# ts_monthly

## Change

New optional Tushare table for Stock monthly bars.
The primary key is `(ts_code, trade_date)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
