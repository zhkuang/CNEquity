# ts_ci_index_weight_d

## Change

New optional table for Tushare Daily CITIC index weights, keyed by
`(ts_code, trade_date, con_code, index_type)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
