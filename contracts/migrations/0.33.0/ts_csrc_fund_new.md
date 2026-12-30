# ts_csrc_fund_new

## Change

New optional Tushare table for Fund launch applications.
The primary key is `(report_date, company, fund_name, row_id)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `report_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
