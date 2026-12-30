# ts_hk_tradecal

## Change

New optional Tushare table for Hong Kong trading calendar.
The primary key is `(cal_date)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `cal_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
