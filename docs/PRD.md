# Product Requirements Document (PRD)
## Indonesia Regional Economic & Social Intelligence

**Version:** 1.0  
**Product type:** Business Intelligence & Data Analytics  
**Primary platform:** Microsoft Power BI Desktop  
**Data provider:** Badan Pusat Statistik (BPS) Indonesia  
**Target users:** Data Analyst, Business Analyst, BI Developer, and policy/research audiences.

---

## 1. Product overview

Indonesia Regional Economic & Social Intelligence is a Power BI report that integrates validated BPS economic and social statistics to analyze regional development and differences across Indonesia. It converts distributed statistical tables and publications into an auditable analytical model and an interactive report.

The product is designed to help users understand regional economic performance, compare social conditions, examine development gaps, and identify areas that warrant further investigation. It is a descriptive and diagnostic analytics product, not a causal inference or policy decision engine.

## 2. Problem statement

BPS statistics are published across multiple tables and publications, with different structures, geographic coverage, units, observation frequencies, reference periods, and methodologies. This makes cross-indicator and cross-region analysis difficult. The project will integrate suitable observations while preserving the original properties of each indicator.

## 3. Objectives

### Primary objectives
- Build an interactive Power BI report based on official BPS statistics.
- Integrate four core indicator families: PDRB, poverty, Human Development Index (IPM), and Open Unemployment Rate (TPT), subject to data-readiness approval.
- Support comparison at the highest validated geographic level, targeting province and kabupaten/kota.
- Show historical trends only where historical observations and methodology have been validated.
- Make every displayed metric traceable to its official source and reference period.

### Secondary objectives
- Implement repeatable extraction and transformation using Python where helpful.
- Use Power Query M for Power BI-side preparation.
- Build a dimensional semantic model.
- Implement explicit DAX measures and KPI definitions.
- Provide data-quality and source-transparency reporting.

## 4. Users and use cases

| User | Main need |
|---|---|
| Executive / general reader | Quickly understand current regional indicators and their reference dates |
| Data Analyst | Compare regions and inspect historical trends |
| Business Analyst | Identify regional patterns relevant to market or operational context |
| Research / policy audience | Explore relationships and gaps while understanding limitations |

Typical questions:
1. Which regions have the largest PDRB and how does sector composition differ?
2. Which regions have higher or lower poverty rates?
3. How does IPM vary across regions and years?
4. Which regions have higher TPT, and for which survey period?
5. Do regions with different economic profiles also differ in social outcomes?
6. Which observations are missing, stale, revised, or not comparable?

## 5. Scope

### In scope
- Indonesia-wide analysis, subject to actual BPS geographic coverage.
- Province and kabupaten/kota analysis where supported by each source.
- Four core indicator families: PDRB, poverty, IPM, and TPT.
- Source registry, data dictionary, historical coverage matrix, data lineage, and quality checks.
- Power BI report with up to six pages.
- Python-based supporting ETL, when necessary.

### Out of scope
- A standalone website or separate dashboard frontend.
- React, Next.js, or a separate web application.
- A public API as a product deliverable.
- Predictive modeling as a release requirement.
- Automated policy recommendations.
- Causal claims based only on descriptive correlation.
- Replacing BPS data with unverified third-party statistics.

## 6. Data sources and readiness

BPS is the primary source. Candidate datasets are described in `docs/DATA_SOURCES.md`. Candidate period claims are provisional until Agent 01 downloads or inspects actual observations.

Initial research leads identified in earlier scoping:
- PDRB quarterly by kabupaten/kota: candidate observations for 2022–2025 were identified. The exact ADHB/ADHK concept must be confirmed from the original table.
- Poverty percentage: historical publications with 2010–2024 series were identified as a lead; exact table coverage and definitions must be inspected.
- Poor population: a current kabupaten/kota table including 2025 was identified as a lead.
- IPM: 2025 regional values were identified as a lead; historical series must be inspected.
- TPT: 2025 kabupaten/kota values were identified as a lead; historical series and survey period must be inspected.

