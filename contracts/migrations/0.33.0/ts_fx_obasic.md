# ts_fx_obasic

## Change

New optional Tushare table for Foreign exchange instruments.
The primary key is `(as_of_date, ts_code)`.

## Migration

No conversion is needed. Collect observations from the current date onward. Do not use the current snapshot to populate earlier dates.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
