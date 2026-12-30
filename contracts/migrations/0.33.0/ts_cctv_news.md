# ts_cctv_news

## Change

New optional table for Tushare CCTV news index, keyed by
`(event_date, event_id)`.
Stores broadcast dates and segment titles. It supplies no intraday timestamps.

## Migration

No conversion is needed. Backfill by Beijing calendar date.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
