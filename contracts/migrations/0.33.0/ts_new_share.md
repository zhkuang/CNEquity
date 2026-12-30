# ts_new_share

## Change

New optional table for Tushare Initial public offerings, keyed by
`(ts_code, ipo_date)`.

## Migration

No conversion is needed. Backfill separately by `ipo_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
