# ts_stock_st

## Change

New optional Tushare table for Daily risk warning list.
The primary key is `(ts_code, trade_date, type)`.

## Migration

No conversion is needed. Store only reported risk warnings. Missing symbols or dates do not establish normal status. Keep the native trading status repair separate.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
