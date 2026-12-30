# ts_hk_cashflow

## Change

New optional Tushare table for Hong Kong cash flow statements.
The primary key is `(ts_code, end_date, ind_name)`.

## Migration

No conversion is needed. Keep the reporting period separate from the disclosure date. Do not infer publication time from a period end.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
