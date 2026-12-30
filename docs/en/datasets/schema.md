# Fields and units

Look up column names, types, units, and data semantics. Use `cne contract show <dataset>` for keys, versions, partition fields, and history capabilities. See [data and coverage](catalog.md) and [query and research](../query/guide.md).

- A-share stock daily volume is in shares. Consult the [relevant release notes](https://github.com/rootSunc/CNEquity/releases) for old data.
- `fetched_at` is the UTC time of the fetch that last wrote the row. A fetch that finds the values unchanged does not rewrite the partition, so the row keeps its time; when the partition is rewritten because other rows changed, the rows fetched again carry the new time. See [point-in-time financial statements](../query/guide.md#pit) for optional time fields and visibility rules.

## Quick jump by tier {#tier-index}

Core (`core`) datasets are expanded below by default; other tiers (`extended`, `best_effort`, `optional`, `on_demand`) are collapsed into expandable boxes—click any link in the table, the right-hand TOC, or a summary bar to open it.

<!-- schema-tier-index:start -->

| Tier | Datasets |
|---|---|
| **L0 Reference** | [`ts_fund_basic`](#ts_fund_basic) · [`ts_fund_company`](#ts_fund_company) · [`ts_fx_obasic`](#ts_fx_obasic) · [`ts_hk_basic`](#ts_hk_basic) · [`ts_hk_tradecal`](#ts_hk_tradecal) · [`ts_us_basic`](#ts_us_basic) · [`ts_us_etf_basic`](#ts_us_etf_basic) · [`ts_us_tradecal`](#ts_us_tradecal) · [`ts_etf_basic`](#ts_etf_basic) · [`ts_etf_index`](#ts_etf_index) · [`ts_index_basic`](#ts_index_basic) · [`ts_stock_basic`](#ts_stock_basic) · [`ts_bse_mapping`](#ts_bse_mapping) · [`ts_stock_company`](#ts_stock_company) · [`ts_trade_cal`](#ts_trade_cal) · [`ts_bak_basic`](#ts_bak_basic) · [`ts_new_share`](#ts_new_share) · [`instruments`](#instruments) · [`name_history`](#name_history) · [`convertible_bonds`](#convertible_bonds) · [`convertible_bond_coupons`](#convertible_bond_coupons) · [`executives`](#executives) · [`etf_profiles`](#etf_profiles) · [`trading_calendar`](#trading_calendar) · [`trading_status`](#trading_status) |
| **L1 Prices** | [`ts_bc_bestotcqt`](#ts_bc_bestotcqt) · [`ts_bc_otcqt`](#ts_bc_otcqt) · [`ts_cb_factor_pro`](#ts_cb_factor_pro) · [`ts_repo_daily`](#ts_repo_daily) · [`ts_fx_daily`](#ts_fx_daily) · [`ts_hk_daily`](#ts_hk_daily) · [`ts_us_daily`](#ts_us_daily) · [`ts_us_daily_adj`](#ts_us_daily_adj) · [`ts_stk_mins`](#ts_stk_mins) · [`ts_etf_mins`](#ts_etf_mins) · [`ts_idx_mins`](#ts_idx_mins) · [`ts_sw_mins`](#ts_sw_mins) · [`ts_stk_auction_o`](#ts_stk_auction_o) · [`ts_stk_auction_c`](#ts_stk_auction_c) · [`ts_stk_auction`](#ts_stk_auction) · [`ts_etf_auction`](#ts_etf_auction) · [`ts_weekly`](#ts_weekly) · [`ts_monthly`](#ts_monthly) · [`ts_index_weekly`](#ts_index_weekly) · [`ts_index_monthly`](#ts_index_monthly) · [`ts_stk_weekly_monthly`](#ts_stk_weekly_monthly) · [`ts_stk_week_month_adj`](#ts_stk_week_month_adj) · [`ts_bak_daily`](#ts_bak_daily) · [`ts_stk_nineturn`](#ts_stk_nineturn) · [`ts_stk_factor`](#ts_stk_factor) · [`ts_stk_factor_pro`](#ts_stk_factor_pro) · [`ts_idx_factor_pro`](#ts_idx_factor_pro) · [`ts_rt_etf_k`](#ts_rt_etf_k) · [`ts_rt_etf_min`](#ts_rt_etf_min) · [`ts_rt_etf_min_daily`](#ts_rt_etf_min_daily) · [`ts_rt_etf_sz_iopv`](#ts_rt_etf_sz_iopv) · [`ts_rt_sw_k`](#ts_rt_sw_k) · [`ts_rt_k`](#ts_rt_k) · [`ts_rt_min`](#ts_rt_min) · [`ts_rt_min_daily`](#ts_rt_min_daily) · [`ts_fund_adj`](#ts_fund_adj) · [`ts_adj_factor`](#ts_adj_factor) · [`ts_etf_limit`](#ts_etf_limit) · [`ts_daily`](#ts_daily) · [`ts_suspend_d`](#ts_suspend_d) · [`ts_fund_nav`](#ts_fund_nav) · [`ts_index_daily`](#ts_index_daily) · [`ts_fund_daily`](#ts_fund_daily) · [`convertible_bond_bars`](#convertible_bond_bars) · [`limit_prices`](#limit_prices) · [`daily_bars`](#daily_bars) · [`index_bars`](#index_bars) · [`minute_bars`](#minute_bars) · [`minute_bars_5m`](#minute_bars) · [`trade_ticks`](#trade_ticks) · [`quote_snapshots`](#quote_snapshots) · [`adj_factors`](#adj_factors) · [`minute_bars_15m`](#minute_bars_15m) · [`minute_bars_30m`](#minute_bars_15m) · [`minute_bars_60m`](#minute_bars_15m) · [`delisting_events`](#delisting_events) · [`delisting_evidence`](#delisting_evidence) · [`cell_decisions`](#cell_decisions) |
| **L2 Corporate events** | [`ts_fund_div`](#ts_fund_div) · [`ts_fund_manager`](#ts_fund_manager) · [`ts_csrc_fund_new`](#ts_csrc_fund_new) · [`ts_stk_seasoned`](#ts_stk_seasoned) · [`ts_stock_st`](#ts_stock_st) · [`ts_st`](#ts_st) · [`ts_dividend`](#ts_dividend) · [`ts_anns_d`](#ts_anns_d) · [`holder_trades`](#holder_trades) · [`share_repurchases`](#share_repurchases) · [`earnings_forecasts`](#earnings_forecasts) · [`investor_visits`](#investor_visits) · [`convertible_bond_calls`](#convertible_bond_calls) · [`convertible_bond_conversions`](#convertible_bond_conversions) · [`corporate_actions`](#corporate_actions) · [`announcement_index`](#announcement_index) · [`earnings_disclosure_schedule`](#earnings_disclosure_schedule) |
| **L3 Fundamentals** | [`ts_income`](#ts_income) · [`ts_balancesheet`](#ts_balancesheet) · [`ts_cashflow`](#ts_cashflow) · [`ts_express`](#ts_express) · [`ts_income_vip`](#ts_income_vip) · [`ts_balancesheet_vip`](#ts_balancesheet_vip) · [`ts_cashflow_vip`](#ts_cashflow_vip) · [`ts_express_vip`](#ts_express_vip) · [`ts_fina_indicator`](#ts_fina_indicator) · [`ts_top10_holders`](#ts_top10_holders) · [`ts_top10_floatholders`](#ts_top10_floatholders) · [`ts_stk_holdernumber`](#ts_stk_holdernumber) · [`ts_forecast_vip`](#ts_forecast_vip) · [`ts_fina_mainbz`](#ts_fina_mainbz) · [`ts_top10_cb_holders`](#ts_top10_cb_holders) · [`ts_hk_cashflow`](#ts_hk_cashflow) · [`ts_hk_fina_indicator`](#ts_hk_fina_indicator) · [`ts_us_income`](#ts_us_income) · [`business_segments`](#business_segments) · [`executive_compensation`](#executive_compensation) · [`financial_statement_items`](#financial_statement_items) · [`share_structure`](#share_structure) · [`shareholder_counts`](#shareholder_counts) · [`top_holders`](#top_holders) · [`valuation_metrics`](#valuation_metrics) · [`analyst_consensus`](#analyst_consensus) · [`broker_forecasts`](#broker_forecasts) |
| **L4 Capital flows** | [`ts_fund_share`](#ts_fund_share) · [`ts_top_inst`](#ts_top_inst) · [`ts_moneyflow_cnt_ths`](#ts_moneyflow_cnt_ths) · [`ts_block_trade`](#ts_block_trade) · [`ts_slb_sec`](#ts_slb_sec) · [`ts_slb_len`](#ts_slb_len) · [`ts_slb_sec_detail`](#ts_slb_sec_detail) · [`ts_slb_len_mm`](#ts_slb_len_mm) · [`ts_cyq_chips`](#ts_cyq_chips) · [`ts_stk_ah_comparison`](#ts_stk_ah_comparison) · [`ts_broker_recommend`](#ts_broker_recommend) · [`ts_bond_blk`](#ts_bond_blk) · [`ts_bond_blk_detail`](#ts_bond_blk_detail) · [`ts_etf_share_size`](#ts_etf_share_size) · [`ts_daily_basic`](#ts_daily_basic) · [`ts_stock_hsgt`](#ts_stock_hsgt) · [`ts_margin`](#ts_margin) · [`ts_margin_detail`](#ts_margin_detail) · [`ts_margin_secs`](#ts_margin_secs) · [`ts_top_list`](#ts_top_list) · [`ts_moneyflow_hsgt`](#ts_moneyflow_hsgt) · [`ts_moneyflow_ind_ths`](#ts_moneyflow_ind_ths) · [`ts_moneyflow_mkt_dc`](#ts_moneyflow_mkt_dc) · [`fund_flow_tushare`](#fund_flow_tushare) · [`chip_distribution`](#chip_distribution) · [`northbound_top10`](#northbound_top10) · [`limit_events`](#limit_events) · [`hot_money_traders`](#hot_money_traders) · [`hot_money_trades`](#hot_money_trades) · [`limit_ladder`](#limit_ladder) · [`kpl_limit_ups`](#kpl_limit_ups) · [`fund_flow_ths_tushare`](#fund_flow_ths_tushare) · [`fund_flow`](#fund_flow) · [`margin_trading`](#margin_trading) · [`etf_shares`](#etf_shares) · [`northbound_holdings`](#northbound_holdings) · [`northbound_flows`](#northbound_flows) · [`dragon_tiger`](#dragon_tiger) · [`block_trades`](#block_trades) · [`institutional_holdings`](#institutional_holdings) · [`fund_flow_ths`](#fund_flow_ths) |
| **L5 Industry structure** | [`ts_etf_bs_sh_detail`](#ts_etf_bs_sh_detail) · [`ts_etf_bs_sz_detail`](#ts_etf_bs_sz_detail) · [`ts_fund_portfolio`](#ts_fund_portfolio) · [`ts_mkt_idx_bmk`](#ts_mkt_idx_bmk) · [`ts_index_dailybasic`](#ts_index_dailybasic) · [`ts_sw_daily`](#ts_sw_daily) · [`ts_ci_daily`](#ts_ci_daily) · [`ts_ci_index_weight_d`](#ts_ci_index_weight_d) · [`ts_dc_index`](#ts_dc_index) · [`ts_dc_member`](#ts_dc_member) · [`ts_dc_daily`](#ts_dc_daily) · [`ts_ths_daily`](#ts_ths_daily) · [`ts_tdx_index`](#ts_tdx_index) · [`ts_tdx_member`](#ts_tdx_member) · [`ts_tdx_daily`](#ts_tdx_daily) · [`ts_kpl_concept_cons`](#ts_kpl_concept_cons) · [`ts_index_classify`](#ts_index_classify) · [`ts_ths_index`](#ts_ths_index) · [`ts_index_member_all`](#ts_index_member_all) · [`ts_ci_index_member`](#ts_ci_index_member) · [`ts_index_weight`](#ts_index_weight) · [`ts_etf_sh_cons`](#ts_etf_sh_cons) · [`ts_etf_sz_cons`](#ts_etf_sz_cons) · [`sector_members`](#sector_members) · [`index_constituents`](#index_constituents) · [`industry_members`](#industry_members) · [`industry_index`](#industry_index) |
| **L6 Macro** | [`ts_stk_account`](#ts_stk_account) · [`ts_cn_schedule`](#ts_cn_schedule) · [`ts_cn_gdp`](#ts_cn_gdp) · [`ts_cn_cpi`](#ts_cn_cpi) · [`ts_cn_ppi`](#ts_cn_ppi) · [`ts_cn_m`](#ts_cn_m) · [`ts_sf_month`](#ts_sf_month) · [`ts_cn_pmi`](#ts_cn_pmi) · [`ts_shibor`](#ts_shibor) · [`ts_shibor_quote`](#ts_shibor_quote) · [`ts_shibor_lpr`](#ts_shibor_lpr) · [`ts_hibor`](#ts_hibor) · [`ts_wz_index`](#ts_wz_index) · [`ts_index_global`](#ts_index_global) · [`ts_vix_index`](#ts_vix_index) · [`ts_fx_midrate`](#ts_fx_midrate) · [`ts_fx_reserves`](#ts_fx_reserves) · [`ts_gold_reserves`](#ts_gold_reserves) · [`ts_sdr_reserves`](#ts_sdr_reserves) · [`ts_us_pce`](#ts_us_pce) · [`ts_us_ppi`](#ts_us_ppi) · [`ts_us_tbr`](#ts_us_tbr) · [`ts_us_tltr`](#ts_us_tltr) · [`ts_us_trltr`](#ts_us_trltr) · [`ts_us_trycr`](#ts_us_trycr) · [`ts_us_tycr`](#ts_us_tycr) · [`ts_us_bp`](#ts_us_bp) · [`ts_us_hs`](#ts_us_hs) · [`ts_us_job_offers`](#ts_us_job_offers) · [`ts_us_unemployment`](#ts_us_unemployment) · [`ts_us_pmi`](#ts_us_pmi) · [`ts_stk_trend_kofia`](#ts_stk_trend_kofia) · [`ts_daily_info`](#ts_daily_info) · [`macro_indicators`](#macro_indicators) · [`market_breadth`](#market_breadth) |
| **L7 Sentiment / rotation** | [`ts_eco_cal`](#ts_eco_cal) · [`ts_fintech_award`](#ts_fintech_award) · [`ts_news`](#ts_news) · [`ts_idx_anns`](#ts_idx_anns) · [`ts_npr`](#ts_npr) · [`ts_major_news`](#ts_major_news) · [`ts_cctv_news`](#ts_cctv_news) · [`ts_monetary_policy`](#ts_monetary_policy) · [`popularity_ranks`](#popularity_ranks) · [`strongest_sectors`](#strongest_sectors) · [`investor_qa`](#investor_qa) · [`sentiment_scores`](#sentiment_scores) · [`hot_rank`](#hot_rank) · [`sector_bars`](#sector_bars) · [`sector_fund_flow`](#sector_fund_flow) · [`sector_fund_flow_ths`](#sector_fund_flow_ths) · [`news_headlines`](#news_headlines) · [`flash_news_wire`](#flash_news_wire) · [`economic_calendar`](#economic_calendar) · [`economic_events`](#economic_events) · [`market_holidays`](#market_holidays) |
| **L8 Risk and compliance** | [`ts_share_float`](#ts_share_float) · [`ts_cb_rating`](#ts_cb_rating) · [`pledge_stats`](#pledge_stats) · [`share_unlock_schedule`](#share_unlock_schedule) · [`regulatory_events`](#regulatory_events) |
| **L9 Derivatives** | [`ts_ft_limit`](#ts_ft_limit) · [`ts_fut_adjfactor`](#ts_fut_adjfactor) · [`ts_fut_basic`](#ts_fut_basic) · [`ts_fut_daily`](#ts_fut_daily) · [`ts_fut_daily_adj`](#ts_fut_daily_adj) · [`ts_fut_inv_weekly`](#ts_fut_inv_weekly) · [`ts_fut_mapping`](#ts_fut_mapping) · [`ts_fut_settle`](#ts_fut_settle) · [`ts_fut_trade_cal`](#ts_fut_trade_cal) · [`ts_fut_trade_param_cfx`](#ts_fut_trade_param_cfx) · [`ts_fut_trade_param_dce`](#ts_fut_trade_param_dce) · [`ts_fut_trade_param_gfe`](#ts_fut_trade_param_gfe) · [`ts_fut_weekly_detail`](#ts_fut_weekly_detail) · [`ts_fut_weekly_monthly`](#ts_fut_weekly_monthly) · [`ts_fut_wsr`](#ts_fut_wsr) · [`ts_sge_basic`](#ts_sge_basic) · [`ts_sge_daily`](#ts_sge_daily) · [`futures_member_positions`](#futures_member_positions) · [`commodity_bars`](#commodity_bars) · [`futures_contracts`](#futures_contracts) · [`option_contracts`](#option_contracts) · [`futures_bars`](#futures_bars) · [`option_bars`](#option_bars) · [`futures_continuous`](#futures_continuous) · [`option_greeks`](#option_greeks) |

<!-- schema-tier-index:end -->

## Dataset fields

#### instruments

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Primary key |
| name | string | Short name, without the exchange's day markers `XD`, `XR`, `DR`, `N` and `C` |
| exchange | string | SH/SZ/BJ |
| asset_type | string | stock/etf/index; the legacy `etf` value also covers some LOFs and the listed REITs (Shanghai `508`, Shenzhen `180` and `181`), so it cannot be used to decide ETF research eligibility |
| list_date | date | Nullable; for a code its quote source gave no date, filled from the CNINFO IPO calendar or an exchange's published date while `source` stays the row's source; the codes filled are listed in that revision's metadata `listing_dates` |
| delist_date | date | Nullable; the last listed session (inclusive, halt placeholders count), i.e. the session before the removal date |
| prev_symbol | string | Nullable |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### etf_profiles

A snapshot of the exchanges' **current directories**; past classifications are not backfilled. The SSE directory gives the ETF subcategory and tracked index;
only its single-market stock, Shanghai/Shenzhen/Beijing cross-market stock and STAR Market stock categories are marked `eligible`. Categories that are clearly out of scope, such as cross-border, bond and
commodity, are `excluded`. The SZSE ETF list provides the fund and its tracked index, and
a separate official fund list gives the investment category: bond, money-market and other non-equity funds can be excluded; equity funds additionally need to be linked by
tracked index code to the official index methodology. Verified code by code so far:
[399006 ChiNext Index](https://www.cnindex.com.cn/docs/gz_399006_e.pdf),
[399330 SZSE 100](https://www.cnindex.com.cn/docs/gz_399330_e.pdf);
the sample space of [399673 ChiNext 50](https://www.cnindex.com.cn/docs/gz_399673_e.pdf) is the ChiNext Index constituents,
so the A-share sample space of 399006 must also be archived and verified before it can be marked `eligible`. All other indices remain `unverified`.
The two SZSE lists must agree code by code.
A missing directory record does not allow eligibility to be inferred from the code prefix either. Data comes from the [SSE ETF list](https://www.sse.com.cn/assortment/fund/etf/list/),
the [SZSE ETF list](https://fund.szse.cn/marketdata/etf/) and the [SZSE fund list](https://fund.szse.cn/marketdata/fundslist/).

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Security code; together with as_of_date forms the snapshot primary key |
| as_of_date | date | Date observed by this lake; together with symbol forms the snapshot primary key |
| exchange | string | Exchange |
| name | string | Fund short name |
| list_date | date | Listing date as given by the source; nullable |
| tracking_index_code | string | Index code from the source; nullable |
| tracking_index_name | string | Index name from the source; nullable |
| fund_category | string | Official fund category |
| investment_category | string | Official investment category; on its own it cannot prove the market scope of an equity index |
| eligibility_status | string | `eligible` / `excluded` / `unverified` |
| classification_basis | string | Basis of the classification; verified Shenzhen rows include the index code and the SHA-256 and URL of the official methodology PDF; name or code prefix alone is not enough |
| source_url | string | Official directory page |
| source | string | Data source |
| data_version | string | Data version |
| fetched_at | timestamp | Time this lake collected it |

#### trading_calendar

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Primary key |
| is_trading | bool |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### trading_status

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| is_trading | bool |  |
| status | string | **Trading status**: `normal` / `suspended` / `delisted` |
| risk_warning | bool | **Risk warning** (`ST` / `*ST`), orthogonal to status; may be null (no evidence) |
| source | string | Delisted rows are determined from `instruments` and marked `derived_delisted` |
| data_version | string |  |
| fetched_at | timestamp |  |

`status` is the trading status and `risk_warning` is the risk warning; the two are independent. A suspension cannot clear the ST flag, and a security known to be delisted must not be treated as trading normally.

`derived_traded` means committed daily bars prove a print on that date (positive volume),
rather than a first-hand status snapshot. It fills only stock/ETF keys with a known
listed life and no existing status row, setting `normal`, `is_trading=true`, and
`risk_warning=null` for stocks or `risk_warning=false` for ETFs/funds (ST does not
apply to funds, so it is not unknown). On a stock row `normal` does not mean
confirmed non-ST. Authoritative session
records take precedence; these derived rows are excluded from the EastMoney outage
carry and do not establish historical ST coverage. Zero or unknown volume, unknown
listing dates, and bars outside the listed life cannot generate these rows. Existing
contradictory statuses need a separate repair.

Historical snapshots cover dates collected by this lake; a first status row does
not establish coverage of earlier history. `cne check --full` reports
`trading_state_historical_coverage` by asset class and month, including dates before
each security's first status. Missing status, derived prints, unknown ST, and
exclusion reasons are counted separately. This report covers printed keys only;
it does not prove complete suspension history or historical ST coverage.

Daily maintenance (`cne run maintain`) finds these missing keys offline and fills them:
it recomputes against the current committed inputs, publishes a new version and
preserves the old one. Strict historical universe reads still require independent ST evidence.

**Reading an old lake does not fail.** Old rows encode ST as `status="st"`, and `validate_dataframe` upgrades them
automatically on read (see `cnequity/domain/trading_status.py`); the physical files need no rewrite.

The migration does **not** add `delisted` rows to history: a day's status is the fact observed at the time, and back-filling it with today's delisting date
would invent point-in-time facts that did not exist then. To fix a stretch of history, rerun the daily update for that stretch.

#### daily_bars

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| open | float64 | Unadjusted |
| high | float64 |  |
| low | float64 |  |
| close | float64 |  |
| pre_close | float64 | Nullable. The previous close published by the exchange; on an ex-date this is the ex-rights reference price (see "Previous close" below) |
| volume | int64 | **Shares** (see "Volume unit" below); guaranteed only for `data_version=v2` |
| amount | float64 | CNY |
| source | string |  |
| data_version | string | `v2` = volume in shares; `v1` = varies by source, deprecated |
| fetched_at | timestamp |  |

##### Volume unit (`daily_bars.volume`) {#volume-unit}

Vendors do not agree on the native unit, and nothing in the payload declares it, so mixing them in one column makes values off by **exactly a factor of 100**: enough to ruin every turnover or liquidity factor, yet small enough that row counts, primary keys and OHLC checks never notice.

**Contract: always store shares.** This is also the only choice under which `amount ≈ close × volume` holds, and that identity is exactly what quality checks rely on to detect unit errors from the data itself. Each adapter converts at its own boundary.

Source data is converted uniformly at the collection boundary. TDX daily bars and minute bars have different native units, so a conversion rule must not be reused across frequencies. Volume in `minute_bars` / `minute_bars_5m` is also in shares.

Quality checks reconcile volume against price per source; data without turnover cannot be checked this way. Single-stock volume/price relationships do not apply to the index points in `index_bars` / `sector_bars`.

**Migration (v1 → v2).** A lake written by 0.12 or earlier needs its v1 rows rewritten to shares; that one-off script has been removed, so migrate such a lake with 0.19 or earlier before upgrading.

##### Previous close (`pre_close`) {#previous-close}

The day's previous close as published in exchange quotes, taken from SSE quote snapshots, the BSE quote board and TDX real-time quotes (Shenzhen stocks and the funds of both exchanges), written by the daily update since 0.13.0. When the BSE quote board is unavailable, Sina's batch quotes are used instead; they state the same previous close. Bar history (TDX history, Sina, Baostock, THS) does not provide it, so those rows and existing history are empty. On an ex-dividend/ex-rights date the previous close is the ex-rights reference price computed by the exchange, so `previous trading day's close ÷ pre_close` is the adjustment-factor step that day should have, and 1 on ordinary days. Derived adjustment factors are checked against it; a deviation beyond tolerance (plus half a fen of rounding on the previous close) reports `adj_factor_pre_close_divergence`. When the same trading day is later backfilled from bars, an existing previous close is kept. Where a Beijing bar lacks its previous close or turnover, `cne run maintain` fills it from the BSE quote board archived that day; with none archived, only the turnover is filled, from TDX, and the previous close stays empty. Where a fallback source states at least one lot less volume than the archived board at equal prices (a block trade it had not counted that evening, say), the board's volume and turnover replace it. A Shanghai or Shenzhen bar without a previous close is filled the same way from the SSE or SZSE board archived that day, only where the board's prices equal the bar's, and never its turnover. SZSE can be asked by date for a day with none archived; SSE serves the current session only, so there the previous close stays empty. `index_bars` shares this column, but nothing currently writes it. For history where it is empty, [`previous_close()`](../query/python-api.md#previous-close) derives it from closes and adjustment factors; the result is never written back to this column.

##### BSE volume and turnover include block trades {#bse-volume-and-turnover-include-block-trades}

BSE daily `volume` / `amount` include that day's block trades. This holds for TDX, the BSE website and THS alike; Shanghai and Shenzhen daily bars do not include them. Block trades often execute at a discount, so a BSE day's `amount / volume` can fall below that day's low (or above the high when at a premium). To compute BSE average price or turnover rate on the Shanghai/Shenzhen basis, first subtract that day's block trades (`block_trades` is in units of 10,000 shares / 10,000 CNY). For the Select Tier period before the market opened on 2021-11-15, `block_trades` has no BSE records (EastMoney does not provide them), so daily bars from that period cannot be adjusted this way.

#### index_bars

Same structure as daily_bars, plus `frequency` (default `1d`).

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| open | float64 |  |
| high | float64 |  |
| low | float64 |  |
| close | float64 |  |
| pre_close | float64 | Nullable previous-close column shared with daily bars; current index sources do not write it |
| volume | int64 | **Not shares**: raw value from TDX `index()`, unit unconfirmed (see below) |
| amount | float64 |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |
| frequency | string | Default `1d` |

**Exception: `volume` is not in shares.** `index_bars` / `sector_bars` keep the raw value from the upstream index endpoint; the unit is unconfirmed, so it must not be used directly for single-stock turnover or summed with constituent volumes. Both datasets are still at `data_version=v1`.

#### minute_bars / minute_bars_5m {#minute_bars}

Intraday bars; the two datasets share one schema. **Optional**, off by default (`[minute_bars].enabled = false`), and not on the default daily wave.

| Dataset | frequency | Bars per trading day | Source horizon |
|--------|-----------|-----------------|---------|
| `minute_bars` | `1m` | 240 | 95 trading days |
| `minute_bars_5m` | `5m` | 48 | 491 trading days (about 2 years) |

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date | Partition column; A-shares have no night session, so it always equals the date of `bar_time` |
| bar_time | timestamp (naive) | **The bar's closing minute**, `Asia/Shanghai` wall clock; see "Bar semantics" below |
| frequency | string | `1m` / `5m` / `15m` / `30m` / `60m`; each dataset holds only one frequency |
| open | float64 | **Unadjusted**; use `load(..., adjust="hfq")` to join the day's factor on `(symbol, trade_date)` at query time |
| high | float64 | **Unadjusted**; use `load(..., adjust="hfq")` to join the day's factor on `(symbol, trade_date)` at query time |
| low | float64 | **Unadjusted**; use `load(..., adjust="hfq")` to join the day's factor on `(symbol, trade_date)` at query time |
| close | float64 | **Unadjusted**; use `load(..., adjust="hfq")` to join the day's factor on `(symbol, trade_date)` at query time |
| volume | int64 | **Shares**. TDX daily bars are in lots while intraday bars are natively in shares, so the intraday path must **not** reuse the daily ×100 conversion |
| amount | float64 | CNY |
| source | string | Provenance column |
| data_version | string | Provenance column |
| fetched_at | timestamp | Provenance column |

**Bar semantics.** The label is the bar's **closing time** (right label): a 1m `09:31` bar covers 09:30–09:31, and a 5m `09:35` bar covers 09:30–09:35; `15:00` includes the closing call auction. The trading session is `09:31–11:30` + `13:01–15:00`, with no bars during the lunch break.

Bars outside the session are filtered out, and the audit check `minute_bars_off_session` reports offending data.

**Minute boundaries can shift.** When the same window is collected again, some trades may be reassigned between adjacent minutes. Take this into account when using absolute per-minute quantities as factors, and reconcile against daily bars after aggregating by day; repeated collection does not guarantee byte-identical bars.

**Minutes with no trades.** TDX's packed-float volume decoding maps a raw 0 to `2**-127` (≈5.88e-39) rather than 0.0 (see `_wire/helper.get_volume`). The intraday path explicitly zeroes these to `volume=0` and `amount=0`, consistent with the lake-wide suspension convention. An illiquid stock has dozens of such minutes a day; a suspended stock has a whole trading day of them.

**History horizon.** The current client limits the backfill window to 95 trading days for 1m and 491 trading days for 5m. Upstream retains data by bar count, so the actual earliest date depends on how actively the instrument trades; the window length is not a guarantee of continuous coverage. For the full mechanism and exceptions, see [catalog.md history horizon](catalog.md); `cne backfill` rejects out-of-range windows outright, and `history_horizon_days` in `list_datasets()` is the programmatic contract.

**Why each dataset holds only one frequency.** The 1m horizon is 95 days and the 5m horizon is 491 days, but a dataset has only one watermark, one `coverage_start` and one `history_horizon_days`. Mixed together, all three would be wrong for both frequencies. `frequency` is still in the schema and the primary key, so the two share the same column definition and the same quality checks.

#### minute_bars_15m / minute_bars_30m / minute_bars_60m {#minute_bars_15m}

Derived datasets resampled from the 1m and 5m data in the lake (`derive/minute_resample.py`). To store a frequency for the first time, run `cne derive minute_bars_15m` (likewise for 30m and 60m). The intraday group then maintains it after publishing the minute inputs. Without putting them in the lake, you can also compute them at query time with `resample_minute_history` using the same rules.

For a given stock and day, 1m is used if present, otherwise 5m; if that day has 1m but some interval is missing a component bar, the whole day is skipped rather than falling back to 5m. Suspended stocks often have one 1m bar missing: days with no trades at all are counted in `skipped_halted_1m`, intraday halts and resumptions (bars unbroken, missing only at the start or end) in `skipped_partial_session_1m`; days with trades but a gap in the middle of the bars are counted in `skipped_incomplete_1m`, and the run is recorded as degraded. Without a window, only trading days not yet computed, or whose 1m / 5m content or computation rules have changed, are recomputed (judged by content, so rollbacks and restores also trigger it); this means 1m data filled in later makes the corresponding trading days get recomputed from 1m. `--start` / `--end` limit the window, and `--full` recomputes everything.

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date | Partition column |
| bar_time | timestamp (naive) | The interval's closing minute; aligned from 09:30 in the morning and 13:00 in the afternoon, never spanning the lunch break |
| frequency | string | `15m` / `30m` / `60m`, matching the dataset |
| open | float64 | **Unadjusted**; OHLC counts only input bars with trades; when the interval has no trades at all, the last quote is carried forward |
| high | float64 | **Unadjusted** |
| low | float64 | **Unadjusted** |
| close | float64 | **Unadjusted** |
| volume | int64 | Shares |
| amount | float64 | CNY |
| resampled_from | string | `1m` or `5m`: which input this bar was computed from. 5m open/high/low prices already include quotes carried forward over minutes with no trades, so a few intervals differ from the 1m result |
| source | string | Provenance column, always `derived` |
| data_version | string | Provenance column |
| fetched_at | timestamp | Provenance column; time of derivation |

#### trade_ticks

Trade tick records. **Optional**, off by default (`[trade_ticks].enabled = false`), with its **own** config section and step group (`ticks`); it does not ride along with `[minute_bars]`.

**First, what it is not: it is not trade-by-trade data.** A-share Level-1 is **a snapshot every 3 seconds**, and one record aggregates all real trades within that frame.
There are no per-order records and no 10-level order book.

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date | Partition column; A-shares have no night session, so it always equals the date of `trade_time` |
| tick_seq | int32 | **0-based dense sequence number in ascending time order within the day**; this is the row's identity (see below) |
| trade_time | timestamp (naive) | **Minute precision**, seconds always `00`. Not truncated: the protocol never carried seconds |
| price | float64 | **Unadjusted**; `load(..., adjust="hfq")` provides `adj_price` |
| volume | int64 | **Shares**. The source is in lots; the adapter multiplies by 100, which is confirmed by reconciliation with daily data rather than assumed |
| direction | string | `buy` / `sell` / `neutral` / `after_hours` (see below) |
| source | string | Provenance column |
| data_version | string | Provenance column |
| fetched_at | timestamp | Provenance column |

**Why the primary key is `tick_seq` rather than `trade_time`.** Timestamps have no seconds, so up to 20 records within one minute share an identical timestamp.
Using `(symbol, trade_date, trade_time)` would drop most rows, and **the order within a minute is exactly what makes tick data valuable**.

`tick_seq` is the sequence number within a complete symbol-day. When paging fails, half a day of data must not be published as a complete result; when reading, do not treat the minute-precision timestamp as a unique key.

**`direction` is inferred, not an exchange field.** TDX uses the tick rule to judge which side initiated the trade.

`after_hours` marks **after-hours fixed-price trades** from 15:05–15:30: the price always equals the day's last trade price, and they are **not included in the exchange's daily volume**.
Reconciling with `daily_bars` requires removing after-hours trades first.

**The trading session has four segments**, unlike the two of minute bars: `09:25` (opening call auction, exactly 1 record per symbol-day), `09:30–11:30`, `13:00–15:00`, `15:05–15:30`.
Note that 09:25 and 13:00 are both **real trades**; in minute bars they are not valid bar labels, because bars are labeled by their closing minute.
Ticks outside these segments are rejected by the adapter, and the audit check `trade_ticks_off_session` reports an error.

**There is no `amount` column.** The source does not provide it. You can compute `price × volume` yourself, but be aware that it is an approximation:
several trades at different prices within one frame are merged into one representative price. An estimate must not be treated as the real turnover published upstream.
Putting an approximation that looks like a fact into the lake is worse than letting users compute it themselves.

**Price scaling depends on instrument type.** Stocks ÷100, funds ÷1000 (`SECURITY_COEFFICIENT`).
When the adapter meets an unrecognized prefix it **raises an error rather than falling back to the stock coefficient**: a wrong scale is invisible, since the numbers all still look like prices.

**The history floor is a fixed date, not a rolling window.** The current client uses **2024-01-02** as the earliest request date; check the collected data for actual coverage.
This is `history_floor_date`, a different mechanism from the minute bars' `history_horizon_days`; see [catalog.md history horizon](catalog.md) for details.

**No data for BSE.** TDX has no tick route for `.BJ` and returns empty instead of an error; the adapter raises explicitly, otherwise it would be indistinguishable from "suspended all day".


**Capacity.** Row counts grow with the instrument scope, trading activity and frequency; compression ratio and final disk usage also depend on raw archives, staging and version retention. The default `scope = "index:000300.SH"` takes only one index's constituents; before expanding to the whole market, estimate from the actual partition sizes of a small sample.

#### futures_bars

Per-**contract** daily bars for futures and options, taken from the daily market data files the exchanges publish themselves ([product boundary](catalog.md#derivative-coverage)). Each file lists every contract listed that day, **with a settlement price even when there was no trade**. Futures and options are split into two datasets, `futures_bars` / `option_bars`, whose shared columns have the same definitions.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Canonical symbol: futures `CU2511.SHF` / `TA2601.CZC` / `IF2512.CFE`; options `IO2512C4000.CFE` (underlying + month + C/P + strike) |
| exchange | string | `SHF` / `INE` / `DCE` / `CZC` / `GFE` / `CFE` |
| exchange_code | string | The exchange's raw code (`cu2511`, `TA601`, `IO2512-C-4000`) |
| product | string | Product code, uppercase |
| trade_date | date | Trading day; the night session belongs to the next trading day (exchange convention) |
| open | float64 | **Null when there was no trade**: no trade, no price |
| high | float64 | **Null when there was no trade**: no trade, no price |
| low | float64 | **Null when there was no trade**: no trade, no price |
| close | float64 | **Null when there was no trade**: no trade, no price |
| settle | float64 | Settlement price. Positive for futures; on expiry day, out-of-the-money options are stored as **0** per the exchange file (a real price, not missing); null in the rare case where an expiring contract has no settlement price in the file |
| pre_settle | float64 | Previous settlement price, same definition as `settle` |
| volume | int64 | Lots, **single-sided**. SHFE/INE/DCE/CZCE counted double-sided before 2020-01-01; those values have been halved (a double-sided value must be even; an odd value is rejected) |
| amount | float64 | CNY (the exchange publishes in 10,000 CNY, ×10⁴; also single-sided) |
| open_interest | int64 | Open interest, single-sided |
| oi_change | int64 | Change in open interest, single-sided |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### option_bars

Per-contract daily bars for options, from the same source and with the same definitions as `futures_bars`, plus option-specific fields.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Canonical symbol: futures `CU2511.SHF` / `TA2601.CZC` / `IF2512.CFE`; options `IO2512C4000.CFE` (underlying + month + C/P + strike) |
| exchange | string | `SHF` / `INE` / `DCE` / `CZC` / `GFE` / `CFE` |
| exchange_code | string | The exchange's raw code (`cu2511`, `TA601`, `IO2512-C-4000`) |
| product | string | Product code, uppercase |
| underlying_symbol | string | Underlying futures contract; for CFFEX options it is an index (IO→`000300.SH`, MO→`000852.SH`, HO→`000016.SH`) |
| option_type | string | `C` / `P` |
| strike | float64 | Strike price (in quote units) |
| trade_date | date | Trading day; the night session belongs to the next trading day (exchange convention) |
| open | float64 | **Null when there was no trade**: no trade, no price |
| high | float64 | **Null when there was no trade**: no trade, no price |
| low | float64 | **Null when there was no trade**: no trade, no price |
| close | float64 | **Null when there was no trade**: no trade, no price |
| settle | float64 | Settlement price. Positive for futures; on expiry day, out-of-the-money options are stored as **0** per the exchange file (a real price, not missing); null in the rare case where an expiring contract has no settlement price in the file |
| pre_settle | float64 | Previous settlement price, same definition as `settle` |
| volume | int64 | Lots, **single-sided**. SHFE/INE/DCE/CZCE counted double-sided before 2020-01-01; those values have been halved (a double-sided value must be even; an odd value is rejected) |
| amount | float64 | CNY (the exchange publishes in 10,000 CNY, ×10⁴; also single-sided) |
| open_interest | int64 | Open interest, single-sided |
| oi_change | int64 | Change in open interest, single-sided |
| exercise_volume | int64 | Exercise volume (not provided in CFFEX files; null) |
| delta | float64 | **Value published by the exchange**; for this lake's own recomputation, see `option_greeks` |
| implied_vol | float64 | IV **published by the exchange**, as a decimal |
| series_implied_vol | float64 | IV published by SHFE/INE per expiry series (not per strike), as a decimal |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

The primary key of both datasets is `(symbol, trade_date)`. Partitioning: `trade_date` (monthly for futures_bars, daily for option_bars).
Validation: futures settlement price > 0, option settlement price ≥ 0; trade prices > 0; a traded row may have only a close (delivery month, exchange for physicals), otherwise OHLC must satisfy the high/low envelope; option |delta| ≤ 1.0001 (SHFE prints deep in-the-money puts as −1.000001). Violating rows are quarantined without bringing down the whole trading day.
`required=false`; enabled by `[futures]`.

#### futures_contracts

Futures contract table, merged into a single file, primary key `symbol`, rebuilt from `futures_bars`. For option contracts, see `option_contracts`; the shared columns of the two tables have the same definitions.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Canonical symbol: futures `CU2511.SHF` / `TA2601.CZC` / `IF2512.CFE`; options `IO2512C4000.CFE` (underlying + month + C/P + strike) |
| exchange | string | `SHF` / `INE` / `DCE` / `CZC` / `GFE` / `CFE` |
| exchange_code | string | The exchange's raw code (`cu2511`, `TA601`, `IO2512-C-4000`) |
| product | string | Product code, uppercase |
| product_name | string | Chinese product name, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| delivery_month | date | Delivery month (1st of the month) |
| list_date | date | Listing date; see `dates_basis` |
| last_trade_date | date | Last trading day; see `dates_basis` |
| multiplier | float64 | Contract multiplier, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| tick_size | float64 | Minimum price increment, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| quote_unit | string | Quote unit, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| dates_basis | string | `exchange`: given by exchange reference files; `observed` / `observed_truncated` / `vendor_observed` / `open`: describe observational evidence only; listing/last trading dates without an authoritative reference are null, and observed bounds are stored separately in first_seen_date/last_seen_date |
| first_seen_date | date | First trading day it appears in the lake |
| last_seen_date | date | Last trading day it appears in the lake |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### option_contracts

Option contract table, merged into a single file, primary key `symbol`, rebuilt from `option_bars`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Canonical symbol: futures `CU2511.SHF` / `TA2601.CZC` / `IF2512.CFE`; options `IO2512C4000.CFE` (underlying + month + C/P + strike) |
| exchange | string | `SHF` / `INE` / `DCE` / `CZC` / `GFE` / `CFE` |
| exchange_code | string | The exchange's raw code (`cu2511`, `TA601`, `IO2512-C-4000`) |
| product | string | Product code, uppercase |
| product_name | string | Chinese product name, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| underlying_symbol | string | Underlying futures contract; for CFFEX options it is an index (IO→`000300.SH`, MO→`000852.SH`, HO→`000016.SH`) |
| underlying_kind | string | `future` / `index` (CFFEX index options) |
| option_type | string | `C` / `P` |
| strike | float64 | Strike price (in quote units) |
| exercise_style | string | `american` / `european`, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| expiry_month | date | Kept for compatibility: the underlying contract's month (1st of the month), not the actual expiry month; use expiry_date for the real expiry |
| list_date | date | Listing date; see `dates_basis` |
| expiry_date | date | Expiry date; see `dates_basis` |
| multiplier | float64 | Contract multiplier, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| tick_size | float64 | Minimum price increment, from `domain/futures_products.py` (with effective dates); null for unknown products, which also produce an audit finding |
| dates_basis | string | `exchange`: given by exchange reference files; `observed` / `observed_truncated` / `vendor_observed` / `open`: describe observational evidence only; listing/expiry dates without an authoritative reference are null, and expiry must not be inferred from the last bar |
| first_seen_date | date | First trading day it appears in the lake |
| last_seen_date | date | Last trading day it appears in the lake |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### futures_continuous

Main / second-main continuous contracts (derived, `derive/futures_continuous.py`, rule `oi_t-1_v2`).

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Product, e.g. `CU.SHF`, `IF.CFE` |
| series | string | `main` / `second` |
| trade_date | date | Trading day |
| contract_symbol | string | The specific contract used that day |
| open | float64 | That contract's raw market data for the day |
| high | float64 | That contract's raw market data for the day |
| low | float64 | That contract's raw market data for the day |
| close | float64 | That contract's raw market data for the day |
| settle | float64 | That contract's raw market data for the day |
| volume | int64 | That contract's raw market data for the day |
| open_interest | int64 | That contract's raw market data for the day |
| rolled | bool | Whether a roll happened that day |
| adj_ratio | float64 | Cumulative roll ratio factor (null after a roll price or the previous trading day is missing): raw price × `adj_ratio` gives the continuous series (the earliest prices stay as they are); dividing by the latest factor gives the back-adjusted view |
| adj_diff | float64 | Cumulative roll difference factor (null once invalidated): raw price + `adj_diff` gives the continuous series; subtracting the latest factor gives the back-adjusted view |
| roll_yield | float64 | main only: ln(main/second) ÷ the gap between their delivery months (in years); positive means backwardation |
| rule | string | `oi_t-1_v2` |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

Rolls are decided only by open interest at the T-1 close; data from day T itself plays no part. Rolls only move to further-out months; a contract with a known last trading day gives way 5 calendar days before it, and one with an unknown last trading day gives way on entering its delivery month. If there is no valid further-out month, that series is missing rather than falling back; a missing previous trading day is not replaced by an earlier observation date. Primary key `(symbol, series, trade_date)`, partitioned monthly, fully rebuilt from futures_bars each time.

#### option_greeks

This lake's own option implied volatility and Greeks (derived, `derive/option_greeks.py`). The exchange-published Delta/IV stay as they are in `option_bars`; this is a recomputation on a single consistent basis.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Canonical option symbol, same as `option_bars` |
| trade_date | date | Trading day |
| underlying_symbol | string | Same as `option_bars` |
| underlying_price | float64 | For commodity options, the same-day settlement price of the underlying future; for CFFEX index options, the forward implied by put-call parity |
| forward_source | string | `future_settle` / `parity` (median over the 3 strikes closest to at-the-money) |
| time_to_expiry | float64 | Calendar days ÷ 365; expiry day counts as 1 day (IV is not solved on that day; see `status`) |
| rate | float64 | `shibor_3m` (decimal); 2% when the lake does not have it |
| rate_source | string | `shibor_3m` / `fallback_constant` |
| model | string | `black76` (European) / `baw` (American, Barone-Adesi–Whaley, zero cost of carry) / `unknown` (exercise style missing; not computed) |
| iv | float64 | Solved from the settlement price, as a decimal |
| delta | float64 | Per unit change in the underlying price |
| gamma | float64 | Per unit change in the underlying price |
| vega | float64 | For a volatility change of 1.00 |
| theta | float64 | Per year |
| rho | float64 | For a rate change of 1.00 |
| status | string | `ok`; otherwise the reason: `expiry_day` (expiry day: the settlement price is the exercise value, with no time value to solve for), `below_intrinsic` (settlement price below the model's lower bound, common deep in the money: GFEX rounds down to the tick grid and is off by 1 tick; CFFEX deep in-the-money puts are inconsistent with the parity forward), `above_bound`, `no_underlying`, `no_expiry`, `no_exercise_style`, `no_price` |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

Primary key `(symbol, trade_date)`, partitioned daily. Content fingerprints of market data, contracts, rates, model code and output are stored; a change in any dependency, a missing receipt or a stale result triggers recomputation. `--start/--end` specify a window and `--full` forces a full recompute; a partial recompute does not wrongly mark other dates as updated and does not move the watermark back. See the [derivatives research guide](../query/guide.md#intraday-and-derivatives) for details.

#### commodity_bars

Daily bars of domestic commodity futures **main continuous** contracts (Sina main continuous; rows before 2026-08 came from EastMoney) + a narrow set of overseas markets (Sina COMEX gold ``GC0.CMX``).

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Domestic `{root}0.{exchange}` (e.g. `AU0.SHF`); overseas `GC0.CMX` (COMEX gold continuous) |
| name | string | Chinese contract name |
| exchange | string | `SHF` / `DCE` / `CZC` / `INE` / `GFE` / `CMX` |
| trade_date | date | Session date of the source exchange (COMEX calendar for overseas; aligning with A-shares is an as-of join on the research side) |
| open | float64 |  |
| high | float64 |  |
| low | float64 |  |
| close | float64 |  |
| volume | int64 | Lots (often 0 for Sina overseas data) |
| amount | float64 | Turnover (Sina serves none, so null; only EastMoney rows before 2026-08 carry it) |
| open_interest | float64 | Nullable |
| source | string | Provenance (`eastmoney` / `sina`) |
| data_version | string | Provenance (`eastmoney` / `sina`) |
| fetched_at | timestamp | Provenance (`eastmoney` / `sina`) |

Primary key: `(symbol, trade_date)`. Partition: `trade_date`.

Daily update: `macro_risk` group. History: `cne backfill commodity_bars [--start 2020-01-01 --end …]`.

`required=false`. Overseas v1 covers **gold only**; not fed into the A-share backtest engine.

#### corporate_actions

| Column | Type | Description |
|--------|------|-------|
| payment_date | date | Nullable; the cash payment date reported by the source, not earlier than `ex_date`; when unknown it is not replaced by the ex-date |
| payment_source | string | Nullable; evidence for the payment date: `issuer_notice:…` (issuer announcement) or `baostock:dividPayDate`; when merging, evidence grade takes precedence over fetch recency |
| symbol | string |  |
| ex_date | date |  |
| action_type | string | cash_dividend/bonus/transfer/allotment/unit_split/reorg_transfer/exchange_reference |
| cash_dividend | float64 | **Per share** (CNY, pre-tax) |
| bonus_ratio | float64 | **Per share** (bonus shares: shares issued per 1 share held) |
| transfer_ratio | float64 | **Per share** (capitalization shares: shares issued per 1 share held) |
| split_factor | float64 | Unit split/consolidation: new units ÷ original units; neutral value 1 |
| allotment_ratio | float64 | **Per share** (rights issue: shares offered per 1 share held); nullable |
| allotment_price | float64 | Rights issue price (CNY/share), **not** a ratio; nullable |
| reference_price | float64 | `reorg_transfer` and `exchange_reference` only: the ex-rights (ex-dividend) reference price (CNY/share); must be null for other types |
| source | string | `<source>_redated`: the source dated the event a few days off and a repair moved it to the session where both factor vendors step; the original date is in that revision's metadata `moved_rows` |
| data_version | string |  |
| fetched_at | timestamp |  |

> **Unit contract (per share).** All ratios and amounts are relative to "1 share held",
> not the "per 10 shares" basis common in TDX (`xdxr`) and EastMoney. Before staging, the adapter
> divides source-side "per 10 shares" values by 10 (e.g. "CNY 8.5 per 10 shares" → 0.85, "8 bonus shares per 10" → 0.8,
> "4 capitalization shares per 10" → 0.4, "3 rights shares per 10" → 0.3). TDX sends these amounts as single-precision floats, so they are half-up rounded to 6 decimal places before that division (the tail is at most 4e-8); the rights price and the unit-split factor are rounded the same way and are not divided by 10. Downstream accounting works on actual holdings with no further division by 10:
> `shares_after = shares × (1 + bonus_ratio + transfer_ratio) × split_factor`,
> `cash = shares × cash_dividend`. `allotment_price` is a per-share price, not a ratio, and is not divided by 10.
> `cash_dividend` is the declared per-share amount. When a company holds repurchased shares, the exchange computes the ex-rights reference price from a virtual per-share amount spread over total shares, which is smaller, so the adjustment factor steps slightly less.
> Note: TDX `xdxr` does not split bonus and capitalization shares; it writes their sum to `bonus_ratio` (`transfer_ratio=0`);
> the total multiplier is correct, but the bonus/capitalization split is distinguishable only on the EastMoney daily path. An EastMoney plan that
> includes a cash dividend, bonus shares and capitalization shares together is split into several `(symbol, ex_date, action_type)` records, so that a single `action_type`
> does not zero out the other distribution components.

`unit_split` separately represents a fund unit split or consolidation: 1 unit becoming 3 is recorded as `split_factor=3`,
10 units consolidated into 1 as `0.1`, without pretending to be bonus or capitalization shares. A missing/null `split_factor` in old records is interpreted as 1;
new split records must give an explicit, finite, positive ratio not equal to 1. Adjustment verification includes the split multiplier in the ex-rights
reference price calculation; conflicting split ratios cannot be resolved automatically by taking the maximum. The split date must be the effective ex-date for trading,
not the record date or announcement date. This field does not represent an amount, and the "divide per-10-share values by 10" conversion does not apply.

`reorg_transfer` represents capital-reserve share conversion in a bankruptcy reorganization: `transfer_ratio` is still the number of shares issued per 1 share held,
and holdings are computed with the formula above; but most converted shares go to creditors and reorganization investors, so the ex-rights price is not computed as `1 + transfer_ratio`;
it is determined by the ex-rights (ex-dividend) reference price the issuer publishes under exchange rules. For such records, adjustment verification uses
`previous close ÷ reference_price` as the day's step instead of the bonus/capitalization formula. A missing or non-positive `reference_price`,
or one present on another type, is rejected at write time.

`exchange_reference` carries no dividend or share terms; it records the previous close the exchange published for the ex-date (the ex-rights reference price). Where the terms recorded for an ex-date give a step that disagrees with the exchange's previous close, it sets the step to `previous session's close ÷ reference_price`. Evidence currently comes from Tushare daily `pre_close` (`source=tushare`).

#### adj_factors

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| adjust_type | string | qfq/hfq |
| factor | float64 | Cumulative factor; qfq: `1/sina_qfq_factor`, hfq: `sina_hfq_factor` |
| source | string | sina (default) |
| data_version | string |  |
| fetched_at | timestamp |  |

#### financial_statement_items

Point-in-time (PIT) queries **must** filter `announce_date <= as_of` on the read side
(`load(..., as_of=)`); never align fundamentals by `report_period` alone.

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| report_period | string | e.g. ``2024Q1`` |
| statement_type | string | income / balance / cashflow / indicator |
| item_code | string | Every item is in [Financial statement items](financial-items.md); the original 30 are below |
| item_value | float64 | Amounts in CNY; ratios as percentages; per-share items in CNY/share |
| announce_date | date | **PIT axis**: first disclosure date (from the earnings report `RPT_LICO_FN_CPD`; F10 rows use `NOTICE_DATE`). When F10 shows a changed figure, the new vintage is dated the day it was observed |
| consolidation | string | `consolidated` or `parent` statements; only consolidated statements are collected. Null on rows written before schema v2, which are all consolidated |
| vintage_kind | string | What made this a vintage: `original` first disclosure, `correction` a correction announcement, `restated_comparative` a later report's restated prior-period figure, `observed_change` a change we observed with no announcement behind it, `reconstructed` a vendor backfill. Null on rows written before schema v2 |
| evidence | int8 | Evidence level: 3 parsed from the original filing, 2 collected daily (exact observation time), 1 vendor backfill (first-disclosure date, possibly restated value), 0 derived. `pit_mode="strict"` rejects 1 and 0; when null, the level follows from `source` as before v2 |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

**The original 30 item_codes** (by `statement_type`; EastMoney's F10 statements add about 470 more each day, see [Financial statement items](financial-items.md)):

| statement_type | item_code |
|----------------|-----------|
| income | `revenue` `operating_cost` `operating_profit` `total_profit` `net_profit` `net_profit_deducted` `income_tax` `sale_expense` `manage_expense` `finance_expense` |
| balance | `total_assets` `total_equity` `total_liabilities` `inventory` `accounts_receivable` `monetary_funds` `fixed_assets` |
| cashflow | `net_cash_operate` `net_cash_invest` `net_cash_finance` `capex` `end_cash` |
| indicator | `roe` `eps` `eps_deducted` `bps` `gross_margin` `ocf_per_share` `revenue_yoy` `net_profit_yoy` |

Definition notes:

- `total_equity` is **total shareholders' equity** (including minority interests), not equity attributable to the parent; mind the numerator when computing B/P,
  or use `bps` (book value per share) × share count instead.
- `capex` is "cash paid to acquire and construct fixed assets, intangible assets and other long-term assets", a proxy rather than strict capital expenditure.
- **Backfilled values are restated**: EastMoney only provides the *current* version of a period's financial data. Backfill gets restated values
  but pairs them with the first disclosure date, so the registry marks `financial_statement_items` as
  `pit_quality="reconstructed"` (legacy alias `pit_grade="partial"`) rather than strict PIT.
  `load(..., pit_mode="strict")` rejects these rows; `pit_mode="best_effort"` can read them,
  but you must check the returned `pit_is_exact` / `pit_quality`. Only versions accumulated day by day that also store the real
  `available_at`/`observed_at` can be called strict PIT.
- **History depth**: `cne backfill financial_statement_items` by default uses EastMoney report periods from **2001** onward
  (chunk with `--start` / `--end`); it does not use baostock. For the actual start on disk, see `list_datasets().coverage_start`.

#### fund_flow

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| main_net_inflow | float64 | CNY |
| super_large_net_inflow | float64 |  |
| large_net_inflow | float64 |  |
| medium_net_inflow | float64 |  |
| small_net_inflow | float64 |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### fund_flow_ths

THS per-stock fund flow, written when EastMoney cannot provide `fund_flow` (`steps/fund_flow_ths.py`).

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date | The THS page carries no date; it is stamped with the trading day it describes, from after the close until before the next trading day's open |
| inflow | float64 | Inflow, CNY (4 significant digits) |
| outflow | float64 | Outflow, CNY |
| net_inflow | float64 | Net = inflow − outflow, CNY; **not** EastMoney's main net inflow |
| amount | float64 | Turnover, CNY |
| change_pct | float64 | Price change, % |
| turnover_pct | float64 | Turnover rate, % |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### margin_trading

The exchange sources collect Shanghai and Shenzhen separately. When one exchange has not yet provided data or later paging fails, already validated data can still be published, but that date is marked as partially covered and a backfill gap is kept; the gap is cleared once a complete retry is published. The EastMoney source also checks coverage of both markets, and a single-market response is not treated as a complete date. `short_balance`, which SSE does not provide, stays null.

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| margin_balance | float64 |  |
| margin_buy | float64 |  |
| short_balance | float64 |  |
| short_sell_volume | float64 |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### etf_shares

Daily total shares of every Shanghai and Shenzhen ETF, from both exchanges' fund size tables, including the money-market ETFs that SSE lists separately. Shanghai starts on 2012-01-04, Shenzhen on 2016-12-28.

- **Usable the next day**: these are the figures after the day's clearing, and SZSE publishes its final version the next business morning, so each session is filled by the following daily update. In a backtest, use them from the next trading day. A day is written once both exchanges have final figures; SZSE's same-evening provisional version is not stored.
- **Unadjusted**: a share split or merger makes the figure jump, which is not a creation or redemption. The jump lands on the session **before** the ex-date, while the price adjusts on the ex-date, so shares × close is off by the split ratio on that session. Handle the `unit_split` rows of `corporate_actions` when computing fund size or net creations.
- **Kept as published**: a few small funds double for one day and revert the next, and some days lack a few funds (about 20 from Shenzhen on 2025-05-19); that is what the exchanges published.

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date | The session the shares belong to |
| total_shares | float64 | Total shares (SSE's table is in units of 10,000; converted) |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### northbound_holdings

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| channel | string | Shanghai/Shenzhen Connect |
| holding_shares | float64 |  |
| holding_mv | float64 |  |
| holding_ratio | float64 |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### northbound_flows

| Column | Type | Description |
|--------|------|-------|
| trade_date | date |  |
| channel | string | SH / SZ |
| net_buy | float64 |  |
| buy_amount | float64 |  |
| sell_amount | float64 |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### valuation_metrics

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| pe_ttm | float64 | Trailing-twelve-month P/E (TTM); null for historical EastMoney push2 rows |
| pb | float64 |  |
| ps_ttm | float64 |  |
| total_mv | float64 | CNY; for the basis, see `total_mv_basis` |
| float_mv | float64 | CNY; for the basis, see `float_mv_basis` |
| pe_dynamic | float64 | Dynamic P/E (latest period annualized, `f9` of historical push2 rows); a different basis from `pe_ttm`, do not mix them |
| total_mv_basis | string | `vendor_reported`, `close_x_share_structure` (close × total shares in effect that day) or `close_x_year_end_shares_estimate` (close × total shares at the previous year end, an estimate); nullable in old rows |
| float_mv_basis | string | `vendor_reported`, `close_x_turn_implied_shares` (close × float shares implied by turnover rate), `close_x_turn_implied_shares_repaired` (converted from the old average-trade-price basis by close/average price) or `vwap_x_turn_implied_shares` (old average-trade-price basis, with no consistent quotes to convert); nullable in old rows |
| shares_as_of | date | Effective or statistics date of the share count used to compute total market value; null for vendor-reported values |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### sector_members

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| sector_code | string |  |
| sector_name | string |  |
| as_of_date | date | Snapshot date |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### announcement_index

PIT queries filter `announce_date <= as_of`.

| Column | Type | Description |
|--------|------|-------|
| announcement_id | string | Primary key |
| symbol | string |  |
| title | string |  |
| announce_date | date | **PIT axis** |
| category | string |  |
| url | string |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### earnings_disclosure_schedule

Scheduled disclosure calendar (EM datacenter `RPT_PUBLIC_BS_APPOIN`, mirroring the SSE/SZSE disclosure calendars).
Current-value semantics, not PIT: a schedule change overwrites `scheduled_date`, `first_scheduled_date` keeps the first scheduled date,
and `actual_date` is filled in after actual disclosure (null before then).

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| report_period | string | e.g. ``2026Q2`` (partition key) |
| scheduled_date | date | Currently effective scheduled disclosure date |
| first_scheduled_date | date | First scheduled disclosure date |
| actual_date | date | Actual disclosure date; null if not yet disclosed |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### dragon_tiger

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| reason | string |  |
| buy_amount | float64 |  |
| sell_amount | float64 |  |
| net_amount | float64 |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### block_trades

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| price | float64 | CNY/share |
| volume | float64 | **10,000 shares** (the basis of EastMoney's original table, also kept by the exchange fallback source) |
| amount | float64 | **10,000 CNY** |
| premium_ratio | float64 | Discount/premium relative to the close |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### index_constituents

Indices read daily from their publisher: SSE Composite, SSE 50, CSI 300, STAR 50, CSI 100, CSI 500, CSI 800 and CSI 1000 (China Securities Index), and Shenzhen Component and ChiNext (CNI). When the publisher cannot be read, EastMoney's membership for the day is used.

| Column | Type | Description |
|--------|------|-------|
| index_symbol | string | e.g. ``000300.SH`` |
| symbol | string | Constituent |
| as_of_date | date | Snapshot / rebalance date |
| weight | float64 | Weight ratio, nullable; EastMoney/CNI adjustment history writes null; official file percentages become ratios summing to approximately 1 |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### industry_members

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| classification_system | string | e.g. ``sw``, ``eastmoney`` |
| industry_code | string | Level-3 (leaf) industry code; see below for EastMoney rows with `data_version=v1` |
| industry_name | string | Level-3 industry name; equals the code on Shenwan rows |
| l1_code | string | Level-1 industry code, nullable |
| l1_name | string | Level-1 industry name, nullable |
| l2_code | string | Level-2 industry code, nullable |
| l2_name | string | Level-2 industry name, nullable |
| l3_code | string | Level-3 industry code, nullable |
| l3_name | string | Level-3 industry name, nullable |
| as_of_date | date | Classification snapshot date |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

One row per security, classification system and snapshot date. The EastMoney datacenter lists every stock under its level 1, 2 and 3 industry boards without saying which is which:
a bigger board is a higher level, and where a level has a single child the two have the same members and the name suffix (`Ⅱ`/`Ⅲ`) tells them apart.
Shenwan rows carry only the six-digit level-3 code; the level-1 and level-2 codes are that code zero-filled (`480101` → `480100` → `480000`). The Shenwan file publishes no names, so the name columns are null.

EastMoney rows with `data_version=v1` (written before 0.20) kept one of the three boards, chosen by the source's page order, so the level varies from day to day.
The `industry-levels` step of `cne migrate` fills the level columns for the stored board and the levels above it; the levels below stay null and `industry_code` is unchanged.
For counts by level, read `l1_*`..`l3_*`, not `industry_code` on those rows.

An industry code is not an identity on its own: Shenwan reused its old code strings when it replaced its taxonomy on 2021-07-30.
The SQL view `industry_taxonomy` gives each industry as `industry_id = system:version:code` (e.g. `sw:2014:480101`, `sw:2021:480101`, `eastmoney:board:1279`),
with its level, name, `parent_id`, first and last snapshot date and largest member count; the Shenwan version follows the snapshot date.
The view `industry_crosswalk` compares the members of Shenwan and EastMoney industries at the same level on every day both have a full snapshot, and gives each pair's overlap evidence and relation
(`equivalent`, `left_within_right`, `right_within_left`, `partial`); it is evidence only and merges no identities.
Both are computed from `industry_members` when read and follow the snapshot the reader pinned, e.g. `cne query --sql "SELECT * FROM industry_taxonomy"`.

#### macro_indicators

A long table: one row is one indicator's value on one observation date; filter by `indicator_id`. The full list is below (the start is the source's first value, not how far the local lake has been backfilled).

| indicator_id | Meaning | Unit | Frequency | Source | Starts |
|---|---|---|---|---|---|
| `shibor_on`, `shibor_1w`, `shibor_2w`, `shibor_1m`, `shibor_3m`, `shibor_6m`, `shibor_9m`, `shibor_1y` | Shibor, eight tenors from overnight to 1 year | % | daily | eastmoney | 2006-10-08 |
| `cnbond_yield_10y` | China 10-year government bond yield | % | daily | eastmoney | 2002-01-04 |
| `usbond_yield_10y` | US 10-year Treasury yield (same report) | % | daily | eastmoney | — |
| `usdcnh` | USD/offshore CNY, Sina forex day-k close | CNY per USD | daily | sina | 2014-11-07 |
| `usdcny` | USD/onshore CNY spot, Sina forex day-k close: the last trade at the end of the night session (03:00 next day since 2023, 23:30 before), not the CFETS official 16:30 close | CNY per USD | daily | sina | 1994-08-30 |
| `dxy` | US dollar index, Sina day-k close | index | daily | sina | 1985-11-08 |
| `cny_central_parity_usd`, `_eur`, `_jpy`, `_hkd` | RMB central parity (published by CFETS at 9:15 each day, taken from SAFE), per one unit of foreign currency | CNY per unit | daily | safe | 1994-01-03; EUR 2002-04-02 |
| `lpr_1y`, `lpr_5y` | Loan Prime Rate; `obs_date` is the release date | % | monthly | eastmoney | 2019-08-20 |
| `cpi_yoy` | National CPI, year on year | % | monthly | eastmoney | — |
| `ppi_yoy` | PPI, year on year | % | monthly | eastmoney | — |
| `m1_yoy`, `m2_yoy` | M1 and M2, year on year | % | monthly | eastmoney | — |
| `pmi_manufacturing` | Manufacturing PMI | index | monthly | eastmoney | — |
| `social_financing` | Aggregate financing to the real economy, monthly increment | 100 million CNY | monthly | pboc | — |
| `household_deposits` | Household deposits outstanding (PBOC Sources and Uses of Credit Funds of Financial Institutions, RMB) | 100 million CNY | monthly | pboc | 2015-01 |
| `rmb_loans_new` | New RMB loans, monthly increment | 100 million CNY | monthly | eastmoney | 2008-01 |
| `fx_reserves`, `gold_reserves` | Foreign exchange reserves and gold reserves | 100 million USD | monthly | eastmoney | 2008-01; gold 2015-06 |
| `rrr_large`, `rrr_small` | Reserve requirement ratio for large and for small/medium institutions, after the change; `obs_date` is the effective date, with no rows between changes | % | event | eastmoney | 2007-01-15 |

Except for LPR, a monthly indicator's `obs_date` is the last day of its month, not the release date; add the publication lag yourself for point-in-time research.

| Column | Type | Description |
|--------|------|-------|
| indicator_id | string | See the table above |
| obs_date | date | Observation / release date |
| value | float64 |  |
| frequency | string | ``daily`` / ``monthly`` / ``event`` (a value only on the day a change takes effect) |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### market_breadth

Computed from published ``daily_bars`` relative to the previous trading day.

Moves are measured from the exchange's previous close: ``pre_close`` of the day's bar, or, where it is missing, the previous day's close scaled by that day's change in ``adj_factors``, so an ex-date is measured from the ex-rights reference price. ``limit_up_count`` and ``limit_down_count`` count stocks closing exactly at the limit price, which follows from the board, the date and the risk-warning state. A close beyond that price means the session had no limit (a new listing's first days, the first day of a delisting period) and is not counted. Stocks marked S (share reform unfinished) are measured with 10%; their limit is 5%.

| Column | Type | Description |
|--------|------|-------|
| trade_date | date |  |
| metric_id | string | ``advance_count``, ``decline_count``, ``limit_up_count``, etc. |
| value | float64 |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### share_unlock_schedule

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| unlock_date | date | Scheduled unlock date |
| unlock_shares | float64 |  |
| unlock_ratio | float64 | Share of float/total shares (depending on source) |
| unlock_type | string | e.g. IPO lock-up, private placement |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### regulatory_events

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Primary key |
| symbol | string |  |
| event_date | date | Announcement date |
| event_type | string | ``penalty``, ``investigation``, ``regulatory_letter``, etc. |
| title | string |  |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### institutional_holdings

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| holder_type | string | ``fund``, ``qfii``, ``social_security``, etc. |
| report_period | string | e.g. ``2024Q1`` |
| holding_shares | float64 | Number of shares held or number of holders (depending on source) |
| holding_ratio | float64 | Percentage of float/total shares |
| holding_mv | float64 | Market value |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### analyst_consensus

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| forecast_date | date | Publication / update date |
| forecast_year | int64 | Target fiscal year |
| eps_forecast | float64 | Consensus EPS |
| pe_forecast | float64 | Implied P/E |
| target_price | float64 | Average target price |
| rating | string | e.g. buy/overweight |
| analyst_count | int64 | Number of covering institutions |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### sentiment_scores

Two channels: ``announcement_keywords`` (announcement titles) and ``stock_news_nlp`` (EastMoney per-stock news + keywords/SnowNLP).

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| score_channel | string | Primary-key dimension; ``announcement_keywords`` / ``stock_news_nlp`` |
| sentiment_score | float64 | [-1, 1] |
| headline_count | int64 | Number of headlines counted in the score |
| source | string | Provenance |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### stock_news (on-demand cache) {#stock_news}

Cached JSON: ``meta/on_demand/stock_news/{symbol}.json``; fetched via ``cne query --dataset stock_news --symbol``.

| Field | Type | Description |
|-------|------|-------|
| symbol | string | |
| items[].news_id | string | |
| items[].title | string | |
| items[].publish_time | string | |
| items[].publish_date | string | ISO date when parseable |
| items[].sentiment_score | float64 | Per-item NLP score |
| items[].sentiment_method | string | ``keyword`` / ``snownlp`` / ``keyword+snownlp`` |
| aggregate_sentiment | float64 | Mean of item scores |
| headline_count | int64 | |
| source / data_version / fetched_at | | Provenance |

#### share_structure

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| change_date | date |  |
| total_shares | float64 |  |
| float_shares | float64 |  |
| restricted_shares | float64 |  |
| float_a_shares | float64 |  |
| free_float_shares | float64 |  |
| change_reason | string |  |
| announce_date | date |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### shareholder_counts

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| count_date | date |  |
| holder_count | float64 |  |
| holder_count_change_pct | float64 |  |
| avg_float_shares | float64 |  |
| avg_holding_value | float64 |  |
| announce_date | date |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### top_holders

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| record_date | date |  |
| holder_scope | string |  |
| holder_rank | int32 |  |
| holder_name | string |  |
| holding_shares | float64 |  |
| holding_pct | float64 |  |
| is_institution | bool |  |
| holder_type | string |  |
| announce_date | date |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### industry_index

| Column | Type | Description |
|--------|------|-------|
| trade_date | date |  |
| industry_code | string |  |
| level | string |  |
| weighting | string |  |
| ret | float64 |  |
| n_members | int64 |  |
| n_priced | int64 |  |
| n_excluded | int64 |  |
| amount | float64 |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### hot_rank

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date |  |
| rank | int64 |  |
| rank_change | int64 |  |
| hist_rank | int64 |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### sector_bars

| Column | Type | Description |
|--------|------|-------|
| sector_code | string |  |
| sector_name | string |  |
| board_type | string |  |
| trade_date | date |  |
| open | float64 |  |
| high | float64 |  |
| low | float64 |  |
| close | float64 |  |
| volume | int64 |  |
| amount | float64 |  |
| change_pct | float64 |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### sector_fund_flow

| Column | Type | Description |
|--------|------|-------|
| sector_code | string |  |
| sector_name | string |  |
| board_type | string |  |
| trade_date | date |  |
| main_net_inflow | float64 |  |
| change_pct | float64 |  |
| turnover_pct | float64 |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### sector_fund_flow_ths

THS industry and concept sector fund flow, the daily source since `sector_fund_flow` stopped its daily update; the sector classification is THS's own and does not map to EastMoney sector codes.

| Column | Type | Description |
|--------|------|-------|
| sector_code | string | THS sector code (industries 881xxx; concepts taken from the detail-page link) |
| sector_name | string |  |
| board_type | string | industry / concept |
| trade_date | date | Same as fund_flow_ths |
| sector_index | float64 | Sector index points |
| change_pct | float64 | Price change, % |
| inflow | float64 | Inflow, CNY (the page unit is 100 million, precise to 0.01) |
| outflow | float64 | Outflow, CNY |
| net_inflow | float64 | Net, CNY |
| company_count | int64 | Number of companies |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### news_headlines

| Column | Type | Description |
|--------|------|-------|
| news_id | string |  |
| publish_date | date |  |
| publish_time | string |  |
| title | string |  |
| summary | string |  |
| related_symbols | string |  |
| channel | string |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### flash_news_wire

| Column | Type | Description |
|--------|------|-------|
| wire_id | string |  |
| wire_source | string |  |
| item_hash | string |  |
| publish_date | date |  |
| publish_time | string |  |
| title | string |  |
| summary | string |  |
| related_symbols | string |  |
| importance | int8 |  |
| channel | string |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### economic_calendar

| Column | Type | Description |
|--------|------|-------|
| event_id | string |  |
| indicator_code | string |  |
| event_date | date |  |
| event_time | string |  |
| country | string |  |
| indicator | string |  |
| importance | int8 |  |
| forecast | float64 |  |
| previous | float64 |  |
| actual | float64 |  |
| unit | string |  |
| withdrawn | bool |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### delisting_events

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| first_trade_date | date |  |
| last_trade_date | date |  |
| ending_pattern | string |  |
| final_close | float64 |  |
| halt_gap_days | int64 |  |
| worst_final_return | float64 |  |
| final_window_return | float64 |  |
| bars | int64 |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### economic_events

| Column | Type | Description |
|--------|------|-------|
| event_id | string |  |
| event_date | date |  |
| event_time | string |  |
| time_status | string |  |
| country | string |  |
| importance | int8 |  |
| people | string |  |
| content | string |  |
| withdrawn | bool |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### market_holidays

| Column | Type | Description |
|--------|------|-------|
| holiday_id | string |  |
| holiday_date | date |  |
| country | string |  |
| exchange | string |  |
| name | string |  |
| note | string |  |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### broker_forecasts

Tushare `report_rc` broker forecasts; needs your own Tushare token in `[sources.tushare]`. One row per report × forecast fiscal year; `report_date` rebuilds the consensus known on any past date.

| Column | Type | Description |
|--------|------|-------|
| forecast_id | string | Primary key; hash of the whole source row (reports carry no ID) |
| symbol | string |  |
| report_date | date | Day the report was published; availability date |
| fiscal_year | int16 | Forecast fiscal year, taken from quarter |
| name | string | Stock short name |
| report_title | string | Report title |
| report_type | string | Report type |
| classify | string | Report class |
| org_name | string | Broker |
| author_name | string | Analysts |
| quarter | string | Forecast period, e.g. 2024Q4 |
| rating | string | Rating, e.g. `买入` (Buy) / `增持` (Overweight) |
| op_rt | float64 | Revenue, 10k CNY |
| op_pr | float64 | Operating profit, 10k CNY |
| tp | float64 | Total profit, 10k CNY |
| np | float64 | Net profit, 10k CNY |
| eps | float64 | EPS, CNY |
| pe | float64 | P/E |
| rd | float64 | Dividend yield, % |
| roe | float64 | ROE, % |
| ev_ebitda | float64 | EV/EBITDA |
| max_price | float64 | Target price high, CNY |
| min_price | float64 | Target price low, CNY |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### name_history

Tushare `namechange` security name history; needs your own Tushare token in `[sources.tushare]`. One row per short name. The ST label is the exchange's own name prefix, so it also covers halted sessions, and derived suspension rows take their `risk_warning` from here first.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | A security whose code changed is listed under its new code |
| name | string | Short name |
| start_date | date | First day the name was in force; availability date |
| end_date | date | Last day of the name; null while still in use |
| announce_date | date | Announcement date of the change; mostly null in early years |
| change_reason | string | The source's reason (such as `*ST`, `撤销ST`, `其他`), stored as given |
| risk_warning | bool | The name carries an ST/*ST prefix (including the S and G forms of 2005–2007); PT does not count |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### limit_prices

Limit-up and limit-down prices, one row per stock and session. The daily update computes them from the lake's bars by the exchanges' rules (`source = derived`), without a token: previous close × the board's band, with the rules for risk-warning stocks, unfinished share reforms and new listings. With a Tushare token, `cne backfill limit_prices` reads `stk_limit` from 2007-01-04; without one it computes sessions from 2020-08-24.

A session without limits is written as the exchanges write it: a very large limit-up price (99999.999 in Shanghai, 999999.999 in Shenzhen, 99999.99 in Beijing) and a limit-down price of 0.01 (null in Beijing). These are a new listing's first sessions (five in Shanghai and Shenzhen, one in Beijing) and the first day of a delisting period, which only shows in prices beyond the usual band. A stock without a reliable previous close is left out. Only stocks with a bar that day are computed.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Legacy Beijing codes are stored under the 920 code |
| trade_date | date | Session |
| up_limit | float64 | Limit-up price (yuan) |
| down_limit | float64 | Limit-down price (yuan) |
| source | string | Provenance (derived, tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### fund_flow_tushare

Tushare's own `moneyflow` measure; needs your own Tushare token in `[sources.tushare]`. Not the same measure as `fund_flow` (EastMoney's) and never mixed with it. Volumes in shares, amounts in yuan.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Legacy Beijing codes are stored under the 920 code |
| trade_date | date | Session |
| buy_small_volume | float64 | Small-order buy volume (shares) |
| buy_small_amount | float64 | Small-order buy amount (yuan) |
| sell_small_volume | float64 | Small-order sell volume (shares) |
| sell_small_amount | float64 | Small-order sell amount (yuan) |
| buy_medium_volume | float64 | Medium-order buy volume (shares) |
| buy_medium_amount | float64 | Medium-order buy amount (yuan) |
| sell_medium_volume | float64 | Medium-order sell volume (shares) |
| sell_medium_amount | float64 | Medium-order sell amount (yuan) |
| buy_large_volume | float64 | Large-order buy volume (shares) |
| buy_large_amount | float64 | Large-order buy amount (yuan) |
| sell_large_volume | float64 | Large-order sell volume (shares) |
| sell_large_amount | float64 | Large-order sell amount (yuan) |
| buy_xlarge_volume | float64 | Extra-large-order buy volume (shares) |
| buy_xlarge_amount | float64 | Extra-large-order buy amount (yuan) |
| sell_xlarge_volume | float64 | Extra-large-order sell volume (shares) |
| sell_xlarge_amount | float64 | Extra-large-order sell amount (yuan) |
| net_volume | float64 | Net inflow volume (shares) |
| net_amount | float64 | Net inflow amount (yuan) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### convertible_bonds

Convertible bond terms, one row per bond, from EastMoney without a token. For a bond already in the lake only the listing date, delisting date, current coupon and conversion price are updated, and other fields are filled where empty; a new bond is written whole. EastMoney has no remaining size, full name, conversion suspension date, offering announcement date or offering method, and no exchangeable or privately placed bonds. With a Tushare token, `cne backfill convertible_bonds` reads `cb_basic` + `cb_issue` for those. Privately placed bonds have no public offering and no listing date.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Bond code, such as `113001.SH` |
| name | string | Short name |
| full_name | string | Full name |
| bond_type | string | `convertible` or `exchangeable` |
| stock_symbol | string | Underlying stock |
| exchange | string | `SH` / `SZ` |
| par_value | float64 | Par value (yuan) |
| issue_price | float64 | Issue price (yuan) |
| issue_size | float64 | Issue size (yuan) |
| remaining_size | float64 | Remaining size (yuan); updated only by a Tushare backfill |
| term_years | float64 | Term (years) |
| coupon_rate | float64 | Current coupon rate (%) |
| coupon_schedule | string | Coupon schedule by year, as given |
| value_date | date | Value date |
| maturity_date | date | Maturity date |
| list_date | date | Listing date |
| delist_date | date | Delisting date |
| conversion_start_date | date | First conversion day |
| conversion_end_date | date | Last conversion day |
| conversion_stop_date | date | Conversion suspended from |
| first_conversion_price | float64 | Conversion price at issue (yuan/share) |
| conversion_price | float64 | Conversion price when read (yuan/share); not a history |
| issue_announce_date | date | Offering announcement date |
| issue_method | string | Offering method, as given |
| subscription_date | date | Online subscription date |
| holder_allotment_record_date | date | Record date for the shareholder allotment |
| source | string | Provenance (eastmoney, tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### convertible_bond_bars

Tushare `cb_daily` convertible bond bars, from 2004-01-02. Needs your own Tushare token in `[sources.tushare]`. A session without a trade (`volume` 0) keeps its row with `open`, `high`, `low` and `close` null; Tushare sends 0 where there is no price, and those zeros are stored as nulls, never as prices.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Bond code |
| trade_date | date | Session |
| open | float64 | Open (yuan per 100 face) |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| pre_close | float64 | Previous close |
| volume | int64 | Volume (bonds) |
| amount | float64 | Amount (yuan) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### holder_trades

Tushare `stk_holdertrade` announced trades by major holders and executives, from 2006. Needs your own Tushare token in `[sources.tushare]`. Rows repeated verbatim are kept once.

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Hash of every field |
| symbol | string | Legacy Beijing codes are stored under the 920 code |
| ann_date | date | Announcement date; availability date |
| holder_name | string | Holder |
| holder_type | string | `company`, `individual` or `executive` |
| direction | string | `increase` / `decrease` |
| change_shares | float64 | Shares traded |
| change_ratio | float64 | Shares traded as % of total shares |
| after_shares | float64 | Shares held afterwards |
| after_ratio | float64 | Holding afterwards (%) |
| avg_price | float64 | Average price (yuan/share) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### share_repurchases

Buyback proposals and progress announcements. The daily update reads EastMoney, without a token. EastMoney keeps only the latest state of each plan, so a plan gives at most three rows: the proposal, the shareholder approval and the latest notice. A notice replaced between two updates is not available. With a Tushare token, `cne backfill share_repurchases` reads `repurchase`, which has every announcement from 2005; EastMoney rows are not written inside the dates Tushare already covers.

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Event identifier: a hash of every field for Tushare rows, of the plan, stage and announcement date for EastMoney rows |
| symbol | string | Legacy Beijing codes are stored under the 920 code |
| ann_date | date | Announcement date; availability date |
| progress_date | date | Progress as of; empty in EastMoney rows |
| stage | string | `plan`, `approved`, `in_progress`, `completed` or `stopped` |
| expiry_date | date | Buyback deadline; empty in EastMoney rows |
| shares | float64 | Shares bought back (or planned); empty in EastMoney `plan` and `approved` rows |
| amount | float64 | Amount bought back (or the planned maximum, yuan); empty in EastMoney `approved` rows |
| price_high | float64 | Price cap; the highest price paid in progress and completion notices (yuan/share) |
| price_low | float64 | Price floor; the lowest price paid in progress and completion notices (yuan/share) |
| source | string | Provenance (eastmoney, tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### pledge_stats

ChinaClear weekly share-pledge totals, from 2014-03-07, read from EastMoney without a token. With a Tushare token, a backfill reads `pledge_stat`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Legacy Beijing codes are stored under the 920 code |
| end_date | date | Last trading session of the week |
| pledge_count | int64 | Number of pledges |
| unrestricted_pledged_shares | float64 | Pledged unrestricted shares |
| restricted_pledged_shares | float64 | Pledged restricted shares |
| total_shares | float64 | Total shares; empty in EastMoney rows |
| pledge_ratio | float64 | Pledge ratio (%) |
| source | string | Provenance (eastmoney, tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### chip_distribution

Tushare `cyq_perf` holding-cost distribution estimate, from 2018-01-02. Needs your own Tushare token in `[sources.tushare]`. A Tushare model output, not exchange data.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Legacy Beijing codes are stored under the 920 code |
| trade_date | date | Session |
| history_low | float64 | All-time low (yuan) |
| history_high | float64 | All-time high (yuan) |
| cost_5pct | float64 | 5th percentile cost (yuan) |
| cost_15pct | float64 | 15th percentile cost (yuan) |
| cost_50pct | float64 | Median cost (yuan) |
| cost_85pct | float64 | 85th percentile cost (yuan) |
| cost_95pct | float64 | 95th percentile cost (yuan) |
| cost_mean | float64 | Weighted mean cost (yuan) |
| winner_rate | float64 | Winner rate: share of holdings with cost below the close (%) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### northbound_top10

Tushare `hsgt_top10` ten most traded Connect stocks per session, from 2014-11-17. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Session |
| channel | string | `sh_connect` / `sz_connect` |
| symbol | string | Stock code |
| rank | int64 | Rank |
| close | float64 | Close (yuan) |
| change | float64 | Change (%) |
| amount | float64 | Turnover (yuan) |
| net_amount | float64 | Net buy (yuan); null after 2024-08-16 |
| buy_amount | float64 | Buy amount (yuan); null after 2024-08-16 |
| sell_amount | float64 | Sell amount (yuan); null after 2024-08-16 |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### limit_events

Tushare `limit_list_d` limit-up, limit-down and broken limit-up stocks, from 2020-01-02. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Beijing legacy codes stored under the 920 code |
| trade_date | date | Session |
| limit_type | string | `up` / `down` / `up_broken` (touched the up limit, then opened) |
| close | float64 | Close (yuan) |
| pct_change | float64 | Change (%) |
| amount | float64 | Turnover (yuan) |
| amount_at_limit | float64 | Turnover at the limit price (yuan) |
| seal_amount | float64 | Seal order amount (yuan) |
| float_market_cap | float64 | Float market cap (yuan) |
| total_market_cap | float64 | Total market cap (yuan) |
| turnover_rate | float64 | Turnover rate (%) |
| first_limit_time | string | First seal time `HH:MM:SS` |
| last_limit_time | string | Last seal time `HH:MM:SS` |
| open_count | int64 | Times the limit opened |
| consecutive_limits | int64 | Consecutive limit-ups |
| recent_limit_ups | int64 | Recent limit-ups (N of the source's `up_stat`) |
| recent_window_days | int64 | Days counted (T of the source's `up_stat`) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### futures_member_positions

Tushare `fut_holding` futures member volume and long/short open-interest rankings, from 2010-01-04. Needs your own Tushare token in `[sources.tushare]`. A member missing from one list has nulls in that list's columns.

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Session |
| exchange | string | SHF / INE / DCE / CZC / CFE / GFE |
| product | string | Product code |
| symbol | string | Contract (`AG2606.SHF`) or product (`AG.SHF`) |
| level | string | `contract` / `product` |
| member | string | Member name; full-width brackets made half-width |
| volume | int64 | Volume (contracts) |
| volume_change | int64 | Volume change (contracts) |
| long_open_interest | int64 | Long open interest (contracts) |
| long_change | int64 | Long change (contracts) |
| short_open_interest | int64 | Short open interest (contracts) |
| short_change | int64 | Short change (contracts) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### earnings_forecasts

Company forecasts of net profit attributable to the parent (业绩预告), read from EastMoney without a token. With a Tushare token, a backfill reads `forecast`, from 2004.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Beijing legacy codes stored under the 920 code |
| ann_date | date | Announcement date |
| period_end | date | Report period end |
| forecast_type | string | `increase` / `slight_increase` / `continued_profit` / `turnaround` / `decrease` / `slight_decrease` / `first_loss` / `continued_loss` / `loss_narrowed` / `loss_widened` / `uncertain` / `other` |
| change_min_pct | float64 | Lower bound of the profit change (%); two decimals from EastMoney |
| change_max_pct | float64 | Upper bound of the profit change (%); two decimals from EastMoney |
| net_profit_min | float64 | Forecast net profit, lower bound (yuan) |
| net_profit_max | float64 | Forecast net profit, upper bound (yuan) |
| prior_net_profit | float64 | Prior-year net profit attributable to the parent (yuan) |
| first_ann_date | date | First announcement date; empty in EastMoney rows |
| summary | string | Forecast summary |
| change_reason | string | Reason for the change |
| source | string | Provenance (eastmoney, tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### business_segments

Tushare `fina_mainbz_vip` revenue breakdown, from 2004. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Beijing legacy codes stored under the 920 code |
| period_end | date | Report period end |
| segment_type | string | `product` / `region` / `industry` |
| segment | string | Segment name |
| revenue | float64 | Revenue (in `currency` units) |
| cost | float64 | Cost |
| gross_profit | float64 | Gross profit (revenue minus cost) |
| currency | string | Currency, almost all CNY |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### investor_visits

Tushare `stk_surv` institutional investor visits, from 2021-08. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Hash of every field |
| symbol | string | Stock code |
| visit_date | date | Visit date |
| visitor_org | string | Visiting organisation |
| org_type | string | Organisation type (source text) |
| visitors | string | Visitors |
| place | string | Place |
| method | string | Method |
| company_hosts | string | Company hosts |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### hot_money_traders

Tushare `hm_list` hot-money roster. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| trader | string | Trader name |
| description | string | Description |
| seats | string | Broker branches (source text) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### hot_money_trades

Tushare `hm_detail` hot-money daily trades, from 2022-08. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Session |
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| trader | string | Trader name |
| seats | string | Broker branches (source text) |
| buy_amount | float64 | Buy amount (yuan) |
| sell_amount | float64 | Sell amount (yuan) |
| net_amount | float64 | Net amount (yuan) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### convertible_bond_calls

Tushare `cb_call` convertible bond redemption announcements. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| ann_date | date | Announcement date |
| call_type | string | `forced` / `maturity` |
| stage | string | `condition_met` / `reminder` / `not_calling` / `calling` / `maturity_redemption` |
| call_date | date | Redemption date |
| call_price | float64 | Call price incl. interest (yuan per 100 face) |
| call_price_after_tax | float64 | Call price after tax |
| call_volume | float64 | Bonds redeemed |
| call_amount | float64 | Amount redeemed (yuan) |
| record_date | date | Record date |
| payment_date | date | Payment date |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### convertible_bond_conversions

Tushare `cb_share` convertible bond conversion reports. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| end_date | date | End date |
| publish_date | date | Publication date |
| issue_size | float64 | Issue size (yuan) |
| first_conversion_price | float64 | Initial conversion price (yuan) |
| conversion_price | float64 | Conversion price (yuan) |
| converted_amount | float64 | Amount converted in the period (yuan) |
| converted_shares | float64 | Shares from conversion in the period |
| converted_pct | float64 | Converted in the period (% of issue) |
| total_converted_amount | float64 | Total amount converted (yuan) |
| total_converted_shares | float64 | Total shares from conversion |
| total_converted_pct | float64 | Total converted (% of issue) |
| remaining_size | float64 | Remaining size (yuan) |
| total_shares | float64 | Total shares |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### convertible_bond_coupons

Tushare `cb_rate` convertible bond coupon rates. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| start_date | date | Start date |
| end_date | date | End date |
| coupon_rate | float64 | Coupon rate (%) |
| payments_per_year | int64 | Payments per year |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### popularity_ranks

Tushare `ths_hot` / `dc_hot` popularity lists, from 2023-11. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Session |
| provider | string | `ths` / `eastmoney` |
| list | string | List; see the catalog |
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| name | string | Name |
| rank | int64 | Rank |
| pct_change | float64 | Change (%) |
| price | float64 | Price (local currency) |
| heat | float64 | Heat (source measure) |
| concepts | string | Concepts |
| reason | string | Reason |
| rank_time | string | Snapshot time |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### limit_ladder

Tushare `limit_step` limit-up ladder, from 2023-11. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| trade_date | date | Session |
| consecutive_limits | int64 | Consecutive limit-ups |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### strongest_sectors

Tushare `limit_cpt_list` strongest boards, from 2023-11. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Session |
| sector_code | string | THS board code |
| sector_name | string | Board name |
| rank | int64 | Rank |
| days_listed | int64 | Days on the list |
| limit_stat | string | Limit-up summary (source text, e.g. `7天4板` for 4 limit-ups in 7 sessions) |
| consecutive_limit_stocks | int64 | Stocks on a streak |
| limit_up_stocks | int64 | Limit-up stocks |
| pct_change | float64 | Change (%) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### kpl_limit_ups

Tushare `kpl_list` Kaipanla (`开盘啦`) limit-up list, from 2018-01. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| trade_date | date | Session |
| status | string | Streak status (source text) |
| first_limit_time | string | First seal time |
| last_limit_time | string | Last seal time |
| reason | string | Reason |
| theme | string | Theme |
| amount | float64 | Turnover (yuan) |
| turnover_rate | float64 | Turnover rate (%) |
| free_float_cap | float64 | Free-float market cap (yuan) |
| main_net_amount | float64 | Main-force net flow (yuan) |
| limit_order_amount | float64 | Seal order amount (yuan) |
| max_limit_order_amount | float64 | Largest seal order (yuan) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### fund_flow_ths_tushare

Tushare `moneyflow_ths` THS stock money flow, from 2024-12. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| trade_date | date | Session |
| close | float64 | Close (yuan) |
| change_pct | float64 | Change (%) |
| net_amount | float64 | Net amount (yuan) |
| net_amount_5d | float64 | 5-day net amount (yuan) |
| large_net_amount | float64 | Large-order net (yuan) |
| large_net_rate | float64 | Large-order net rate (%) |
| medium_net_amount | float64 | Medium-order net (yuan) |
| medium_net_rate | float64 | Medium-order net rate (%) |
| small_net_amount | float64 | Small-order net (yuan) |
| small_net_rate | float64 | Small-order net rate (%) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### investor_qa

Tushare `irm_qa_sh` / `irm_qa_sz` investor Q&A. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| qa_id | string | Hash of stock, time, question and answer |
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| exchange | string | `SH` / `SZ` |
| trade_date | date | Session |
| published_at | string | Publication time |
| question | string | Question |
| answer | string | Answer |
| industry | string | Industry (SZSE only) |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### executives

Tushare `stk_managers` directors, supervisors and executives. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| record_id | string | Hash of the identifying fields |
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| ann_date | date | Announcement date |
| name | string | Name |
| gender | string | Gender M/F |
| role_group | string | Group (source text) |
| title | string | Title |
| education | string | Education |
| nationality | string | Nationality |
| birth_year | string | Birth year |
| start_date | date | Start date |
| end_date | date | End date |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### executive_compensation

Tushare `stk_rewards` executive pay and holdings. Needs your own Tushare token in `[sources.tushare]`.

| Column | Type | Description |
|--------|------|-------|
| record_id | string | Hash of the identifying fields |
| symbol | string | Code; Beijing legacy codes stored under the 920 code |
| period_end | date | Report period end |
| name | string | Name |
| title | string | Title |
| ann_date | date | Announcement date |
| pay | float64 | Pay (yuan) |
| shares_held | float64 | Shares held |
| source | string | Provenance (tushare) |
| data_version | string | Provenance |
| fetched_at | timestamp | Provenance |

#### delisting_evidence

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| status | string | `sina` rows: `delisted` or `never_issued` (the code was never issued); always `delisted` on `baostock` rows |
| last_traded_date | date | `sina` rows: the last session with a trade |
| list_date | date | `baostock` rows: listing date |
| delist_date | date | `baostock` rows: formal delisting date |
| source | string | `sina` (delisting catalogue probe) or `baostock` (security master) |
| data_version | string |  |
| fetched_at | timestamp |  |

#### cell_decisions

The log of corrections made by rule to daily bars and trading statuses, and of missing bars added with their adjustment factor: what each source said, what the rule concluded, and the row before and after. It is published in the same commit as the rows it explains, so every correction can be traced to its evidence and a batch can be undone. A session no rule looked at has no entry. A session may have several; the latest `decided_at` counts, and a `disputed` entry leaves the earlier conclusion standing.

`cne run maintain` judges, once a day, the sessions that have no bar but that a cached source answer speaks about. A row that was corrected or confirmed is not replaced by what a single source returns later, until its decision is undone.

`verdict` is `settled` (the evidence agrees and the row was changed), `agrees` (the evidence supports the row as stored), `disputed` (no answer explains the evidence, nothing was changed, see `reason`) or `reverted` (an earlier correction was undone; the same rule version will not make it again).

| Column | Type | Description |
|--------|------|-------|
| dataset | string | Whose row this is about: `daily_bars`, `adj_factors` or `trading_status` |
| symbol | string |  |
| trade_date | date |  |
| decided_at | timestamp | When it was decided |
| verdict | string | `settled`, `agrees`, `disputed` or `reverted` |
| state | string | The session: `traded`, `no_print` (open without a trade, so no bar is owed) or `halted`; null when undecided |
| reason | string | Why nothing was decided; also set on a changed row whose stated previous close could not be confirmed |
| rule | string | `print` (prices, volume, turnover, previous close), `missing_print` (a missing bar added with its factor) or `session` (the state of the day) |
| rule_version | int64 | Version of the rule; an undo names a rule and a version |
| before | string | The whole row before, as JSON; null when there was none |
| after | string | The whole row after, as JSON |
| evidence | string | Every reading the rule was given, as JSON |
| source | string |  |
| data_version | string |  |
| fetched_at | timestamp |  |

#### quote_snapshots

Intraday quote snapshots. **Optional**, off by default (`[quote_snapshots].enabled = false`). During the session, `cne realtime record` polls the configured scope (a watchlist or every A-share) every interval and keeps only rows that changed since the previous poll, spooling them under the data root. The next daily update's `quote_snapshots` step (group `realtime`) publishes each finished session. `cne schedule` starts the recorder on trading days.

**Missed stretches cannot be recovered**: no vendor replays its quote page. Only the latest session is owed; a session with nothing recorded, and the stretches a recorded one is missing, are answered `lost` with the reason and times, which `cne check` lists but does not report as owed and `cne sync` does not chase. These are the vendors' Level-1 snapshots (the exchange publishes one about every 3 seconds), not individual trades.

| Column | Type | Description |
|--------|------|-------|
| symbol | string |  |
| trade_date | date | Partition column; the quote's session |
| quote_time | timestamp (naive) | The vendor's quote time (Beijing time, to the second); the poll's time when the vendor gives none. Part of the key: one row per time |
| last | float64 | Latest price, **unadjusted** |
| prev_close | float64 | The exchange's previous close |
| open | float64 |  |
| high | float64 |  |
| low | float64 |  |
| volume | int64 | Session volume so far, **shares** |
| amount | float64 | Session turnover so far, yuan |
| bid1 | float64 | Bid price 1 |
| bid2 | float64 | Bid price 2 |
| bid3 | float64 | Bid price 3 |
| bid4 | float64 | Bid price 4 |
| bid5 | float64 | Bid price 5 |
| bid_vol1 | int64 | Bid size 1, shares |
| bid_vol2 | int64 | Bid size 2, shares |
| bid_vol3 | int64 | Bid size 3, shares |
| bid_vol4 | int64 | Bid size 4, shares |
| bid_vol5 | int64 | Bid size 5, shares |
| ask1 | float64 | Ask price 1 |
| ask2 | float64 | Ask price 2 |
| ask3 | float64 | Ask price 3 |
| ask4 | float64 | Ask price 4 |
| ask5 | float64 | Ask price 5 |
| ask_vol1 | int64 | Ask size 1, shares |
| ask_vol2 | int64 | Ask size 2, shares |
| ask_vol3 | int64 | Ask size 3, shares |
| ask_vol4 | int64 | Ask size 4, shares |
| ask_vol5 | int64 | Ask size 5, shares |
| status | string | `trading`, `suspended` and so on; null when unknown |
| source | string | Provenance (Tencent, Sina or TDX) |
| data_version | string |  |
| fetched_at | timestamp |  |

#### ts_fund_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Fund code with exchange suffix |
| trade_date | date | Trading session |
| open | float64 | Open (CNY) |
| high | float64 | High (CNY) |
| low | float64 | Low (CNY) |
| close | float64 | Close (CNY) |
| pre_close | float64 | Previous close (CNY) |
| change | float64 | Price change (CNY) |
| pct_chg | float64 | Price change (%) |
| vol | float64 | Volume in lots, including fractions |
| amount | float64 | Turnover in thousands of yuan |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Retrieval time in UTC |

#### ts_etf_sh_cons

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading session |
| ts_code | string | Fund code with exchange suffix |
| con_code | string | Basket component code with exchange suffix |
| con_name | string | Component name |
| qty | int64 | Component quantity in shares, including zero |
| sub_flag | string | Cash substitution flag |
| cpr | float64 | Creation cash substitution premium (%) |
| rdr | float64 | Redemption cash substitution discount (%) |
| sca | float64 | Cash substitution amount (CNY) |
| exchange | string | Component market code |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Retrieval time in UTC |

#### ts_etf_sz_cons

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading session |
| ts_code | string | Fund code with exchange suffix |
| con_code | string | Basket component code with exchange suffix |
| con_name | string | Component name |
| qty | int64 | Component quantity in shares, including zero |
| sub_flag | string | Cash substitution flag |
| cpr | float64 | Creation cash substitution margin rate (%) |
| rdr | float64 | Redemption cash substitution margin rate (%) |
| sub_cc | float64 | Creation cash substitution amount (CNY) |
| red_cc | float64 | Redemption cash substitution amount (CNY) |
| exchange | string | Component market code |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Retrieval time in UTC |

#### ts_news

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Identifier derived from the publisher, publication time, headline and body |
| event_date | date | Publication date on the Beijing calendar |
| published_at | timestamp | Reported publication time in UTC, required on ingestion. It does not establish when the item first became visible |
| src | string | Publisher code. Only publishers listed in `sources.tushare.news_sources` are collected |
| title | string | Headline, if supplied |
| content | string | Flash news text |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_anns_d

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Identifier derived from announcement date, security code and URL. One document may cover several securities |
| event_date | date | Announcement date on the Beijing calendar, which may differ from the local publication date |
| published_at | timestamp | Reported publication time in UTC. Missing times and midnight placeholders are null. This does not establish first visibility |
| ts_code | string | Security code including the market suffix. Funds and bonds are retained |
| name | string | Security name, if supplied |
| title | string | Announcement title |
| url | string | Announcement page or attachment URL |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_idx_anns

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Identifier derived from announcement date, publisher, category, title and URL |
| event_date | date | Index announcement date on the Beijing calendar. Verify the effective date separately |
| published_at | timestamp | Publication time in UTC. This field is null because the feed supplies a date only. First visibility is unknown |
| publisher | string | Index publisher from the feed’s `source` field |
| type | string | Announcement category |
| title | string | Announcement title |
| url | string | Announcement URL, if supplied |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_npr

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Identifier based on publication date and time, title, document number and issuer. Adding the text preserves it |
| event_date | date | Policy publication date on the Beijing calendar |
| published_at | timestamp | Reported publication time in UTC, null for date-only records. It does not establish first visibility |
| title | string | Policy title |
| pcode | string | Document number, if supplied |
| puborg | string | Issuing authority |
| ptype | string | Policy category |
| url | string | Document URL, if supplied |
| content_html | string | Original policy HTML, nullable. Index records are retained when text is unavailable |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_adj

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| adj_factor | float64 | Fund adjustment factor |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_adj_factor

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| adj_factor | float64 | Adjustment factor |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_share_size

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| total_share | float64 | Fund shares outstanding (provider units) |
| total_size | float64 | Fund assets (provider units) |
| nav | float64 | Net asset value per unit (CNY) |
| close | float64 | Close (CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_limit

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| up_limit | float64 | Upper price limit (CNY) |
| down_limit | float64 | Lower price limit (CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_daily

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open (CNY) |
| high | float64 | High (CNY) |
| low | float64 | Low (CNY) |
| close | float64 | Close (CNY) |
| pre_close | float64 | Previous close (CNY) |
| change | float64 | Change (CNY) |
| pct_chg | float64 | Percentage change (%) |
| vol | float64 | Trading volume (lots) |
| amount | float64 | Turnover (thousand CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_daily_basic

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| turnover_rate | float64 | Turnover rate (%) |
| turnover_rate_f | float64 | Free-float turnover rate (%) |
| dv_ratio | float64 | Dividend yield (%) |
| dv_ttm | float64 | Trailing twelve-month dividend yield (%) |
| volume_ratio | float64 | Volume ratio |
| pe | float64 | Price to earnings |
| pe_ttm | float64 | Trailing price to earnings |
| pb | float64 | Price to book |
| ps | float64 | Price to sales |
| ps_ttm | float64 | Trailing price to sales |
| total_share | float64 | Total shares (ten thousand shares) |
| float_share | float64 | Tradable shares (ten thousand shares) |
| free_share | float64 | Free float (ten thousand shares) |
| total_mv | float64 | Market capitalization (ten thousand CNY) |
| circ_mv | float64 | Tradable market capitalization (ten thousand CNY) |
| close | float64 | Close (CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_suspend_d

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| suspend_timing | string | Suspension interval |
| suspend_type | string | Suspension or resumption type |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stock_hsgt

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| type | string | Stock Connect category |
| name | string | Name |
| type_name | string | Type name |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_daily_info

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| ts_name | string | Market segment name |
| exchange | string | Exchange |
| com_count | int64 | Listed companies |
| total_share | float64 | Total shares (provider units) |
| float_share | float64 | Tradable shares (provider units) |
| total_mv | float64 | Market capitalization (provider units) |
| float_mv | float64 | Tradable market capitalization (provider units) |
| amount | float64 | Turnover (provider units) |
| vol | float64 | Trading volume (provider units) |
| trans_count | float64 | Number of transactions (provider units) |
| pe | float64 | Price to earnings |
| tr | float64 | Turnover rate (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_dailybasic

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| turnover_rate | float64 | Turnover rate (%) |
| pe_ttm | float64 | Trailing price to earnings |
| pb | float64 | Price to book |
| total_mv | float64 | Market capitalization (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_sw_daily

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| open | float64 | Open (index points) |
| high | float64 | High (index points) |
| low | float64 | Low (index points) |
| close | float64 | Close (index points) |
| change | float64 | Change (index points) |
| pct_change | float64 | Percentage change (%) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| pe | float64 | Price to earnings |
| pb | float64 | Price to book |
| float_mv | float64 | Tradable market capitalization (provider units) |
| total_mv | float64 | Market capitalization (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_ci_daily

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open (index points) |
| high | float64 | High (index points) |
| low | float64 | Low (index points) |
| close | float64 | Close (index points) |
| change | float64 | Change (index points) |
| pct_change | float64 | Percentage change (%) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| pre_close | float64 | Previous close (index points) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_ci_index_weight_d

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| con_code | string | Constituent code |
| index_type | string | Index type |
| weight | float64 | Constituent weight (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_dc_index

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| up_num | int64 | Advancing securities |
| down_num | int64 | Declining securities |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_dc_member

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| con_code | string | Constituent code |
| name | string | Provider-supplied name |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_dc_daily

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| close | float64 | Close (index points) |
| pct_change | float64 | Percentage change (%) |
| amount | float64 | Turnover (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_ths_daily

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| close | float64 | Close (index points) |
| pct_change | float64 | Percentage change (%) |
| vol | float64 | Trading volume (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_tdx_index

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| idx_type | string | Sector type |
| idx_count | int64 | Constituent count |
| total_share | float64 | Total shares (provider units) |
| float_share | float64 | Tradable shares (provider units) |
| total_mv | float64 | Market capitalization (provider units) |
| float_mv | float64 | Tradable market capitalization (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_tdx_member

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| con_code | string | Constituent code |
| con_name | string | Constituent name |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_tdx_daily

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| up_num | int64 | Advancing securities |
| down_num | int64 | Declining securities |
| limit_up_num | int64 | Securities at the upper limit |
| limit_down_num | int64 | Securities at the lower limit |
| open | float64 | Open (index points) |
| high | float64 | High (index points) |
| low | float64 | Low (index points) |
| close | float64 | Close (index points) |
| change | float64 | Change (index points) |
| pct_change | float64 | Percentage change (%) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| pre_close | float64 | Previous close (index points) |
| vol_ratio | float64 | Volume ratio |
| pe | float64 | Price to earnings |
| pb | float64 | Price to book |
| turnover_rate | float64 | Turnover rate (%) |
| swing | float64 | Trading range (%) |
| float_mv | float64 | Tradable market capitalization (provider units) |
| ab_total_mv | float64 | A- and B-share market capitalization (provider units) |
| float_share | float64 | Tradable shares (provider units) |
| total_share | float64 | Total shares (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_kpl_concept_cons

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| con_name | string | Constituent name |
| con_code | string | Constituent code |
| desc | string | Constituent description |
| hot_num | int64 | Popularity score |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_margin

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| exchange_id | string | Exchange code |
| rzye | float64 | Outstanding margin loans (CNY) |
| rzmre | float64 | Margin purchases (CNY) |
| rzche | float64 | Margin repayments (CNY) |
| rqye | float64 | Outstanding short-sale value (CNY) |
| rzrqye | float64 | Combined margin and short-sale balance (CNY) |
| rqyl | float64 | Outstanding borrowed securities (shares) |
| rqmcl | float64 | Short-sale volume (shares) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_margin_detail

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| rzye | float64 | Outstanding margin loans (CNY) |
| rzmre | float64 | Margin purchases (CNY) |
| rzche | float64 | Margin repayments (CNY) |
| rqye | float64 | Outstanding short-sale value (CNY) |
| rzrqye | float64 | Combined margin and short-sale balance (CNY) |
| rqyl | float64 | Outstanding borrowed securities (shares) |
| rqmcl | float64 | Short-sale volume (shares) |
| rqchl | float64 | Returned securities (shares) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_margin_secs

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| exchange | string | Exchange |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_top_list

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| reason | string | Listing reason |
| close | float64 | Close (CNY) |
| amount | float64 | Turnover (CNY) |
| l_sell | float64 | Ranked sales (CNY) |
| l_buy | float64 | Ranked purchases (CNY) |
| l_amount | float64 | Ranked turnover (CNY) |
| net_amount | float64 | Net ranked purchases (CNY) |
| float_values | float64 | Tradable market capitalization (CNY) |
| pct_change | float64 | Percentage change (%) |
| turnover_rate | float64 | Turnover rate (%) |
| net_rate | float64 | Net amount share (%) |
| amount_rate | float64 | Turnover share (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_moneyflow_hsgt

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ggt_ss | float64 | Southbound via Shanghai (million CNY) |
| ggt_sz | float64 | Southbound via Shenzhen (million CNY) |
| hgt | float64 | Northbound via Shanghai (million CNY) |
| sgt | float64 | Northbound via Shenzhen (million CNY) |
| north_money | float64 | Northbound flows (million CNY) |
| south_money | float64 | Southbound flows (million CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_moneyflow_ind_ths

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ts_code | string | Provider code with its original suffix |
| industry | string | Industry |
| lead_stock | string | Leading security |
| company_num | int64 | Company count |
| close | float64 | Close (index points) |
| close_price | float64 | Leading stock close (CNY) |
| pct_change | float64 | Percentage change (%) |
| pct_change_stock | float64 | Stock percentage change (%) |
| net_buy_amount | float64 | Net purchases (hundred million CNY) |
| net_sell_amount | float64 | Net sales (hundred million CNY) |
| net_amount | float64 | Net amount (hundred million CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_moneyflow_mkt_dc

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| close_sh | float64 | Shanghai index close (index points) |
| close_sz | float64 | Shenzhen index close (index points) |
| pct_change_sh | float64 | Shanghai index percentage change (%) |
| pct_change_sz | float64 | Shenzhen index percentage change (%) |
| net_amount | float64 | Net amount (provider units) |
| buy_elg_amount | float64 | Extra-large orders net inflow (provider units) |
| buy_lg_amount | float64 | Large orders net inflow (provider units) |
| buy_md_amount | float64 | Medium orders net inflow (provider units) |
| buy_sm_amount | float64 | Small orders net inflow (provider units) |
| net_amount_rate | float64 | Net amount share (%) |
| buy_elg_amount_rate | float64 | Extra-large orders net inflow share (%) |
| buy_lg_amount_rate | float64 | Large orders net inflow share (%) |
| buy_md_amount_rate | float64 | Medium orders net inflow share (%) |
| buy_sm_amount_rate | float64 | Small orders net inflow share (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| extname | string | Extended fund abbreviation |
| index_code | string | Index code |
| index_name | string | Index name |
| list_status | string | Listing status |
| exchange | string | Exchange |
| etf_type | string | ETF type |
| list_date | date | Listing date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_index

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| indx_name | string | Tracked index name |
| pub_date | date | Publication date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| publisher | string | Publisher |
| category | string | Category |
| market | string | Market |
| list_date | date | Index launch date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stock_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| market | string | Market |
| exchange | string | Exchange |
| list_status | string | Listing status |
| list_date | date | Listing date |
| delist_date | date | Delisting date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bse_mapping

| Column | Type | Description |
|--------|------|-------|
| o_code | string | Former security code |
| n_code | string | New security code |
| name | string | Name |
| list_date | date | Listing date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stock_company

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| com_name | string | Company name |
| com_id | string | Company identifier |
| province | string | Province |
| city | string | City |
| website | string | Company website |
| main_business | string | Principal business |
| exchange | string | Exchange |
| setup_date | date | Incorporation date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_classify

| Column | Type | Description |
|--------|------|-------|
| index_code | string | Index code |
| industry_name | string | Industry name |
| level | string | Industry level |
| industry_code | string | Industry code |
| is_pub | string | Whether the index is published |
| parent_code | string | Parent code |
| src | string | Classification version |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_ths_index

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| type | string | Type code |
| list_date | date | Sector launch date |
| count | int64 | Number of constituents |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_member_all

| Column | Type | Description |
|--------|------|-------|
| l1_code | string | Level 1 industry code |
| l1_name | string | Level 1 industry name |
| l2_code | string | Level 2 industry code |
| l2_name | string | Level 2 industry name |
| l3_code | string | Level 3 industry code |
| l3_name | string | Level 3 industry name |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| is_new | string | Provider’s current membership flag |
| in_date | date | Inclusion date |
| out_date | date | Removal date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_ci_index_member

| Column | Type | Description |
|--------|------|-------|
| l1_code | string | Level 1 industry code |
| l1_name | string | Level 1 industry name |
| l2_code | string | Level 2 industry code |
| l2_name | string | Level 2 industry name |
| l3_code | string | Level 3 industry code |
| l3_name | string | Level 3 industry name |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| is_new | string | Provider’s current membership flag |
| in_date | date | Inclusion date |
| out_date | date | Removal date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_nav

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| nav_date | date | Net asset value date |
| ann_date | date | Disclosure date, distinct from the valuation date |
| unit_nav | float64 | Net asset value per fund unit (CNY) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| open | float64 | Open (index points) |
| high | float64 | High (index points) |
| low | float64 | Low (index points) |
| close | float64 | Close (index points) |
| pre_close | float64 | Previous close (index points) |
| change | float64 | Change (index points) |
| pct_chg | float64 | Percentage change (%) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_weight

| Column | Type | Description |
|--------|------|-------|
| index_code | string | Index code |
| con_code | string | Constituent code |
| trade_date | date | Trading date |
| weight | float64 | Constituent weight (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_trade_cal

| Column | Type | Description |
|--------|------|-------|
| exchange | string | Exchange |
| cal_date | date | Calendar date |
| pretrade_date | date | Previous trading date |
| is_open | int64 | Whether the exchange is open |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_st

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| st_type | string | Risk warning type |
| st_reason | string | Risk warning reason |
| st_explain | string | Risk warning details |
| imp_date | date | Implementation date |
| pub_date | date | Publication date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_new_share

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| sub_code | string | Subscription code |
| name | string | Name |
| ipo_date | date | Subscription date |
| issue_date | date | Issue date |
| price | float64 | Issue price (CNY) |
| pe | float64 | Price to earnings |
| amount | float64 | Total shares offered (provider units) |
| market_amount | float64 | Shares offered online (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_dividend

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| div_proc | string | Distribution status |
| ann_date | date | Announcement date |
| end_date | date | Reporting period end |
| record_date | date | Record date |
| ex_date | date | Ex-dividend date |
| pay_date | date | Payment date |
| div_listdate | date | Bonus share listing date |
| imp_ann_date | date | Implementation announcement date |
| stk_div | float64 | Stock distribution per share |
| stk_bo_rate | float64 | Bonus shares per share |
| stk_co_rate | float64 | Capitalization shares per share |
| cash_div | float64 | Net dividend per share |
| cash_div_tax | float64 | Gross dividend per share |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_major_news

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Event identifier |
| event_date | date | Calendar date in Beijing |
| published_at | timestamp | Reported publication time in UTC. Null for date-only records. First visibility is unknown |
| src | string | News publisher |
| title | string | Title |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cctv_news

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Event identifier |
| event_date | date | Calendar date in Beijing |
| published_at | timestamp | Reported publication time in UTC. Null for date-only records. First visibility is unknown |
| title | string | Title |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_monetary_policy

| Column | Type | Description |
|--------|------|-------|
| event_id | string | Event identifier |
| event_date | date | Calendar date in Beijing |
| published_at | timestamp | Reported publication time in UTC. Null for date-only records. First visibility is unknown |
| title | string | Title |
| url | string | Report page URL |
| pdf_url | string | PDF URL |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_bs_sh_detail

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| etf_name | string | ETF name |
| comp_name | string | Company name |
| publish_iopv | string | Indicative value publication flag |
| creation_redemption | string | Creation and redemption status |
| etf_class | string | ETF class |
| trade_date | date | Trading date |
| ann_date | date | Announcement date |
| pre_cash_component | float64 | Previous cash component (provider units) |
| navpercu | float64 | NAV per creation and redemption unit (provider units) |
| nav | float64 | Net asset value per unit (provider units) |
| estimated_cash_component | float64 | Estimated cash component (provider units) |
| max_cash_ratio | float64 | Maximum cash substitution ratio (provider units) |
| creation_limit | float64 | Creation limit (provider units) |
| redemption_limit | float64 | Redemption limit (provider units) |
| creation_redemption_unit | float64 | Creation and redemption unit (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_bs_sz_detail

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| etf_name | string | ETF name |
| comp_name | string | Company name |
| publish_iopv | string | Indicative value publication flag |
| creation_redemption | string | Creation and redemption status |
| trade_date | date | Trading date |
| ann_date | date | Announcement date |
| pre_cash_component | float64 | Previous cash component (provider units) |
| navpercu | float64 | NAV per creation and redemption unit (provider units) |
| nav | float64 | Net asset value per unit (provider units) |
| estimated_cash_component | float64 | Estimated cash component (provider units) |
| max_cash_ratio | float64 | Maximum cash substitution ratio (provider units) |
| creation_limit | float64 | Creation limit (provider units) |
| redemption_limit | float64 | Redemption limit (provider units) |
| creation_redemption_unit | float64 | Creation and redemption unit (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_portfolio

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| symbol | string | Portfolio security code |
| ann_date | date | Announcement date |
| end_date | date | Reporting period end |
| mkv | float64 | Period-end market value (provider units) |
| amount | float64 | Units held (provider units) |
| stk_mkv_ratio | float64 | Share of equity market value (provider units) |
| stk_float_ratio | float64 | Percentage of tradable shares held (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_div

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| ann_date | date | Announcement date |
| record_date | date | Record date |
| ex_date | date | Ex-dividend date |
| pay_date | date | Payment date |
| div_cash | float64 | Dividend per unit (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_share

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| fd_share | float64 | Fund shares outstanding (ten thousand shares) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| management | string | Fund manager |
| fund_type | string | Fund type |
| benchmark | string | Performance benchmark |
| market | string | Market |
| status | string | Status |
| list_date | date | Listing date |
| found_date | date | Inception date |
| due_date | date | Maturity date |
| delist_date | date | Delisting date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_company

| Column | Type | Description |
|--------|------|-------|
| name | string | Name |
| shortname | string | Short name |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fund_manager

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Fund manager name |
| ann_date | date | Announcement date |
| begin_date | date | Start date |
| end_date | date | End of appointment |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_mkt_idx_bmk

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| symbol | string | Benchmark symbol |
| name | string | Name |
| fullname | string | Full name |
| bmk_level | string | Benchmark level |
| bmk_type | string | Benchmark type |
| bmk_src | string | Benchmark source |
| idx_type | string | Sector type |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_csrc_fund_new

| Column | Type | Description |
|--------|------|-------|
| company | string | Company name |
| fund_name | string | Fund name |
| status | string | Status |
| report_date | date | Application date |
| status_date | date | Status date |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_top_inst

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exalter | string | Trading branch |
| side | string | Side |
| reason | string | Listing reason |
| trade_date | date | Trading date |
| buy | float64 | Purchases (provider units) |
| buy_rate | float64 | Share of purchases (provider units) |
| sell | float64 | Sales (provider units) |
| sell_rate | float64 | Share of sales (provider units) |
| net_buy | float64 | Net purchases (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_moneyflow_cnt_ths

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| trade_date | date | Trading date |
| net_amount | float64 | Net amount (provider units) |
| company_num | int64 | Company count |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_block_trade

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| buyer | string | Buyer |
| seller | string | Seller |
| trade_date | date | Trading date |
| price | float64 | Trade price (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Amount (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_slb_sec

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| trade_date | date | Trading date |
| ope_inv | float64 | Opening balance in units (provider units) |
| lent_qnt | float64 | Lent quantity (provider units) |
| cls_inv | float64 | Closing balance in units (provider units) |
| end_bal | float64 | Closing balance (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_slb_len

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| ob | float64 | Opening balance (provider units) |
| auc_amount | float64 | Auction amount (provider units) |
| repo_amount | float64 | Repo amount (provider units) |
| repay_amount | float64 | Repayment amount (provider units) |
| cb | float64 | Closing balance (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_slb_sec_detail

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| tenor | string | Tenor |
| trade_date | date | Trading date |
| fee_rate | float64 | Fee rate (provider units) |
| lent_qnt | float64 | Lent quantity (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_slb_len_mm

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| trade_date | date | Trading date |
| ope_inv | float64 | Opening balance in units (provider units) |
| lent_qnt | float64 | Lent quantity (provider units) |
| cls_inv | float64 | Closing balance in units (provider units) |
| end_bal | float64 | Closing balance (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cyq_chips

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| price | float64 | Cost level (CNY) |
| percent | float64 | Percentage (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_account

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| weekly_new | float64 | New accounts this week (provider units) |
| total | float64 | Total accounts (provider units) |
| weekly_hold | float64 | Accounts holding securities this week (provider units) |
| weekly_trade | float64 | Accounts trading this week (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_ah_comparison

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| hk_code | string | Hong Kong security code |
| hk_name | string | Hong Kong security name |
| name | string | Name |
| trade_date | date | Trading date |
| hk_pct_chg | float64 | Hong Kong price change in percent (provider units) |
| hk_close | float64 | Hong Kong closing price (provider units) |
| close | float64 | Close (provider units) |
| pct_chg | float64 | Percentage change (provider units) |
| ah_comparison | float64 | A- to H-share price ratio (provider units) |
| ah_premium | float64 | A-share premium over H shares (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_broker_recommend

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| broker | string | Broker |
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_income

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| report_type | string | Statement type |
| comp_type | string | Company type |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| f_ann_date | date | Actual announcement date |
| total_revenue | float64 | Total revenue (provider units) |
| revenue | float64 | Revenue (provider units) |
| operate_profit | float64 | Operating profit (provider units) |
| total_profit | float64 | Total profit (provider units) |
| n_income | float64 | Net income (provider units) |
| n_income_attr_p | float64 | Net income attributable to the parent (provider units) |
| basic_eps | float64 | Basic earnings per share (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_balancesheet

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| report_type | string | Statement type |
| comp_type | string | Company type |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| f_ann_date | date | Actual announcement date |
| total_assets | float64 | Total assets (provider units) |
| total_liab | float64 | Total liabilities (provider units) |
| total_hldr_eqy_exc_min_int | float64 | Equity attributable to the parent (provider units) |
| money_cap | float64 | Cash and bank balances (provider units) |
| total_cur_assets | float64 | Total current assets (provider units) |
| total_cur_liab | float64 | Total current liabilities (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cashflow

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| report_type | string | Statement type |
| comp_type | string | Company type |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| f_ann_date | date | Actual announcement date |
| n_cashflow_act | float64 | Net operating cash flow (provider units) |
| n_cashflow_inv_act | float64 | Net investing cash flow (provider units) |
| n_cash_flows_fnc_act | float64 | Net financing cash flow (provider units) |
| n_incr_cash_cash_equ | float64 | Net change in cash and cash equivalents (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_express

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| perf_summary | string | Performance summary |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| revenue | float64 | Revenue (provider units) |
| operate_profit | float64 | Operating profit (provider units) |
| total_profit | float64 | Total profit (provider units) |
| n_income | float64 | Net income (provider units) |
| total_assets | float64 | Total assets (provider units) |
| total_hldr_eqy_exc_min_int | float64 | Equity attributable to the parent (provider units) |
| diluted_eps | float64 | Diluted earnings per share (provider units) |
| diluted_roe | float64 | Diluted return on equity (provider units) |
| yoy_net_profit | float64 | Year-on-year change in net profit (provider units) |
| bps | float64 | Book value per share (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_income_vip

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| report_type | string | Statement type |
| comp_type | string | Company type |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| f_ann_date | date | Actual announcement date |
| total_revenue | float64 | Total revenue (provider units) |
| revenue | float64 | Revenue (provider units) |
| operate_profit | float64 | Operating profit (provider units) |
| total_profit | float64 | Total profit (provider units) |
| n_income | float64 | Net income (provider units) |
| n_income_attr_p | float64 | Net income attributable to the parent (provider units) |
| basic_eps | float64 | Basic earnings per share (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_balancesheet_vip

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| report_type | string | Statement type |
| comp_type | string | Company type |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| f_ann_date | date | Actual announcement date |
| total_assets | float64 | Total assets (provider units) |
| total_liab | float64 | Total liabilities (provider units) |
| total_hldr_eqy_exc_min_int | float64 | Equity attributable to the parent (provider units) |
| money_cap | float64 | Cash and bank balances (provider units) |
| total_cur_assets | float64 | Total current assets (provider units) |
| total_cur_liab | float64 | Total current liabilities (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cashflow_vip

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| report_type | string | Statement type |
| comp_type | string | Company type |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| f_ann_date | date | Actual announcement date |
| n_cashflow_act | float64 | Net operating cash flow (provider units) |
| n_cashflow_inv_act | float64 | Net investing cash flow (provider units) |
| n_cash_flows_fnc_act | float64 | Net financing cash flow (provider units) |
| n_incr_cash_cash_equ | float64 | Net change in cash and cash equivalents (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_express_vip

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| perf_summary | string | Performance summary |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| revenue | float64 | Revenue (provider units) |
| operate_profit | float64 | Operating profit (provider units) |
| total_profit | float64 | Total profit (provider units) |
| n_income | float64 | Net income (provider units) |
| total_assets | float64 | Total assets (provider units) |
| total_hldr_eqy_exc_min_int | float64 | Equity attributable to the parent (provider units) |
| diluted_eps | float64 | Diluted earnings per share (provider units) |
| diluted_roe | float64 | Diluted return on equity (provider units) |
| yoy_net_profit | float64 | Year-on-year change in net profit (provider units) |
| bps | float64 | Book value per share (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fina_indicator

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| update_flag | string | Provider revision flag |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| eps | float64 | Earnings per share (provider units) |
| roe | float64 | Return on equity (provider units) |
| grossprofit_margin | float64 | Gross profit margin (provider units) |
| netprofit_margin | float64 | Net profit margin (provider units) |
| debt_to_assets | float64 | Debt-to-assets ratio (provider units) |
| current_ratio | float64 | Current ratio (provider units) |
| ocfps | float64 | Operating cash flow per share (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_top10_holders

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| holder_name | string | Holder name |
| holder_type | string | Holder type |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| hold_amount | float64 | Units held (provider units) |
| hold_ratio | float64 | Ownership share (provider units) |
| hold_float_ratio | float64 | Share of tradable stock (provider units) |
| hold_change | float64 | Change in holdings (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_top10_floatholders

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| holder_name | string | Holder name |
| holder_type | string | Holder type |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| hold_amount | float64 | Units held (provider units) |
| hold_ratio | float64 | Ownership share (provider units) |
| hold_float_ratio | float64 | Share of tradable stock (provider units) |
| hold_change | float64 | Change in holdings (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_share_float

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| holder_name | string | Holder name |
| share_type | string | Share type |
| ann_date | date | Announcement date |
| float_date | date | Release date |
| float_share | float64 | Tradable shares (provider units) |
| float_ratio | float64 | Release ratio (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_holdernumber

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| ann_date | date | Announcement date |
| end_date | date | Reporting period end |
| holder_num | int64 | Holder count |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_seasoned

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| fo_type | string | Offering type |
| cur_stage | string | Current stage |
| fo_purpose | string | Use of proceeds |
| fo_investor | string | Eligible investors |
| pricing_method | string | Pricing method |
| update_flag | string | Provider revision flag |
| ann_date | date | Announcement date |
| first_ann_date | date | Initial announcement date |
| board_approval_dt | date | Board approval date |
| sh_approval_dt | date | Shareholder approval date |
| csrc_approval_dt | date | Regulatory approval date |
| new_share_list_dt | date | New share listing date |
| fo_vol_high | float64 | Maximum issue size (provider units) |
| fo_vol_low | float64 | Minimum issue size (provider units) |
| fo_price_high | float64 | Maximum issue price (provider units) |
| fo_price_low | float64 | Minimum issue price (provider units) |
| fo_raise_total | float64 | Planned gross proceeds (provider units) |
| fo_price_act | float64 | Actual issue price (provider units) |
| fo_vol_act | float64 | Actual shares issued (provider units) |
| fo_raise_total_act | float64 | Actual gross proceeds (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_forecast_vip

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| type | string | Type code |
| summary | string | Summary |
| change_reason | string | Reason for change |
| end_date | date | Reporting period end |
| ann_date | date | Announcement date |
| first_ann_date | date | Initial announcement date |
| p_change_min | float64 | Lower bound of earnings change (provider units) |
| p_change_max | float64 | Upper bound of earnings change (provider units) |
| net_profit_min | float64 | Estimated minimum profit (provider units) |
| net_profit_max | float64 | Estimated maximum profit (provider units) |
| last_parent_net | float64 | Prior-year net income attributable to the parent (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fina_mainbz

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| type | string | Type code |
| bz_item | string | Business segment |
| curr_type | string | Currency |
| end_date | date | Reporting period end |
| bz_sales | float64 | Segment revenue (provider units) |
| bz_profit | float64 | Segment profit (provider units) |
| bz_cost | float64 | Segment cost (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bc_bestotcqt

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| best_buy_price | float64 | Best bid (provider units) |
| best_sell_price | float64 | Best ask (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bc_otcqt

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| bank | string | Bank |
| qt_time | string | Quote time as reported by the provider, preserved as text |
| trade_date | date | Trading date |
| buy_price | float64 | Bid price (provider units) |
| sell_price | float64 | Ask price (provider units) |
| buy_yield | float64 | Bid yield to maturity (%) |
| sell_yield | float64 | Ask yield to maturity (%) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bond_blk

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| trade_date | date | Trading date |
| price | float64 | Trade price (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Amount (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bond_blk_detail

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| buy_dp | string | Buying branch |
| sell_dp | string | Selling branch |
| trade_date | date | Trading date |
| price | float64 | Trade price (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Amount (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cb_factor_pro

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| pre_close | float64 | Previous close (provider units) |
| change | float64 | Change (provider units) |
| pct_change | float64 | Percentage change (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| ma_bfq_5 | float64 | Unadjusted 5-period moving average (provider units) |
| ma_bfq_20 | float64 | Unadjusted 20-period moving average (provider units) |
| ma_bfq_60 | float64 | Unadjusted 60-period moving average (provider units) |
| rsi_bfq_12 | float64 | Unadjusted 12-period relative strength index (provider units) |
| macd_bfq | float64 | Unadjusted MACD histogram (provider units) |
| macd_dif_bfq | float64 | Unadjusted MACD difference line (provider units) |
| macd_dea_bfq | float64 | Unadjusted MACD signal line (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cb_rating

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| rating_com_name | string | Rating agency |
| rating_way | string | Rating method |
| rating_type | string | Rating type |
| rating | string | Credit rating |
| rating_outlook | string | Rating outlook |
| ann_date | date | Announcement date |
| rating_date | date | Rating date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_repo_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| repo_maturity | string | Repo maturity |
| trade_date | date | Trading date |
| pre_close | float64 | Previous close (provider units) |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| weight | float64 | Weighted value (provider units) |
| weight_r | float64 | Weighted repo rate measure (provider units) |
| amount | float64 | Turnover (provider units) |
| num | int64 | Number of transactions |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_top10_cb_holders

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| holder_rank | string | Holder rank |
| holder_name | string | Holder name |
| end_date | date | Reporting period end |
| hold_amount | float64 | Units held (provider units) |
| hold_ratio | float64 | Ownership share (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_ft_limit

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| cont | string | Contract identifier |
| exchange | string | Exchange |
| trade_date | date | Trading date |
| up_limit | float64 | Upper price limit (provider units) |
| down_limit | float64 | Lower price limit (provider units) |
| m_ratio | float64 | Margin ratio (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_adjfactor

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exchange | string | Exchange |
| trade_date | date | Trading date |
| adj_factor | float64 | Adjustment factor (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| symbol | string | Contract symbol |
| exchange | string | Exchange |
| name | string | Name |
| fut_code | string | Futures product code |
| trade_unit | string | Trading unit |
| quote_unit | string | Quote unit |
| quote_unit_desc | string | Quote unit description |
| d_mode_desc | string | Delivery method |
| d_month | string | Delivery month |
| list_date | date | Listing date |
| delist_date | date | Delisting date |
| last_ddate | date | Last delivery date |
| multiplier | float64 | Contract multiplier (provider units) |
| per_unit | float64 | Quantity per lot (provider units) |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| pre_close | float64 | Previous close (provider units) |
| pre_settle | float64 | Previous settlement price (provider units) |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| settle | float64 | Settlement price (provider units) |
| change1 | float64 | First reported price change (provider units) |
| change2 | float64 | Second reported price change (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| oi | float64 | Open interest (provider units) |
| oi_chg | float64 | Change in open interest (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_daily_adj

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exchange | string | Exchange |
| trade_date | date | Trading date |
| pre_close | float64 | Previous close (provider units) |
| pre_settle | float64 | Previous settlement price (provider units) |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| settle | float64 | Settlement price (provider units) |
| change1 | float64 | First reported price change (provider units) |
| change2 | float64 | Second reported price change (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| oi | float64 | Open interest (provider units) |
| oi_chg | float64 | Change in open interest (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_inv_weekly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| fut_name | string | Futures product name |
| exchange | string | Exchange |
| area | string | Region |
| warehouse | string | Warehouse |
| grade | string | Grade |
| unit | string | Unit |
| trade_date | date | Trading date |
| pre_total | float64 | Previous total inventory (provider units) |
| pre_futures | float64 | Previous futures inventory (provider units) |
| cur_total | float64 | Current total inventory (provider units) |
| cur_futures | float64 | Current futures inventory (provider units) |
| chg_total | float64 | Change in total inventory (provider units) |
| chg_futures | float64 | Change in futures inventory (provider units) |
| pre_capacity | float64 | Previous storage capacity (provider units) |
| cur_capacity | float64 | Current storage capacity (provider units) |
| chg_capacity | float64 | Change in storage capacity (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_mapping

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| mapping_ts_code | string | Mapped contract code |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_settle

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| settle | float64 | Settlement price (provider units) |
| trading_fee_rate | float64 | Trading fee rate (provider units) |
| trading_fee | float64 | Trading fee (provider units) |
| delivery_fee | float64 | Delivery fee (provider units) |
| b_hedging_margin_rate | float64 | Long hedge margin rate (provider units) |
| s_hedging_margin_rate | float64 | Short hedge margin rate (provider units) |
| long_margin_rate | float64 | Long margin rate (provider units) |
| short_margin_rate | float64 | Short margin rate (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_trade_cal

| Column | Type | Description |
|--------|------|-------|
| exchange | string | Exchange |
| cal_date | date | Calendar date |
| pretrade_date | date | Previous trading date |
| is_open | int64 | Whether the exchange is open |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_trade_param_cfx

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exchange | string | Exchange |
| trade_type | string | Trade category |
| trade_month | string | Trading month |
| product_id | string | Product identifier |
| trade_date | date | Trading date |
| listing_date | date | Listing date |
| end_trade_date | date | Last trading date |
| upper_limit | float64 | Upper limit (provider units) |
| lower_limit | float64 | Lower limit (provider units) |
| basis_price | float64 | Reference price (provider units) |
| long_limit | float64 | Long position limit (provider units) |
| upper_limit_price | float64 | Upper limit price (provider units) |
| lower_limit_price | float64 | Lower limit price (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_trade_param_dce

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exchange | string | Exchange |
| trade_type | string | Trade category |
| type | string | Type code |
| trade_date | date | Trading date |
| spec_buy_rate | float64 | Speculative long margin rate (provider units) |
| spec_buy | float64 | Speculative long margin (provider units) |
| hedge_buy_rate | float64 | Long hedge margin rate (provider units) |
| hedge_buy | float64 | Long hedge margin (provider units) |
| rise_limit_rate | float64 | Upside limit rate (provider units) |
| rise_limit | float64 | Upside limit (provider units) |
| fall_limit | float64 | Downside limit (provider units) |
| self_tot_buy_posi_quota | float64 | Proprietary long position limit (provider units) |
| client_buy_posi_quota | float64 | Customer long position limit (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_trade_param_gfe

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exchange | string | Exchange |
| trade_type | string | Trade category |
| type | string | Type code |
| trade_date | date | Trading date |
| spec_buy_rate | float64 | Speculative long margin rate (provider units) |
| spec_buy | float64 | Speculative long margin (provider units) |
| hedge_buy_rate | float64 | Long hedge margin rate (provider units) |
| hedge_buy | float64 | Long hedge margin (provider units) |
| rise_limit_rate | float64 | Upside limit rate (provider units) |
| rise_limit | float64 | Upside limit (provider units) |
| fall_limit | float64 | Downside limit (provider units) |
| self_tot_buy_posi_quota | float64 | Proprietary long position limit (provider units) |
| client_buy_posi_quota | float64 | Customer long position limit (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_weekly_detail

| Column | Type | Description |
|--------|------|-------|
| exchange | string | Exchange |
| prd | string | Product |
| name | string | Name |
| week | string | Reference week |
| week_date | string | Week date |
| vol | float64 | Trading volume (provider units) |
| vol_yoy | float64 | Year-on-year change in trading volume (provider units) |
| amount | float64 | Amount (provider units) |
| amout_yoy | float64 | Year-on-year change in turnover (provider units) |
| cumvol | float64 | Cumulative volume (provider units) |
| cumvol_yoy | float64 | Year-on-year change in cumulative volume (provider units) |
| cumamt | float64 | Cumulative turnover (provider units) |
| cumamt_yoy | float64 | Year-on-year change in cumulative turnover (provider units) |
| open_interest | float64 | Open interest (provider units) |
| interest_wow | float64 | Week-on-week change in open interest (provider units) |
| mc_close | float64 | Most active contract close (provider units) |
| close_wow | float64 | Week-on-week change in closing price (provider units) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_weekly_monthly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| freq | string | Data frequency |
| exchange | string | Exchange |
| trade_date | date | Trading date |
| end_date | date | End of the bar period |
| pre_close | float64 | Previous close (provider units) |
| pre_settle | float64 | Previous settlement price (provider units) |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| settle | float64 | Settlement price (provider units) |
| change1 | float64 | First reported price change (provider units) |
| change2 | float64 | Second reported price change (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| oi | float64 | Open interest (provider units) |
| oi_chg | float64 | Change in open interest (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fut_wsr

| Column | Type | Description |
|--------|------|-------|
| symbol | string | Product code |
| fut_name | string | Futures product name |
| warehouse | string | Warehouse |
| unit | string | Unit |
| trade_date | date | Trading date |
| pre_vol | float64 | Previous volume (provider units) |
| vol | float64 | Current warehouse receipt volume (provider units) |
| vol_chg | float64 | Change in warehouse receipt volume (provider units) |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_sge_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| ts_name | string | Instrument name |
| trade_type | string | Trade category |
| trade_mode | string | Trading mode |
| trade_time | string | Trading sessions |
| list_date | date | Listing date |
| t_unit | float64 | Trading unit (provider units) |
| p_unit | float64 | Price unit (provider units) |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_sge_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cn_schedule

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| publish_date | string | Scheduled release date |
| title | string | Title |
| issuing_org | string | Issuing organization |
| data_api | string | Related API |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cn_gdp

| Column | Type | Description |
|--------|------|-------|
| quarter | string | Reporting quarter |
| gdp | float64 | Gross domestic product (provider units) |
| gdp_yoy | float64 | GDP year-on-year growth (%) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cn_cpi

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| nt_val | float64 | National consumer price index (index points) |
| nt_yoy | float64 | National year-on-year change (%) |
| nt_mom | float64 | National month-on-month change (%) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cn_ppi

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| ppi_yoy | float64 | All products year-on-year change (provider units) |
| ppi_mp_yoy | float64 | Producer goods year-on-year change (provider units) |
| ppi_mp_qm_yoy | float64 | Mining year-on-year change (provider units) |
| ppi_mp_rm_yoy | float64 | Raw materials year-on-year change (provider units) |
| ppi_mp_p_yoy | float64 | Processing year-on-year change (provider units) |
| ppi_cg_yoy | float64 | Consumer goods year-on-year change (provider units) |
| ppi_cg_f_yoy | float64 | Food year-on-year change (provider units) |
| ppi_cg_c_yoy | float64 | Clothing year-on-year change (provider units) |
| ppi_cg_adu_yoy | float64 | Daily necessities year-on-year change (provider units) |
| ppi_cg_dcg_yoy | float64 | Durable goods year-on-year change (provider units) |
| ppi_mom | float64 | All products month-on-month change (provider units) |
| ppi_mp_mom | float64 | Producer goods month-on-month change (provider units) |
| ppi_mp_qm_mom | float64 | Mining month-on-month change (provider units) |
| ppi_mp_rm_mom | float64 | Raw materials month-on-month change (provider units) |
| ppi_mp_p_mom | float64 | Processing month-on-month change (provider units) |
| ppi_cg_mom | float64 | Consumer goods month-on-month change (provider units) |
| ppi_cg_f_mom | float64 | Food month-on-month change (provider units) |
| ppi_cg_c_mom | float64 | Clothing month-on-month change (provider units) |
| ppi_cg_adu_mom | float64 | Daily necessities month-on-month change (provider units) |
| ppi_cg_dcg_mom | float64 | Durable goods month-on-month change (provider units) |
| ppi_accu | float64 | All products cumulative year-on-year change (provider units) |
| ppi_mp_accu | float64 | Producer goods cumulative year-on-year change (provider units) |
| ppi_mp_qm_accu | float64 | Mining cumulative year-on-year change (provider units) |
| ppi_mp_rm_accu | float64 | Raw materials cumulative year-on-year change (provider units) |
| ppi_mp_p_accu | float64 | Processing cumulative year-on-year change (provider units) |
| ppi_cg_accu | float64 | Consumer goods cumulative year-on-year change (provider units) |
| ppi_cg_f_accu | float64 | Food cumulative year-on-year change (provider units) |
| ppi_cg_c_accu | float64 | Clothing cumulative year-on-year change (provider units) |
| ppi_cg_adu_accu | float64 | Daily necessities cumulative year-on-year change (provider units) |
| ppi_cg_dcg_accu | float64 | Durable goods cumulative year-on-year change (provider units) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cn_m

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| m0 | float64 | Currency in circulation (provider units) |
| m1 | float64 | Narrow money (provider units) |
| m2 | float64 | Broad money (provider units) |
| m2_yoy | float64 | Year-on-year M2 growth (%) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_sf_month

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| inc_month | float64 | Monthly increase (provider units) |
| inc_cumval | float64 | Cumulative increase (provider units) |
| stk_endval | float64 | Period-end balance (provider units) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_cn_pmi

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| pmi010000 | float64 | Manufacturing PMI (index points) |
| pmi010400 | float64 | Manufacturing PMI component 010400 (index points) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_shibor

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| on | float64 | Overnight rate (%) |
| 1w | float64 | 1-week rate (%) |
| 2w | float64 | 2-week rate (%) |
| 1m | float64 | 1-month rate (%) |
| 3m | float64 | 3-month rate (%) |
| 6m | float64 | 6-month rate (%) |
| 9m | float64 | 9-month rate (%) |
| 1y | float64 | 1-year rate (%) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_shibor_quote

| Column | Type | Description |
|--------|------|-------|
| bank | string | Bank |
| date | date | Provider date |
| on_b | float64 | Overnight rate bid (%) |
| on_a | float64 | Overnight rate offer (%) |
| 1w_b | float64 | 1-week rate bid (%) |
| 1w_a | float64 | 1-week rate offer (%) |
| 2w_b | float64 | 2-week rate bid (%) |
| 2w_a | float64 | 2-week rate offer (%) |
| 1m_b | float64 | 1-month rate bid (%) |
| 1m_a | float64 | 1-month rate offer (%) |
| 3m_b | float64 | 3-month rate bid (%) |
| 3m_a | float64 | 3-month rate offer (%) |
| 6m_b | float64 | 6-month rate bid (%) |
| 6m_a | float64 | 6-month rate offer (%) |
| 9m_b | float64 | 9-month rate bid (%) |
| 9m_a | float64 | 9-month rate offer (%) |
| 1y_b | float64 | 1-year rate bid (%) |
| 1y_a | float64 | 1-year rate offer (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_shibor_lpr

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| 1y | float64 | 1-year rate (%) |
| 5y | float64 | 5-year rate (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_hibor

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| on | float64 | Overnight rate (%) |
| 1w | float64 | 1-week rate (%) |
| 2w | float64 | 2-week rate (%) |
| 1m | float64 | 1-month rate (%) |
| 2m | float64 | 2-month rate (%) |
| 3m | float64 | 3-month rate (%) |
| 6m | float64 | 6-month rate (%) |
| 12m | float64 | 12-month rate (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_wz_index

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| comp_rate | float64 | Composite rate (%) |
| center_rate | float64 | Private lending registration center rate (%) |
| micro_rate | float64 | Microfinance companies’ rate (%) |
| cm_rate | float64 | Private lending rate series CM (%) |
| sdb_rate | float64 | Private lending rate series SDB (%) |
| om_rate | float64 | Private lending rate series OM (%) |
| aa_rate | float64 | Private lending rate series AA (%) |
| m1_rate | float64 | 1-month rate (%) |
| m3_rate | float64 | 3-month rate (%) |
| m6_rate | float64 | 6-month rate (%) |
| m12_rate | float64 | 12-month rate (%) |
| long_rate | float64 | Long-term rate (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_eco_cal

| Column | Type | Description |
|--------|------|-------|
| time | string | Provider time |
| country | string | Country or region |
| event | string | Event |
| date | date | Provider date |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_global

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| open | float64 | Open (index points) |
| close | float64 | Close (index points) |
| high | float64 | High (index points) |
| low | float64 | Low (index points) |
| pre_close | float64 | Previous close (index points) |
| change | float64 | Change (index points) |
| pct_chg | float64 | Percentage change (%) |
| swing | float64 | Trading range (%) |
| vol | float64 | Trading volume (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_vix_index

| Column | Type | Description |
|--------|------|-------|
| trade_date | date | Trading date |
| open | float64 | Open (index points) |
| high | float64 | High (index points) |
| low | float64 | Low (index points) |
| close | float64 | Close (index points) |
| pct_change | float64 | Percentage change (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fx_midrate

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| mid_rate | float64 | Central parity rate (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fx_obasic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| classify | string | Instrument class |
| exchange | string | Exchange |
| trading_hours | string | Trading hours |
| break_time | string | Market breaks |
| min_unit | float64 | Minimum lot (provider units) |
| max_unit | float64 | Maximum lot (provider units) |
| pip | float64 | Pip size (provider units) |
| pip_cost | float64 | Pip value (provider units) |
| traget_spread | float64 | Target spread (provider units) |
| min_stop_distance | float64 | Minimum stop distance (provider units) |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fx_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| bid_close | float64 | Closing bid (provider units) |
| ask_close | float64 | Closing ask (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fx_reserves

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| ann_date | date | Announcement date |
| fc_res_usd | float64 | Foreign exchange reserves in USD (provider units) |
| fc_res_sdr | float64 | Foreign exchange reserves in SDR (provider units) |
| usd_sdr | float64 | USD and SDR conversion rate (provider units) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_gold_reserves

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| ann_date | date | Announcement date |
| gold_usd | float64 | Gold reserves in USD (provider units) |
| gold_sdr | float64 | Gold reserves in SDR (provider units) |
| usd_sdr | float64 | USD and SDR conversion rate (provider units) |
| gold_oz | float64 | Gold reserves in ounces (provider units) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_sdr_reserves

| Column | Type | Description |
|--------|------|-------|
| month | string | Reference month |
| ann_date | date | Announcement date |
| sdr_usd | float64 | SDR holdings in USD (provider units) |
| sdr_sdr | float64 | SDR holdings in SDR (provider units) |
| usd_sdr | float64 | USD and SDR conversion rate (provider units) |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_pce

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| trade_date | date | Trading date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_ppi

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| trade_date | date | Trading date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_tbr

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| w4_bd | float64 | 4-week discount rate (%) |
| w4_ce | float64 | 4-week coupon-equivalent yield (%) |
| w8_bd | float64 | 8-week discount rate (%) |
| w8_ce | float64 | 8-week coupon-equivalent yield (%) |
| w13_bd | float64 | 13-week discount rate (%) |
| w13_ce | float64 | 13-week coupon-equivalent yield (%) |
| w26_bd | float64 | 26-week discount rate (%) |
| w26_ce | float64 | 26-week coupon-equivalent yield (%) |
| w52_bd | float64 | 52-week discount rate (%) |
| w52_ce | float64 | 52-week coupon-equivalent yield (%) |
| w17_bd | float64 | 17-week discount rate (%) |
| w17_ce | float64 | 17-week coupon-equivalent yield (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_tltr

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| ltc | float64 | US long-term composite rate (%) |
| cmt | float64 | US constant maturity Treasury yield (%) |
| e_factor | float64 | Extrapolation factor (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_trltr

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| ltr_avg | float64 | Average US long-term real rate (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_trycr

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| y5 | float64 | 5-year yield (%) |
| y7 | float64 | 7-year yield (%) |
| y10 | float64 | 10-year yield (%) |
| y20 | float64 | 20-year yield (%) |
| y30 | float64 | 30-year yield (%) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_tycr

| Column | Type | Description |
|--------|------|-------|
| date | date | Provider date |
| y2 | float64 | 2-year yield (%) |
| y10 | float64 | 10-year yield (%) |
| y30 | float64 | 30-year yield (%) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_bp

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| trade_date | date | Trading date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_hs

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| trade_date | date | Trading date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_job_offers

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| ts_date | date | Provider date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_unemployment

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| frequency | string | Data frequency |
| trade_date | date | Trading date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_pmi

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| unit | string | Unit |
| trade_date | date | Trading date |
| value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_trend_kofia

| Column | Type | Description |
|--------|------|-------|
| category | string | Category |
| metric | string | Metric name |
| trade_date | date | Trading date |
| kospi | float64 | KOSPI market (provider units) |
| kosdaq | float64 | KOSDAQ market (provider units) |
| k_otc | float64 | K-OTC market (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_hk_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| list_date | date | Listing date |
| trade_unit | int64 | Trading unit (shares) |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_hk_cashflow

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| ind_name | string | Indicator name |
| end_date | date | Reporting period end |
| ind_value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_hk_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| close | float64 | Close (provider units) |
| change | float64 | Change (provider units) |
| pct_chg | float64 | Percentage change (%) |
| pre_close | float64 | Previous close (provider units) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_hk_fina_indicator

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| report_type | string | Statement type |
| currency | string | Currency |
| end_date | date | Reporting period end |
| basic_eps | float64 | Basic earnings per share (provider units) |
| diluted_eps | float64 | Diluted earnings per share (provider units) |
| bps | float64 | Book value per share (provider units) |
| operate_income | float64 | Operating revenue (provider units) |
| operate_income_yoy | float64 | Year-on-year change in operating revenue (provider units) |
| gross_profit | float64 | Gross profit (provider units) |
| holder_profit | float64 | Profit attributable to shareholders (provider units) |
| gross_profit_ratio | float64 | Gross margin (provider units) |
| net_profit_ratio | float64 | Net margin (provider units) |
| roe_avg | float64 | Average return on equity (provider units) |
| roa | float64 | Return on assets (provider units) |
| total_assets | float64 | Total assets (provider units) |
| total_liabilities | float64 | Total liabilities (provider units) |
| netcash_operate | float64 | Net operating cash flow (provider units) |
| netcash_invest | float64 | Net investing cash flow (provider units) |
| netcash_finance | float64 | Net financing cash flow (provider units) |
| end_cash | float64 | Period-end cash balance (provider units) |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_hk_tradecal

| Column | Type | Description |
|--------|------|-------|
| cal_date | date | Calendar date |
| pretrade_date | date | Previous trading date |
| is_open | int64 | Whether the exchange is open |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| exchange | string | Exchange |
| list_status | string | Listing status |
| list_date | date | Listing date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_date | date | Trading date |
| close | float64 | Close (provider units) |
| pct_change | float64 | Percentage change (%) |
| pe | float64 | Price to earnings |
| pb | float64 | Price to book |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_daily_adj

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| exchange | string | Exchange |
| trade_date | date | Trading date |
| close | float64 | Close (provider units) |
| open | float64 | Open (provider units) |
| high | float64 | High (provider units) |
| low | float64 | Low (provider units) |
| pre_close | float64 | Previous close (provider units) |
| change | float64 | Change (provider units) |
| pct_change | float64 | Percentage change (%) |
| vol | float64 | Trading volume (provider units) |
| amount | float64 | Turnover (provider units) |
| vwap | float64 | Volume-weighted average price (provider units) |
| adj_factor | float64 | Adjustment factor |
| turnover_ratio | float64 | Turnover rate (provider units) |
| free_share | float64 | Free float (provider units) |
| total_share | float64 | Total shares (provider units) |
| free_mv | float64 | Free-float market value (provider units) |
| total_mv | float64 | Market capitalization (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_etf_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| enname | string | English name |
| exchange | string | Exchange |
| list_status | string | Listing status |
| type | string | Type code |
| setup_country | string | Country or region of registration |
| mgr_name | string | Manager name |
| custod_name | string | Custodian name |
| index_code | string | Index code |
| index_name | string | Index name |
| curr_type | string | Currency |
| fund_type | string | Fund type |
| invest_field | string | Investment focus |
| list_date | date | Listing date |
| delist_date | date | Delisting date |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| row_id | string | Digest of the full record and request scope, with an occurrence number |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_income

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| ind_name | string | Indicator name |
| report_type | string | Statement type |
| end_date | date | Reporting period end |
| ind_value | float64 | Indicator value (provider units) |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_us_tradecal

| Column | Type | Description |
|--------|------|-------|
| cal_date | date | Calendar date |
| pretrade_date | date | Previous trading date |
| is_open | int64 | Whether the exchange is open |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_mins

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Trading time |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_mins

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Trading time |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_idx_mins

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Trading time |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_sw_mins

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Trading time |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_auction_o

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Opening auction volume. Do not add conflicting values for the same stock and day. |
| amount | float64 | Opening auction turnover. Do not add conflicting values for the same stock and day. |
| vwap | float64 | Volume-weighted average price |
| trade_date | date | Trading date |
| row_id | string | Record identifier based on request scope, contents and occurrence. A stock can have conflicting records on one day. Never sum them. Apply a documented business rule to select one or exclude that stock-day. |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_auction_c

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| vwap | float64 | Volume-weighted average price |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_auction

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| vol | float64 | Trading volume |
| price | float64 | Auction price |
| amount | float64 | Amount |
| pre_close | float64 | Previous close |
| turnover_rate | float64 | Turnover rate |
| volume_ratio | float64 | Volume ratio |
| float_share | float64 | Tradable shares |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_etf_auction

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| vol | float64 | Trading volume |
| price | float64 | Auction price |
| amount | float64 | Amount |
| pre_close | float64 | Previous close |
| volume_ratio | float64 | Volume ratio |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_weekly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_chg | float64 | Percentage change |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_monthly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_chg | float64 | Percentage change |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_weekly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_chg | float64 | Percentage change |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_index_monthly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_chg | float64 | Percentage change |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_weekly_monthly

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_chg | float64 | Percentage change |
| trade_date | date | Trading date |
| end_date | date | End of the bar period |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_week_month_adj

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_chg | float64 | Percentage change |
| open_qfq | float64 | Forward-adjusted open |
| high_qfq | float64 | Forward-adjusted high |
| low_qfq | float64 | Forward-adjusted low |
| close_qfq | float64 | Forward-adjusted close |
| open_hfq | float64 | Backward-adjusted open |
| high_hfq | float64 | Backward-adjusted high |
| low_hfq | float64 | Backward-adjusted low |
| close_hfq | float64 | Backward-adjusted close |
| trade_date | date | Trading date |
| end_date | date | End of the bar period |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bak_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| industry | string | Industry |
| area | string | Region |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| change | float64 | Change |
| pct_change | float64 | Percentage change |
| vol_ratio | float64 | Volume ratio |
| turn_over | float64 | Turnover rate |
| swing | float64 | Trading range |
| pe | float64 | Price to earnings |
| float_mv | float64 | Tradable market capitalization |
| total_mv | float64 | Market capitalization |
| trade_date | date | Trading date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_nineturn

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| up_count | float64 | Up count |
| down_count | float64 | Down count |
| nine_up_turn | float64 | Upward nine-turn flag |
| nine_down_turn | float64 | Downward nine-turn flag |
| trade_date | date | Trading date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_factor

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| adj_factor | float64 | Adjustment factor |
| close_hfq | float64 | Backward-adjusted close |
| close_qfq | float64 | Forward-adjusted close |
| macd_dif | float64 | MACD difference line |
| macd_dea | float64 | MACD signal line |
| macd | float64 | MACD histogram |
| kdj_k | float64 | KDJ K line |
| kdj_d | float64 | KDJ D line |
| kdj_j | float64 | KDJ J line |
| rsi_6 | float64 | 6-period relative strength index |
| rsi_12 | float64 | 12-period relative strength index |
| rsi_24 | float64 | 24-period relative strength index |
| boll_upper | float64 | Upper Bollinger band |
| boll_mid | float64 | Middle Bollinger band |
| boll_lower | float64 | Lower Bollinger band |
| cci | float64 | Commodity channel index |
| trade_date | date | Trading date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stk_factor_pro

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| close_qfq | float64 | Forward-adjusted close |
| close_hfq | float64 | Backward-adjusted close |
| adj_factor | float64 | Adjustment factor |
| pe | float64 | Price to earnings |
| pb | float64 | Price to book |
| turnover_rate | float64 | Turnover rate |
| ma_bfq_5 | float64 | Unadjusted 5-period moving average |
| ma_bfq_20 | float64 | Unadjusted 20-period moving average |
| macd_bfq | float64 | Unadjusted MACD histogram |
| rsi_bfq_12 | float64 | Unadjusted 12-period relative strength index |
| trade_date | date | Trading date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_idx_factor_pro

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| pct_change | float64 | Percentage change |
| ma_bfq_5 | float64 | Unadjusted 5-period moving average |
| ma_bfq_20 | float64 | Unadjusted 20-period moving average |
| macd_bfq | float64 | Unadjusted MACD histogram |
| rsi_bfq_12 | float64 | Unadjusted 12-period relative strength index |
| trade_date | date | Trading date |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_fintech_award

| Column | Type | Description |
|--------|------|-------|
| year | string | Reference year |
| seq_no | string | Sequence number |
| project_name | string | Project name |
| lead_org | string | Lead organization |
| participant_org | string | Participating organizations |
| contributors | string | Contributors |
| award_grade | string | Award level |
| period_end | date | Reference period end for partitioning. This is not the release date |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_etf_k

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_etf_min

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| freq | string | Data frequency |
| updated_at | string | Provider update time |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_etf_min_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| freq | string | Data frequency |
| updated_at | string | Provider update time |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_etf_sz_iopv

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| updated_at | string | Provider update time |
| vol | float64 | Trading volume |
| num | float64 | Count |
| amount | float64 | Amount |
| price | float64 | Last price |
| iopv | float64 | Indicative value per fund unit |
| pre_iopv | float64 | Previous indicative value |
| buy_num | float64 | Buy count |
| buy_vol | float64 | Buy volume |
| sell_num | float64 | Sell count |
| sell_vol | float64 | Sell volume |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_sw_k

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| name | string | Name |
| updated_at | string | Provider update time |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| pct_change | float64 | Percentage change |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_k

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| pre_close | float64 | Previous close |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_min

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_rt_min_daily

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| trade_time | string | Provider quote time, which can precede the observation date |
| freq | string | Data frequency |
| open | float64 | Open |
| high | float64 | High |
| low | float64 | Low |
| close | float64 | Close |
| vol | float64 | Trading volume |
| amount | float64 | Turnover |
| as_of_date | date | Observation date. Do not backdate this snapshot |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_stock_st

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Name |
| trade_date | date | Trading date |
| type | string | Risk warning code |
| type_name | string | Risk warning category |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

#### ts_bak_basic

| Column | Type | Description |
|--------|------|-------|
| ts_code | string | Provider code with its original suffix |
| name | string | Security name on this date |
| industry | string | Industry |
| area | string | Region |
| trade_date | date | Trading date |
| list_date | date | Listing date |
| pe | float64 | Price to earnings |
| float_share | float64 | Tradable shares (provider units) |
| total_share | float64 | Total shares (provider units) |
| total_assets | float64 | Total assets (provider units) |
| liquid_assets | float64 | Current assets (provider units) |
| fixed_assets | float64 | Fixed assets (provider units) |
| reserved | float64 | Capital reserves (provider units) |
| reserved_pershare | float64 | Capital reserves per share (provider units) |
| eps | float64 | Earnings per share (provider units) |
| bvps | float64 | Book value per share (provider units) |
| pb | float64 | Price to book |
| undp | float64 | Undistributed profits (provider units) |
| per_undp | float64 | Undistributed profits per share (provider units) |
| rev_yoy | float64 | Year-on-year revenue change (provider units) |
| profit_yoy | float64 | Year-on-year profit change (provider units) |
| gpr | float64 | Gross profit margin (provider units) |
| npr | float64 | Net profit margin (provider units) |
| holder_num | int64 | Shareholder count |
| extra_json | string | Additional provider fields stored as JSON |
| source | string | Always `tushare` |
| data_version | string | Data version |
| fetched_at | timestamp | Time of this fetch in UTC |

### Export Parquet

To access published data as standalone files, see [export Parquet](../query/guide.md#parquet).

## Next steps {#next}

| Goal | Go to |
|---|---|
| See which data exists and how far it reaches | [Data and coverage](catalog.md) |
| Read and query with research semantics | [Query and research](../query/guide.md) |
| Look up financial statement item codes | [Financial statement items](financial-items.md) |
