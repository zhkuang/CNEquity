# ts_us_unemployment

## Change

New optional Tushare table for US unemployment statistics.
The primary key is `(trade_date, category, unit, frequency)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
