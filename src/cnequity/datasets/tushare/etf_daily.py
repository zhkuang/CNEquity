"""Tushare fund_daily in vendor units (https://tushare.pro/document/2?doc_id=127)."""

from __future__ import annotations

from datetime import date

import polars as pl

from cnequity.datasets.tushare.etf_rows import parse_rows, row_schema
from cnequity.domain import tushare_etf

_API = "fund_daily"
FIELDS = ",".join(tushare_etf.FIELDS[_API])
PRIMARY_KEY = tushare_etf.PRIMARY_KEYS[_API]
UNITS = tushare_etf.UNITS[_API]
SCHEMA = row_schema(_API)


def parse(names: list[str], items: list[list], day: date) -> pl.DataFrame:
    """Keep fractional lots and thousands of yuan exactly as reported."""
    frame = parse_rows(_API, names, items, day)
    # Historical fund_daily also returns e.g. 1500011.SZ on 2010-07-26.
    # Never truncate a vendor identifier to a six-digit exchange code.
    if not frame["ts_code"].str.contains(r"^[0-9]{6,7}\.(SH|SZ)$").all():
        raise ValueError("fund_daily: invalid ts_code")
    if frame.select(pl.any_horizontal(pl.col("vol", "amount") < 0).any()).item():
        raise ValueError("fund_daily: negative vol or amount")
    return frame
