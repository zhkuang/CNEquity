"""Tushare issuer and index announcements, preserving document associations."""

from __future__ import annotations

from datetime import date
from urllib.parse import urlsplit

import polars as pl

from cnequity.datasets.tushare.information_rows import event_id, published_at
from cnequity.domain.tushare_information import ROW_SCHEMAS

_REQUIRED = {
    "anns_d": {"ann_date", "ts_code", "title", "url"},
    "idx_anns": {"ann_date", "source", "type", "title"},
}


def _text(record: dict, field: str, *, required: bool = False) -> str | None:
    value = record.get(field)
    if value is not None and not isinstance(value, str):
        raise ValueError(f"invalid announcement {field}")
    value = value.strip() if value else None
    if value in (None, "", "-", "--"):
        if required:
            raise ValueError(f"missing announcement {field}")
        return None
    return value


def _issuer_time(record: dict, day: date):
    # A gateway may supply either spelling. Midnight is a date placeholder.
    times = {
        published_at(record.get(field), day, midnight_unknown=True)
        for field in ("rec_time", "ann_time")
    }
    times.discard(None)
    if len(times) > 1:
        raise ValueError("conflicting rec_time and ann_time")
    return next(iter(times), None)


def parse(
    api: str, names: list[str], items: list[list], day: date, *, src: str = ""
) -> pl.DataFrame:
    """Parse one announcement date. A publication timestamp can precede it."""
    schema = ROW_SCHEMAS[api]
    if not names and not items:
        return pl.DataFrame(schema=schema)
    if len(set(names)) != len(names) or not _REQUIRED[api].issubset(names):
        raise ValueError(f"{api}: unexpected announcement fields")

    rows = {}
    for item in items:
        if not isinstance(item, list) or len(item) != len(names):
            raise ValueError(f"{api}: malformed row")
        record = dict(zip(names, item, strict=True))
        if _text(record, "ann_date") != day.strftime("%Y%m%d"):
            raise ValueError(f"{api}: unexpected ann_date")
        title = _text(record, "title", required=True)
        url = _text(record, "url", required=api == "anns_d")
        if url:
            parts = urlsplit(url)
            if (
                parts.scheme not in ("https", "http")
                or not parts.hostname
                or parts.username is not None
            ):
                raise ValueError(f"{api}: invalid url")
        if api == "anns_d":
            # A document can belong to both a stock and a convertible bond.
            # Different links under the same title are distinct observations.
            code = _text(record, "ts_code", required=True)
            key = event_id(api, day.isoformat(), code, url)
            extra = {"ts_code": code, "name": _text(record, "name")}
            timestamp = _issuer_time(record, day)
        else:
            publisher = _text(record, "source", required=True)
            category = _text(record, "type")
            key = event_id(api, day.isoformat(), publisher, category, title, url)
            extra = {"publisher": publisher, "type": category}
            timestamp = None
        row = {
            "event_id": key,
            "event_date": day,
            "published_at": timestamp,
            "title": title,
            "url": url,
            "source": "tushare",
            **extra,
        }
        if key in rows and rows[key] != row:
            raise ValueError(f"{api}: conflicting rows for the same announcement")
        rows[key] = row
    return pl.DataFrame(list(rows.values()), schema=schema)
