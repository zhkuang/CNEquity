"""Offline checks for period keys, overseas calendars and issuer scopes."""

import json
from datetime import date

import polars as pl
import pytest

from cnequity.datasets.tushare import declared
from cnequity.datasets.tushare.scopes import previous_close, requests_for
from cnequity.domain.tushare_macro import MACRO


def test_all_macro_contracts_keep_types_caps_and_native_calendar():
    assert len(MACRO) == 45
    for name, spec in MACRO.items():
        assert declared.SPECS[name] is spec
        assert spec.mode == "snapshot" or spec.calendar, name
        assert set(spec.units) == {
            k for k, v in spec.columns.items() if v in (pl.Int64, pl.Float64)
        }, name
        assert spec.date_col in spec.key and spec.schema[spec.date_col] == pl.Date
        assert set(spec.key) <= set(spec.schema)
    assert MACRO["eco_cal"].page_size <= 100
    assert MACRO["hk_fina_indicator"].page_size <= 200
    assert MACRO["vix_index"].page_size <= 300
    assert MACRO["shibor_quote"].key == ("date", "bank")
    assert "frequency" in MACRO["us_unemployment"].key


@pytest.mark.parametrize(
    ("api", "param", "token", "end"),
    [
        ("cn_schedule", "m", "202402", date(2024, 2, 29)),
        ("cn_cpi", "m", "202402", date(2024, 2, 29)),
        ("cn_gdp", "q", "2024Q1", date(2024, 3, 31)),
        ("fx_reserves", "month", "202407", date(2024, 7, 31)),
    ],
)
def test_period_selection_keeps_the_provider_period(api, param, token, end):
    spec = MACRO[api]
    assert previous_close(spec.mode, end) == end
    assert requests_for(spec, end, []) == [{param: token}]
    assert spec.period_field in spec.columns and spec.date_col not in spec.columns
    assert spec.date_col == "period_end"


def test_release_date_after_reference_month_is_preserved():
    day = date(2024, 7, 31)
    names = ["month", "ann_date", "fc_res_usd", "fc_res_sdr", "usd_sdr"]
    raw = ["202407", "20250107", "12.3", None, "0.7"]
    frame = declared.parse("fx_reserves", names, [raw], day, {"month": "202407"})
    assert frame["ann_date"].item() == date(2025, 1, 7)
    assert frame["period_end"].item() == day
    assert frame["fc_res_usd"].item() == 12.3
    with pytest.raises(ValueError):
        declared.parse("fx_reserves", names, [raw], date(2024, 8, 31), {"month": "202408"})


def test_quarterly_metrics_and_other_supplier_fields_remain_distinct():
    names = ["quarter", "gdp", "gdp_yoy", "pi"]
    frame = declared.parse(
        "cn_gdp", names, [["2026Q3", "123.45", 3.5, 40]], date(2026, 9, 30), {"q": "2026Q3"}
    )
    assert frame["quarter"].item() == "2026Q3"
    assert frame["gdp"].item() == 123.45
    assert json.loads(frame["extra_json"].item()) == {"pi": 40}


def test_job_offers_uses_wire_ts_date_and_calendar_queries_include_weekends():
    day = date(2024, 7, 27)
    expected = [{"start_date": "20240727", "end_date": "20240727"}]
    for api in ("us_job_offers", "us_unemployment", "us_tradecal", "hk_tradecal"):
        assert requests_for(MACRO[api], day, []) == expected
    assert MACRO["us_job_offers"].date_col == "ts_date"
    assert MACRO["us_unemployment"].date_col == "trade_date"
    assert MACRO["us_tradecal"].date_col == "cal_date"


@pytest.mark.parametrize(
    ("api", "scope", "symbol"),
    [
        ("hk_cashflow", "hk", "00700.HK"),
        ("hk_fina_indicator", "hk", "00700.HK"),
        ("us_income", "us", "MSFT"),
    ],
)
def test_issuer_statement_uses_actual_period_end_not_publication_date(api, scope, symbol):
    day = date(2024, 6, 30)
    spec = MACRO[api]
    assert spec.date_col == "end_date"
    assert requests_for(spec, day, [], {scope: [symbol]}) == [
        {"ts_code": symbol, "period": "20240630"}
    ]
    with pytest.raises(ValueError):
        requests_for(spec, day, [], {})


def test_daily_fx_retains_the_provider_day_and_selected_symbol():
    day = date(2026, 9, 30)
    result = requests_for(MACRO["fx_daily"], day, [], {"fx": ["USDCNH.FXCM"]})
    assert result == [{"ts_code": "USDCNH.FXCM", "trade_date": "20260930"}]
    frame = declared.parse(
        "fx_daily",
        ["ts_code", "trade_date", "bid_close", "ask_close"],
        [["USDCNH.FXCM", "20260930", "7.05", "7.06"]],
        day,
        result[0],
    )
    assert frame["trade_date"].item() == day
    assert frame["bid_close"].item() == 7.05
