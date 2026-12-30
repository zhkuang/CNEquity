# ts_etf_bs_sh_detail

## Change

New optional Tushare table for Shanghai ETF creation and redemption terms.
The primary key is `(trade_date, ts_code)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `trade_date` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
