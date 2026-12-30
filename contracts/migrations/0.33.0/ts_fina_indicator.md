# ts_fina_indicator

## Change

New optional Tushare table for Financial indicators.
The primary key is `(end_date, ts_code, row_id)`.

## Migration

No conversion is needed. Keep the reporting period separate from the disclosure date. Do not infer publication time from a period end.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
