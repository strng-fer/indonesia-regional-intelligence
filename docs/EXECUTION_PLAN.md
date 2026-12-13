# Execution Plan & Project Management

## 1. Delivery approach

Execute the project in dependency order. Dataset verification and data quality are prerequisites for metric design and dashboard implementation. The five-week schedule is an indicative part-time plan; extend it if BPS data extraction or historical validation requires more work.

## 2. Phases

| Phase | Indicative timing | Main work | Deliverables | Exit gate |
|---|---|---|---|---|
| 1. Research & discovery | Week 1 | Inspect BPS tables/publications, download data, record coverage and definitions | Source registry, data dictionary, availability matrix | Gate 1: sources and observations verified |
| 2. Data engineering | Week 2 | Preserve raw data, normalize, map regions, transform, log | Raw snapshots, processed tables, ETL scripts | Gate 2: schema/model contract approved; Gate 3: quality passed |
| 3. Modeling & analytics | Week 3 | Design semantic model, define KPI, write/reconcile DAX | Model diagram, KPI catalog, DAX measures | Gate 4: metric definitions approved |
| 4. Power BI development | Week 4 | Build pages, slicers, drill-through, tooltips, navigation | Functional PBIX | Report feature checklist passed |
| 5. QA & documentation | Week 5 | Reconcile, test filters, performance, document refresh and limitations | Final PBIX, QA report, README, screenshots | Gate 5 and Gate 6 passed |

## 3. Task dependency map

```text
Agent 01: BPS Data Research
          |
          v
Orchestrator approval: Data Availability Matrix
          |
          v
Agent 02: Data Engineering -----> Agent 03: Data Quality
          |                               |
          +---------------<---------------+
                          |
                          v
             Orchestrator approval: Model + QA
                          |
                          v
                Agent 04: Data Analysis
                          |
                          v
                Agent 05: Power BI Developer
                          |
                          v
                Agent 06: QA & Documentation
                          |
                          v
                    Final release
```

Agent 03 should be involved early to define validation rules, then re-run checks after ETL changes. Agent 04 can draft candidate analytical questions during research, but final KPI definitions depend on validated data.

## 4. Work breakdown structure

### Phase 1
- Find candidate official BPS tables and publications.
- Open source pages and inspect data downloads.
- Download representative and historical observations.
- Record years, periods, geography, units, definitions, and methodology.
- Identify discontinuities and revisions.
- Approve only datasets that pass readiness criteria.

### Phase 2
- Establish naming conventions and schemas.
- Create raw/staging/processed folder workflow.
- Standardize region codes and names.
- Preserve quarterly/survey periods.
- Build ETL and validation scripts.
- Reconcile sample records against BPS source.

### Phase 3
- Finalize fact-table grains and dimensions.
- Define KPI calculation and aggregation rules.
- Create DAX measures.
- Reconcile measures against official values or manually verified calculations.

### Phase 4
- Create report theme and navigation.
- Build Overview, Economic, Social, Regional, Relationship, and Data Quality pages.
- Add relevant slicers, tooltips, drill-through, and dynamic titles.
- Check visual interactions and period labels.

### Phase 5
- Perform end-to-end refresh test.
- Perform source-to-report reconciliation.
- Test missing-value behavior and filters.
- Review performance and accessibility.
- Finalize documentation and portfolio materials.

## 5. Risk register

| Risk | Impact | Mitigation |
|---|---|---|
| Historical data not available in a consistent table | High | Use separate source snapshots; reduce history or defer indicator |
| Different reference periods | High | Preserve period columns and label every metric |
| ADHB confused with real growth | High | Separate nominal level from ADHK/growth metrics |
| Region code/name changes | High | Use official crosswalk and validity dates |
| BPS page/download structure changes | Medium | Keep raw snapshots, log downloads, allow manual fallback |
| Missing values mistaken for zero | High | Keep nulls and display unavailable state |
| National percentage calculated incorrectly | High | Use official aggregate or weighted numerator/denominator method |
| Power BI model ambiguity | Medium | Separate fact grains; one-direction relationships by default |
| Refresh automation not supported | Medium | Deliver repeatable manual refresh first; automate only after validation |

## 6. Definition of phase completion

A phase is complete only when:
- All specified outputs exist.
- Evidence and validation are attached.
- Open issues are listed.
- The Orchestrator approves the gate.
- Downstream agents know which data/schema version is approved.
