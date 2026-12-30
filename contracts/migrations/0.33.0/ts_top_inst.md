# ts_top_inst

## Change

New optional Tushare table for Institutional trades on the Dragon and Tiger list.
The primary key is `(trade_date, ts_code, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
