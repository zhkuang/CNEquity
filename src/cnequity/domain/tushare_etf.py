"""Tushare ETF contracts shared by the registry and the source adapters.

Keys here are API names. The lake adds a `ts_` prefix because these tables
retain vendor identifiers, fields and units, including fractional lots.
"""

import polars as pl

_BASKET = {
    "trade_date": pl.Date,
    "ts_code": pl.String,
    "con_code": pl.String,
    "con_name": pl.String,
    "qty": pl.Int64,
    "sub_flag": pl.String,
    "cpr": pl.Float64,
    "rdr": pl.Float64,
}
_COLUMNS = {
    "fund_daily": {
        "ts_code": pl.String,
        "trade_date": pl.Date,
        "open": pl.Float64,
        "high": pl.Float64,
        "low": pl.Float64,
        "close": pl.Float64,
        "pre_close": pl.Float64,
        "change": pl.Float64,
        "pct_chg": pl.Float64,
        "vol": pl.Float64,
        "amount": pl.Float64,
    },
    "etf_sh_cons": {**_BASKET, "sca": pl.Float64, "exchange": pl.String},
    "etf_sz_cons": {
        **_BASKET,
        "sub_cc": pl.Float64,
        "red_cc": pl.Float64,
        "exchange": pl.String,
    },
}
FIELDS = {api: tuple(columns) for api, columns in _COLUMNS.items()}
SCHEMAS = {
    api: {
        **columns,
        "source": pl.String,
        "data_version": pl.String,
        "fetched_at": pl.Datetime(time_unit="us", time_zone="UTC"),
    }
    for api, columns in _COLUMNS.items()
}
PRIMARY_KEYS = {
    "fund_daily": ["ts_code", "trade_date"],
    "etf_sh_cons": ["trade_date", "ts_code", "con_code"],
    "etf_sz_cons": ["trade_date", "ts_code", "con_code"],
}
_BASKET_UNITS = {"qty": "share", "cpr": "percent", "rdr": "percent"}
UNITS = {
    "fund_daily": {
        "open": "CNY",
        "high": "CNY",
        "low": "CNY",
        "close": "CNY",
        "pre_close": "CNY",
        "change": "CNY",
        "pct_chg": "percent",
        "vol": "lot",
        "amount": "1k_CNY",
    },
    "etf_sh_cons": {**_BASKET_UNITS, "sca": "CNY"},
    "etf_sz_cons": {**_BASKET_UNITS, "sub_cc": "CNY", "red_cc": "CNY"},
}
