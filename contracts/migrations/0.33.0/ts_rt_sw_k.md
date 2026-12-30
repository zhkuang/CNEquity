# ts_rt_sw_k

## Change

New optional Tushare table for Live Shenwan industry bars.
The primary key is `(as_of_date, ts_code, trade_time)`.

## Migration

No conversion is needed. Collect observations from the current date onward. Do not use the current snapshot to populate earlier dates.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
