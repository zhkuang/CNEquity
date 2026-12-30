# ts_st

## Change

New optional table for Tushare Risk warning events, keyed by
`(ts_code, imp_date, st_type)`.

## Migration

No conversion is needed. Backfill separately by `imp_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
