// Page language for the serve console. Dataset ids stay the command and API
// names; the page shows a localized title beside that id.

const KEY = "cne-lang";

// No choice stored yet: follow the browser, as the CLI follows the system
// locale. Simplified Chinese reads Chinese; anything else reads English.
export function browserLang(languages = globalThis.navigator?.languages ?? [globalThis.navigator?.language]) {
  for (const tag of languages || []) {
    if (!tag) continue;
    const value = String(tag).toLowerCase().replace("_", "-");
    if (value === "zh" || value.startsWith("zh-cn") || value.startsWith("zh-sg") || value.startsWith("zh-hans")) return "zh";
    return "en";
  }
  return "en";
}

function storedLang() {
  try {
    const value = globalThis.localStorage?.getItem(KEY);
    return value === "en" || value === "zh" ? value : browserLang();
  } catch {
    return browserLang();
  }
}

let lang = storedLang();
const listeners = new Set();

function applyDocumentLang() {
  const root = globalThis.document?.documentElement;
  if (root) root.lang = lang === "en" ? "en" : "zh-CN";
}

applyDocumentLang();

export function getLang() {
  return lang;
}

export function locale() {
  return lang === "en" ? "en" : "zh-CN";
}

export function tr(zh, en) {
  return lang === "en" ? en : zh;
}

// Server payloads carry their display text in Chinese under `key` and, where a
// translation exists, in English under `key_en`. Falls back to the Chinese.
export function pick(obj, key) {
  if (!obj) return "";
  return lang === "en" ? (obj[`${key}_en`] ?? obj[key]) : obj[key];
}

export function setLang(next) {
  const value = next === "en" ? "en" : "zh";
  if (value === lang) return;
  lang = value;
  try {
    globalThis.localStorage?.setItem(KEY, lang);
  } catch {
    /* private browsing still switches the current page */
  }
  applyDocumentLang();
  for (const listener of listeners) listener(lang);
}

export function onLanguageChange(listener) {
  listeners.add(listener);
  return () => listeners.delete(listener);
}

