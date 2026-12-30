# ts_idx_anns

## Change

New Tushare index announcements keyed by `(event_date, event_id)`.
The date follows the Beijing calendar. Announcement dates and index changes
can have different effective dates. The feed supplies no time of day, so
`published_at` is null and first visibility is unknown.

## Migration

No conversion is needed. Backfill by announcement date and keep the index
publisher in `publisher` alongside the Tushare source label.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
