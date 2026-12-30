# ts_bc_otcqt

## Change

New optional Tushare table for Over-the-counter bond quotes.
The primary key is `(trade_date, ts_code, row_id)`.
Keep the provider’s quote time (`qt_time`) as reported. Bid and ask yields to maturity (`buy_yield`, `sell_yield`) are in percent.

## Migration

No conversion is needed. For a fresh installation, backfill by trade date. If a pre-release lake already contains the earlier price-only schema, rebuild the affected partitions separately before switching readers. Additional quote fields may change row identifiers.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