const DATASETS = {
  instruments: ["证券列表", "Instruments"],
  etf_profiles: ["ETF 档案", "ETF profiles"],
  ts_fund_daily: ["Tushare 基金日行情", "Tushare daily fund prices"],
  ts_etf_sh_cons: ["沪市 ETF 申赎清单", "Shanghai ETF baskets"],
  ts_etf_sz_cons: ["深市 ETF 申赎清单", "Shenzhen ETF baskets"],
  ts_news: ["Tushare 新闻快讯", "Tushare news flashes"],
  ts_anns_d: ["Tushare 证券公告", "Tushare securities announcements"],
  ts_idx_anns: ["指数公司公告", "Index provider announcements"],
  ts_npr: ["国家政策法规", "National policies and regulations"],
  ts_fund_adj: ["Tushare ETF 复权因子", "Tushare ETF adjustment factors"],
  ts_adj_factor: ["Tushare A 股复权因子", "Tushare A-share adjustment factors"],
  ts_etf_share_size: ["Tushare ETF 份额规模", "Tushare ETF shares and assets"],
  ts_etf_limit: ["Tushare ETF 涨跌停价格", "Tushare ETF price limits"],
  ts_daily: ["Tushare A 股未复权日线", "Tushare Unadjusted A-share daily bars"],
  ts_daily_basic: ["Tushare A 股每日指标", "Tushare Daily A-share indicators"],
  ts_suspend_d: ["Tushare 每日停复牌信息", "Tushare Trading suspensions and resumptions"],
  ts_stock_hsgt: ["Tushare 沪深港通股票列表", "Tushare Stock Connect securities"],
  ts_daily_info: ["Tushare 沪深市场交易统计", "Tushare Shanghai and Shenzhen market statistics"],
  ts_index_dailybasic: ["Tushare 大盘指数每日指标", "Tushare Daily index indicators"],
  ts_sw_daily: ["Tushare 申万行业日线", "Tushare Shenwan industry bars"],
  ts_ci_daily: ["Tushare 中信行业日线", "Tushare CITIC industry bars"],
  ts_ci_index_weight_d: ["Tushare 中信指数日度成分权重", "Tushare Daily CITIC index weights"],
  ts_dc_index: ["Tushare 东财板块分类及涨跌家数", "Tushare Eastmoney sector breadth"],
  ts_dc_member: ["Tushare 东财板块成分", "Tushare Eastmoney sector constituents"],
  ts_dc_daily: ["Tushare 东财板块日线", "Tushare Eastmoney sector bars"],
  ts_ths_daily: ["Tushare 同花顺板块日线", "Tushare THS sector bars"],
  ts_tdx_index: ["Tushare 通达信板块分类", "Tushare TDX sector directory"],
  ts_tdx_member: ["Tushare 通达信板块成分", "Tushare TDX sector constituents"],
  ts_tdx_daily: ["Tushare 通达信板块日线", "Tushare TDX sector bars"],
  ts_kpl_concept_cons: ["Tushare 开盘啦题材成分", "Tushare KPL theme constituents"],
  ts_margin: ["Tushare 交易所融资融券汇总", "Tushare Exchange margin totals"],
  ts_margin_detail: ["Tushare 证券融资融券明细", "Tushare Margin trading by security"],
  ts_margin_secs: ["Tushare 盘前融资融券标的", "Tushare Eligible margin securities"],
  ts_top_list: ["Tushare 龙虎榜每日统计", "Tushare Dragon and Tiger daily totals"],
  ts_moneyflow_hsgt: ["Tushare 沪深港通资金流向", "Tushare Stock Connect flows"],
  ts_moneyflow_ind_ths: ["Tushare 同花顺行业资金流向", "Tushare THS industry flows"],
  ts_moneyflow_mkt_dc: ["Tushare 东财大盘资金流向", "Tushare Eastmoney market flows"],
  ts_etf_basic: ["Tushare ETF 上市与跟踪指数", "Tushare ETF profiles"],
  ts_etf_index: ["Tushare ETF 跟踪指数名录", "Tushare ETF benchmark directory"],
  ts_index_basic: ["Tushare 指数名录（沪深及中证）", "Tushare Index directory"],
  ts_stock_basic: ["Tushare A 股上市、暂停与退市名录", "Tushare Stock directory"],
  ts_bse_mapping: ["Tushare 北交所新旧证券代码", "Tushare Beijing exchange code mapping"],
  ts_stock_company: ["Tushare 上市公司资料", "Tushare Company profiles"],
  ts_index_classify: ["Tushare 申万行业分类（2021 版）", "Tushare Shenwan industry classification"],
  ts_ths_index: ["Tushare 同花顺板块名录", "Tushare THS sector directory"],
  ts_index_member_all: ["Tushare 申万行业成员及进出日期", "Tushare Shenwan industry constituents"],
  ts_ci_index_member: ["Tushare 中信行业成员及进出日期", "Tushare CITIC industry constituents"],
  ts_fund_nav: ["Tushare 场内基金净值", "Tushare Fund net asset values"],
  ts_index_daily: ["Tushare 指定指数日线", "Tushare Daily index bars"],
  ts_index_weight: ["Tushare 指定指数成分与权重", "Tushare Index constituents and weights"],
  ts_trade_cal: ["Tushare 沪深交易日历", "Tushare Exchange calendars"],
  ts_st: ["Tushare 风险警示实施记录", "Tushare Risk warning events"],
  ts_new_share: ["Tushare 新股申购", "Tushare Initial public offerings"],
  ts_dividend: ["Tushare 分红送股公告", "Tushare Dividends and stock distributions"],
  ts_major_news: ["Tushare 长篇新闻目录", "Tushare News article index"],
  ts_cctv_news: ["Tushare 新闻联播目录", "Tushare CCTV news index"],
  ts_monetary_policy: ["Tushare 央行货币政策执行报告", "Tushare PBOC monetary policy reports"],
  ts_etf_bs_sh_detail: ["Tushare 沪市 ETF 申赎参数", "Tushare Shanghai ETF creation and redemption terms"],
  ts_etf_bs_sz_detail: ["Tushare 深市 ETF 申赎参数", "Tushare Shenzhen ETF creation and redemption terms"],
  ts_fund_portfolio: ["Tushare 基金披露持仓", "Tushare Disclosed fund holdings"],
  ts_fund_div: ["Tushare 基金分红公告", "Tushare Fund distributions"],
  ts_fund_share: ["Tushare 基金份额", "Tushare Fund shares outstanding"],
  ts_fund_basic: ["Tushare 公募基金名录", "Tushare Fund directory"],
  ts_fund_company: ["Tushare 基金管理人名录", "Tushare Fund management companies"],
  ts_fund_manager: ["Tushare 基金经理任职公告", "Tushare Fund managers"],
  ts_mkt_idx_bmk: ["Tushare 基金业绩基准名录", "Tushare Fund benchmarks"],
  ts_csrc_fund_new: ["Tushare 新发基金申报记录", "Tushare Fund launch applications"],
  ts_top_inst: ["Tushare 龙虎榜机构交易明细", "Tushare Institutional trades on the Dragon and Tiger list"],
  ts_moneyflow_cnt_ths: ["Tushare 同花顺概念板块资金流向", "Tushare THS sector flows"],
  ts_block_trade: ["Tushare 股票大宗交易", "Tushare Equity block trades"],
  ts_slb_sec: ["Tushare 转融券交易汇总（历史）", "Tushare Securities refinancing totals (discontinued)"],
  ts_slb_len: ["Tushare 转融资交易汇总", "Tushare Margin refinancing totals"],
  ts_slb_sec_detail: ["Tushare 转融券交易明细（历史）", "Tushare Securities refinancing details (discontinued)"],
  ts_slb_len_mm: ["Tushare 做市借券交易汇总（历史）", "Tushare Market maker stock loans (discontinued)"],
  ts_cyq_chips: ["Tushare 个股筹码分布", "Tushare Daily cost distribution"],
  ts_stk_account: ["Tushare 股票周度开户统计（历史）", "Tushare Brokerage account openings (discontinued)"],
  ts_stk_ah_comparison: ["Tushare AH 股比价", "Tushare A- and H-share price comparison"],
  ts_broker_recommend: ["Tushare 券商月度金股", "Tushare Monthly broker stock picks"],
  ts_express: ["Tushare 业绩快报", "Tushare Preliminary earnings"],
  ts_income: ["Tushare 利润表", "Tushare Income statements"],
  ts_balancesheet: ["Tushare 资产负债表", "Tushare Balance sheets"],
  ts_cashflow: ["Tushare 现金流量表", "Tushare Cash flow statements"],
  ts_fina_indicator: ["Tushare 财务指标", "Tushare Financial indicators"],
  ts_top10_holders: ["Tushare 前十大股东", "Tushare Top ten shareholders"],
  ts_top10_floatholders: ["Tushare 前十大流通股东", "Tushare Top ten tradable shareholders"],
  ts_share_float: ["Tushare 限售股解禁公告", "Tushare Restricted share releases"],
  ts_stk_holdernumber: ["Tushare 股东人数公告", "Tushare Shareholder counts"],
  ts_stk_seasoned: ["Tushare 增发进展公告", "Tushare Follow-on stock offerings"],
  ts_income_vip: ["Tushare 利润表（季度批量）", "Tushare Quarterly income statements"],
  ts_balancesheet_vip: ["Tushare 资产负债表（季度批量）", "Tushare Quarterly balance sheets"],
  ts_cashflow_vip: ["Tushare 现金流量表（季度批量）", "Tushare Quarterly cash flow statements"],
  ts_express_vip: ["Tushare 业绩快报（季度批量）", "Tushare Quarterly preliminary earnings"],
  ts_forecast_vip: ["Tushare 业绩预告（季度批量）", "Tushare Quarterly earnings forecasts"],
  ts_fina_mainbz: ["Tushare 主营业务构成", "Tushare Revenue by business segment"],
  ts_cn_schedule: ["Tushare 中国经济数据发布日程", "Tushare Chinese economic release calendar"],
  ts_cn_gdp: ["Tushare 国内生产总值（季度）", "Tushare China GDP"],
  ts_cn_cpi: ["Tushare 居民消费价格指数", "Tushare China CPI"],
  ts_cn_ppi: ["Tushare 工业生产者出厂价格指数", "Tushare China PPI"],
  ts_cn_m: ["Tushare 货币供应量", "Tushare China monthly money supply"],
  ts_sf_month: ["Tushare 社会融资规模增量与存量", "Tushare Monthly aggregate financing"],
  ts_cn_pmi: ["Tushare 中国采购经理指数", "Tushare China PMI"],
  ts_shibor: ["Tushare 上海银行间同业拆放利率", "Tushare Shibor rates"],
  ts_shibor_quote: ["Tushare 上海银行间拆放利率银行报价", "Tushare Shibor quotes"],
  ts_shibor_lpr: ["Tushare 贷款市场报价利率", "Tushare Loan prime rates"],
  ts_hibor: ["Tushare 香港银行同业拆息", "Tushare Hibor rates"],
  ts_wz_index: ["Tushare 温州民间借贷利率（历史）", "Tushare Wenzhou private lending rates"],
  ts_eco_cal: ["Tushare 全球财经事件日历", "Tushare Global economic calendar"],
  ts_index_global: ["Tushare 国际主要指数", "Tushare Global benchmark indices"],
  ts_vix_index: ["Tushare 美股恐慌指数", "Tushare VIX daily levels"],
  ts_fx_midrate: ["Tushare 人民币汇率中间价", "Tushare Renminbi central parity rates"],
  ts_fx_obasic: ["Tushare 海外外汇品种名录", "Tushare Foreign exchange instruments"],
  ts_fx_daily: ["Tushare 海外外汇日线（GMT）", "Tushare Foreign exchange daily bars"],
  ts_fx_reserves: ["Tushare 外汇储备", "Tushare Foreign exchange reserves"],
  ts_gold_reserves: ["Tushare 黄金储备", "Tushare Gold reserves"],
  ts_sdr_reserves: ["Tushare 特别提款权", "Tushare Special drawing rights"],
  ts_us_pce: ["Tushare 美国核心个人消费支出价格指数", "Tushare US core PCE price index"],
  ts_us_ppi: ["Tushare 美国生产者价格指数", "Tushare US producer price index"],
  ts_us_tbr: ["Tushare 美国短期国债利率", "Tushare US Treasury bill rates"],
  ts_us_tltr: ["Tushare 美国长期国债利率", "Tushare US Treasury long-term rates"],
  ts_us_trltr: ["Tushare 美国实际长期国债利率均值", "Tushare US Treasury average long-term real rates"],
  ts_us_trycr: ["Tushare 美国国债实际收益率曲线", "Tushare US Treasury real yield curve"],
  ts_us_tycr: ["Tushare 美国国债收益率曲线", "Tushare US Treasury yield curve"],
  ts_us_bp: ["Tushare 美国建筑许可", "Tushare US building permits"],
  ts_us_hs: ["Tushare 美国新屋开工", "Tushare US housing starts"],
  ts_us_job_offers: ["Tushare 美国职位空缺与劳动力流动", "Tushare US job openings and labor turnover"],
  ts_us_unemployment: ["Tushare 美国劳工统计局就业数据", "Tushare US unemployment statistics"],
  ts_us_pmi: ["Tushare 美国采购经理指数", "Tushare US PMI"],
  ts_stk_trend_kofia: ["Tushare 韩国股市趋势", "Tushare Korean equity market trends"],
  ts_hk_basic: ["Tushare 港股证券名录", "Tushare Hong Kong stock directory"],
  ts_hk_cashflow: ["Tushare 港股现金流量表", "Tushare Hong Kong cash flow statements"],
  ts_hk_daily: ["Tushare 港股日线", "Tushare Hong Kong stock daily bars"],
  ts_hk_fina_indicator: ["Tushare 港股财务指标", "Tushare Hong Kong financial indicators"],
  ts_hk_tradecal: ["Tushare 港股交易日历", "Tushare Hong Kong trading calendar"],
  ts_us_basic: ["Tushare 美股证券名录", "Tushare US stock directory"],
  ts_us_daily: ["Tushare 美股未复权行情及估值", "Tushare US stock daily bars"],
  ts_us_daily_adj: ["Tushare 美股复权日线", "Tushare Adjusted US stock daily bars"],
  ts_us_etf_basic: ["Tushare 美股 ETF 名录", "Tushare US ETF directory"],
  ts_us_income: ["Tushare 美股利润表", "Tushare US income statements"],
  ts_us_tradecal: ["Tushare 美股交易日历", "Tushare US trading calendar"],
  ts_bc_bestotcqt: ["Tushare 柜台债券最优报价", "Tushare Best over-the-counter bond quotes"],
  ts_bc_otcqt: ["Tushare 柜台债券分机构报价", "Tushare Over-the-counter bond quotes"],
  ts_bond_blk: ["Tushare 债券大宗交易汇总", "Tushare Bond block trades"],
  ts_bond_blk_detail: ["Tushare 债券大宗交易明细", "Tushare Bond block trade details"],
  ts_cb_factor_pro: ["Tushare 可转债行情与技术指标", "Tushare Convertible bond technical indicators"],
  ts_cb_rating: ["Tushare 可转债评级记录快照", "Tushare Convertible bond ratings"],
  ts_repo_daily: ["Tushare 债券回购日行情", "Tushare Daily bond repo quotes"],
  ts_top10_cb_holders: ["Tushare 可转债十大持有人", "Tushare Top ten convertible bond holders"],
  ts_ft_limit: ["Tushare 期货合约涨跌停", "Tushare Futures price limits"],
  ts_fut_adjfactor: ["Tushare 期货复权因子", "Tushare Futures adjustment factors"],
  ts_fut_basic: ["Tushare 期货合约名录", "Tushare Futures contract directory"],
  ts_fut_daily: ["Tushare 期货日行情", "Tushare Futures daily bars"],
  ts_fut_daily_adj: ["Tushare 期货复权日行情", "Tushare Adjusted futures daily bars"],
  ts_fut_inv_weekly: ["Tushare 期货库存周报", "Tushare Weekly futures exchange inventories"],
  ts_fut_mapping: ["Tushare 期货连续合约映射", "Tushare Continuous futures mappings"],
  ts_fut_settle: ["Tushare 期货结算参数", "Tushare Futures settlement terms"],
  ts_fut_trade_cal: ["Tushare 期货交易日历", "Tushare Futures trading calendar"],
  ts_fut_trade_param_cfx: ["Tushare 中金所交易参数", "Tushare CFFEX trading parameters"],
  ts_fut_trade_param_dce: ["Tushare 大商所交易参数", "Tushare DCE trading parameters"],
  ts_fut_trade_param_gfe: ["Tushare 广期所交易参数", "Tushare GFEX trading parameters"],
  ts_fut_weekly_detail: ["Tushare 期货主要品种交易周报", "Tushare Futures weekly reports"],
  ts_fut_weekly_monthly: ["Tushare 期货周月行情（按交易日观察）", "Tushare Futures weekly and monthly bars"],
  ts_fut_wsr: ["Tushare 期货仓单日报", "Tushare Daily warehouse receipts"],
  ts_sge_basic: ["Tushare 上海黄金交易所品种名录", "Tushare Shanghai Gold Exchange instruments"],
  ts_sge_daily: ["Tushare 上海黄金交易所现货日行情", "Tushare Shanghai Gold Exchange daily bars"],
  ts_stk_mins: ["Tushare A 股历史分钟线", "Tushare Historical stock minute bars"],
  ts_etf_mins: ["Tushare ETF 历史分钟线", "Tushare Historical ETF minute bars"],
  ts_idx_mins: ["Tushare 指数历史分钟线", "Tushare Historical index minute bars"],
  ts_sw_mins: ["Tushare 申万行业历史分钟线", "Tushare Historical Shenwan minute bars"],
  ts_stk_auction_o: ["Tushare 股票开盘集合竞价", "Tushare Opening stock auctions"],
  ts_stk_auction_c: ["Tushare 股票收盘集合竞价", "Tushare Closing stock auctions"],
  ts_stk_auction: ["Tushare 股票开盘竞价成交", "Tushare Current opening stock auctions"],
  ts_etf_auction: ["Tushare ETF 集合竞价", "Tushare Current ETF auctions"],
  ts_weekly: ["Tushare 股票周线", "Tushare Stock weekly bars"],
  ts_monthly: ["Tushare 股票月线", "Tushare Stock monthly bars"],
  ts_stk_weekly_monthly: ["Tushare 股票滚动周月线", "Tushare Daily updates to stock weekly and monthly bars"],
  ts_stk_week_month_adj: ["Tushare 股票复权滚动周月线", "Tushare Adjusted stock weekly and monthly bars"],
  ts_index_weekly: ["Tushare 指数周线", "Tushare Index weekly bars"],
  ts_index_monthly: ["Tushare 指数月线", "Tushare Index monthly bars"],
  ts_bak_daily: ["Tushare 股票备用行情", "Tushare Alternative stock daily bars"],
  ts_stk_nineturn: ["Tushare 神奇九转日频计数", "Tushare Nine-turn stock indicators"],
  ts_stk_factor: ["Tushare 股票技术因子", "Tushare Stock technical indicators"],
  ts_stk_factor_pro: ["Tushare 股票技术因子专业版", "Tushare Advanced stock technical indicators"],
  ts_idx_factor_pro: ["Tushare 指数技术因子专业版", "Tushare Advanced index technical indicators"],
  ts_fintech_award: ["Tushare 金融科技发展奖", "Tushare Financial technology awards"],
  ts_rt_etf_k: ["Tushare ETF 实时日线", "Tushare Live ETF daily bars"],
  ts_rt_etf_min: ["Tushare ETF 实时分钟线", "Tushare Live ETF minute bars"],
  ts_rt_etf_min_daily: ["Tushare ETF 当日累计分钟线", "Tushare Intraday ETF minute history"],
  ts_rt_etf_sz_iopv: ["Tushare 深市 ETF 实时参考净值", "Tushare Shenzhen ETF indicative values"],
  ts_rt_sw_k: ["Tushare 申万行业实时行情", "Tushare Live Shenwan industry bars"],
  ts_rt_k: ["Tushare A 股实时日线", "Tushare Live stock daily bars"],
  ts_rt_min: ["Tushare A 股实时分钟线", "Tushare Live stock minute bars"],
  ts_rt_min_daily: ["Tushare A 股当日累计分钟线", "Tushare Intraday stock minute history"],
  ts_stock_st: ["Tushare 每日风险警示股票名单", "Tushare Daily risk warning list"],
  ts_bak_basic: ["Tushare 历史股票基本资料", "Tushare Historical stock profiles"],
  trading_calendar: ["交易日历", "Trading calendar"],
  trading_status: ["交易状态", "Trading status"],
  daily_bars: ["日线", "Daily bars"],
  index_bars: ["指数行情", "Index bars"],
  minute_bars: ["1 分钟线", "1-minute bars"],
  minute_bars_5m: ["5 分钟线", "5-minute bars"],
  minute_bars_15m: ["15 分钟线", "15-minute bars"],
  minute_bars_30m: ["30 分钟线", "30-minute bars"],
  minute_bars_60m: ["60 分钟线", "60-minute bars"],
  trade_ticks: ["分笔", "Trade ticks"],
  quote_snapshots: ["盘中快照", "Quote snapshots"],
  adj_factors: ["复权因子", "Adjustment factors"],
  delisting_events: ["退市事件", "Delisting events"],
  delisting_evidence: ["退市证据", "Delisting evidence"],
  cell_decisions: ["订正记录", "Correction log"],
  corporate_actions: ["公司行为", "Corporate actions"],
  announcement_index: ["公告索引", "Announcements"],
  earnings_disclosure_schedule: ["预约披露", "Earnings schedule"],
  financial_statement_items: ["财务报表", "Financial statements"],
  valuation_metrics: ["估值指标", "Valuation"],
  analyst_consensus: ["一致预期", "Analyst consensus"],
  share_structure: ["股本结构", "Share structure"],
  shareholder_counts: ["股东户数", "Shareholder counts"],
  top_holders: ["十大股东", "Top holders"],
  fund_flow: ["资金流向", "Fund flow"],
  fund_flow_ths: ["同花顺资金流", "THS fund flow"],
  margin_trading: ["融资融券", "Margin trading"],
  etf_shares: ["ETF 份额", "ETF shares"],
  northbound_holdings: ["北向持股", "Northbound holdings"],
  northbound_flows: ["北向资金", "Northbound flows"],
  dragon_tiger: ["龙虎榜", "Dragon-tiger list"],
  block_trades: ["大宗交易", "Block trades"],
  institutional_holdings: ["机构持仓", "Institutional holdings"],
  sector_members: ["板块成分", "Sector members"],
  index_constituents: ["指数成分", "Index constituents"],
  industry_members: ["行业分类", "Industry members"],
  industry_index: ["行业指数", "Industry index"],
  macro_indicators: ["宏观指标", "Macro indicators"],
  market_breadth: ["市场宽度", "Market breadth"],
  sentiment_scores: ["情绪得分", "Sentiment"],
  hot_rank: ["人气榜", "Hot rank"],
  sector_bars: ["板块行情", "Sector bars"],
  sector_fund_flow: ["板块资金流", "Sector fund flow"],
  sector_fund_flow_ths: ["同花顺板块资金", "THS sector flow"],
  news_headlines: ["新闻标题", "News headlines"],
  flash_news_wire: ["快讯", "Flash news"],
  economic_calendar: ["财经日历", "Economic calendar"],
  economic_events: ["财经事件", "Economic events"],
  market_holidays: ["交易所休市", "Market holidays"],
  share_unlock_schedule: ["限售解禁", "Share unlocks"],
  regulatory_events: ["监管事件", "Regulatory events"],
  commodity_bars: ["商品主连", "Commodity bars"],
  futures_contracts: ["期货合约", "Futures contracts"],
  option_contracts: ["期权合约", "Option contracts"],
  futures_bars: ["期货日线", "Futures bars"],
  option_bars: ["期权日线", "Option bars"],
  futures_continuous: ["期货连续", "Continuous futures"],
  option_greeks: ["期权希腊值", "Option greeks"],
  name_history: ["证券名称史", "Name history"],
  limit_prices: ["涨跌停价", "Limit prices"],
  limit_events: ["涨跌停与炸板", "Limit events"],
  limit_ladder: ["连板天梯", "Limit-up ladder"],
  kpl_limit_ups: ["开盘啦涨停榜", "KPL limit-ups"],
  strongest_sectors: ["最强板块", "Strongest sectors"],
  popularity_ranks: ["同花顺东财人气榜", "Popularity ranks"],
  chip_distribution: ["筹码分布", "Chip distribution"],
  fund_flow_tushare: ["Tushare 资金流", "Tushare fund flow"],
  fund_flow_ths_tushare: ["同花顺分单资金流", "THS order-size flow"],
  hot_money_traders: ["游资名录", "Hot-money traders"],
  hot_money_trades: ["游资交易", "Hot-money trades"],
  northbound_top10: ["沪深股通十大成交", "Northbound top 10"],
  holder_trades: ["股东增减持", "Holder trades"],
  share_repurchases: ["股份回购", "Share repurchases"],
  pledge_stats: ["股权质押统计", "Pledge statistics"],
  earnings_forecasts: ["业绩预告", "Earnings forecasts"],
  broker_forecasts: ["卖方盈利预测", "Broker forecasts"],
  business_segments: ["主营构成", "Business segments"],
  executives: ["董监高", "Executives"],
  executive_compensation: ["董监高薪酬持股", "Executive compensation"],
  investor_qa: ["互动问答", "Investor Q&A"],
  investor_visits: ["机构调研", "Investor visits"],
  convertible_bonds: ["可转债条款", "Convertible bonds"],
  convertible_bond_bars: ["可转债日线", "Convertible bond bars"],
  convertible_bond_calls: ["可转债赎回", "Convertible bond calls"],
  convertible_bond_conversions: ["可转债转股", "Convertible bond conversions"],
  convertible_bond_coupons: ["可转债票息", "Convertible bond coupons"],
  futures_member_positions: ["期货会员持仓", "Futures member positions"],
  stock_news: ["个股新闻", "Stock news"],
  research_reports: ["研究报告", "Research reports"],
};

