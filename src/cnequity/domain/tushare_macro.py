"""Macro observations, release schedules and foreign instruments.

The vendor observation period is independent of the publication date. Never
infer release time from a period end or move a foreign market bar onto a
mainland trading day. FXCM dates are the provider's GMT dates.
"""

from __future__ import annotations

import polars as pl

from cnequity.domain.tushare_specs_base import Spec


def _cols(text="", dates="", numbers="", integers=""):
    return {
        **dict.fromkeys(text.split(), pl.String),
        **dict.fromkeys(dates.split(), pl.Date),
        **dict.fromkeys(numbers.split(), pl.Float64),
        **dict.fromkeys(integers.split(), pl.Int64),
    }


def _period(title, metrics, *, param="m", dates="", text="", key=(), units=None, passthrough=False):
    period = "quarter" if param == "q" else "month"
    return Spec(
        title,
        _cols(f"{period} {text}", dates, metrics),
        ("period_end", *key),
        {**dict.fromkeys(metrics.split(), "source_native"), **(units or {})},
        mode=period,
        date_col="period_end",
        date_param=param,
        period_field=period,
        tier="L6",
        calendar=True,
        passthrough=passthrough,
    )


def _rate(title, tenors, *, by_bank=False, passthrough=False):
    return Spec(
        title,
        _cols("bank" if by_bank else "", "date", tenors),
        ("date", "bank") if by_bank else ("date",),
        dict.fromkeys(tenors.split(), "percent"),
        date_col="date",
        tier="L6",
        calendar=True,
        sparse=True,
        passthrough=passthrough,
    )


def _us_series(title, *, date_col="trade_date", frequency=False):
    # A date can have several observations, potentially at different frequencies.
    dimensions = "category unit frequency" if frequency else "category unit"
    return Spec(
        title,
        _cols(dimensions, date_col, "value"),
        (date_col, *dimensions.split()),
        {"value": "source_native"},
        date_col=date_col,
        mode="window",
        tier="L6",
        sparse=True,
        calendar=True,
        page_size=300,
    )


def _quote(
    title,
    metrics,
    *,
    text="ts_code",
    key=("ts_code",),
    scope="",
    page_size=2000,
    units=None,
    passthrough=False,
):
    return Spec(
        title,
        _cols(text, "trade_date", metrics),
        ("trade_date", *key),
        {**dict.fromkeys(metrics.split(), "source_native"), **(units or {})},
        scope=scope,
        calendar=True,
        sparse=True,
        page_size=page_size,
        passthrough=passthrough,
        tier="L1" if scope else "L6",
    )


def _foreign_calendar(title):
    return Spec(
        title,
        _cols(dates="cal_date pretrade_date", integers="is_open"),
        ("cal_date",),
        {"is_open": "flag"},
        mode="window",
        date_col="cal_date",
        tier="L0",
        calendar=True,
    )


def _statement(title, scope, text, numbers, identity, *, page_size=2000, passthrough=False):
    # Financial year ends vary by issuer; do not force Gregorian quarters.
    return Spec(
        title,
        _cols("ts_code " + text, "end_date", numbers),
        ("ts_code", "end_date", *identity.split()),
        dict.fromkeys(numbers.split(), "source_native"),
        scope=scope,
        date_col="end_date",
        date_param="period",
        tier="L3",
        calendar=True,
        sparse=True,
        page_size=page_size,
        passthrough=passthrough,
    )


_PPI = " ".join(
    f"ppi{sector}_{metric}"
    for metric in ("yoy", "mom", "accu")
    for sector in (
        "",
        "_mp",
        "_mp_qm",
        "_mp_rm",
        "_mp_p",
        "_cg",
        "_cg_f",
        "_cg_c",
        "_cg_adu",
        "_cg_dcg",
    )
)
_SHIBOR = "on 1w 2w 1m 3m 6m 9m 1y"
_BANK_QUOTES = " ".join(f"{term}_{side}" for term in _SHIBOR.split() for side in ("b", "a"))
_INDEX_PRICES = dict.fromkeys("open high low close pre_close change".split(), "point")

