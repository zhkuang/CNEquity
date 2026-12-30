# ts_bse_mapping

## Change

New optional table for Tushare Beijing exchange code mapping, keyed by
`(as_of_date, o_code, n_code)`.
The observation date records when this snapshot was collected.

## Migration

No conversion is needed. Start collecting current snapshots. Do not backdate the directory or infer past membership from its latest rows.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
