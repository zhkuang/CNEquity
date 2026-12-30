# ts_anns_d

## Change

New Tushare issuer announcements keyed by `(event_date, event_id)`.
The Beijing calendar date, security code and URL identify a document association.
Funds and bonds are retained. The UTC publication time is null for missing
or placeholder values and cannot establish first visibility.

## Migration

No conversion is needed. Backfill calendar dates independently of the CNInfo
`announcement_index`. A link can point to a detail page or a document.

## Rollback

Version 0.32.0 ignores the new table. Its partitions remain on disk.
