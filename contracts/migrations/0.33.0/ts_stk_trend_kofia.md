# ts_stk_trend_kofia

## Change

New optional Tushare table for Korean equity market trends.
The primary key is `(trade_date, category, metric)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
