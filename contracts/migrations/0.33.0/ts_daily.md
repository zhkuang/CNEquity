# ts_daily

## Change

New optional table for Tushare Unadjusted A-share daily bars, keyed by
`(ts_code, trade_date)`.
Prices are unadjusted. Volume is in lots and turnover is in thousands of yuan.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
