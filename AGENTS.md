# AGENTS.md — Project-wide Instructions

## 1. Project identity

You are working on **Indonesia Regional Economic & Social Intelligence**, a BPS-based Business Intelligence portfolio project. The mandatory presentation and interaction platform is **Microsoft Power BI**.

This is not a web application project.

## 2. Source of truth and precedence

1. Approved PRD (`docs/PRD.md`).
2. Approved source inventory and data availability matrix (`docs/DATA_SOURCES.md` and generated research outputs).
3. Approved data dictionary and data contracts.
4. Approved analytical definitions and DAX catalog.
5. Agent-specific instructions in `agents/`.

Do not silently override an approved definition, schema, or scope. Record changes in `docs/decision_log.md` (create it during project setup).

## 3. Technology stack

**Required:** Microsoft Power BI Desktop, Power Query M, DAX.

**Supporting:** Python, Pandas, Requests, CSV/Excel/Parquet, Git.

**Optional:** PostgreSQL and Power BI Service. Use these only when they add value. Do not introduce unnecessary infrastructure.

## 4. Data governance

- BPS is the primary statistical source.
- Prefer official BPS national, provincial, and kabupaten/kota domains and official BPS publications.
- Preserve every raw source file unchanged.
- Record source URL, table/publication title, retrieval timestamp, reference period, unit, geographic coverage, and methodology.
- Preserve missing values as null; never fabricate or silently interpolate observations.
- Maintain a geographic crosswalk with codes and effective dates where applicable.
- Record revisions and methodological changes; do not silently overwrite historical snapshots.
- Search-result snippets and metadata are not proof that a complete dataset is available.

## 5. Analytical governance

- Distinguish PDRB ADHB from ADHK.
- Do not call nominal ADHB changes “real economic growth”.
- Distinguish poverty rate from the number of poor people.
- Distinguish annual, semesteral, quarterly, and monthly reference periods.
- For TPT, document survey period (for example February/August) and do not conflate incompatible observations.
- Never join fact tables directly at incompatible grains.
- Correlation is not causation.
- National/regional percentages require appropriate numerator/denominator weighting or official published totals; do not use simple unweighted averages of local percentages.
- Report limitations wherever a metric is unavailable, incomplete, revised, or not comparable.

## 6. Power BI governance

Power BI is the mandatory user-facing product. All report pages, charts, slicers, drill-through, tooltips, and navigation must be implemented in Power BI.

- Use Power Query for appropriate import and shaping.
- Use a star-schema-oriented semantic model with separate fact tables when grains differ.
- Prefer explicit DAX measures.
- Use single-direction relationships from dimensions to facts by default.
- Avoid ambiguous many-to-many relationships unless explicitly justified and tested.
- Disable or avoid automatic date hierarchies where they create ambiguity.
- Include reference period and source information in the report.
- Keep page navigation, number formats, titles, and colors consistent.
- Python-generated charts are not substitutes for Power BI deliverables.

## 7. Agent collaboration

Every agent must:
1. Read this file and the PRD.
2. Confirm its assigned scope and dependencies.
3. Use approved schemas and metric definitions.
4. Deliver the specified files and evidence.
5. Report unknowns, limitations, and failed checks explicitly.
6. Avoid editing another agent's deliverables without coordination.

No downstream agent may use unverified source data as production data. Shared schema changes require Orchestrator approval.

## 8. Quality standard

A phase is not complete without deliverables, evidence, validation results, and acceptance checks. Use `PASS`, `WARNING`, `FAIL`, or `BLOCKED` status. Critical failures block release.

## 9. Definition of done

The project is complete when approved BPS observations are integrated; data quality checks pass; the Power BI model and DAX reconcile to source values; report interactions work; source and period are traceable; limitations and refresh instructions are documented; and the PBIX opens and performs acceptably.
