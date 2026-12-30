# ts_etf_sh_cons

## Change

New Shanghai ETF creation and redemption baskets from Tushare, keyed by
`(trade_date, ts_code, con_code)`. The single cash substitution amount
in `sca` is in yuan.

## Migration

No conversion is needed. Backfill the Shanghai baskets by trading session.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
