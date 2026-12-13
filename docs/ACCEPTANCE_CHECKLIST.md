# Final Acceptance Checklist

Scope v1 ? Provincial snapshot ? See [QA evidence](final_qa_report.md) and [accepted limitations](known_limitations.md).

## A. Data sources
- [x] Each included indicator uses an official BPS source.
- [x] The original table/publication was opened and the observations were downloaded or inspected.
- [x] Source URL and exact official title are recorded.
- [x] Retrieval timestamp and statistical reference period are separate fields.
- [x] Historical coverage is documented; no unsupported common period is assumed.
- [x] Geographic coverage and level are documented.
- [x] Units, definitions, and methodology notes are documented.

## B. Data engineering and quality
- [x] Raw files are preserved unchanged.
- [x] Transformations are repeatable and documented.
- [x] Region codes/names are standardized using an approved crosswalk.
- [x] No unexplained duplicate keys remain.
- [x] Nulls remain null; missing observations are not fabricated.
- [x] Units and numeric formats are consistent.
- [x] ADHB and ADHK are distinguished.
- [x] Poverty rate and poor population are distinct measures.
- [x] TPT survey periods are preserved.
- [x] Source-to-output reconciliation has evidence.

## C. Semantic model and DAX
- [x] Fact-table grains are documented.
- [x] Fact tables are not directly joined at incompatible grains.
- [x] Dimension relationships are validated.
- [x] Aggregation rules are appropriate.
- [x] National percentages are not simple unweighted averages of local percentages.
- [x] Measures are reconciled against BPS values or verified calculations.
- [x] Missing periods do not appear as zero.

## D. Power BI report
- [x] Executive Overview works.
- [x] Economic Performance works.
- [x] Social Welfare works.
- [x] Regional Comparison works.
- [x] Economic-Social Relationship works, where data supports it.
- [x] Data Quality & Sources works.
- [x] Slicers and cross-filtering behave correctly.
- [x] Drill-through and tooltips work.
- [x] Metric units and reference periods are visible.
- [x] Source links or source identifiers are traceable.
- [x] Page layout is readable at 16:9.

## E. Delivery
- [x] PBIX opens successfully.
- [x] Refresh instructions are documented and tested.
- [x] README and methodology are complete.
- [x] Data dictionary and source registry are included.
- [x] QA report and known limitations are included.
- [x] Screenshots show the actual final Power BI report.
