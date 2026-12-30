# ts_adj_factor

## Change

New optional table for Tushare A-share adjustment factors, keyed by
`(ts_code, trade_date)`.
Preserve reported adjustment factors alongside unadjusted prices.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
