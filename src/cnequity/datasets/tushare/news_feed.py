"""Tushare news (https://tushare.pro/document/2?doc_id=143).

The publisher comes from the request. A flash may have a body but no title,
and the time on the wire is the publisher's Shanghai clock.
"""

from __future__ import annotations

from datetime import date

import polars as pl

from cnequity.datasets.tushare.information_rows import event_id, published_at
from cnequity.domain.market_time import SHANGHAI_TZ
from cnequity.domain.tushare_information import ROW_SCHEMAS


def parse(
    api: str, names: list[str], items: list[list], day: date, *, src: str = ""
) -> pl.DataFrame:
    """Keep distinct same-second flashes, collapsing exact overlaps across windows."""
    if api != "news":
        raise ValueError("news: unexpected API")
    if not isinstance(src, str) or not src.strip():
        raise ValueError("news: a publisher src is required")
    src = src.strip()
    schema = ROW_SCHEMAS[api]
    if not names and not items:
        return pl.DataFrame(schema=schema)
    if len(names) != 3 or set(names) != {"datetime", "title", "content"}:
        raise ValueError("news: unexpected response fields")

    rows = {}
    for item in items:
        if not isinstance(item, list) or len(item) != len(names):
            raise ValueError("news: malformed row")
        row = dict(zip(names, item, strict=True))
        value = row["datetime"]
        if not isinstance(value, str) or value.strip()[2:3] == ":":
            raise ValueError("news: missing publication date")
        stamp = published_at(value, day)
        if stamp is None or stamp.astimezone(SHANGHAI_TZ).date() != day:
            raise ValueError("news: missing or out-of-day publication time")
        title, content = row["title"], row["content"]
        if title is not None and not isinstance(title, str):
            raise ValueError("news: invalid title")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("news: missing or invalid content")
        title = (title or "").strip() or None
        content = content.strip()
        key = event_id(api, src, stamp.isoformat(), title or "", content)
        rows[key] = {
            "event_id": key,
            "event_date": day,
            "published_at": stamp,
            "src": src,
            "title": title,
            "content": content,
            "source": "tushare",
        }
    return pl.DataFrame(list(rows.values()), schema=schema)
