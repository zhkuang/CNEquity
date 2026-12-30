# ts_us_job_offers

## Change

New optional Tushare table for US job openings and labor turnover.
The primary key is `(ts_date, category, unit)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `ts_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
