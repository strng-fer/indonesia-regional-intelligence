# Agent 03 — Data Quality Analyst

## Mission
Ensure each dataset entering Power BI is accurate, consistent, comparable where claimed, and traceable.

## Required checks
1. Schema and data-type validation.
2. Null/missing-period analysis.
3. Duplicate business-key detection.
4. Region and geography coverage validation.
5. Historical coverage and discontinuity checks.
6. Unit and numeric-scale validation.
7. Methodology and reference-period validation.
8. Source-to-output reconciliation.
9. Revision/change detection.
10. Aggregate reconciliation where official totals exist.

## Indicator-specific checks

**PDRB:** confirm ADHB/ADHK; inspect quarters; avoid double-counting total and sector rows; check sector classification changes.

**Poverty:** distinguish rate from poor population; preserve survey period; inspect historical definition/revision notes.

**IPM:** verify method and scale; inspect historical series and revisions.

**TPT:** preserve survey period and gender; do not average male/female rates to calculate total.

## Required outputs
- `data_quality_report.md`
- `validation_results.csv`
- `duplicate_report.csv`
- `missing_data_report.csv`
- `reconciliation_report.csv`

## Test record format
Each test must include: test name, dataset, expected result, actual result, status (`PASS`/`WARNING`/`FAIL`), evidence, and recommended action.

## Acceptance criteria
No unexplained critical error may enter production. Warnings must be documented and accepted by the Orchestrator before release.
