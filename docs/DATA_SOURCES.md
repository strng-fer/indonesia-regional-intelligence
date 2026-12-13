# BPS Data Sources & Verification Register

## 1. Verification policy

This file is a research register, not proof that all observations are currently downloadable or complete. Agent 01 must visit the original BPS table/publication and inspect actual downloadable observations before marking a dataset `VERIFIED`.

Use these status values:
- `VERIFIED`: official source inspected and observations downloaded/inspected; coverage and definitions documented.
- `PARTIALLY_VERIFIED`: source exists but coverage, periods, or definitions are incomplete.
- `UNAVAILABLE`: no suitable official observations found for the required scope.
- `BLOCKED`: access or download problem prevents verification.

Record the table title exactly as displayed by BPS, not only a paraphrased name.

## 2. Candidate core datasets

| ID | Indicator | Candidate BPS table/publication | Candidate coverage from initial scoping | Key verification issue |
|---|---|---|---|---|
| SRC-PDRB | PDRB | PDRB triwulanan menurut lapangan usaha di kabupaten/kota | 2022–2025 identified as a lead | Confirm ADHB/ADHK, unit, quarter coverage, sectors, total and geography |
| SRC-POV-RATE | Poverty rate | Persentase penduduk miskin menurut kabupaten/kota; historical publications | 2010–2024 identified as a historical lead | Inspect actual years, March/September period, revisions, and table continuity |
| SRC-POV-COUNT | Poor population | Jumlah penduduk miskin menurut kabupaten/kota | 2025 identified as a lead | Confirm unit (often thousand people), observation period, and full geography |
| SRC-HDI | IPM | Indeks Pembangunan Manusia menurut kabupaten/kota | 2025 identified as a lead | Download historical series; check methodology and revision notes |
| SRC-TPT | TPT | TPT menurut jenis kelamin dan kabupaten/kota | 2025 identified as a lead | Inspect historical years and February/August reference period |

## 3. Starting points

Use BPS's official catalogue and the relevant BPS provincial/regency portals to locate the latest table and historical publications:

- BPS statistics tables: https://www.bps.go.id/id/statistics-table
- BPS main portal: https://www.bps.go.id/
- BPS Lampung portal: https://lampung.bps.go.id/
- BPS publications: https://www.bps.go.id/id/publication
- BPS Web API / developer resources: locate current documentation from BPS official developer portal before implementation.

The previous scoping conversation included candidate table links for quarterly PDRB, poverty, IPM, and TPT. Re-open the official table pages and capture their current exact URLs in `source_registry.csv`; do not assume a URL copied from an earlier draft remains valid.

## 4. Required source registry columns

Create `source_registry.csv` with:

- `source_id`
- `indicator_code`
- `official_table_title`
- `publisher`
- `source_url`
- `source_type` (table/publication/API/download)
- `download_url_or_method`
- `retrieved_at`
- `reference_period_start`
- `reference_period_end`
- `geographic_level`
- `geographic_coverage`
- `unit`
- `methodology_notes`
- `revision_notes`
- `verification_status`
- `evidence_file`

## 5. Required availability matrix

Create `data_availability_matrix.csv` with one row per dataset × geography level × reference period, or another documented structure that makes gaps explicit. Minimum columns:

- `dataset_id`
- `indicator_name`
- `geographic_level`
- `province_count`
- `regency_municipality_count`
- `first_period`
- `last_period`
- `available_period_count`
- `expected_period_count` (only when a defensible expectation exists)
- `missing_periods`
- `observation_frequency`
- `unit`
- `methodology_version`
- `download_status`
- `verification_status`
- `notes`

## 6. Dataset-specific verification questions

### PDRB
- Is the table ADHB, ADHK, or both?
- Is the data at kabupaten/kota or provincial level?
- Are all four quarters available for each year and region?
- Is the total PDRB provided, or must sector components be aggregated?
- Are sector classifications consistent across years?
- Is a separate official real growth-rate table available?

### Poverty
- Is the indicator poverty rate, poor population, or both?
- Is the reference period March, September, or another period?
- Is the historical series continuous at the same geographic level?
- Are there methodological revisions or boundary changes?
- Are official provincial/national aggregates available for reconciliation?

### IPM
- Are historical values available for all regions?
- Is the calculation methodology consistent across the period?
- Are there revisions or changed regional boundaries?
- What is the index scale and precision?

### TPT
- Does each row refer to February or August?
- Is the table total TPT and split by sex?
- Are historical values available for all regions and periods?
- Can the selected observation period be aligned with any other indicator?

## 7. Data selection rule

Only include an indicator in a report visual if:
1. The source is official and has been inspected.
2. The displayed observation period is explicit.
3. Unit and definition are known.
4. The region key is mapped.
5. The aggregation is appropriate.
6. Missing coverage is visible or clearly documented.

Do not force a common year range. Use indicator-specific latest available periods and clearly label them.
