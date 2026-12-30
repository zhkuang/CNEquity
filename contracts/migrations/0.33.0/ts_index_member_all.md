# ts_index_member_all

## Change

New optional table for Tushare Shenwan industry constituents, keyed by
`(as_of_date, ts_code, l3_code, in_date)`.
The observation date records when this snapshot was collected.

## Migration

No conversion is needed. Start collecting current snapshots. Do not backdate the directory or infer past membership from its latest rows.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
