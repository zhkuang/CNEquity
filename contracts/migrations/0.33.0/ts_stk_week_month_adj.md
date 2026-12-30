# ts_stk_week_month_adj

## Change

New optional Tushare table for Adjusted stock weekly and monthly bars.
The primary key is `(ts_code, trade_date, freq)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
