# ts_npr

## Change

New Tushare policy notices keyed by `(event_date, event_id)`.
The date follows the Beijing calendar. `published_at` stores the reported UTC
instant when known and does not establish first visibility. The original HTML
and document URL can both be null.

## Migration

No conversion is needed. Backfill calendar dates. Missing HTML does not
prevent a notice from entering the index. Adding text preserves the event ID.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
