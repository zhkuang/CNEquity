# ts_stock_hsgt

## Change

New optional table for Tushare Stock Connect securities, keyed by
`(ts_code, trade_date, type)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
