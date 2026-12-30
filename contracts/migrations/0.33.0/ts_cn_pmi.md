# ts_cn_pmi

## Change

New optional Tushare table for China PMI.
The primary key is `(period_end)`.

## Migration

No conversion is needed. Collect the selected coverage separately. Check the provider’s dates against the `period_end` partition before expanding coverage.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
