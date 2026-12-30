# ts_moneyflow_hsgt

## Change

New optional table for Tushare Stock Connect flows, keyed by
`(trade_date)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
