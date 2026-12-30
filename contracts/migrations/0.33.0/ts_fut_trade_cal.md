# ts_fut_trade_cal

## Change

New optional Tushare table for Futures trading calendar.
The primary key is `(cal_date, exchange)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `cal_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
