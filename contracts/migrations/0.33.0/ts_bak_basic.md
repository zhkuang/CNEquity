# ts_bak_basic

## Change

New optional Tushare table for Historical stock profiles.
The primary key is `(ts_code, trade_date)`.

## Migration

No conversion is needed. Backfill by trading day. Preserve the historical company name, original financial values and any additional response fields. Keep the native trading status repair separate.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
