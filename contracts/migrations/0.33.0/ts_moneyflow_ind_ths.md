# ts_moneyflow_ind_ths

## Change

New optional table for Tushare THS industry flows, keyed by
`(ts_code, trade_date)`.

## Migration

No conversion is needed. Backfill separately by `trade_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
