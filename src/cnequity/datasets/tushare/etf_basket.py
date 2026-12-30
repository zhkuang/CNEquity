"""Tushare's daily ETF creation and redemption baskets (PCFs).

The exchange of the fund determines the layout, not the exchange of a
component. Shanghai publishes a single cash substitution amount and premium
and discount rates. Shenzhen gives separate creation and redemption amounts
and two margin rates. Both report percentages as points and amounts in CNY.

See https://tushare.pro/document/2?doc_id=471 and
https://tushare.pro/document/2?doc_id=472.
"""

from __future__ import annotations

from datetime import date

import polars as pl

from cnequity.datasets.tushare.etf_rows import parse_rows, row_schema
from cnequity.domain import tushare_etf

_MARKETS = {"etf_sh_cons": "SH", "etf_sz_cons": "SZ"}
FIELDS = {api: ",".join(tushare_etf.FIELDS[api]) for api in _MARKETS}
PRIMARY_KEYS = {api: tushare_etf.PRIMARY_KEYS[api] for api in _MARKETS}
UNITS = {api: tushare_etf.UNITS[api] for api in _MARKETS}
SCHEMAS = {api: row_schema(api) for api in _MARKETS}


def parse(api: str, names: list[str], items: list[list], day: date) -> pl.DataFrame:
    """Parse one session, keeping cash components and zero quantities."""
    market = _MARKETS[api]
    rows = parse_rows(api, names, items, day)
    # Only the ETF has to be listed on this market. The basket can also
    # contain, for example, Hong Kong securities or a 159900.SZ cash leg.
    if not rows["ts_code"].str.contains(rf"^[0-9]{{6}}\.{market}$").all():
        raise ValueError(f"{api}: expected a six-digit {market} ETF ts_code")
    if (rows["qty"] < 0).any():
        raise ValueError(f"{api}: negative qty in basket")
    return rows
