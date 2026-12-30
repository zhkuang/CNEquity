# ts_dc_member

## Change

New optional table for Tushare Eastmoney sector constituents, keyed by
`(ts_code, trade_date, con_code)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
