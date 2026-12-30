"""Day-keyed Tushare tables, in vendor identifiers and units.

A date filter alone is not proof of whole-market coverage. Each table is opt-in.
Use source_native where the multiplier depends on the provider, instrument or
series. The unit labels are metadata, never an instruction to rescale a value.
"""

from typing import Literal

import polars as pl

from cnequity.domain.tushare_specs_base import Spec

_CODE_DAY = ("ts_code", "trade_date")
_MEMBER = (*_CODE_DAY, "con_code")
_GROUPS = tuple({"idx_type": name} for name in ("行业板块", "概念板块", "地域板块"))


def _day(
    title: str,
    *,
    key: tuple[str, ...] = _CODE_DAY,
    text: str = "ts_code",
    count: str = "",
    units: dict[str, str] | None = None,
    nonnegative: tuple[str, ...] = (),
    positive: tuple[str, ...] = (),
    sparse: bool = False,
    page_size: int = 2000,
    tier: Literal["L1", "L4", "L5", "L6"] = "L1",
    params: tuple[dict[str, str], ...] | None = None,
) -> Spec:
    # Use the response column names as the single source for fields and types.
    # Keep date and identifier columns separate from nullable numeric values.
    measures = units or {}
    columns: dict[str, pl.DataType | type[pl.DataType]] = {"trade_date": pl.Date}
    columns.update(dict.fromkeys(text.split(), pl.String))
    columns.update(dict.fromkeys(count.split(), pl.Int64))
    columns.update(dict.fromkeys(measures, pl.Float64))
    return Spec(
        title=title,
        columns=columns,
        key=key,
        units={**dict.fromkeys(count.split(), "count"), **measures},
        nonnegative=(*count.split(), *nonnegative),
        positive=positive,
        sparse=sparse,
        page_size=page_size,
        tier=tier,
        params=params or ({},),
    )


def _units(unit: str, names: str) -> dict[str, str]:
    return dict.fromkeys(names.split(), unit)


_FACTOR = {"adj_factor": "ratio"}
_INDEX_BAR = {
    **_units("point", "open high low close change"),
    "pct_change": "percent",
    **_units("source_native", "vol amount"),
}
_MARGIN = {
    **_units("CNY", "rzye rzmre rzche rqye rzrqye"),
    **_units("share", "rqyl rqmcl"),
}

