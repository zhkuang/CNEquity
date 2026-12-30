"""The vendor's row identity and units must survive generic ingestion."""

import polars as pl

from cnequity.domain.tushare_daily_specs import DAILY


def test_vendor_day_contracts_preserve_source_units_and_identifier_types():
    for api, spec in DAILY.items():
        assert spec.mode == "day" and spec.columns["trade_date"] == pl.Date, api
        assert set(spec.units) == {
            field for field, dtype in spec.columns.items() if dtype in (pl.Float64, pl.Int64)
        }, api
        for name in ("ts_code", "con_code", "exchange_id"):
            if name in spec.columns:
                assert spec.columns[name] == pl.String, api
                assert name in spec.key, api
        assert all("ts_code" not in scope and "con_code" not in scope for scope in spec.params), api
    assert DAILY["daily"].units["vol"] == "lot"
    assert DAILY["daily"].units["amount"] == "1k_CNY"
    assert DAILY["daily_basic"].units["circ_mv"] == "10k_CNY"
    assert DAILY["margin_detail"].units["rqye"] == "CNY"
    assert DAILY["margin_detail"].units["rqyl"] == "share"
    assert DAILY["moneyflow_ind_ths"].units["net_amount"] == "100m_CNY"


def test_vendor_day_keys_distinguish_memberships_and_multiple_events():
    for api in ("tdx_member", "dc_member", "kpl_concept_cons", "ci_index_weight_d"):
        assert {"ts_code", "trade_date", "con_code"} <= set(DAILY[api].key)
    assert "type" in DAILY["stock_hsgt"].key
    assert "reason" in DAILY["top_list"].key
    assert "suspend_type" in DAILY["suspend_d"].key
    assert DAILY["suspend_d"].sparse
    for api in ("moneyflow_mkt_dc", "moneyflow_hsgt"):
        assert DAILY[api].key == ("trade_date",)
    assert {p["idx_type"] for p in DAILY["dc_index"].params} == {"概念板块", "行业板块", "地域板块"}


def test_adjustments_require_positive_factors_but_signed_flows_are_valid():
    for api in ("fund_adj", "adj_factor"):
        assert DAILY[api].positive == ("adj_factor",)
    for api in ("moneyflow_ind_ths", "moneyflow_mkt_dc", "top_list"):
        spec = DAILY[api]
        assert "net_amount" not in spec.nonnegative + spec.positive
