# ts_dividend

## Change

New optional table for Tushare Dividends and stock distributions, keyed by
`(ts_code, ann_date, end_date, div_proc)`.
Preserve the distribution status and reporting period as announced.

## Migration

No conversion is needed. Backfill separately by `ann_date`. An empty date may be valid.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
