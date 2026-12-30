"""Date and symbol scopes for the declared Tushare requests."""

from __future__ import annotations

import re
from calendar import monthrange
from datetime import date, timedelta

from cnequity.domain.tushare_specs_base import Spec


def previous_close(mode: str, day: date) -> date:
    """Last completed observation period. Never shift a publication to this date."""
    if mode == "week":
        return day - timedelta(days=(day.weekday() - 6) % 7)
    months = {"month": 1, "quarter": 3, "year": 12}[mode]
    end_month = ((day.month - 1) // months + 1) * months
    end = date(day.year, end_month, monthrange(day.year, end_month)[1])
    return end if day == end else date(day.year, end_month - months + 1, 1) - timedelta(days=1)


def period_token(mode: str, day: date) -> str:
    if mode == "week":
        return day.strftime("%G%V")
    if mode == "quarter":
        return f"{day.year}Q{(day.month - 1) // 3 + 1}"
    return day.strftime("%Y" if mode == "year" else "%Y%m")


def _dates(spec: Spec, day: date) -> dict[str, str]:
    ymd = day.strftime("%Y%m%d")
    if spec.mode == "snapshot":
        return {}
    if spec.mode == "minute":
        return {"start_date": f"{day} 00:00:00", "end_date": f"{day} 23:59:59"}
    if spec.mode in ("window", "index"):
        return {"start_date": ymd, "end_date": ymd}
    if spec.periodic:
        name = (
            spec.date_param
            or {"month": "m", "year": "year", "week": "week", "quarter": "q"}[spec.mode]
        )
        token = period_token(spec.mode, day)
        if name == "start_week":
            return {"start_week": token, "end_week": token}
        return {name: ymd if name == "period" else token}
    return {spec.date_param or spec.date_col: ymd}


def requests_for(
    spec: Spec,
    day: date,
    index_codes: list[str],
    symbols: dict[str, list[str]] | None = None,
    frequency: str = "5min",
) -> list[dict[str, str]]:
    dates = _dates(spec, day)
    scope = "index" if spec.mode == "index" else spec.scope
    filters = [{}]
    if scope:
        codes = (symbols or {}).get(scope, []) or (index_codes if scope == "index" else [])
        if not codes or any(
            not re.fullmatch(r"[A-Za-z0-9_\-]+(?:\.[A-Za-z0-9_\-]+)*", c) for c in codes
        ):
            raise ValueError(f"configure sources.tushare.symbols.{scope} with explicit codes")
        field = (
            "index_code"
            if spec.mode == "index" and "index_code" in spec.columns
            else spec.code_param
        )
        filters = [{field: c} for c in dict.fromkeys(codes)]
    if spec.mode == "minute" or (spec.realtime and "freq" in spec.columns):
        if frequency.lower() not in {"1min", "5min", "15min", "30min", "60min"}:
            raise ValueError("unsupported minute_frequency")
        dates["freq"] = frequency.upper() if spec.realtime else frequency.lower()
    return [{**p, **f, **dates} for f in filters for p in spec.params]
