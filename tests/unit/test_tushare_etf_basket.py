"""Offline coverage of the two Tushare PCF layouts."""

from __future__ import annotations

from datetime import date

import polars as pl
import pytest

from cnequity.datasets.tushare.etf_basket import FIELDS, PRIMARY_KEYS, SCHEMAS, UNITS, parse

_DAY = date(2026, 6, 25)
_SH = "etf_sh_cons"
_SZ = "etf_sz_cons"
_STOCK = ["20260625", "517030.SH", "00003.HK", "香港中华煤气", 1000, "允许", 30, 0, "5928.35", "HK"]


def test_shanghai_keeps_cross_market_codes_and_distinguishes_missing_from_zero():
    other = ["20260625", "517030.SH", "00001.HK", "长和", 0, "必须", "-", "-", 0, "HK"]
    local = ["20260625", "517030.SH", "688981.SH", "中芯国际", 200, "允许", 73, 0, "-", "SH"]
    rows = parse(_SH, FIELDS[_SH].split(","), [_STOCK, other, local, _STOCK], _DAY)
    assert rows.height == 3
    assert rows["trade_date"].to_list() == [_DAY] * 3
    assert rows["source"].to_list() == ["tushare"] * 3
    by_code = {row["con_code"]: row for row in rows.to_dicts()}
    assert by_code["00003.HK"]["exchange"] == "HK"
    assert by_code["00003.HK"]["cpr"] == 30
    assert by_code["00003.HK"]["rdr"] == 0
    assert by_code["00003.HK"]["sca"] == pytest.approx(5928.35)
    assert by_code["00001.HK"]["qty"] == by_code["00001.HK"]["sca"] == 0
    assert by_code["00001.HK"]["cpr"] is by_code["00001.HK"]["rdr"] is None
    assert by_code["688981.SH"]["sca"] is None
    assert UNITS[_SH]["sca"] == "CNY"


def test_shenzhen_keeps_cash_leg_for_each_fund_and_both_amounts_by_name():
    cash = [
        "20260625", "159051.SZ", "159900.SZ", "申赎现金", 0, "必须", 0, 0, 512407.5, 141173.9, "SZ"
    ]  # fmt: skip
    second = [cash[0], "159052.SZ", *cash[2:]]
    # A relay can reorder fields, including the two cash columns.
    rows = parse(_SZ, FIELDS[_SZ].split(",")[::-1], [cash[::-1], second[::-1]], _DAY)
    assert set(rows["ts_code"]) == {"159051.SZ", "159052.SZ"}
    assert rows["con_code"].to_list() == ["159900.SZ"] * 2
    assert rows["con_name"].to_list() == ["申赎现金"] * 2
    assert rows["sub_flag"].to_list() == ["必须"] * 2
    assert rows["qty"].to_list() == [0, 0]
    assert rows["sub_cc"].to_list() == [512407.5] * 2
    assert rows["red_cc"].to_list() == [141173.9] * 2
    assert "sca" not in rows.columns
    assert UNITS[_SZ]["sub_cc"] == UNITS[_SZ]["red_cc"] == "CNY"


@pytest.mark.parametrize("api", [_SH, _SZ])
def test_empty_basket_is_typed(api):
    frame = parse(api, [], [], _DAY)
    assert frame.is_empty()
    assert frame.schema == SCHEMAS[api]
    assert frame.schema["trade_date"] == pl.Date
    assert frame.schema["qty"] == pl.Int64
    assert UNITS[api]["qty"] == "share"
    assert UNITS[api]["cpr"] == UNITS[api]["rdr"] == "percent"
    assert PRIMARY_KEYS[api] == ["trade_date", "ts_code", "con_code"]


@pytest.mark.parametrize(
    ("field", "invalid"),
    [
        ("trade_date", "20260624"),
        ("ts_code", "159051.SZ"),
        ("ts_code", "bogus.SH"),
        ("con_code", None),
        ("qty", -1),
        ("qty", 0.5),
        ("sca", "invalid"),
    ],
)
def test_invalid_basket_rejected(field, invalid):
    row = _STOCK.copy()
    names = FIELDS[_SH].split(",")
    row[names.index(field)] = invalid
    with pytest.raises(ValueError):
        parse(_SH, names, [row], _DAY)


def test_conflicting_component_amounts_are_not_silently_overwritten():
    changed = _STOCK.copy()
    names = FIELDS[_SH].split(",")
    changed[names.index("sca")] = 100
    with pytest.raises(ValueError, match="conflicting"):
        parse(_SH, names, [_STOCK, changed], _DAY)
