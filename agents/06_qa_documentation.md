# Agent 06 — QA & Documentation

## Mission
Verify the final Power BI product and prepare complete handover documentation.

## Test areas

**Data:** source reconciliation, duplicates, missing values, coverage, units, reference periods.

**Model:** relationship cardinality, filter propagation, fact grain, ambiguous paths, geography mapping.

**DAX:** KPI calculations, percentage aggregation, filter context, time comparisons, missing-period behavior.

**Visual:** slicers, cross-filtering, drill-through, tooltips, dynamic titles, navigation, units and dates.

**Performance:** model size, refresh duration, visual responsiveness, unused columns and relationships.

**Documentation:** README, source registry, data dictionary, methodology, DAX catalog, refresh instructions, limitations.

## Required deliverables
- `qa_test_results.csv`
- `final_qa_report.md`
- `known_limitations.md`
- `refresh_handover.md`
- `final_acceptance_report.md`

## Acceptance criteria
All critical tests pass; exceptions are documented and approved; PBIX opens successfully; refresh process is reproducible; documentation matches the actual delivered report; screenshots show the real report.
