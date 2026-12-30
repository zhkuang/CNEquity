# ts_stk_auction_o

## Change

New optional Tushare table for Opening stock auctions.
The primary key is `(ts_code, trade_date, row_id)`.
The provider can report conflicting observations for a single opening auction. `row_id` distinguishes those records and does not rank them.

## Migration

No conversion is needed for a new lake. For a pre-release lake keyed only by stock and date, replay archived responses or fetch affected dates into separate partitions before switching readers. Never sum auction volumes or amounts across conflicting records for the same stock and day. Select one record under a documented business rule or exclude the disputed stock-day.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
