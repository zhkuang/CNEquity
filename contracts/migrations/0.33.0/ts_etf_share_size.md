# ts_etf_share_size

## Change

New optional table for Tushare ETF shares and assets, keyed by
`(ts_code, trade_date)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