MACRO: dict[str, Spec] = {
    "cn_schedule": _period(
        "中国经济数据发布日程",
        "",
        text="publish_date title issuing_org data_api",
        key=("publish_date", "title"),
    ),
    "cn_gdp": _period(
        "国内生产总值（季度）",
        "gdp gdp_yoy",
        param="q",
        units={"gdp_yoy": "percent"},
        passthrough=True,
    ),
    "cn_cpi": _period(
        "居民消费价格指数",
        "nt_val nt_yoy nt_mom",
        units={"nt_val": "point", "nt_yoy": "percent", "nt_mom": "percent"},
        passthrough=True,
    ),
    "cn_ppi": _period("工业生产者出厂价格指数", _PPI),
    "cn_m": _period("货币供应量", "m0 m1 m2 m2_yoy", units={"m2_yoy": "percent"}, passthrough=True),
    "sf_month": _period("社会融资规模增量与存量", "inc_month inc_cumval stk_endval"),
    "cn_pmi": _period(
        "中国采购经理指数",
        "pmi010000 pmi010400",
        units={"pmi010000": "point", "pmi010400": "point"},
        passthrough=True,
    ),
    "shibor": _rate("上海银行间同业拆放利率", _SHIBOR, passthrough=True),
    "shibor_quote": _rate("上海银行间拆放利率银行报价", _BANK_QUOTES, by_bank=True),
    "shibor_lpr": _rate("贷款市场报价利率", "1y 5y"),
    "hibor": _rate("香港银行同业拆息", "on 1w 2w 1m 2m 3m 6m 12m"),
    "wz_index": _rate(
        "温州民间借贷利率（历史）",
        "comp_rate center_rate micro_rate cm_rate sdb_rate om_rate aa_rate m1_rate m3_rate m6_rate m12_rate long_rate",
    ),
    "eco_cal": Spec(
        "全球财经事件日历",
        _cols("time country event", "date"),
        ("date", "row_id"),
        date_col="date",
        tier="L7",
        row_id=True,
        sparse=True,
        calendar=True,
        page_size=100,
        passthrough=True,
    ),
    "index_global": _quote(
        "国际主要指数",
        "open close high low pre_close change pct_chg swing vol",
        units={**_INDEX_PRICES, "pct_chg": "percent", "swing": "percent"},
    ),
    "vix_index": _quote(
        "美股恐慌指数",
        "open high low close pct_change",
        text="",
        key=(),
        units={**dict.fromkeys(("open", "high", "low", "close"), "point"), "pct_change": "percent"},
        page_size=300,
    ),
    "fx_midrate": _quote("人民币汇率中间价", "mid_rate"),
    "fx_obasic": Spec(
        "海外外汇品种名录",
        _cols(
            "ts_code name classify exchange trading_hours break_time",
            numbers="min_unit max_unit pip pip_cost traget_spread min_stop_distance",
        ),
        ("as_of_date", "ts_code"),
        mode="snapshot",
        date_col="as_of_date",
        tier="L0",
        units=dict.fromkeys(
            "min_unit max_unit pip pip_cost traget_spread min_stop_distance".split(),
            "source_native",
        ),
    ),
    "fx_daily": _quote(
        "海外外汇日线（GMT）", "bid_close ask_close", scope="fx", page_size=1000, passthrough=True
    ),
    "fx_reserves": _period(
        "外汇储备", "fc_res_usd fc_res_sdr usd_sdr", dates="ann_date", param="month"
    ),
    "gold_reserves": _period(
        "黄金储备", "gold_usd gold_sdr usd_sdr gold_oz", dates="ann_date", param="month"
    ),
    "sdr_reserves": _period(
        "特别提款权", "sdr_usd sdr_sdr usd_sdr", dates="ann_date", param="month"
    ),
    "us_pce": _us_series("美国核心个人消费支出价格指数"),
    "us_ppi": _us_series("美国生产者价格指数"),
    "us_tbr": _rate(
        "美国短期国债利率",
        "w4_bd w4_ce w8_bd w8_ce w13_bd w13_ce w26_bd w26_ce w52_bd w52_ce w17_bd w17_ce",
    ),
    "us_tltr": _rate("美国长期国债利率", "ltc cmt e_factor"),
    "us_trltr": _rate("美国实际长期国债利率均值", "ltr_avg"),
    "us_trycr": _rate("美国国债实际收益率曲线", "y5 y7 y10 y20 y30"),
    "us_tycr": _rate("美国国债收益率曲线", "y2 y10 y30", passthrough=True),
    "us_bp": _us_series("美国建筑许可"),
    "us_hs": _us_series("美国新屋开工"),
    "us_job_offers": _us_series("美国职位空缺与劳动力流动", date_col="ts_date"),
    "us_unemployment": _us_series("美国劳工统计局就业数据", frequency=True),
    "us_pmi": _us_series("美国采购经理指数"),
    "stk_trend_kofia": _quote(
        "韩国股市趋势", "kospi kosdaq k_otc", text="category metric", key=("category", "metric")
    ),
    "hk_basic": Spec(
        "港股证券名录",
        _cols("ts_code name", "list_date", integers="trade_unit"),
        ("as_of_date", "ts_code"),
        {"trade_unit": "share"},
        mode="snapshot",
        date_col="as_of_date",
        tier="L0",
        params=tuple({"list_status": s} for s in ("L", "D", "P")),
        passthrough=True,
    ),
    "hk_cashflow": _statement("港股现金流量表", "hk", "name ind_name", "ind_value", "ind_name"),
    "hk_daily": _quote(
        "港股日线",
        "open high low close change pct_chg pre_close vol amount",
        scope="hk",
        units={"pct_chg": "percent"},
    ),
    "hk_fina_indicator": _statement(
        "港股财务指标",
        "hk",
        "name report_type currency",
        "basic_eps diluted_eps bps operate_income operate_income_yoy gross_profit holder_profit "
        "gross_profit_ratio net_profit_ratio roe_avg roa total_assets total_liabilities "
        "netcash_operate netcash_invest netcash_finance end_cash",
        "report_type",
        page_size=200,
        passthrough=True,
    ),
    "hk_tradecal": _foreign_calendar("港股交易日历"),
    "us_basic": Spec(
        "美股证券名录",
        _cols("ts_code name exchange list_status", "list_date"),
        ("as_of_date", "ts_code", "row_id"),
        mode="snapshot",
        date_col="as_of_date",
        row_id=True,
        tier="L0",
        page_size=500,
    ),
    "us_daily": _quote(
        "美股未复权行情及估值",
        "close pct_change pe pb",
        scope="us",
        units={"pct_change": "percent", "pe": "ratio", "pb": "ratio"},
        passthrough=True,
    ),
    "us_daily_adj": _quote(
        "美股复权日线",
        "close open high low pre_close change pct_change vol amount vwap adj_factor "
        "turnover_ratio free_share total_share free_mv total_mv",
        text="ts_code exchange",
        scope="us",
        units={"pct_change": "percent", "adj_factor": "ratio"},
    ),
    "us_etf_basic": Spec(
        "美股 ETF 名录",
        _cols(
            "ts_code name enname exchange list_status type setup_country mgr_name custod_name "
            "index_code index_name curr_type fund_type invest_field",
            "list_date delist_date",
        ),
        ("as_of_date", "ts_code", "row_id"),
        mode="snapshot",
        scope="us_etf",
        date_col="as_of_date",
        row_id=True,
        tier="L0",
        passthrough=True,
    ),
    "us_income": _statement(
        "美股利润表", "us", "ind_name report_type", "ind_value", "report_type ind_name"
    ),
    "us_tradecal": _foreign_calendar("美股交易日历"),
}
