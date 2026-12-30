# ts_fund_manager

## Change

New optional Tushare table for Fund managers.
The primary key is `(ann_date, ts_code, name, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `ann_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
