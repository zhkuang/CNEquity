"""Tushare day partitions with optional exact response capture per request."""

from __future__ import annotations

from collections.abc import Callable
from datetime import UTC, date, datetime
from functools import partial
from tempfile import SpooledTemporaryFile
from types import SimpleNamespace

import polars as pl

from cnequity.config import Config
from cnequity.datasets.tushare import declared, etf_basket, etf_daily
from cnequity.datasets.tushare.scopes import previous_close
from cnequity.domain.tushare_etf import FIELDS
from cnequity.orchestrator.outcomes import SourcePayloadError, SourceUnavailableError
from cnequity.run_scope import backfill_of
from cnequity.sources.raw_capture import archive_response, configured_archive, exact_response_bytes
from cnequity.sources.tushare import SOURCE, TushareClient, TusharePaginationError, TushareRefused
from cnequity.steps.common import walk_day_backfill
from cnequity.steps.http_common import verify_raw_archive, write_fetched
from cnequity.storage.raw_archive import RawArchiveError

# Never apply a fund filter here. Coverage settles for an entire market day.
Parser = Callable[[list[str], list[list], date], pl.DataFrame]
SESSION_TABLES: dict[str, tuple[Parser, str]] = {
    "fund_daily": (etf_daily.parse, "Listed fund daily bars including ETFs (Tushare)"),
    "etf_sh_cons": (partial(etf_basket.parse, "etf_sh_cons"), "SSE ETF baskets (Tushare)"),
    "etf_sz_cons": (partial(etf_basket.parse, "etf_sz_cons"), "SZSE ETF baskets (Tushare)"),
}


def session_run(api: str, parse: Parser) -> Callable[[Config, date, str], dict]:
    fields = ",".join(FIELDS[api])

    def fetch(client: TushareClient, day: date) -> pl.DataFrame:
        size = client.config.tushare_session_page_size
        names, items = client.all_rows(
            api, {"trade_date": day.strftime("%Y%m%d")}, fields, page_size=size, max_pages=5000
        )
        frame = parse(names, items, day)
        if len(items) > size and frame.height != len(items):
            raise ValueError(f"{api}: overlapping keys in paginated result")
        return frame

    return day_run(api, fetch, "trade_date")


def day_run(
    api: str,
    fetch: Callable[[TushareClient, date], pl.DataFrame],
    date_col: str,
    *,
    sparse: bool = False,
    calendar: bool = False,
    snapshot: bool = False,
    scoped: bool = False,
    period: str = "",
) -> Callable[[Config, date, str], dict]:
    """Use the same capture, verification and publication for daily and backfill."""
    dataset = f"ts_{api}"

    def run(config: Config, trade_date: date, run_id: str) -> dict:
        if not 1 <= config.tushare_session_page_size <= 3000:
            raise ValueError("sources.tushare.session_page_size must be between 1 and 3000")
        counts: dict[date, int] = {}

        def fetch_day(day: date) -> pl.DataFrame:
            scope = f"day:{day.isoformat()}"
            # Keep only wire bytes, not HTTP requests (which contain credentials).
            # Large batches spill to a temporary file deleted on every exit path.
            receipts = []

            def capture(params, response, body):
                wire = exact_response_bytes(response)
                buffer.write(wire)
                receipts.append(
                    (
                        len(wire),
                        params,
                        str(response.url.copy_with(query=None)),
                        response.status_code,
                        response.headers.get("content-type"),
                        datetime.now(UTC),
                    )
                )

            with SpooledTemporaryFile(max_size=8 * 1024 * 1024) as buffer:
                try:
                    callback = capture if config.should_archive_raw(dataset) else None
                    with TushareClient(config, on_page=callback) as client:
                        frame = fetch(client, day)
                    if frame.is_empty() and not sparse:
                        raise SourceUnavailableError(f"{dataset}: no rows for {day}")
                    if not frame.is_empty():
                        if frame[date_col].null_count() or not (frame[date_col] == day).all():
                            raise ValueError(f"{api}: invalid {date_col}")
                        declared.check_market_rows(api, frame)
                except TushareRefused as exc:
                    if getattr(exc, "reason_code", None) != "source_unavailable":
                        raise
                    raise SourceUnavailableError(
                        f"{api}: upstream unavailable ({exc.code})"
                    ) from exc
                except (ValueError, TusharePaginationError) as exc:
                    raise SourcePayloadError(str(exc)) from exc

                if receipts:
                    archive = configured_archive(
                        config, dataset, run_id=run_id, request_scope=scope, source=SOURCE
                    )
                    buffer.seek(0)
                    for size, params, url, status, content_type, captured_at in receipts:
                        wire = buffer.read(size)
                        if len(wire) != size:
                            raise RawArchiveError(f"{api}: truncated page buffer")
                        archive_response(
                            archive,
                            dataset,
                            SimpleNamespace(
                                content=wire,
                                status_code=status,
                                headers={"content-type": content_type},
                            ),
                            source=SOURCE,
                            run_id=run_id,
                            request_scope=scope,
                            url=url,
                            captured_at=captured_at,
                            request_params={"api_name": api, **params},
                            pagination={k: params[k] for k in ("limit", "offset") if k in params},
                        )
                if not frame.is_empty() and config.should_archive_raw(dataset):
                    counts[day] = len(receipts)
                return frame

        def publish(part: pl.DataFrame, batch_id: str) -> dict:
            day = part[date_col].unique().item()
            evidence = None
            if config.should_archive_raw(dataset):
                evidence = verify_raw_archive(
                    config, dataset, run_id, source=SOURCE, request_scope=f"day:{day.isoformat()}"
                )
                if len(evidence.record_keys) != counts.pop(day):
                    raise RawArchiveError(f"{api}: missing page receipt")
            return write_fetched(
                config,
                run_id,
                dataset,
                part,
                source=SOURCE,
                batch_id=batch_id,
                raw_archive_evidence=evidence,
            )

        if snapshot:
            from cnequity.domain.market_time import shanghai_today

            if backfill_of(config).active:
                raise ValueError(f"{dataset}: snapshots cannot be backdated")
            trade_date = shanghai_today()
        if period and not backfill_of(config).active:
            trade_date = previous_close(period, trade_date)

        if backfill_of(config).active:
            return walk_day_backfill(
                config,
                trade_date,
                run_id,
                dataset,
                fetch_day,
                source=SOURCE,
                date_col=date_col,
                calendar_days=calendar or bool(period) or date_col == "event_date",
                allow_empty_days=sparse,
                # A previously stored subset cannot settle a different index universe.
                existing_dates_fn=(lambda days: set()) if scoped or period else None,
                date_filter=(lambda d: previous_close(period, d) == d) if period else None,
                floor=None,
                flush_days=1,
                max_consecutive_failures=3,
                publish_fn=publish,
            )
        result = fetch_day(trade_date)
        if result.is_empty():
            return {"status": "success", "rows_written": 0, "reason": "no rows for the day"}
        return publish(result, "batch-0")

    return run
