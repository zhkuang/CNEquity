# ts_fintech_award

## Change

New optional Tushare table for Financial technology awards.
The primary key is `(period_end, seq_no, project_name)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `period_end` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
