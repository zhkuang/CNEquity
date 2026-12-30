"""Tushare fund, flow, disclosure, bond and derivative contracts.

Keep securities and financial values in source units. An end_date partition
identifies a reporting period, never the date the report became public.
Default-field feeds also retain unmodelled vendor fields in extra_json.
"""

from __future__ import annotations

from typing import Literal

import polars as pl

from cnequity.domain.tushare_specs_base import Spec


def _asset(
    title: str,
    *,
    text: str = "ts_code",
    dates: str = "",
    nums: str = "",
    counts: str = "",
    key: str = "ts_code",
    day: str = "trade_date",
    mode: Literal["day", "week", "quarter", "month", "snapshot", "window"] = "day",
    tier: str = "L4",
    scope: str = "",
    params: tuple[dict[str, str], ...] | None = None,
    date_param: str = "",
    period_field: str = "",
    inject: tuple[str, ...] = (),
    many: bool = False,
    sparse: bool = False,
    keep_extra: bool = False,
    page: int = 1000,
    units: dict[str, str] | None = None,
) -> Spec:
    if mode == "snapshot":
        day = "as_of_date"
    elif period_field:
        day = "period_end"
    else:
        dates = f"{day} {dates}"
    cols: dict[str, pl.DataType | type[pl.DataType]] = {
        **dict.fromkeys(text.split(), pl.String),
        **dict.fromkeys(dates.split(), pl.Date),
        **dict.fromkeys(nums.split(), pl.Float64),
        **dict.fromkeys(counts.split(), pl.Int64),
    }
    identity = (day, *key.split())
    if many:
        identity = (*identity, "row_id")
    return Spec(
        title,
        cols,
        identity,
        units={
            **dict.fromkeys(nums.split(), "source_native"),
            **dict.fromkeys(counts.split(), "count"),
            **(units or {}),
        },
        tier=tier,
        mode=mode,
        date_col=day,
        scope=scope,
        params=params or ({},),
        date_param=date_param,
        period_field=period_field,
        inject=inject,
        row_id=many,
        passthrough=keep_extra,
        sparse=sparse,
        page_size=page,
        calendar=mode in {"quarter", "month", "week", "window"}
        or day in {"ann_date", "report_date"},
    )


def _basket(shanghai: bool) -> Spec:
    return _asset(
        "沪市 ETF 申赎参数" if shanghai else "深市 ETF 申赎参数",
        text="ts_code etf_name comp_name publish_iopv creation_redemption"
        + (" etf_class" if shanghai else ""),
        dates="ann_date",
        nums="pre_cash_component navpercu nav estimated_cash_component max_cash_ratio "
        "creation_limit redemption_limit creation_redemption_unit",
        tier="L5",
        keep_extra=True,
    )


_FUNDS = {
    "etf_bs_sh_detail": _basket(True),
    "etf_bs_sz_detail": _basket(False),
    # The same position can be disclosed again in an amended report.
    "fund_portfolio": _asset(
        "基金披露持仓",
        text="ts_code symbol",
        day="ann_date",
        dates="end_date",
        key="ts_code end_date symbol",
        nums="mkv amount stk_mkv_ratio stk_float_ratio",
        many=True,
        sparse=True,
        keep_extra=True,
        tier="L5",
    ),
    "fund_div": _asset(
        "基金分红公告",
        day="ann_date",
        dates="record_date ex_date pay_date",
        nums="div_cash",
        many=True,
        sparse=True,
        keep_extra=True,
        tier="L2",
    ),
    "fund_share": _asset(
        "基金份额",
        nums="fd_share",
        params=tuple({"market": m} for m in ("SH", "SZ", "O")),
        units={"fd_share": "10k_share"},
    ),
    "fund_basic": _asset(
        "公募基金名录",
        mode="snapshot",
        text="ts_code name management fund_type benchmark market status",
        dates="list_date found_date due_date delist_date",
        params=({"market": "E"}, {"market": "O"}),
        inject=("market",),
        tier="L0",
        keep_extra=True,
    ),
    "fund_company": _asset(
        "基金管理人名录",
        mode="snapshot",
        key="name",
        text="name shortname",
        tier="L0",
        keep_extra=True,
    ),
    "fund_manager": _asset(
        "基金经理任职公告",
        day="ann_date",
        dates="begin_date end_date",
        key="ts_code name",
        text="ts_code name",
        many=True,
        sparse=True,
        keep_extra=True,
        tier="L2",
    ),
    "mkt_idx_bmk": _asset(
        "基金业绩基准名录",
        mode="snapshot",
        text="ts_code symbol name fullname bmk_level bmk_type bmk_src idx_type",
        tier="L5",
        many=True,
        page=500,
    ),
    "csrc_fund_new": _asset(
        "新发基金申报记录",
        day="report_date",
        dates="status_date",
        text="company fund_name status",
        key="company fund_name",
        many=True,
        sparse=True,
        tier="L2",
    ),
}


