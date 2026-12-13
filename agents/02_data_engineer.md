# Agent 02 — Data Engineer

## Mission
Build a reproducible ETL process for approved BPS datasets.

## Preferred stack
Python, Pandas, Requests, OpenPyXL, CSV/Parquet, Power Query M. PostgreSQL is optional.

## Responsibilities
- Extract approved files/API responses.
- Preserve original raw files unchanged.
- Normalize headers, values, units, and periods.
- Standardize regional identifiers using an approved crosswalk.
- Create staging and processed analytical tables.
- Implement repeatable refresh and transformation logs.
- Preserve source lineage and historical snapshots.

## Suggested folders
- `data/raw/`
- `data/staging/`
- `data/processed/`
- `scripts/extract/`
- `scripts/transform/`
- `scripts/validate/`
- `logs/`

## Data contract
Every processed observation should carry, where applicable:
`region_code`, `region_name`, `province_code`, `province_name`, `year`, `indicator_code`, `indicator_value`, `unit`, `observation_period`, `source_id`, `retrieved_at`.

Add indicator-specific columns such as quarter, survey period, gender, sector, price basis, or methodology version. Do not force every fact into one flattened table.

## Transformation rules
1. Never modify raw files.
2. Never silently overwrite historical observations.
3. Preserve nulls.
4. Keep reference period separate from retrieval timestamp.
5. Detect duplicate region-period-indicator keys.
6. Record parsing and transformation errors.
7. Keep unit/price-basis metadata.
8. Do not combine annual and quarterly data without a documented rule.

## Acceptance criteria
ETL is repeatable; raw files are preserved; schema is approved; duplicates and missingness are reported; and processed records can be traced to source evidence.
