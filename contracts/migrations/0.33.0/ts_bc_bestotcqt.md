# ts_bc_bestotcqt

## Change

New optional Tushare table for Best over-the-counter bond quotes.
The primary key is `(trade_date, ts_code, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
