"""Metadata only for long-form news, CCTV segments and PBoC reports."""

from __future__ import annotations

from datetime import date
from urllib.parse import urlsplit

import polars as pl

from cnequity.datasets.tushare.information_rows import event_id, published_at
from cnequity.domain.market_time import SHANGHAI_TZ
from cnequity.domain.tushare_information import ROW_SCHEMAS

FIELDS = {
    "major_news": ("pub_time", "title", "src"),
    "cctv_news": ("date", "title"),
    "monetary_policy": ("pub_date", "title", "url", "pdf_url"),
}


def _link(value: str | None) -> str | None:
    if not value:
        return None
    parts = urlsplit(value)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
        raise ValueError("monetary_policy: invalid report URL")
    return value


def parse(
    api: str, names: list[str], items: list[list], day: date, *, src: str = ""
) -> pl.DataFrame:
    """A release date alone is never evidence for an intraday timestamp."""
    expected = FIELDS[api]
    # Even a sparse day must return the requested fields to confirm the query.
    if len(names) != len(expected) or set(names) != set(expected):
        raise ValueError(f"{api}: unexpected response fields")
    records = {}
    for item in items:
        if not isinstance(item, list) or len(item) != len(names):
            raise ValueError(f"{api}: malformed row")
        raw = {}
        for name, value in zip(names, item, strict=True):
            if value is not None and not isinstance(value, str):
                raise ValueError(f"{api}: invalid {name}")
            text = (value or "").strip()
            raw[name] = text if text not in ("", "-", "--") else None
        title = raw["title"]
        value = raw[expected[0]]
        if not title or not value:
            raise ValueError(f"{api}: missing title or date")
        stamp = None
        extra = {}
        if api == "major_news":
            if not src or raw["src"] != src:
                raise ValueError("major_news: unexpected publisher")
            stamp = published_at(value, day)
            if not stamp or value[2:3] == ":" or stamp.astimezone(SHANGHAI_TZ).date() != day:
                raise ValueError("major_news: missing or out-of-day publication time")
            extra = {"src": src}
        elif value not in (day.isoformat(), day.strftime("%Y%m%d")):
            raise ValueError(f"{api}: unexpected publication date")
        elif api == "monetary_policy":
            extra = {"url": _link(raw["url"]), "pdf_url": _link(raw["pdf_url"])}
        key = event_id(api, day.isoformat(), stamp.isoformat() if stamp else None, src, title)
        row = {
            "event_id": key,
            "event_date": day,
            "published_at": stamp,
            "title": title,
            "source": "tushare",
            **extra,
        }
        if key in records and records[key] != row:
            raise ValueError(f"{api}: conflicting records for the same release")
        records[key] = row
    return pl.DataFrame(list(records.values()), schema=ROW_SCHEMAS[api])
