# Data and coverage

Datasets are grouped by research purpose, from L0 to L9. The tables show the registry's support levels, primary sources, and history modes. Actual collection depends on your configuration, permissions, and provider availability.

## Check coverage first {#coverage}

| History mode | Meaning |
|---|---|
| `by_date` | Dated history is supported within provider and client limits. Derived datasets also depend on input coverage. |
| `snapshot_with_backfill` | Daily collection takes the current snapshot. A separate source provides historical backfill and may have different coverage or semantics. |
| `snapshot_only` | Only observed snapshots can accumulate. Where the table shows a credentialed backfill source, that history path requires enabling the source and configuring valid credentials. |

Run `cne status --datasets --all-columns` on your lake, or use `list_datasets()` in Python, to check enabled datasets, `history_mode`, and coverage. Gaps can exist between the first and last dates. The floor dates and trading-session counts in the tables are request limits from the registry.

`core` is the core acceptance scope. `extended` covers additional research data, `best_effort` is enabled by configuration, and `optional` covers opt-in use cases. Check the config and status for what is enabled locally. See [license and sources](../legal-and-data-sources.md) for upstream conditions.

## Data contract {#contract}

```bash
cne contract show daily_bars
cne contract show --out dataset-contract.json
cne contract diff old-contract.json dataset-contract.json
```

