# ts_fund_daily

## Change

New Tushare fund prices keyed by `(ts_code, trade_date)`. Volume is in lots,
turnover in thousands of yuan and percentage change in percentage points.

## Migration

No conversion is needed. Backfill this table separately from `daily_bars`.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
