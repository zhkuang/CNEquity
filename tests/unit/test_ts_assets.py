"""Scope, identity and publication-date checks for the extra asset families."""

import json
from datetime import date

import pytest

from cnequity.datasets.tushare.declared import parse
from cnequity.datasets.tushare.scopes import requests_for
from cnequity.domain.tushare_assets import ASSETS

DAY = date(2024, 6, 30)


def test_fund_share_uses_exchange_codes_and_otc():
    assert [p["market"] for p in requests_for(ASSETS["fund_share"], DAY, [])] == ["SH", "SZ", "O"]


def test_fund_nav_empty_placeholders_do_not_become_prices():
    fields = ["ts_code", "nav_date", "ann_date", "unit_nav"]
    missing = ["167503.SZ", "20240630", None, None]
    actual = ["510300.SH", "20240630", "20240701", 1.23]
    out = parse("fund_nav", fields, [missing, actual], DAY, {})
    assert out["ts_code"].to_list() == ["510300.SH"]
    with pytest.raises(ValueError, match="primary key"):
        parse("fund_nav", fields, [[*missing[:3], 1.0]], DAY, {})


def test_sge_contract_sizes_are_numeric():
    frame = parse("sge_basic", ["ts_code", "t_unit", "p_unit"], [["Au99.95", 1000.0, 1.0]], DAY, {})
    assert frame["t_unit"][0] == 1000.0
    assert frame["p_unit"][0] == 1.0


def test_opening_auction_conflicting_amounts_remain_separate():
    fields = "ts_code open high low close vol amount vwap trade_date".split()
    rows = [
        ["000001.SZ", 11.36, 11.36, 11.33, 11.34, 419200, amount, 11.36, "20240630"]
        for amount in [4760039.04, 4760040.0]
    ]
    frame = parse("stk_auction_o", fields, rows, DAY, {"ts_code": "000001.SZ"})
    assert frame["amount"].to_list() == [4760039.04, 4760040.0]
    assert frame["row_id"].n_unique() == 2


def test_security_and_vip_reports_use_different_universes():
    for name in ("income", "cashflow", "balancesheet", "express"):
        scoped = ASSETS[name]
        with pytest.raises(ValueError, match="stock"):
            requests_for(scoped, DAY, [])
        assert requests_for(scoped, DAY, [], {"stock": ["600519.SH"]}) == [
            {"ts_code": "600519.SH", "period": "20240630"}
        ]
        assert requests_for(ASSETS[name + "_vip"], DAY, []) == [{"period": "20240630"}]


def test_revisions_preserve_disclosure_dates_and_unknown_fields():
    names = ["ts_code", "ann_date", "f_ann_date", "end_date", "total_revenue", "vendor_extra"]
    first = ["600519.SH", "20240801", "20240802", "20240630", 1.0, "A"]
    later = ["600519.SH", "20240901", "20240902", "20240630", 1.5, "B"]
    frame = parse(
        "income", names, [first, later], DAY, {"ts_code": "600519.SH", "period": "20240630"}
    )
    assert frame["ann_date"].to_list() == [date(2024, 8, 1), date(2024, 9, 1)]
    assert frame["f_ann_date"].to_list() == [date(2024, 8, 2), date(2024, 9, 2)]
    assert frame["end_date"].to_list() == [DAY, DAY]
    assert frame["row_id"].n_unique() == 2
    assert json.loads(frame["extra_json"][0]) == {"vendor_extra": "A"}
    with pytest.raises(ValueError, match="end_date"):
        parse("income", names, [first], date(2023, 12, 31), {})


def test_announcement_and_holding_dates_are_separate():
    frame = parse(
        "fund_portfolio",
        ["ts_code", "symbol", "ann_date", "end_date", "mkv"],
        [["159996.SZ", "000001.SZ", "20240717", "20240630", 3480]],
        date(2024, 7, 17),
        {"ann_date": "20240717"},
    )
    assert frame["end_date"][0] == DAY
    assert ASSETS["fund_portfolio"].date_col == "ann_date"


def test_identical_trade_prints_have_stable_separate_identities():
    names = ["trade_date", "ts_code", "price", "vol", "amount", "buyer", "seller"]
    row = ["20240630", "000001.SZ", 6.7, 10, 67, "buyer", "seller"]

    def replay():
        return parse("block_trade", names, [row, row], DAY, {"trade_date": "20240630"})["row_id"]

    assert replay().n_unique() == 2
    assert replay().to_list() == replay().to_list()


def test_grouping_parameter_keeps_same_segment_from_different_groupings_separate():
    names = ["ts_code", "end_date", "bz_item", "bz_sales"]
    row = ["600519.SH", "20240630", "其他", 1.5]
    params = requests_for(ASSETS["fina_mainbz"], DAY, [], {"stock": ["600519.SH"]})
    frames = [parse("fina_mainbz", names, [row], DAY, p) for p in params]
    assert {f["type"][0] for f in frames} == {"P", "D", "I", "S"}
    assert len({f["row_id"][0] for f in frames}) == 4


def test_week_and_month_use_source_keys():
    assert requests_for(ASSETS["broker_recommend"], DAY, []) == [{"month": "202406"}]
    assert requests_for(ASSETS["fut_weekly_detail"], DAY, []) == [
        {"start_week": "202426", "end_week": "202426"}
    ]
    assert requests_for(ASSETS["fut_weekly_monthly"], DAY, []) == [
        {"trade_date": "20240630", "freq": "week"},
        {"trade_date": "20240630", "freq": "month"},
    ]
    frame = parse(
        "broker_recommend",
        ["month", "broker", "ts_code", "name"],
        [["202406", "broker", "000001.SZ", "stock"]],
        DAY,
        {"month": "202406"},
    )
    assert frame["period_end"][0] == DAY


def test_quote_contracts_require_identifier_and_prices():
    with pytest.raises(ValueError, match="response fields"):
        parse("bc_bestotcqt", ["best_buy_price", "best_sell_price"], [[99, 101]], DAY, {})
    with pytest.raises(ValueError, match="response fields"):
        parse("bc_otcqt", ["ts_code", "trade_date"], [["bond", "20240630"]], DAY, {})


def test_snapshots_never_require_a_false_historical_date():
    assert requests_for(ASSETS["cb_rating"], DAY, [], {"bond": ["113052.SH"]}) == [
        {"ts_code": "113052.SH"}
    ]
    frame = parse(
        "fund_basic", ["ts_code", "name"], [["510300.SH", "沪深300"]], DAY, {"market": "E"}
    )
    assert frame["market"][0] == "E"
    assert frame["as_of_date"][0] == DAY
