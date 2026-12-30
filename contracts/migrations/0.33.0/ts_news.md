# ts_news

## Change

New Tushare flash news for the publishers selected in
`sources.tushare.news_sources`. Each event is keyed by `(event_date, event_id)`.
The date follows the Beijing calendar. The feed must report a publication time,
which is stored in UTC. It does not establish first visibility.

## Migration

No conversion is needed. Select the publishers and backfill calendar dates.
If the publisher list expands, revisit dates already covered by the old list.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
