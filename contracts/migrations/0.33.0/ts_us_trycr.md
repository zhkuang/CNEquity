# ts_us_trycr

## Change

New optional Tushare table for US Treasury real yield curve.
The primary key is `(date)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
