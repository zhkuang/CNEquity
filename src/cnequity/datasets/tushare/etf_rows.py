"""Validate one Tushare ETF response before handing it to the lake writer."""

from __future__ import annotations

from datetime import date

import polars as pl

from cnequity.domain.numeric import finite_float, finite_int64
from cnequity.domain.tushare_etf import FIELDS, PRIMARY_KEYS, SCHEMAS


def row_schema(api: str) -> dict:
    """The writer supplies the version and fetch timestamp."""
    return {field: SCHEMAS[api][field] for field in (*FIELDS[api], "source")}


def _number(value: object, dtype: type) -> float | int | None:
    if value in (None, "", "-", "--"):
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValueError
    if dtype == pl.Int64:
        return finite_int64(value)
    number = finite_float(value)
    if number is None:
        raise ValueError
    return number


def parse_rows(api: str, names: list[str], items: list[list], day: date) -> pl.DataFrame:
    """Map by field name and reject conflicting primary keys across pages."""
    schema = row_schema(api)
    if not names and not items:
        return pl.DataFrame(schema=schema)
    if len(names) != len(FIELDS[api]) or set(names) != set(FIELDS[api]):
        raise ValueError(f"{api}: unexpected response fields")

    expected_day = day.strftime("%Y%m%d")
    rows: dict[tuple, dict] = {}
    for item in items:
        if not isinstance(item, list) or len(item) != len(names):
            raise ValueError(f"{api}: malformed row")
        row = dict(zip(names, item, strict=True))
        for field, value in row.items():
            if isinstance(value, str):
                value = value.strip()
            if field == "trade_date":
                if value != expected_day:
                    raise ValueError(f"{api}: unexpected trade_date")
                row[field] = day
            elif schema[field] == pl.String:
                if value is not None and not isinstance(value, str):
                    raise ValueError(f"{api}: invalid {field}")
                row[field] = value or None
            else:
                try:
                    row[field] = _number(value, schema[field])
                except (ValueError, OverflowError):
                    raise ValueError(f"{api}: invalid {field}") from None
        key = tuple(row[field] for field in PRIMARY_KEYS[api])
        if any(value in (None, "-", "--") for value in key):
            raise ValueError(f"{api}: missing primary key")
        row["source"] = "tushare"
        if key in rows and rows[key] != row:
            raise ValueError(f"{api}: conflicting rows for the same primary key")
        rows[key] = row
    return pl.DataFrame(list(rows.values()), schema=schema)
