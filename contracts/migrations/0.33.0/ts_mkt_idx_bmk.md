# ts_mkt_idx_bmk

## Change

New optional Tushare table for Fund benchmarks.
The primary key is `(as_of_date, ts_code, row_id)`.

## Migration

No conversion is needed. Collect observations from the current date onward. Do not use the current snapshot to populate earlier dates.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
