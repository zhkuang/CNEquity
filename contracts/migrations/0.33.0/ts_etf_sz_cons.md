# ts_etf_sz_cons

## Change

New Shenzhen ETF creation and redemption baskets from Tushare, keyed by
`(trade_date, ts_code, con_code)`. Creation and redemption substitution
amounts are stored separately in `sub_cc` and `red_cc`, both in yuan.

## Migration

No conversion is needed. Backfill the Shenzhen baskets by trading session.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
