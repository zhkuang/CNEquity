# ts_fina_mainbz

## Change

New optional Tushare table for Revenue by business segment.
The primary key is `(end_date, ts_code, type, bz_item, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `end_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
