# ts_suspend_d

## Change

New optional table for Tushare Trading suspensions and resumptions, keyed by
`(ts_code, trade_date, suspend_type)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
