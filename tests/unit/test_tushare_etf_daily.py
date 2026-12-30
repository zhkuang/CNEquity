"""Offline checks for fund_daily, including its original units."""

from __future__ import annotations

from datetime import date

import polars as pl
import pytest

from cnequity.datasets.tushare import etf_daily

_DAY = date(2025, 6, 17)
_FIELDS = "ts_code,trade_date,open,high,low,close,pre_close,change,pct_chg,vol,amount".split(",")
_ROW = [
    "510330.SH",
    "20250617",
    4.015,
    4.022,
    4,
    4.014,
    4.015,
    -0.001,
    -0.0249,
    440272.04,
    176617.125,
]


def test_daily_fields_are_mapped_by_name_without_unit_conversion():
    frame = etf_daily.parse(_FIELDS[::-1], [_ROW[::-1], _ROW[::-1]], _DAY)
    assert frame.schema == etf_daily.SCHEMA
    assert frame.schema["trade_date"] == pl.Date
    assert all(frame.schema[name] == pl.Float64 for name in _FIELDS[2:])
    assert frame.to_dicts() == [
        {**dict(zip(_FIELDS, _ROW, strict=True)), "trade_date": _DAY, "source": "tushare"}
    ]
    assert etf_daily.FIELDS.split(",") == _FIELDS
    assert etf_daily.PRIMARY_KEY == ["ts_code", "trade_date"]
    assert etf_daily.UNITS["vol"] == "lot"
    assert etf_daily.UNITS["amount"] == "1k_CNY"
    assert etf_daily.UNITS["pct_chg"] == "percent"


def test_historical_vendor_identifiers_are_not_truncated():
    rows = [[code, *_ROW[1:]] for code in ("1500011.SZ", "150001.SZ")]
    frame = etf_daily.parse(_FIELDS, rows, _DAY)
    assert frame["ts_code"].to_list() == ["1500011.SZ", "150001.SZ"]


def test_daily_preserves_nulls_and_zeroes():
    row = ["159919.SZ", "20250617", None, None, None, 3.8, None, None, None, 0, 0]
    frame = etf_daily.parse(_FIELDS, [_ROW, row], _DAY)
    assert frame["ts_code"].to_list() == ["510330.SH", "159919.SZ"]
    assert frame["pre_close"].to_list() == [4.015, None]
    assert frame["vol"].to_list() == [440272.04, 0.0]
    assert frame["amount"].to_list() == [176617.125, 0.0]
    assert etf_daily.parse([], [], _DAY).schema == etf_daily.SCHEMA


@pytest.mark.parametrize(
    ("field", "invalid"),
    [
        ("ts_code", None),
        ("ts_code", "510330"),
        ("trade_date", "20250618"),
        ("close", "bad"),
        ("vol", -0.5),
        ("amount", float("nan")),
        ("pct_chg", float("inf")),
        ("high", True),
    ],
)
def test_invalid_daily_row_rejects_the_session(field, invalid):
    row = ["159919.SZ", *_ROW[1:]]
    row[_FIELDS.index(field)] = invalid
    with pytest.raises(ValueError):
        etf_daily.parse(_FIELDS, [_ROW, row], _DAY)


def test_daily_rejects_bad_shapes_and_conflicting_keys():
    with pytest.raises(ValueError, match="fields"):
        etf_daily.parse([*_FIELDS[:-1], "vol"], [_ROW], _DAY)
    with pytest.raises(ValueError, match="fields"):
        etf_daily.parse(_FIELDS[:-1], [_ROW[:-1]], _DAY)
    with pytest.raises(ValueError, match="malformed"):
        etf_daily.parse(_FIELDS, [_ROW[:-1]], _DAY)
    with pytest.raises(ValueError, match="conflicting"):
        etf_daily.parse(_FIELDS, [_ROW, [*_ROW[:-1], 0]], _DAY)
