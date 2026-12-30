# ts_moneyflow_mkt_dc

## Change

New optional table for Tushare Eastmoney market flows, keyed by
`(trade_date)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
