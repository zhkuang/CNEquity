# ts_index_daily

## Change

New optional table for Tushare Daily index bars, keyed by
`(ts_code, trade_date)`.
Only the configured indices are in scope.

## Migration

No conversion is needed. Backfill selected index codes. Revisit covered dates when expanding the selection.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
