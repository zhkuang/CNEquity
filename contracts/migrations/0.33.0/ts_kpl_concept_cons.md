# ts_kpl_concept_cons

## Change

New optional table for Tushare KPL theme constituents, keyed by
`(ts_code, trade_date, con_code)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
