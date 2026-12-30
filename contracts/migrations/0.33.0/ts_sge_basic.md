# ts_sge_basic

## Change

New optional Tushare table for Shanghai Gold Exchange instruments.
The primary key is `(as_of_date, ts_code)`.
The trading unit (`t_unit`) and price unit (`p_unit`) are numeric `float64` values in provider units.

## Migration

No conversion is needed for a new lake. For pre-release snapshots with text units, reparse archived source values as numbers and verify both fields before switching readers. Preserve original observation dates and do not backdate a new snapshot.

## Rollback

Version 0.32.0 ignores this table and leaves its partitions on disk.
