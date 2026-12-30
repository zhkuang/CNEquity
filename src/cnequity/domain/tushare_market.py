"""Order auctions, aggregate bars, intraday feeds and technical indicators."""

from __future__ import annotations

import polars as pl

from cnequity.domain.tushare_specs_base import Spec

_BAR = "open high low close vol amount"
_PERIOD = _BAR + " pre_close change pct_chg"


def _columns(text, measures, dates=""):
    return {
        **dict.fromkeys(text.split(), pl.String),
        **dict.fromkeys(measures.split(), pl.Float64),
        **dict.fromkeys(dates.split(), pl.Date),
    }


def _minutes(title, scope):
    # Preserve the requested frequency even when the provider omits it.
    return Spec(
        title,
        _columns("ts_code trade_time freq", _BAR),
        ("trade_date", "ts_code", "freq", "trade_time"),
        mode="minute",
        scope=scope,
        inject=("freq",),
        nonnegative=("vol", "amount"),
        sparse=True,
    )


def _live(title, scope, measures, text=""):
    # trade_time is the provider's stamp. as_of_date is the actual capture
    # date: an off-hours response can still carry the previous session's quote.
    return Spec(
        title,
        _columns(f"ts_code trade_time {text}", measures),
        ("as_of_date", "ts_code", *(("freq",) if "freq" in text else ()), "trade_time"),
        date_col="as_of_date",
        mode="snapshot",
        scope=scope,
        realtime=True,
        passthrough=True,
    )


def _bars(
    title,
    measures,
    *,
    scope="stock",
    sparse=False,
    wide=False,
    text="",
    window=False,
    params=({},),
    frequencies=False,
):
    return Spec(
        title,
        _columns(
            "ts_code " + text, measures, "trade_date end_date" if frequencies else "trade_date"
        ),
        ("ts_code", "trade_date", *(("freq",) if frequencies else ())),
        mode="window" if window else "day",
        scope=scope,
        sparse=sparse,
        params=params,
        passthrough=wide,
    )


def _rolling(title, adjusted=False):
    adj = " open_qfq high_qfq low_qfq close_qfq open_hfq high_hfq low_hfq close_hfq"
    return _bars(
        title,
        _PERIOD + (adj if adjusted else ""),
        text="freq",
        window=True,
        frequencies=True,
        params=({"freq": "week"}, {"freq": "month"}),
        sparse=True,
    )


MARKET: dict[str, Spec] = {
    "stk_mins": _minutes("A 股历史分钟线", "stock"),
    "etf_mins": _minutes("ETF 历史分钟线", "etf"),
    "idx_mins": _minutes("指数历史分钟线", "index"),
    "sw_mins": _minutes("申万行业历史分钟线", "sw"),
    # The wire may return multiple amounts for the same auction. Preserve
    # conflicting observations as alternatives, never sum them as trades.
    "stk_auction_o": Spec(
        "股票开盘集合竞价",
        _columns("ts_code", _BAR + " vwap", "trade_date"),
        ("ts_code", "trade_date", "row_id"),
        scope="stock",
        sparse=True,
        row_id=True,
    ),
    "stk_auction_c": _bars("股票收盘集合竞价", _BAR + " vwap", sparse=True),
    "stk_auction": _bars(
        "股票开盘竞价成交",
        "vol price amount pre_close turnover_rate volume_ratio float_share",
        sparse=True,
    ),
    "etf_auction": _bars(
        "ETF 集合竞价", "vol price amount pre_close volume_ratio", scope="etf", sparse=True
    ),
    "weekly": _bars("股票周线", _PERIOD, window=True, sparse=True),
    "monthly": _bars("股票月线", _PERIOD, window=True, sparse=True),
    "index_weekly": _bars("指数周线", _PERIOD, scope="index", window=True, sparse=True),
    "index_monthly": _bars("指数月线", _PERIOD, scope="index", window=True, sparse=True),
    "stk_weekly_monthly": _rolling("股票滚动周月线"),
    "stk_week_month_adj": _rolling("股票复权滚动周月线", True),
    "bak_daily": _bars(
        "股票备用行情",
        _BAR + " pre_close change pct_change vol_ratio turn_over swing pe float_mv total_mv",
        text="name industry area",
        wide=True,
    ),
    "stk_nineturn": _bars(
        "神奇九转日频计数",
        "up_count down_count nine_up_turn nine_down_turn",
        params=({"freq": "daily"},),
        sparse=True,
    ),
    "stk_factor": _bars(
        "股票技术因子",
        _BAR
        + " adj_factor close_hfq close_qfq macd_dif macd_dea macd kdj_k kdj_d kdj_j rsi_6 rsi_12 rsi_24 boll_upper boll_mid boll_lower cci",
        wide=True,
    ),
    "stk_factor_pro": _bars(
        "股票技术因子专业版",
        _BAR
        + " close_qfq close_hfq adj_factor pe pb turnover_rate ma_bfq_5 ma_bfq_20 macd_bfq rsi_bfq_12",
        wide=True,
    ),
    "idx_factor_pro": _bars(
        "指数技术因子专业版",
        _BAR + " pre_close pct_change ma_bfq_5 ma_bfq_20 macd_bfq rsi_bfq_12",
        scope="index",
        wide=True,
    ),
    "fintech_award": Spec(
        "金融科技发展奖",
        _columns("year seq_no project_name lead_org participant_org contributors award_grade", ""),
        ("period_end", "seq_no", "project_name"),
        mode="year",
        period_field="year",
        date_col="period_end",
        tier="L7",
        calendar=True,
    ),
    "rt_etf_k": _live("ETF 实时日线", "etf", _BAR + " pre_close"),
    "rt_etf_min": _live("ETF 实时分钟线", "etf", _BAR, "freq updated_at"),
    "rt_etf_min_daily": _live("ETF 当日累计分钟线", "etf", _BAR, "freq updated_at"),
    "rt_etf_sz_iopv": _live(
        "深市 ETF 实时参考净值",
        "etf",
        "vol num amount price iopv pre_iopv buy_num buy_vol sell_num sell_vol",
        "updated_at",
    ),
    "rt_sw_k": _live("申万行业实时行情", "sw", _BAR + " pre_close pct_change", "name updated_at"),
    "rt_k": _live("A 股实时日线", "stock", _BAR + " pre_close"),
    "rt_min": _live("A 股实时分钟线", "stock", _BAR, "freq"),
    "rt_min_daily": _live("A 股当日累计分钟线", "stock", _BAR, "freq"),
}
