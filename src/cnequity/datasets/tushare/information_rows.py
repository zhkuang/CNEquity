"""Stable event identities and vendor timestamps for Tushare information feeds."""

from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, time, timezone

from cnequity.domain.market_time import SHANGHAI_TZ as SHANGHAI


def event_id(*parts: str | None) -> str:
    raw = json.dumps(parts, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def published_at(value: object, day: date, *, midnight_unknown: bool = False) -> datetime | None:
    """The date on a disclosure can differ from its release timestamp."""
    if value is None or (isinstance(value, str) and value.strip() in {"", "-", "--"}):
        return None
    if not isinstance(value, (datetime, str)):
        raise ValueError("invalid publication time")
    text = str(value).strip()
    if ":" not in text:
        # A date alone has no observable intraday publication time.
        date.fromisoformat(text)
        return None
    if text[2:3] == ":":
        text = f"{day.isoformat()} {text}"
    stamp = datetime.fromisoformat(text)
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=SHANGHAI)
    if midnight_unknown and stamp.astimezone(SHANGHAI).time() == time.min:
        return None
    return stamp.astimezone(timezone.utc)
