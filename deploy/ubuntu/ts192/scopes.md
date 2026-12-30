# 需要证券代码的 50 张表

在持久化的 cne.toml 里编辑已有的 `[sources.tushare.symbols]`。每组只能配置一个共享代码列表。表中名称可复制到对应的 steps 数组，保留末尾的 compact。按代码、按期回补可能重复请求，先预览小区间。

|代码组|方式|表名|
|---|---|---|
|bond|按期，复查修订|`"ts_top10_cb_holders"`|
|bond|交易日，加到日更组|`"ts_bc_bestotcqt"`|
|bond|当日快照，按需加到日更组|`"ts_cb_rating"`|
|etf|分钟，独立分批|`"ts_etf_mins"`|
|etf|实时采样，需交易时段|`"ts_rt_etf_k", "ts_rt_etf_min", "ts_rt_etf_min_daily", "ts_rt_etf_sz_iopv"`|
|etf|交易日，加到日更组|`"ts_etf_auction"`|
|fx|自然日，加到 ts_calendar|`"ts_fx_daily"`|
|hk|自然日，加到 ts_calendar|`"ts_hk_cashflow", "ts_hk_daily", "ts_hk_fina_indicator"`|
|index|自然日，加到 ts_calendar|`"ts_index_weight"`|
|index|分钟，独立分批|`"ts_idx_mins"`|
|index|交易日，加到日更组|`"ts_idx_factor_pro", "ts_index_daily", "ts_index_monthly", "ts_index_weekly"`|
|stock|自然日，加到 ts_calendar|`"ts_share_float"`|
|stock|分钟，独立分批|`"ts_stk_mins"`|
|stock|按期，复查修订|`"ts_balancesheet", "ts_cashflow", "ts_express", "ts_fina_indicator", "ts_fina_mainbz", "ts_income", "ts_top10_floatholders", "ts_top10_holders"`|
|stock|实时采样，需交易时段|`"ts_rt_k"`|
|stock|拒绝样本，待复验|`"ts_rt_min", "ts_rt_min_daily", "ts_stk_auction_o"`|
|stock|交易日，加到日更组|`"ts_bak_daily", "ts_cyq_chips", "ts_monthly", "ts_stk_auction", "ts_stk_auction_c", "ts_stk_factor", "ts_stk_factor_pro", "ts_stk_nineturn", "ts_stk_week_month_adj", "ts_stk_weekly_monthly", "ts_weekly"`|
|sw|分钟，独立分批|`"ts_sw_mins"`|
|sw|实时采样，需交易时段|`"ts_rt_sw_k"`|
|us|自然日，加到 ts_calendar|`"ts_us_daily", "ts_us_daily_adj", "ts_us_income"`|
|us_etf|当日快照，按需加到日更组|`"ts_us_etf_basic"`|

海外市场不要按 A 股交易日判断应有数据。季报、财报更正和迟到公告需按历史期间回看，日更只读当前任务对应日或最近已完结的报告期。实时数据不得伪造历史日期。一个共享范围无法正确覆盖时，先按有效期和接口拆小范围，不能用当下在市清单推断历史全集。
