"""Extra Tushare contracts. Keep provider keys and values separate from native tables."""

from __future__ import annotations

import polars as pl

from cnequity.domain.tushare_assets import ASSETS
from cnequity.domain.tushare_daily_specs import DAILY
from cnequity.domain.tushare_macro import MACRO
from cnequity.domain.tushare_market import MARKET
from cnequity.domain.tushare_specs_base import Spec


def _cols(text="", dates="", numbers="", integers=""):
    return {
        **dict.fromkeys(text.split(), pl.String),
        **dict.fromkeys(dates.split(), pl.Date),
        **dict.fromkeys(numbers.split(), pl.Float64),
        **dict.fromkeys(integers.split(), pl.Int64),
    }


def _snapshot(title, columns, key="ts_code", *, params=({},), tier="L0", page_size=2000):
    return Spec(
        title,
        columns,
        ("as_of_date", *key.split()),
        mode="snapshot",
        date_col="as_of_date",
        params=params,
        tier=tier,
        page_size=page_size,
    )


def _members(title):
    return _snapshot(
        title,
        _cols(
            "l1_code l1_name l2_code l2_name l3_code l3_name ts_code name is_new",
            "in_date out_date",
        ),
        "ts_code l3_code in_date",
        tier="L5",
        params=({"is_new": "Y"}, {"is_new": "N"}),
    )


_HISTORICAL_MEASURES = (
    "pe float_share total_share total_assets liquid_assets fixed_assets reserved "
    "reserved_pershare eps bvps pb undp per_undp rev_yoy profit_yoy gpr npr"
)


SPECS: dict[str, Spec] = {
    **ASSETS,
    **MACRO,
    **MARKET,
    **DAILY,
    "etf_basic": _snapshot(
        "ETF 上市与跟踪指数",
        _cols("ts_code extname index_code index_name list_status exchange etf_type", "list_date"),
        params=({"list_status": "L"}, {"list_status": "D"}),
    ),
    "etf_index": _snapshot("ETF 跟踪指数名录", _cols("ts_code indx_name", "pub_date")),
    "index_basic": _snapshot(
        "指数名录（沪深及中证）",
        _cols("ts_code name publisher category market", "list_date"),
        params=tuple({"market": m} for m in ("SSE", "SZSE", "CSI")),
    ),
    "stock_basic": _snapshot(
        "A 股上市、暂停与退市名录",
        _cols("ts_code name market exchange list_status", "list_date delist_date"),
        params=tuple({"list_status": s} for s in ("L", "D", "P")),
    ),
    "bse_mapping": _snapshot(
        "北交所新旧证券代码", _cols("o_code n_code name", "list_date"), "o_code n_code"
    ),
    "stock_company": _snapshot(
        "上市公司资料",
        _cols("ts_code com_name com_id province city website main_business exchange", "setup_date"),
        params=tuple({"exchange": e} for e in ("SSE", "SZSE", "BSE")),
    ),
    "index_classify": _snapshot(
        "申万行业分类（2021 版）",
        _cols("index_code industry_name level industry_code is_pub parent_code src"),
        "src index_code",
        tier="L5",
        params=tuple({"src": "SW2021", "level": level} for level in ("L1", "L2", "L3")),
    ),
    "ths_index": _snapshot(
        "同花顺板块名录", _cols("ts_code name type", "list_date", integers="count"), tier="L5"
    ),
    "index_member_all": _members("申万行业成员及进出日期"),
    "ci_index_member": _members("中信行业成员及进出日期"),
    "fund_nav": Spec(
        "场内基金净值",
        _cols("ts_code", "nav_date ann_date", "unit_nav"),
        ("ts_code", "nav_date", "ann_date"),
        {"unit_nav": "CNY"},
        date_col="nav_date",
        params=({"market": "E"},),
        positive=("unit_nav",),
    ),
    "index_daily": Spec(
        "指定指数日线",
        _cols("ts_code", "trade_date", "open high low close pre_close change pct_chg vol amount"),
        ("ts_code", "trade_date"),
        {
            **dict.fromkeys("open high low close pre_close change".split(), "point"),
            "pct_chg": "percent",
            "vol": "source_native",
            "amount": "source_native",
        },
        mode="index",
        nonnegative=("vol", "amount"),
    ),
    "index_weight": Spec(
        "指定指数成分与权重",
        _cols("index_code con_code", "trade_date", "weight"),
        ("index_code", "con_code", "trade_date"),
        {"weight": "percent"},
        mode="index",
        nonnegative=("weight",),
        sparse=True,
        tier="L5",
        calendar=True,
    ),
    "trade_cal": Spec(
        "沪深交易日历",
        _cols("exchange", "cal_date pretrade_date", integers="is_open"),
        ("exchange", "cal_date"),
        date_col="cal_date",
        mode="window",
        calendar=True,
        tier="L0",
        params=({"exchange": "SSE"}, {"exchange": "SZSE"}),
    ),
    # Preserve positive observations independently of the trading_status repair.
    # A sampled or missing day never implies normal status for unlisted symbols.
    "stock_st": Spec(
        "每日风险警示股票名单",
        _cols("ts_code name", "trade_date") | _cols("type type_name"),
        ("ts_code", "trade_date", "type"),
        page_size=1000,
        tier="L2",
        sparse=True,
    ),
    "bak_basic": Spec(
        "历史股票基本资料",
        _cols(
            "ts_code name industry area", "trade_date list_date", _HISTORICAL_MEASURES, "holder_num"
        ),
        ("ts_code", "trade_date"),
        {
            **dict.fromkeys(_HISTORICAL_MEASURES.split(), "source_native"),
            "pe": "ratio",
            "pb": "ratio",
            "holder_num": "count",
        },
        nonnegative=("holder_num",),
        tier="L0",
        passthrough=True,
    ),
    "st": Spec(
        "风险警示实施记录",
        _cols("ts_code name st_type st_reason st_explain", "imp_date pub_date"),
        ("ts_code", "imp_date", "st_type"),
        date_col="imp_date",
        tier="L2",
        sparse=True,
    ),
    "new_share": Spec(
        "新股申购",
        _cols("ts_code sub_code name", "ipo_date issue_date", "price pe amount market_amount"),
        ("ts_code", "ipo_date"),
        {
            "price": "CNY",
            "pe": "ratio",
            "amount": "source_native",
            "market_amount": "source_native",
        },
        date_col="ipo_date",
        mode="window",
        tier="L0",
        sparse=True,
    ),
    "dividend": Spec(
        "分红送股公告",
        _cols(
            "ts_code div_proc",
            "ann_date end_date record_date ex_date pay_date div_listdate imp_ann_date",
            "stk_div stk_bo_rate stk_co_rate cash_div cash_div_tax",
        ),
        ("ts_code", "ann_date", "end_date", "div_proc"),
        date_col="ann_date",
        calendar=True,
        tier="L2",
        sparse=True,
    ),
}
