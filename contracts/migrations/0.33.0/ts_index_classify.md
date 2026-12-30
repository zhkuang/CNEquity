# ts_index_classify

## Change

New optional table for Tushare Shenwan industry classification, keyed by
`(as_of_date, src, index_code)`.
The observation date records when this snapshot was collected.

## Migration

No conversion is needed. Start collecting current snapshots. Do not backdate the directory or infer past membership from its latest rows.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