const TIERS = {
  L0: ["基础参考", "Reference"],
  L1: ["行情", "Prices"],
  L2: ["公司事件", "Corporate events"],
  L3: ["基本面", "Fundamentals"],
  L4: ["资金面", "Capital flows"],
  L5: ["结构行业", "Industry structure"],
  L6: ["宏观", "Macro"],
  L7: ["舆情 / 轮动", "Sentiment"],
  L8: ["风险合规", "Risk and compliance"],
  L9: ["衍生品", "Derivatives"],
};

const HISTORY = {
  by_date: ["按日可补", "By date"],
  snapshot_with_backfill: ["快照，可回填", "Snapshot with backfill"],
  snapshot_only: ["仅快照", "Snapshot only"],
  derived: ["派生", "Derived"],
};

const GRAIN = {
  day: ["日", "Day"],
  month: ["月", "Month"],
  quarter: ["季", "Quarter"],
  year: ["年", "Year"],
  merge: ["单文件", "Single file"],
};

const STATUS = {
  fresh: ["最新", "Fresh"],
  stale: ["落后", "Stale"],
  empty: ["空", "Empty"],
  "n/a": ["不按日更判定", "Not judged daily"],
  none: ["暂无数据", "No data yet"],
  retired: ["源已停更", "Source retired"],
  sample: ["样例数据", "Sample data"],
  success: ["成功", "Success"],
  running: ["运行中", "Running"],
  failed: ["失败", "Failed"],
  error: ["错误", "Error"],
  warning: ["警告", "Warning"],
  degraded: ["未取全", "Incomplete"],
  interrupted: ["中断", "Interrupted"],
  info: ["信息", "Info"],
};

