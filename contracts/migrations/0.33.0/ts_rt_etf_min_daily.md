# ts_rt_etf_min_daily

## Change

New optional Tushare table for Intraday ETF minute history.
The primary key is `(as_of_date, ts_code, freq, trade_time)`.

## Migration

No conversion is needed. Collect observations from the current date onward. Do not use the current snapshot to populate earlier dates.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