**No common date range is assumed.** Each fact table retains its own valid observations. The dashboard must not imply that all four indicators refer to the same year or survey period.

## 7. Functional requirements

| ID | Requirement | Acceptance summary |
|---|---|---|
| FR-01 | Source integration | Use approved official BPS sources and keep source metadata |
| FR-02 | Data transformation | Normalize data into documented analytical tables |
| FR-03 | Geography standardization | Use validated region codes and names; maintain crosswalk |
| FR-04 | Historical analysis | Show only available, validated reference periods |
| FR-05 | Regional comparison | Compare provinces and kabupaten/kota where supported |
| FR-06 | KPI monitoring | Show PDRB, poverty, IPM, and TPT with reference dates |
| FR-07 | Trend analysis | Show trends at the native frequency of each indicator |
| FR-08 | Cross-indicator analysis | Align geography and period; disclose limitations |
| FR-09 | Data quality | Show freshness, completeness, source and coverage information |
| FR-10 | Drill-down | Support national-to-province-to-regency navigation where data permits |
| FR-11 | Filtering | Provide applicable geography, year, and period filters |
| FR-12 | Traceability | Retain source URL, retrieval date, and statistical reference period |

## 8. Non-functional requirements

- All figures must be traceable to an official source.
- No synthetic observations in production report pages.
- Missing values remain null and are not silently replaced.
- Different frequencies and reference periods must not be presented as equivalent.
- Historical revisions and methodology changes must be documented.
- Report design must be consistent and readable at a 16:9 desktop layout.
- Refresh must not silently overwrite approved historical values.
- The model must allow future indicators without redesigning the entire project.

## 9. Report pages

1. **Executive Overview:** national/regional KPI summary, latest available reference periods, map, and selected trends.
2. **Economic Performance:** PDRB levels, sector breakdown, quarterly trend, and regional ranking. Real growth only if ADHK or official growth-rate data passes validation.
3. **Social Welfare:** poverty rate/population, IPM, and TPT with separate reference-period labels.
4. **Regional Comparison:** region benchmarking, rankings, and drill-through to a regional profile.
5. **Economic-Social Relationship:** scatter plots and descriptive segmentation; include comparability warnings and avoid causal claims.
6. **Data Quality & Sources:** source registry, latest retrieval date, data periods, coverage, completeness, and warnings.

Pages may be deferred if the underlying data fails readiness checks.

## 10. Data model requirements

Use separate fact tables for distinct grains. Candidate dimensions and facts are specified in `docs/BLUEPRINT.md`. Never join fact tables directly merely on region and year if one has multiple quarters or survey periods.

## 11. Success criteria

- Four core indicator families are either approved for use or explicitly reported as blocked/partial with evidence.
- Data availability matrix completed.
- Geographic crosswalk validated.
- No unexplained duplicate business keys.
- Missingness and historical coverage documented.
- DAX measures reconciled against source observations or official aggregates.
- Power BI interactions tested.
- Every displayed indicator shows a reference period and source path.
- README, methodology, data dictionary, and refresh process delivered.

## 12. Deliverables

1. Power BI `.pbix` file.
2. Original BPS raw files and source registry.
3. Cleaned analytical datasets.
4. Extraction/transformation/validation scripts where applicable.
5. Power Query M documentation.
6. DAX measure catalog.
7. Data dictionary and geographic crosswalk.
8. Data-quality report and reconciliation evidence.
9. Methodology and limitations documentation.
10. Project README and report screenshots.

## 13. Release gates

- **Gate 1 — Data readiness:** original sources and observations inspected; coverage and definitions documented.
- **Gate 2 — Model approval:** grains, keys, dimensions, and relationships approved.
- **Gate 3 — Data quality:** required checks pass or documented exceptions are accepted.
- **Gate 4 — Metric approval:** KPI definitions and aggregation methods approved.
- **Gate 5 — Power BI QA:** report visuals, DAX, filters, and navigation tested.
- **Gate 6 — Final release:** documentation and PBIX delivered.
