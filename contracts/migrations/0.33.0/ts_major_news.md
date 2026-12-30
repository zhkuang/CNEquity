# ts_major_news

## Change

New optional table for Tushare News article index, keyed by
`(event_date, event_id)`.
Stores title, publisher and publication time, without article bodies.

## Migration

No conversion is needed. Backfill by Beijing calendar date.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