def _loan(title: str) -> Spec:
    return _asset(title, text="ts_code name", nums="ope_inv lent_qnt cls_inv end_bal", sparse=True)


_FLOWS = {
    "top_inst": _asset(
        "龙虎榜机构交易明细",
        text="ts_code exalter side reason",
        nums="buy buy_rate sell sell_rate net_buy",
        many=True,
        sparse=True,
    ),
    "moneyflow_cnt_ths": _asset(
        "同花顺概念板块资金流向",
        text="ts_code name",
        counts="company_num",
        nums="net_amount",
        keep_extra=True,
    ),
    # Several indistinguishable prints may coexist on a single trading day.
    "block_trade": _asset(
        "股票大宗交易", text="ts_code buyer seller", nums="price vol amount", many=True, sparse=True
    ),
    "slb_sec": _loan("转融券交易汇总（历史）"),
    "slb_len": _asset(
        "转融资交易汇总",
        key="",
        text="",
        nums="ob auc_amount repo_amount repay_amount cb",
        sparse=True,
    ),
    "slb_sec_detail": _asset(
        "转融券交易明细（历史）",
        text="ts_code name tenor",
        nums="fee_rate lent_qnt",
        many=True,
        sparse=True,
    ),
    "slb_len_mm": _loan("做市借券交易汇总（历史）"),
    "cyq_chips": _asset(
        "个股筹码分布",
        scope="stock",
        nums="price percent",
        key="ts_code price",
        sparse=True,
        units={"price": "CNY", "percent": "percent"},
    ),
    "stk_account": _asset(
        "股票周度开户统计（历史）",
        text="",
        day="date",
        key="",
        nums="weekly_new total weekly_hold weekly_trade",
        sparse=True,
        tier="L6",
    ),
    "stk_ah_comparison": _asset(
        "AH 股比价",
        text="ts_code hk_code hk_name name",
        nums="hk_pct_chg hk_close close pct_chg ah_comparison ah_premium",
        key="ts_code hk_code",
        sparse=True,
    ),
    "broker_recommend": _asset(
        "券商月度金股",
        mode="month",
        date_param="month",
        period_field="month",
        text="month broker ts_code name",
        key="broker ts_code",
        sparse=True,
    ),
}


def _quarter(
    title: str,
    *,
    nums: str,
    text: str = "",
    dates: str = "",
    vip: bool = False,
    scope: str = "stock",
    key: str = "ts_code",
    page: int = 1000,
    params: tuple[dict[str, str], ...] | None = None,
    inject: tuple[str, ...] = (),
) -> Spec:
    # Retain revisions, report types, non-calendar announcement dates and
    # vendor-specific columns. Ordinary and VIP calls never share storage.
    return _asset(
        title,
        mode="quarter",
        day="end_date",
        date_param="period",
        text=f"ts_code {text}",
        nums=nums,
        dates=dates,
        scope="" if vip else scope,
        key=key,
        many=True,
        sparse=True,
        keep_extra=True,
        page=page,
        params=params,
        inject=inject,
        tier="L3",
    )


def _statements(vip: bool) -> dict[str, Spec]:
    names = {
        "income": (
            "利润表",
            "total_revenue revenue operate_profit total_profit n_income n_income_attr_p basic_eps",
        ),
        "balancesheet": (
            "资产负债表",
            "total_assets total_liab total_hldr_eqy_exc_min_int money_cap total_cur_assets total_cur_liab",
        ),
        "cashflow": (
            "现金流量表",
            "n_cashflow_act n_cashflow_inv_act n_cash_flows_fnc_act n_incr_cash_cash_equ",
        ),
    }
    suffix = "_vip" if vip else ""
    label = "（季度批量）" if vip else ""
    result = {
        name + suffix: _quarter(
            title + label,
            text="report_type comp_type update_flag",
            dates="ann_date f_ann_date",
            nums=nums,
            vip=vip,
        )
        for name, (title, nums) in names.items()
    }
    result["express" + suffix] = _quarter(
        "业绩快报" + label,
        dates="ann_date",
        vip=vip,
        text="perf_summary update_flag",
        nums="revenue operate_profit total_profit n_income total_assets total_hldr_eqy_exc_min_int "
        "diluted_eps diluted_roe yoy_net_profit bps",
    )
    return result


