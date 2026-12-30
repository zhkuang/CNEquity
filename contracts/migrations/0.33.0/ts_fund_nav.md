# ts_fund_nav

## Change

New optional table for Tushare Fund net asset values, keyed by
`(ts_code, nav_date, ann_date)`.
The valuation date and the announcement date are separate.

## Migration

No conversion is needed. Backfill separately by `nav_date`.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
