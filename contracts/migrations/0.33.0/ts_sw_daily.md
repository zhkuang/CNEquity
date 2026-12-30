# ts_sw_daily

## Change

New optional table for Tushare Shenwan industry bars, keyed by
`(ts_code, trade_date)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