def _holders(title: str) -> Spec:
    return _quarter(
        title,
        text="holder_name holder_type",
        dates="ann_date",
        key="ts_code holder_name",
        nums="hold_amount hold_ratio hold_float_ratio hold_change",
    )


_FINANCE = {
    **_statements(False),
    **_statements(True),
    "fina_indicator": _quarter(
        "财务指标",
        dates="ann_date",
        text="update_flag",
        page=100,
        nums="eps roe grossprofit_margin netprofit_margin debt_to_assets current_ratio ocfps",
    ),
    "top10_holders": _holders("前十大股东"),
    "top10_floatholders": _holders("前十大流通股东"),
    "share_float": _asset(
        "限售股解禁公告",
        scope="stock",
        day="ann_date",
        dates="float_date",
        text="ts_code holder_name share_type",
        nums="float_share float_ratio",
        many=True,
        sparse=True,
        tier="L8",
    ),
    "stk_holdernumber": _asset(
        "股东人数公告",
        day="ann_date",
        dates="end_date",
        counts="holder_num",
        many=True,
        sparse=True,
        tier="L3",
    ),
    "stk_seasoned": _asset(
        "增发进展公告",
        day="ann_date",
        text="ts_code fo_type cur_stage fo_purpose fo_investor pricing_method update_flag",
        dates="first_ann_date board_approval_dt sh_approval_dt csrc_approval_dt new_share_list_dt",
        nums="fo_vol_high fo_vol_low fo_price_high fo_price_low fo_raise_total fo_price_act fo_vol_act fo_raise_total_act",
        many=True,
        sparse=True,
        tier="L2",
        keep_extra=True,
    ),
    "forecast_vip": _quarter(
        "业绩预告（季度批量）",
        vip=True,
        text="type summary change_reason",
        nums="p_change_min p_change_max net_profit_min net_profit_max last_parent_net",
        dates="ann_date first_ann_date",
    ),
    "fina_mainbz": _quarter(
        "主营业务构成",
        text="type bz_item curr_type",
        key="ts_code type bz_item",
        nums="bz_sales bz_profit bz_cost",
        params=tuple({"type": t} for t in ("P", "D", "I", "S")),
        inject=("type",),
        page=100,
    ),
}


_BONDS = {
    # The gateway defaults expose only prices, or only identifiers. Ask for
    # both explicitly so a quote cannot be assigned to an anonymous bond.
    "bc_bestotcqt": _asset(
        "柜台债券最优报价",
        scope="bond",
        nums="best_buy_price best_sell_price",
        sparse=True,
        many=True,
        tier="L1",
    ),
    "bc_otcqt": _asset(
        "柜台债券分机构报价",
        text="ts_code bank qt_time",
        nums="buy_price sell_price buy_yield sell_yield",
        units={"buy_yield": "percent", "sell_yield": "percent"},
        many=True,
        sparse=True,
        tier="L1",
    ),
    "bond_blk": _asset(
        "债券大宗交易汇总", text="ts_code name", nums="price vol amount", many=True, sparse=True
    ),
    "bond_blk_detail": _asset(
        "债券大宗交易明细",
        text="ts_code name buy_dp sell_dp",
        nums="price vol amount",
        many=True,
        sparse=True,
    ),
    "cb_factor_pro": _asset(
        "可转债行情与技术指标",
        nums="open high low close pre_close change pct_change vol amount ma_bfq_5 ma_bfq_20 "
        "ma_bfq_60 rsi_bfq_12 macd_bfq macd_dif_bfq macd_dea_bfq",
        keep_extra=True,
        tier="L1",
    ),
    # This endpoint accepts a bond, but no historical observation date.
    "cb_rating": _asset(
        "可转债评级记录快照",
        mode="snapshot",
        scope="bond",
        many=True,
        dates="ann_date rating_date",
        text="ts_code rating_com_name rating_way rating_type rating rating_outlook",
        tier="L8",
    ),
    "repo_daily": _asset(
        "债券回购日行情",
        text="ts_code repo_maturity",
        nums="pre_close open high low close weight weight_r amount",
        counts="num",
        tier="L1",
    ),
    "top10_cb_holders": _quarter(
        "可转债十大持有人",
        scope="bond",
        text="holder_rank holder_name",
        key="ts_code holder_name",
        nums="hold_amount hold_ratio",
    ),
}


_FUTURES_MARKETS = tuple(
    {"exchange": name} for name in ("CFFEX", "DCE", "CZCE", "SHFE", "INE", "GFEX")
)
_BAR = "pre_close pre_settle open high low close settle change1 change2 vol amount oi oi_chg"