const MODES = {
  只读: ["只读", "Read only"],
  首次配置: ["首次配置", "First-time setup"],
  远程浏览: ["远程浏览", "Remote view"],
  可发起取数: ["可发起取数", "Can start jobs"],
};

function pair(table, key) {
  const row = table[key];
  return row ? tr(row[0], row[1]) : "";
}

export function datasetIds() {
  return Object.keys(DATASETS);
}

export function ds(id) {
  const name = pair(DATASETS, id);
  return name || String(id ?? "");
}

export function dsSearch(id) {
  const row = DATASETS[id];
  return row ? `${id} ${row[0]} ${row[1]}` : String(id ?? "");
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"]/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]));
}

export function dsMarkup(id) {
  const code = String(id ?? "");
  const name = ds(code);
  if (!code || name === code) return `<span class="ds-label"><span class="ds-title">${escapeHtml(name)}</span></span>`;
  return `<span class="ds-label"><span class="ds-title">${escapeHtml(name)}</span><span class="ds-id">${escapeHtml(code)}</span></span>`;
}

export function dsWithCode(id) {
  const name = ds(id);
  if (!name || name === id) return String(id ?? "");
  return lang === "en" ? `${name} (${id})` : `${name}（${id}）`;
}

export function tierText(code, fallback = "") {
  return pair(TIERS, code) || fallback || String(code ?? "");
}

export function historyText(mode) {
  return pair(HISTORY, mode) || String(mode ?? "");
}

export function grainText(value) {
  if (!value) return pair(GRAIN, "merge");
  return pair(GRAIN, value) || String(value);
}

export function statusText(status) {
  return pair(STATUS, status) || String(status ?? "");
}

/** A dataset's status word: one the daily gate does not judge says first whether it holds anything. */
export function datasetStatus(d) {
  return (d.freshness === "n/a" || d.freshness === "empty") && d.has_data === false ? "none" : d.freshness;
}

export function modeLabel(label) {
  return pair(MODES, label) || String(label ?? "");
}

export function choiceLabel(field, choice) {
  // `name` is the derive target, which is a dataset for everything but the
  // mapping tables; dsWithCode leaves those as their bare code.
  if (field === "dataset" || field === "datasets" || field === "name") return dsWithCode(choice);
  if (field === "pack") {
    const packs = { market: tr("行情", "Market"), fundamentals: tr("基本面", "Fundamentals"), universe: tr("股票池", "Universe") };
    if (packs[choice]) return packs[choice];
  }
  return String(choice ?? "");
}
