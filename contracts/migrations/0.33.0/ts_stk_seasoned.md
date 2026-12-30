# ts_stk_seasoned

## Change

New optional Tushare table for Follow-on stock offerings.
The primary key is `(ann_date, ts_code, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `ann_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
