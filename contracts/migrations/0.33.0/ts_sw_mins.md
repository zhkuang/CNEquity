# ts_sw_mins

## Change

New optional Tushare table for Historical Shenwan minute bars.
The primary key is `(trade_date, ts_code, freq, trade_time)`.

## Migration

No conversion is needed. Backfill by the selected instrument and interval. Keep different bar frequencies separate.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