def _trading_rules(title: str) -> Spec:
    return _asset(
        title,
        text="ts_code exchange trade_type type",
        nums="spec_buy_rate spec_buy hedge_buy_rate hedge_buy rise_limit_rate rise_limit fall_limit "
        "self_tot_buy_posi_quota client_buy_posi_quota",
        tier="L9",
        many=True,
        keep_extra=True,
    )


_DERIVATIVES = {
    "ft_limit": _asset(
        "期货合约涨跌停",
        text="ts_code name cont exchange",
        nums="up_limit down_limit m_ratio",
        tier="L9",
    ),
    "fut_adjfactor": _asset("期货复权因子", text="ts_code exchange", nums="adj_factor", tier="L9"),
    "fut_basic": _asset(
        "期货合约名录",
        mode="snapshot",
        params=_FUTURES_MARKETS,
        text="ts_code symbol exchange name fut_code trade_unit quote_unit quote_unit_desc d_mode_desc d_month",
        dates="list_date delist_date last_ddate",
        nums="multiplier per_unit",
        tier="L9",
        keep_extra=True,
    ),
    "fut_daily": _asset("期货日行情", nums=_BAR, keep_extra=True, tier="L9"),
    "fut_daily_adj": _asset(
        "期货复权日行情", text="ts_code exchange", nums=_BAR, keep_extra=True, tier="L9"
    ),
    "fut_inv_weekly": _asset(
        "期货库存周报",
        text="ts_code fut_name exchange area warehouse grade unit",
        nums="pre_total pre_futures cur_total cur_futures chg_total chg_futures pre_capacity cur_capacity chg_capacity",
        many=True,
        sparse=True,
        tier="L9",
    ),
    "fut_mapping": _asset("期货连续合约映射", text="ts_code mapping_ts_code", tier="L9"),
    "fut_settle": _asset(
        "期货结算参数",
        nums="settle trading_fee_rate trading_fee delivery_fee "
        "b_hedging_margin_rate s_hedging_margin_rate long_margin_rate short_margin_rate",
        tier="L9",
    ),
    "fut_trade_cal": _asset(
        "期货交易日历",
        mode="window",
        day="cal_date",
        key="exchange",
        text="exchange",
        dates="pretrade_date",
        counts="is_open",
        params=_FUTURES_MARKETS[:-1],
        tier="L9",
    ),
    "fut_trade_param_cfx": _asset(
        "中金所交易参数",
        text="ts_code exchange trade_type trade_month product_id",
        dates="listing_date end_trade_date",
        nums="upper_limit lower_limit basis_price long_limit upper_limit_price lower_limit_price",
        many=True,
        keep_extra=True,
        tier="L9",
    ),
    "fut_trade_param_dce": _trading_rules("大商所交易参数"),
    "fut_trade_param_gfe": _trading_rules("广期所交易参数"),
    # The API spells this field 'amout_yoy'. Keep week_date verbatim as it
    # can represent a date range, and retain the provider's original week.
    "fut_weekly_detail": _asset(
        "期货主要品种交易周报",
        mode="week",
        date_param="start_week",
        period_field="week",
        text="exchange prd name week week_date",
        key="exchange prd",
        nums="vol vol_yoy amount amout_yoy cumvol cumvol_yoy cumamt cumamt_yoy open_interest "
        "interest_wow mc_close close_wow",
        sparse=True,
        keep_extra=True,
        tier="L9",
    ),
    "fut_weekly_monthly": _asset(
        "期货周月行情（按交易日观察）",
        text="ts_code freq exchange",
        dates="end_date",
        nums=_BAR,
        key="ts_code freq end_date",
        params=({"freq": "week"}, {"freq": "month"}),
        inject=("freq",),
        keep_extra=True,
        sparse=True,
        tier="L9",
    ),
    "fut_wsr": _asset(
        "期货仓单日报",
        text="symbol fut_name warehouse unit",
        key="",
        nums="pre_vol vol vol_chg",
        many=True,
        sparse=True,
        tier="L9",
    ),
    "sge_basic": _asset(
        "上海黄金交易所品种名录",
        mode="snapshot",
        text="ts_code ts_name trade_type trade_mode trade_time",
        nums="t_unit p_unit",
        dates="list_date",
        keep_extra=True,
        page=100,
        tier="L9",
    ),
    "sge_daily": _asset(
        "上海黄金交易所现货日行情",
        nums="open high low close vol amount",
        tier="L9",
        keep_extra=True,
    ),
}


ASSETS: dict[str, Spec] = {**_FUNDS, **_FLOWS, **_FINANCE, **_BONDS, **_DERIVATIVES}
