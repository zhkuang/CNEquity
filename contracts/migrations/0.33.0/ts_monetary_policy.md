# ts_monetary_policy

## Change

New optional table for Tushare PBOC monetary policy reports, keyed by
`(event_date, event_id)`.
Stores the report listing and links. A publication date alone cannot identify the first public timestamp.

## Migration

No conversion is needed. Backfill by Beijing calendar date.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
