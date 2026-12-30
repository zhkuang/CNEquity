# ts_trade_cal

## Change

New optional table for Tushare Exchange calendars, keyed by
`(exchange, cal_date)`.

## Migration

No conversion is needed. Backfill separately by `cal_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
