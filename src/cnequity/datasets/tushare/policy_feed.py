"""National Policy Repository (https://tushare.pro/document/2?doc_id=406)."""

from __future__ import annotations

from datetime import date

import polars as pl

from cnequity.datasets.tushare.information_rows import event_id, published_at
from cnequity.domain.market_time import SHANGHAI_TZ
from cnequity.domain.tushare_information import ROW_SCHEMAS

_DEFAULT = {"pubtime", "title", "pcode", "puborg", "ptype"}
_ALLOWED = _DEFAULT | {"url", "content_html"}


def _text(value: object, field: str) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f"npr: invalid {field}")
    if value.strip() in {"", "-", "--"}:
        return None
    # The optional original HTML is opaque text, including its whitespace.
    return value if field == "content_html" else value.strip()


def parse(
    api: str, names: list[str], items: list[list], day: date, *, src: str = ""
) -> pl.DataFrame:
    """Keep policy metadata even when this subscription has no document text."""
    if api != "npr":
        raise ValueError(f"unexpected policy API: {api}")
    schema = ROW_SCHEMAS[api]
    if not names and not items:
        return pl.DataFrame(schema=schema)
    if len(set(names)) != len(names) or not _DEFAULT <= set(names) <= _ALLOWED:
        raise ValueError("npr: unexpected response fields")

    rows = {}
    for item in items:
        if not isinstance(item, list) or len(item) != len(names):
            raise ValueError("npr: malformed row")
        raw = dict(zip(names, item, strict=True))
        value = _text(raw["pubtime"], "pubtime")
        if not value or value[2:3] == ":":
            raise ValueError("npr: missing publication date")
        stamp = published_at(value, day)
        local_day = stamp.astimezone(SHANGHAI_TZ).date() if stamp else date.fromisoformat(value)
        if local_day != day:
            raise ValueError("npr: mismatched publication date")

        row = {k: _text(raw.get(k), k) for k in _ALLOWED - {"pubtime"}}
        if not row["title"]:
            raise ValueError("npr: missing title")
        # Document numbers can be absent. An enriched response must identify
        # the same document as the default five-column metadata.
        key = event_id(
            api,
            day.isoformat(),
            stamp.isoformat() if stamp else None,
            row["title"],
            row["pcode"],
            row["puborg"],
        )
        record = dict(row, event_id=key, event_date=day, published_at=stamp, source="tushare")
        if key in rows and record != rows[key]:
            raise ValueError("npr: conflicting rows for the same policy")
        rows[key] = record
    return pl.DataFrame(list(rows.values()), schema=schema)
