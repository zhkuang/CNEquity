# ts_cashflow_vip

## Change

New optional Tushare table for Quarterly cash flow statements.
The primary key is `(end_date, ts_code, row_id)`.

## Migration

No conversion is needed. Keep the reporting period separate from the disclosure date. Do not infer publication time from a period end.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