DAILY: dict[str, Spec] = {
    "fund_adj": _day("ETF 复权因子", units=_FACTOR, positive=("adj_factor",)),
    "adj_factor": _day("A 股复权因子", units=_FACTOR, positive=("adj_factor",)),
    "etf_share_size": _day(
        "ETF 份额规模",
        units={
            **_units("source_native", "total_share total_size"),
            **_units("CNY", "nav close"),
        },
        nonnegative=("total_share", "total_size"),
        tier="L4",
    ),
    "etf_limit": _day(
        "ETF 涨跌停价格",
        units=_units("CNY", "up_limit down_limit"),
        nonnegative=("up_limit", "down_limit"),
    ),
    "daily": _day(
        "A 股未复权日线",
        units={
            **_units("CNY", "open high low close pre_close change"),
            "pct_chg": "percent",
            "vol": "lot",
            "amount": "1k_CNY",
        },
        nonnegative=("vol", "amount"),
    ),
    "daily_basic": _day(
        "A 股每日指标",
        units={
            **_units("percent", "turnover_rate turnover_rate_f dv_ratio dv_ttm"),
            **_units("ratio", "volume_ratio pe pe_ttm pb ps ps_ttm"),
            **_units("10k_share", "total_share float_share free_share"),
            **_units("10k_CNY", "total_mv circ_mv"),
            "close": "CNY",
        },
        tier="L4",
    ),
    "suspend_d": _day(
        "每日停复牌信息",
        text="ts_code suspend_timing suspend_type",
        key=(*_CODE_DAY, "suspend_type"),
        sparse=True,
    ),
    "stock_hsgt": _day(
        "沪深港通股票列表",
        text="ts_code type name type_name",
        key=(*_CODE_DAY, "type"),
        tier="L4",
    ),
    "daily_info": _day(
        "沪深市场交易统计",
        text="ts_code ts_name exchange",
        count="com_count",
        units={
            **_units(
                "source_native", "total_share float_share total_mv float_mv amount vol trans_count"
            ),
            "pe": "ratio",
            "tr": "percent",
        },
        tier="L6",
    ),
    "index_dailybasic": _day(
        "大盘指数每日指标",
        units={
            "turnover_rate": "percent",
            "pe_ttm": "ratio",
            "pb": "ratio",
            "total_mv": "source_native",
        },
        tier="L5",
    ),
    "sw_daily": _day(
        "申万行业日线",
        text="ts_code name",
        units={
            **_INDEX_BAR,
            **_units("ratio", "pe pb"),
            **_units("source_native", "float_mv total_mv"),
        },
        nonnegative=("vol", "amount"),
        tier="L5",
    ),
    "ci_daily": _day(
        "中信行业日线",
        units={**_INDEX_BAR, "pre_close": "point"},
        nonnegative=("vol", "amount"),
        tier="L5",
    ),
    "ci_index_weight_d": _day(
        "中信指数日度成分权重",
        text="ts_code con_code index_type",
        key=(*_MEMBER, "index_type"),
        units={"weight": "source_native"},
        nonnegative=("weight",),
        tier="L5",
    ),
    "dc_index": _day(
        "东财板块分类及涨跌家数",
        text="ts_code name",
        count="up_num down_num",
        params=_GROUPS,
        tier="L5",
    ),
    "dc_member": _day("东财板块成分", text="ts_code con_code name", key=_MEMBER, tier="L5"),
    "dc_daily": _day(
        "东财板块日线",
        units={"close": "point", "pct_change": "percent", "amount": "source_native"},
        tier="L5",
    ),
    "ths_daily": _day(
        "同花顺板块日线",
        units={"close": "point", "pct_change": "percent", "vol": "source_native"},
        tier="L5",
    ),
    "tdx_index": _day(
        "通达信板块分类",
        text="ts_code name idx_type",
        count="idx_count",
        units=_units("source_native", "total_share float_share total_mv float_mv"),
        page_size=1000,
        tier="L5",
    ),
    "tdx_member": _day("通达信板块成分", text="ts_code con_code con_name", key=_MEMBER, tier="L5"),
    "tdx_daily": _day(
        "通达信板块日线",
        count="up_num down_num limit_up_num limit_down_num",
        units={
            **_INDEX_BAR,
            "pre_close": "point",
            **_units("ratio", "vol_ratio pe pb"),
            **_units("percent", "turnover_rate swing"),
            **_units("source_native", "float_mv ab_total_mv float_share total_share"),
        },
        tier="L5",
    ),
    "kpl_concept_cons": _day(
        "开盘啦题材成分",
        text="ts_code name con_name con_code desc",
        key=_MEMBER,
        count="hot_num",
        tier="L5",
        sparse=True,
    ),
    "margin": _day(
        "交易所融资融券汇总",
        text="exchange_id",
        key=("exchange_id", "trade_date"),
        units=_MARGIN,
        tier="L4",
    ),
    "margin_detail": _day(
        "证券融资融券明细",
        units={**_MARGIN, "rqchl": "share"},
        tier="L4",
    ),
    "margin_secs": _day("盘前融资融券标的", text="ts_code name exchange", tier="L4"),
    "top_list": _day(
        "龙虎榜每日统计",
        text="ts_code name reason",
        key=(*_CODE_DAY, "reason"),
        units={
            **_units("CNY", "close amount l_sell l_buy l_amount net_amount float_values"),
            **_units("percent", "pct_change turnover_rate net_rate amount_rate"),
        },
        sparse=True,
        tier="L4",
    ),
    "moneyflow_hsgt": _day(
        "沪深港通资金流向",
        text="",
        key=("trade_date",),
        units=_units("1m_CNY", "ggt_ss ggt_sz hgt sgt north_money south_money"),
        tier="L4",
        sparse=True,
    ),
    "moneyflow_ind_ths": _day(
        "同花顺行业资金流向",
        text="ts_code industry lead_stock",
        count="company_num",
        units={
            "close": "point",
            "close_price": "CNY",
            **_units("percent", "pct_change pct_change_stock"),
            **_units("100m_CNY", "net_buy_amount net_sell_amount net_amount"),
        },
        tier="L4",
    ),
    "moneyflow_mkt_dc": _day(
        "东财大盘资金流向",
        text="",
        key=("trade_date",),
        units={
            **_units("point", "close_sh close_sz"),
            **_units("percent", "pct_change_sh pct_change_sz"),
            **_units(
                "source_native",
                "net_amount buy_elg_amount buy_lg_amount buy_md_amount buy_sm_amount",
            ),
            **_units(
                "percent",
                "net_amount_rate buy_elg_amount_rate buy_lg_amount_rate buy_md_amount_rate buy_sm_amount_rate",
            ),
        },
        tier="L4",
    ),
}
