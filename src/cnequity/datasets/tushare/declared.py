"""Parse and validate complete Tushare request scopes without rescaling vendor data."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from datetime import date, datetime

import polars as pl

from cnequity.datasets.tushare.scopes import period_token, requests_for
from cnequity.domain.numeric import finite_float, finite_int64
from cnequity.domain.tushare_specs import SPECS
from cnequity.orchestrator.outcomes import SourceUnavailableError
from cnequity.sources.tushare import TushareClient


def _value(raw, dtype):
    if isinstance(raw, str):
        raw = raw.strip()
    if raw in (None, "", "-", "--"):
        return None
    if isinstance(raw, bool) or not isinstance(raw, (str, int, float)):
        raise ValueError
    if dtype == pl.String:
        if not isinstance(raw, (str, int)):
            raise ValueError
        return str(raw)
    if dtype == pl.Date:
        text = str(raw)
        if re.fullmatch(r"(?:\d{8}|\d{4}-\d{2}-\d{2})[ T]00:00:00", text):
            text = text.split(" ")[0].split("T")[0]
        if not re.fullmatch(r"(?:[0-9]{8}|[0-9]{4}-[0-9]{2}-[0-9]{2})", text):
            raise ValueError
        return date.fromisoformat(text)
    if dtype == pl.Int64:
        return finite_int64(raw)
    if dtype == pl.Float64:
        number = finite_float(raw)
        if number is not None:
            return number
    raise ValueError


def parse(
    api: str, names: list[str], rows: list[list], day: date, params: dict[str, str]
) -> pl.DataFrame:
    spec = SPECS[api]
    required = set(spec.columns) - set(spec.inject)
    if spec.passthrough:
        required &= (
            set(spec.key) | {spec.date_col, spec.period_field, spec.code_param} | set(spec.positive)
        )
    if (
        not names
        or len(names) != len(set(names))
        or not required.issubset(names)
        or (not spec.passthrough and set(names) - set(spec.columns))
    ):
        raise ValueError(f"{api}: unexpected response fields")
    schema = {k: v for k, v in spec.schema.items() if k not in ("data_version", "fetched_at")}
    values = []
    occurrences: Counter[str] = Counter()
    for item in rows:
        if len(item) != len(names):
            raise ValueError(f"{api}: invalid row width")
        original = dict(zip(names, item, strict=True))
        # The NAV feed also carries placeholders for funds without a valuation.
        # Never invent a disclosure date or convert a missing NAV to zero.
        if api == "fund_nav" and original["unit_nav"] is None and original["ann_date"] is None:
            continue
        row = {}
        for name in spec.columns:
            raw = original.get(name, params.get(name) if name in spec.inject else None)
            try:
                row[name] = _value(raw, spec.columns[name])
            except (ValueError, OverflowError):
                raise ValueError(f"{api}: invalid {name}") from None
        if spec.mode == "snapshot":
            if spec.realtime:
                stamp = str(row["trade_time"])
                try:
                    observed = datetime.fromisoformat(stamp)
                except ValueError:
                    raise ValueError(f"{api}: invalid trade_time") from None
                if observed.tzinfo is not None or observed.date() != day:
                    raise ValueError(f"{api}: stale or future trade_time")
                if "freq" in spec.columns and len(stamp) < 14:
                    raise ValueError(f"{api}: incomplete minute trade_time")
            row[spec.date_col] = day
        elif spec.mode == "minute":
            stamp = datetime.fromisoformat(str(row["trade_time"]))
            if stamp.tzinfo is not None or stamp.date() != day or len(str(row["trade_time"])) < 14:
                raise ValueError(f"{api}: invalid local trade_time")
            row[spec.date_col] = day
        elif spec.period_field:
            marker = str(row[spec.period_field]).upper().replace("-", "")
            if marker != period_token(spec.mode, day):
                raise ValueError(f"{api}: wrong observation period")
            row[spec.date_col] = day
        if spec.passthrough:
            extra = {k: v for k, v in original.items() if k not in spec.columns}
            row["extra_json"] = json.dumps(
                extra, ensure_ascii=False, sort_keys=True, allow_nan=False, separators=(",", ":")
            )
        if spec.row_id:
            # Two identical trades in one response can both be genuine. Assign
            # stable multiplicities after combining all pages of one scope.
            identity = json.dumps(
                [params, row], default=str, sort_keys=True, ensure_ascii=False, allow_nan=False
            )
            digest = hashlib.sha256(identity.encode()).hexdigest()
            occurrences[digest] += 1
            row["row_id"] = f"{digest}-{occurrences[digest]}"
        if row[spec.date_col] != day:
            raise ValueError(f"{api}: wrong {spec.date_col}")
        if any(row[k] is None for k in spec.key):
            raise ValueError(f"{api}: missing primary key")
        for k, v in params.items():
            # Query bounds are not a row's reporting period or bar end.
            # Validate the requested date against the partition column above.
            if k in ("start_date", "end_date", "start_week", "end_week"):
                continue
            if k == "freq" and k in row and str(row[k]).lower() == str(v).lower():
                row[k] = v
                continue
            if k in row and k != spec.date_col and row[k] != v:
                raise ValueError(f"{api}: response outside requested {k}")
        for k in spec.positive:
            if row[k] is None or row[k] <= 0:
                raise ValueError(f"{api}: expected positive {k}")
        for k in spec.nonnegative:
            if row[k] is not None and row[k] < 0:
                raise ValueError(f"{api}: negative {k}")
        if api in ("trade_cal", "hk_tradecal", "us_tradecal", "fut_trade_cal") and row[
            "is_open"
        ] not in (0, 1):
            raise ValueError("trade_cal: invalid open flag")
        row["source"] = "tushare"
        values.append(row)
    return pl.DataFrame(values, schema=schema)


def check_market_rows(api: str, frame: pl.DataFrame) -> None:
    """Reject contradictory observations before archiving or staging a day."""
    if api == "stk_auction_o" and frame.n_unique(subset=["trade_date", "ts_code"]) != frame.height:
        raise ValueError(f"{api}: conflicting opening auction observations")
    if "vol" in frame.columns and frame.select((pl.col("vol") < 0).any()).item():
        raise ValueError(f"{api}: negative volume")
    if not {"open", "high", "low", "close"} <= set(frame.columns):
        return
    o, h, low, c = map(pl.col, ("open", "high", "low", "close"))
    invalid = (h < low) | (h < o) | (h < c) | (low > o) | (low > c)
    if "amount" in frame.columns:
        invalid |= pl.col("amount") < 0
    # A suspended security may have only a reference close and no trades.
    if "vol" in frame.columns:
        invalid |= (pl.col("vol") > 0) & pl.any_horizontal(
            o.is_null(), h.is_null(), low.is_null(), c.is_null()
        )
    if api not in {"repo_daily", "fut_daily", "fut_daily_adj", "fut_weekly_monthly"}:
        invalid |= pl.any_horizontal(o < 0, h < 0, low < 0, c < 0)
        if "vol" in frame.columns:
            invalid |= (pl.col("vol") > 0) & (low == 0)
    invalid |= pl.all_horizontal(o.is_null(), h.is_null(), low.is_null(), c.is_null())
    if frame.select(invalid.any()).item():
        raise ValueError(f"{api}: inconsistent OHLC or turnover")


def fetch(api: str, client: TushareClient, day: date) -> pl.DataFrame:
    spec = SPECS[api]
    size = min(client.config.tushare_session_page_size, spec.page_size)
    frames = []
    cfg = client.config
    for params in requests_for(
        spec, day, cfg.tushare_index_codes, cfg.tushare_symbols, cfg.tushare_minute_frequency
    ):
        if api == "stk_nineturn":
            params["trade_date"] = f"{day} 00:00:00"
        if spec.realtime:
            # The provider omits trade_time on default daily quote responses.
            fields = ",".join(spec.columns) if api in ("rt_k", "rt_etf_k") else spec.fields
            names, rows = client.rows(api, params, fields)
        else:
            names, rows = client.all_rows(api, params, spec.fields, page_size=size, max_pages=5000)
        part = parse(api, names, rows, day, params)
        if part.is_empty() and not spec.sparse and params.get("list_status") != "P":
            raise SourceUnavailableError(f"{api}: empty request scope for {day}")
        frames.append(part)
    frame = pl.concat(frames)
    if frame.n_unique(subset=list(spec.key)) != frame.height:
        raise ValueError(f"{api}: duplicate key across rows, pages or scopes")
    return frame
