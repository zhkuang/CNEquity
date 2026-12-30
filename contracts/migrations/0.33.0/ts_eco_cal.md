# ts_eco_cal

## Change

New optional Tushare table for Global economic calendar.
The primary key is `(date, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