Contracts record keys, column types, units, versions, and history semantics. Versioned copies live in [contracts](https://github.com/rootSunc/CNEquity/tree/main/contracts). See [fields and units](schema.md) for column explanations. Data provenance includes `source`, `data_version`, and `fetched_at`. See [query and research](../query/guide.md#pit) for point-in-time evidence requirements.

## Dataset groups {#data-tiers}

<!-- dataset-catalog:start -->

## L0 Reference

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_fund_basic | best_effort | tushare | snapshot_only | — | — |
| ts_fund_company | best_effort | tushare | snapshot_only | — | — |
| ts_fx_obasic | best_effort | tushare | snapshot_only | — | — |
| ts_hk_basic | best_effort | tushare | snapshot_only | — | — |
| ts_hk_tradecal | best_effort | tushare | by_date | — | — |
| ts_us_basic | best_effort | tushare | snapshot_only | — | — |
| ts_us_etf_basic | best_effort | tushare | snapshot_only | — | — |
| ts_us_tradecal | best_effort | tushare | by_date | — | — |
| ts_etf_basic | best_effort | tushare | snapshot_only | — | — |
| ts_etf_index | best_effort | tushare | snapshot_only | — | — |
| ts_index_basic | best_effort | tushare | snapshot_only | — | — |
| ts_stock_basic | best_effort | tushare | snapshot_only | — | — |
| ts_bse_mapping | best_effort | tushare | snapshot_only | — | — |
| ts_stock_company | best_effort | tushare | snapshot_only | — | — |
| ts_trade_cal | best_effort | tushare | by_date | — | — |
| ts_bak_basic | best_effort | tushare | by_date | — | — |
| ts_new_share | best_effort | tushare | by_date | — | — |
| instruments | core | tdx_protocol | by_date | baostock | — |
| name_history | extended | tushare | by_date | — | — |
| convertible_bonds | extended | eastmoney | by_date | — | — |
| convertible_bond_coupons | best_effort | tushare | by_date | — | — |
| executives | best_effort | tushare | by_date | — | 1990-01-01 |
| etf_profiles | extended | exchange | snapshot_only | — | — |
| trading_calendar | core | tdx_protocol | by_date | — | — |
| trading_status | core | exchange | snapshot_with_backfill | baostock | — |

## L1 Prices

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_bc_bestotcqt | best_effort | tushare | by_date | — | — |
| ts_bc_otcqt | best_effort | tushare | by_date | — | — |
| ts_cb_factor_pro | best_effort | tushare | by_date | — | — |
| ts_repo_daily | best_effort | tushare | by_date | — | — |
| ts_fx_daily | best_effort | tushare | by_date | — | — |
| ts_hk_daily | best_effort | tushare | by_date | — | — |
| ts_us_daily | best_effort | tushare | by_date | — | — |
| ts_us_daily_adj | best_effort | tushare | by_date | — | — |
| ts_stk_mins | best_effort | tushare | by_date | — | — |
| ts_etf_mins | best_effort | tushare | by_date | — | — |
| ts_idx_mins | best_effort | tushare | by_date | — | — |
| ts_sw_mins | best_effort | tushare | by_date | — | — |
| ts_stk_auction_o | best_effort | tushare | by_date | — | — |
| ts_stk_auction_c | best_effort | tushare | by_date | — | — |
| ts_stk_auction | best_effort | tushare | by_date | — | — |
| ts_etf_auction | best_effort | tushare | by_date | — | — |
| ts_weekly | best_effort | tushare | by_date | — | — |
| ts_monthly | best_effort | tushare | by_date | — | — |
| ts_index_weekly | best_effort | tushare | by_date | — | — |
| ts_index_monthly | best_effort | tushare | by_date | — | — |
| ts_stk_weekly_monthly | best_effort | tushare | by_date | — | — |
| ts_stk_week_month_adj | best_effort | tushare | by_date | — | — |
| ts_bak_daily | best_effort | tushare | by_date | — | — |
| ts_stk_nineturn | best_effort | tushare | by_date | — | — |
| ts_stk_factor | best_effort | tushare | by_date | — | — |
| ts_stk_factor_pro | best_effort | tushare | by_date | — | — |
| ts_idx_factor_pro | best_effort | tushare | by_date | — | — |
| ts_rt_etf_k | best_effort | tushare | snapshot_only | — | — |
| ts_rt_etf_min | best_effort | tushare | snapshot_only | — | — |
| ts_rt_etf_min_daily | best_effort | tushare | snapshot_only | — | — |
| ts_rt_etf_sz_iopv | best_effort | tushare | snapshot_only | — | — |
| ts_rt_sw_k | best_effort | tushare | snapshot_only | — | — |
| ts_rt_k | best_effort | tushare | snapshot_only | — | — |
| ts_rt_min | best_effort | tushare | snapshot_only | — | — |
| ts_rt_min_daily | best_effort | tushare | snapshot_only | — | — |
| ts_fund_adj | best_effort | tushare | by_date | — | — |
| ts_adj_factor | best_effort | tushare | by_date | — | — |
| ts_etf_limit | best_effort | tushare | by_date | — | — |
| ts_daily | best_effort | tushare | by_date | — | — |
| ts_suspend_d | best_effort | tushare | by_date | — | — |
| ts_fund_nav | best_effort | tushare | by_date | — | — |
| ts_index_daily | best_effort | tushare | by_date | — | — |
| ts_fund_daily | best_effort | tushare | by_date | — | 2000-01-03 |
| convertible_bond_bars | best_effort | tushare | by_date | — | 2004-01-02 |
| limit_prices | extended | derived | by_date | — | 2007-01-04 |
| daily_bars | core | tdx_protocol | by_date | — | — |
| index_bars | core | tdx_protocol | by_date | — | — |
| minute_bars | optional | tdx_protocol | by_date | — | 95 trading sessions |
| minute_bars_5m | optional | tdx_protocol | by_date | — | 491 trading sessions |
| trade_ticks | optional | tdx_protocol | by_date | — | 2024-01-02 |
| quote_snapshots | optional | tencent | snapshot_only | — | — |
| adj_factors | core | sina | by_date | — | — |
| minute_bars_15m | optional | derived | by_date | — | — |
| minute_bars_30m | optional | derived | by_date | — | — |
| minute_bars_60m | optional | derived | by_date | — | — |
| delisting_events | core | derived | by_date | — | — |
| delisting_evidence | core | derived | by_date | — | — |
| cell_decisions | extended | derived | by_date | — | — |

## L2 Corporate events

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_fund_div | best_effort | tushare | by_date | — | — |
| ts_fund_manager | best_effort | tushare | by_date | — | — |
| ts_csrc_fund_new | best_effort | tushare | by_date | — | — |
| ts_stk_seasoned | best_effort | tushare | by_date | — | — |
| ts_stock_st | best_effort | tushare | by_date | — | — |
| ts_st | best_effort | tushare | by_date | — | — |
| ts_dividend | best_effort | tushare | by_date | — | — |
| ts_anns_d | best_effort | tushare | by_date | — | 2010-01-01 |
| holder_trades | best_effort | tushare | by_date | — | 2006-01-01 |
| share_repurchases | extended | eastmoney | by_date | — | 2005-01-01 |
| earnings_forecasts | extended | eastmoney | by_date | — | 2004-01-01 |
| investor_visits | best_effort | tushare | by_date | — | 2021-08-01 |
| convertible_bond_calls | best_effort | tushare | by_date | — | — |
| convertible_bond_conversions | best_effort | tushare | by_date | — | 2000-01-01 |
| corporate_actions | core | tdx_protocol | by_date | tdx_protocol | — |
| announcement_index | extended | cninfo | by_date | — | — |
| earnings_disclosure_schedule | extended | eastmoney | by_date | — | — |

## L3 Fundamentals

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_income | best_effort | tushare | by_date | — | — |
| ts_balancesheet | best_effort | tushare | by_date | — | — |
| ts_cashflow | best_effort | tushare | by_date | — | — |
| ts_express | best_effort | tushare | by_date | — | — |
| ts_income_vip | best_effort | tushare | by_date | — | — |
| ts_balancesheet_vip | best_effort | tushare | by_date | — | — |
| ts_cashflow_vip | best_effort | tushare | by_date | — | — |
| ts_express_vip | best_effort | tushare | by_date | — | — |
| ts_fina_indicator | best_effort | tushare | by_date | — | — |
| ts_top10_holders | best_effort | tushare | by_date | — | — |
| ts_top10_floatholders | best_effort | tushare | by_date | — | — |
| ts_stk_holdernumber | best_effort | tushare | by_date | — | — |
| ts_forecast_vip | best_effort | tushare | by_date | — | — |
| ts_fina_mainbz | best_effort | tushare | by_date | — | — |
| ts_top10_cb_holders | best_effort | tushare | by_date | — | — |
| ts_hk_cashflow | best_effort | tushare | by_date | — | — |
| ts_hk_fina_indicator | best_effort | tushare | by_date | — | — |
| ts_us_income | best_effort | tushare | by_date | — | — |
| business_segments | best_effort | tushare | by_date | — | 2004-03-31 |
| executive_compensation | best_effort | tushare | by_date | — | 1990-01-01 |
| financial_statement_items | core | eastmoney | by_date | — | — |
| share_structure | core | eastmoney | by_date | — | 1990-01-01 |
| shareholder_counts | extended | eastmoney | by_date | — | 1992-01-01 |
| top_holders | extended | eastmoney | by_date | — | 2003-01-01 |
| valuation_metrics | core | eastmoney | snapshot_with_backfill | baostock | — |
| analyst_consensus | best_effort | eastmoney | snapshot_only | — | — |
| broker_forecasts | best_effort | tushare | by_date | — | 2016-01-01 |

## L4 Capital flows

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_fund_share | best_effort | tushare | by_date | — | — |
| ts_top_inst | best_effort | tushare | by_date | — | — |
| ts_moneyflow_cnt_ths | best_effort | tushare | by_date | — | — |
| ts_block_trade | best_effort | tushare | by_date | — | — |
| ts_slb_sec | best_effort | tushare | by_date | — | — |
| ts_slb_len | best_effort | tushare | by_date | — | — |
| ts_slb_sec_detail | best_effort | tushare | by_date | — | — |
| ts_slb_len_mm | best_effort | tushare | by_date | — | — |
| ts_cyq_chips | best_effort | tushare | by_date | — | — |
| ts_stk_ah_comparison | best_effort | tushare | by_date | — | — |
| ts_broker_recommend | best_effort | tushare | by_date | — | — |
| ts_bond_blk | best_effort | tushare | by_date | — | — |
| ts_bond_blk_detail | best_effort | tushare | by_date | — | — |
| ts_etf_share_size | best_effort | tushare | by_date | — | — |
| ts_daily_basic | best_effort | tushare | by_date | — | — |
| ts_stock_hsgt | best_effort | tushare | by_date | — | — |
| ts_margin | best_effort | tushare | by_date | — | — |
| ts_margin_detail | best_effort | tushare | by_date | — | — |
| ts_margin_secs | best_effort | tushare | by_date | — | — |
| ts_top_list | best_effort | tushare | by_date | — | — |
| ts_moneyflow_hsgt | best_effort | tushare | by_date | — | — |
| ts_moneyflow_ind_ths | best_effort | tushare | by_date | — | — |
| ts_moneyflow_mkt_dc | best_effort | tushare | by_date | — | — |
| fund_flow_tushare | best_effort | tushare | by_date | — | 2010-01-04 |
| chip_distribution | best_effort | tushare | by_date | — | 2018-01-02 |
| northbound_top10 | best_effort | tushare | by_date | — | 2014-11-17 |
| limit_events | best_effort | tushare | by_date | — | 2020-01-02 |
| hot_money_traders | best_effort | tushare | by_date | — | — |
| hot_money_trades | best_effort | tushare | by_date | — | 2022-08-01 |
| limit_ladder | best_effort | tushare | by_date | — | 2023-10-01 |
| kpl_limit_ups | best_effort | tushare | by_date | — | 2017-10-01 |
| fund_flow_ths_tushare | best_effort | tushare | by_date | — | 2024-10-01 |
| fund_flow | best_effort | eastmoney | snapshot_only | tushare (API key) | 2023-09-11 |
| margin_trading | extended | exchange | by_date | — | 2010-03-31 |
| etf_shares | extended | exchange | by_date | — | 2012-01-04 |
| northbound_holdings | best_effort | eastmoney | by_date | — | — |
| northbound_flows | best_effort | eastmoney | by_date | — | 2014-11-17 to 2024-08-16 (source retired) |
| dragon_tiger | extended | eastmoney | by_date | — | — |
| block_trades | extended | eastmoney | by_date | — | — |
| institutional_holdings | extended | eastmoney | by_date | — | — |
| fund_flow_ths | best_effort | ths | snapshot_only | — | — |

## L5 Industry structure

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_etf_bs_sh_detail | best_effort | tushare | by_date | — | — |
| ts_etf_bs_sz_detail | best_effort | tushare | by_date | — | — |
| ts_fund_portfolio | best_effort | tushare | by_date | — | — |
| ts_mkt_idx_bmk | best_effort | tushare | snapshot_only | — | — |
| ts_index_dailybasic | best_effort | tushare | by_date | — | — |
| ts_sw_daily | best_effort | tushare | by_date | — | — |
| ts_ci_daily | best_effort | tushare | by_date | — | — |
| ts_ci_index_weight_d | best_effort | tushare | by_date | — | — |
| ts_dc_index | best_effort | tushare | by_date | — | — |
| ts_dc_member | best_effort | tushare | by_date | — | — |
| ts_dc_daily | best_effort | tushare | by_date | — | — |
| ts_ths_daily | best_effort | tushare | by_date | — | — |
| ts_tdx_index | best_effort | tushare | by_date | — | — |
| ts_tdx_member | best_effort | tushare | by_date | — | — |
| ts_tdx_daily | best_effort | tushare | by_date | — | — |
| ts_kpl_concept_cons | best_effort | tushare | by_date | — | — |
| ts_index_classify | best_effort | tushare | snapshot_only | — | — |
| ts_ths_index | best_effort | tushare | snapshot_only | — | — |
| ts_index_member_all | best_effort | tushare | snapshot_only | — | — |
| ts_ci_index_member | best_effort | tushare | snapshot_only | — | — |
| ts_index_weight | best_effort | tushare | by_date | — | — |
| ts_etf_sh_cons | best_effort | tushare | by_date | — | 2007-05-01 |
| ts_etf_sz_cons | best_effort | tushare | by_date | — | 2008-04-01 |
| sector_members | best_effort | eastmoney | snapshot_only | — | — |
| index_constituents | core | exchange | snapshot_with_backfill | cni | — |
| industry_members | extended | eastmoney | snapshot_with_backfill | sw | — |
| industry_index | extended | derived | by_date | — | — |

## L6 Macro

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_stk_account | best_effort | tushare | by_date | — | — |
| ts_cn_schedule | best_effort | tushare | by_date | — | — |
| ts_cn_gdp | best_effort | tushare | by_date | — | — |
| ts_cn_cpi | best_effort | tushare | by_date | — | — |
| ts_cn_ppi | best_effort | tushare | by_date | — | — |
| ts_cn_m | best_effort | tushare | by_date | — | — |
| ts_sf_month | best_effort | tushare | by_date | — | — |
| ts_cn_pmi | best_effort | tushare | by_date | — | — |
| ts_shibor | best_effort | tushare | by_date | — | — |
| ts_shibor_quote | best_effort | tushare | by_date | — | — |
| ts_shibor_lpr | best_effort | tushare | by_date | — | — |
| ts_hibor | best_effort | tushare | by_date | — | — |
| ts_wz_index | best_effort | tushare | by_date | — | — |
| ts_index_global | best_effort | tushare | by_date | — | — |
| ts_vix_index | best_effort | tushare | by_date | — | — |
| ts_fx_midrate | best_effort | tushare | by_date | — | — |
| ts_fx_reserves | best_effort | tushare | by_date | — | — |
| ts_gold_reserves | best_effort | tushare | by_date | — | — |
| ts_sdr_reserves | best_effort | tushare | by_date | — | — |
| ts_us_pce | best_effort | tushare | by_date | — | — |
| ts_us_ppi | best_effort | tushare | by_date | — | — |
| ts_us_tbr | best_effort | tushare | by_date | — | — |
| ts_us_tltr | best_effort | tushare | by_date | — | — |
| ts_us_trltr | best_effort | tushare | by_date | — | — |
| ts_us_trycr | best_effort | tushare | by_date | — | — |
| ts_us_tycr | best_effort | tushare | by_date | — | — |
| ts_us_bp | best_effort | tushare | by_date | — | — |
| ts_us_hs | best_effort | tushare | by_date | — | — |
| ts_us_job_offers | best_effort | tushare | by_date | — | — |
| ts_us_unemployment | best_effort | tushare | by_date | — | — |
| ts_us_pmi | best_effort | tushare | by_date | — | — |
| ts_stk_trend_kofia | best_effort | tushare | by_date | — | — |
| ts_daily_info | best_effort | tushare | by_date | — | — |
| macro_indicators | extended | eastmoney | by_date | — | — |
| market_breadth | extended | derived | by_date | — | — |

## L7 Sentiment / rotation

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_eco_cal | best_effort | tushare | by_date | — | — |
| ts_fintech_award | best_effort | tushare | by_date | — | — |
| ts_news | best_effort | tushare | by_date | — | — |
| ts_idx_anns | best_effort | tushare | by_date | — | 2018-06-01 |
| ts_npr | best_effort | tushare | by_date | — | — |
| ts_major_news | best_effort | tushare | by_date | — | — |
| ts_cctv_news | best_effort | tushare | by_date | — | 2017-01-01 |
| ts_monetary_policy | best_effort | tushare | by_date | — | 2001-01-01 |
| popularity_ranks | best_effort | tushare | by_date | — | 2023-10-01 |
| strongest_sectors | best_effort | tushare | by_date | — | 2023-10-01 |
| investor_qa | best_effort | tushare | by_date | — | 2022-01-01 |
| sentiment_scores | best_effort | derived | by_date | — | — |
| hot_rank | best_effort | eastmoney | snapshot_only | — | — |
| sector_bars | best_effort | ths | snapshot_with_backfill | ths | — |
| sector_fund_flow | best_effort | eastmoney | snapshot_only | tushare (API key) | 2023-09-12 |
| sector_fund_flow_ths | best_effort | ths | snapshot_only | — | — |
| news_headlines | best_effort | sina | snapshot_with_backfill | ths | — |
| flash_news_wire | best_effort | sina | snapshot_only | — | — |
| economic_calendar | best_effort | jin10 | snapshot_with_backfill | jin10 | — |
| economic_events | best_effort | jin10 | snapshot_only | — | — |
| market_holidays | best_effort | jin10 | snapshot_only | — | — |

## L8 Risk and compliance

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_share_float | best_effort | tushare | by_date | — | — |
| ts_cb_rating | best_effort | tushare | snapshot_only | — | — |
| pledge_stats | extended | eastmoney | by_date | — | 2014-03-07 |
| share_unlock_schedule | extended | eastmoney | snapshot_with_backfill | eastmoney | — |
| regulatory_events | extended | cninfo | by_date | — | — |

## L9 Derivatives

| Dataset | Support | Primary source | History mode | Backfill source | Registry request limit |
|---|---|---|---|---|---|
| ts_ft_limit | best_effort | tushare | by_date | — | — |
| ts_fut_adjfactor | best_effort | tushare | by_date | — | — |
| ts_fut_basic | best_effort | tushare | snapshot_only | — | — |
| ts_fut_daily | best_effort | tushare | by_date | — | — |
| ts_fut_daily_adj | best_effort | tushare | by_date | — | — |
| ts_fut_inv_weekly | best_effort | tushare | by_date | — | — |
| ts_fut_mapping | best_effort | tushare | by_date | — | — |
| ts_fut_settle | best_effort | tushare | by_date | — | — |
| ts_fut_trade_cal | best_effort | tushare | by_date | — | — |
| ts_fut_trade_param_cfx | best_effort | tushare | by_date | — | — |
| ts_fut_trade_param_dce | best_effort | tushare | by_date | — | — |
| ts_fut_trade_param_gfe | best_effort | tushare | by_date | — | — |
| ts_fut_weekly_detail | best_effort | tushare | by_date | — | — |
| ts_fut_weekly_monthly | best_effort | tushare | by_date | — | — |
| ts_fut_wsr | best_effort | tushare | by_date | — | — |
| ts_sge_basic | best_effort | tushare | snapshot_only | — | — |
| ts_sge_daily | best_effort | tushare | by_date | — | — |
| futures_member_positions | best_effort | tushare | by_date | — | 2010-01-04 |
| commodity_bars | extended | sina | by_date | sina_kline+sina_global | — |
| futures_contracts | optional | futures_exchange | by_date | — | — |
| option_contracts | optional | futures_exchange | by_date | — | — |
| futures_bars | optional | futures_exchange | by_date | — | 2002-01-07 |
| option_bars | optional | futures_exchange | by_date | — | 2017-04-19 |
| futures_continuous | optional | derived | by_date | — | — |
| option_greeks | optional | derived | by_date | — | — |

<!-- dataset-catalog:end -->

## Daily futures and options sources {#derivative-coverage}

<!-- derivative-capabilities:start -->

| Publisher | Route | Futures since | Options since | Lifecycle reference | Historical reference | Status |
|---|---|---|---|---|---|---|
| SHF | official | 2002-01-07 | 2018-09-21 | yes | yes | supported |
| CZC | official | 2010-01-04 | 2017-04-19 | yes | yes | supported |
| GFE | official | 2022-12-22 | 2022-12-23 | yes | no | supported |
| DCE | sina | 2018-06-01 | not supported | no | no | supported |
| CFE | official | 2010-04-16 | 2019-12-23 | yes | yes | supported |
| DCE | official | 2000-01-04 | 2017-03-31 | no | no | experimental |

Generated by `scripts/dev/sync_docs.py` from the reader registry. Start dates are adapter route boundaries; they do not prove that the source or this lake is continuous and complete. `experimental` routes have not yet passed acceptance on real payloads. INE futures for 2018 come from the energy center's own daily files; from 2019 they are published together with the SHF route, so the SHF dates do not apply to INE's separate start.

<!-- derivative-capabilities:end -->

## Next steps {#next}

| Goal | Go to |
|---|---|
| Look up column names, types, and units | [Fields and units](schema.md) |
| Read prices, PIT statements, historical universes | [Query and research](../query/guide.md) |
| Check source terms of use | [License, sources, and citation](../legal-and-data-sources.md) |
