# ts_cn_schedule

## Change

New optional Tushare table for Chinese economic release calendar.
The primary key is `(period_end, publish_date, title)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `period_end` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
