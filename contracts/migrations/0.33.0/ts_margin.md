# ts_margin

## Change

New optional table for Tushare Exchange margin totals, keyed by
`(exchange_id, trade_date)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
