# ts_index_weight

## Change

New optional table for Tushare Index constituents and weights, keyed by
`(index_code, con_code, trade_date)`.
Only the configured indices are in scope.

## Migration

No conversion is needed. Backfill selected index codes. Revisit covered dates when expanding the selection.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
