# ts_broker_recommend

## Change

New optional Tushare table for Monthly broker stock picks.
The primary key is `(period_end, broker, ts_code)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `period_end` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
