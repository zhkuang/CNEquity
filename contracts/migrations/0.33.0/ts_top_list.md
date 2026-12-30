# ts_top_list

## Change

New optional table for Tushare Dragon and Tiger daily totals, keyed by
`(ts_code, trade_date, reason)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
