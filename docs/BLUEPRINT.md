# Technical & Power BI Blueprint

## 1. Architecture

```text
Official BPS tables / publications / official API (where available)
                         |
                         v
               Raw source snapshots
       (unchanged originals + source registry)
                         |
                         v
          Python ETL (optional but recommended)
       extract -> normalize -> validate -> log
                         |
                         v
             Processed analytical files
            CSV / Parquet / optional database
                         |
                         v
                 Power BI Desktop
       Power Query -> Semantic model -> DAX
                         |
                         v
              Interactive Power BI report
```

Power BI is the only required user-facing dashboard. Python supports data preparation; it does not replace Power BI visuals. For a simple first version, processed CSV/Excel files can be loaded directly into Power BI. PostgreSQL is optional.

## 2. Layer responsibilities

### Raw
- Keep files exactly as downloaded.
- Store retrieval timestamp and source identifier.
- Never edit raw files in place.

### Staging
- Normalize headers and data types.
- Standardize decimal and thousands separators.
- Normalize region identifiers and period columns.
- Preserve source row identifiers where possible.

### Processed
- One analytical table per distinct fact grain.
- Store stable, documented column names.
- Keep source lineage fields.
- Do not create fake or interpolated observations.

### Power BI
- Import validated processed tables.
- Apply remaining report-specific Power Query steps only when documented.
- Create a dimensional semantic model.
- Implement explicit measures in DAX.
- Build report pages and interactions.

## 3. Proposed dimensional model

Do not flatten all indicators into one large table. Each fact table has its own grain.

### Dimensions

**DimRegion** — one row per stable geographic identifier (plus validity dates if boundary changes are relevant):
- `region_key` (surrogate key, optional)
- `region_code`
- `region_name`
- `province_code`
- `province_name`
- `region_level` (province/regency/municipality)
- `valid_from`
- `valid_to`

**DimYear** — one row per year:
- `year`
- `year_label`

**DimQuarter** — one row per quarter:
- `quarter_number`
- `quarter_label`

**DimSource** — one row per source/table/download:
- `source_id`
- `official_table_title`
- `source_url`
- `retrieved_at`
- `publisher`

Optional dimensions may include `DimSurveyPeriod`, `DimGender`, and `DimSector` if required by the final normalized design.

### Fact tables

| Table | Grain / candidate key | Important fields |
|---|---|---|
| FactPDRB | region + year + quarter + price basis + sector (if sector rows) | PDRB value, unit, price basis, sector key, source ID |
| FactPoverty | region + year + survey period + indicator type | value, unit, poverty rate or poor population, source ID |
| FactHDI | region + year + methodology version | HDI value, source ID |
| FactUnemployment | region + year + survey period + gender | TPT value, source ID |

If PDRB source data is wide by sector, normalize it to long form before model design, or document and justify a wide form. Do not aggregate total and sector rows together as if they were additive components.

### Relationships

- `DimRegion` 1:* to each fact table.
- `DimYear` 1:* to each fact table.
- `DimQuarter` 1:* to `FactPDRB` only.
- `DimSource` 1:* to facts where source lineage is represented.
- `DimSurveyPeriod` 1:* to relevant fact tables if periods need common filtering.
- `DimGender` 1:* to `FactUnemployment` if gender is stored as rows.

Use single-direction dimension-to-fact filtering by default. Avoid direct fact-to-fact relationships. Avoid many-to-many unless there is a documented bridge and test evidence.

## 4. Grain and period rules

- PDRB quarterly values remain quarterly; do not duplicate one annual value across four quarters.
- Poverty reference period must be preserved exactly (for example, March/September when applicable).
- IPM remains annual unless the source explicitly defines otherwise.
- TPT survey period must be preserved (for example, February/August).
- Do not create a single “latest year” KPI that hides different reference periods across indicators. Use individual latest-period labels.
- Cross-indicator scatter analyses must use an explicit alignment rule, such as same region and nearest valid annual reference period, and must disclose it.

## 5. Power BI page blueprint

### Page 1 — Executive Overview
- KPI cards for available PDRB, poverty, IPM, and TPT metrics.
- Each card includes its own reference period.
- Map at the highest common geography level that is actually supported.
- Trend visuals for selected metrics, not one combined time axis if frequencies differ.
- Dynamic explanatory text or subtitles to disclose selected region and date context.

### Page 2 — Economic Performance
- PDRB by region.
- PDRB by sector (when source classification and data layout are verified).
- Quarterly PDRB trend.
- Regional ranking.
- Separate nominal ADHB from real ADHK/growth analysis.

### Page 3 — Social Welfare
- Poverty rate and poor population as separate metrics.
- IPM trend and comparison.
- TPT total and, if validated, split by gender.
- Clear labels for reference period and unit.

### Page 4 — Regional Comparison
- Province/regency selector.
- Regional benchmark table/matrix.
- Rankings with metric-specific sorting.
- Drill-through to regional profile.
- Do not compare levels and rates in the same ranking without clear separate measures.

### Page 5 — Economic-Social Relationship
- Scatter plots such as IPM vs poverty and TPT vs IPM where observations can be aligned.
- PDRB per capita only after obtaining a compatible population denominator.
- Show selected period and sample size.
- Use descriptive language; do not claim causation.

### Page 6 — Data Quality & Sources
- Source table and URLs.
- Retrieval/refresh date.
- Latest reference period by indicator.
- Geographic coverage and completeness.
- Missing period warnings.
- Methodology and comparability notes.

## 6. Suggested interactions

- Slicers: province, kabupaten/kota, year, and indicator-specific period where appropriate.
- Drill-down: province to kabupaten/kota where hierarchy and coverage are valid.
- Drill-through: regional profile page.
- Tooltips: metric definition, unit, source, reference period.
- Bookmarks: navigation and optional reset-filter experience.
- Dynamic titles: show selected region and reference period.

Do not force a single date slicer to imply synchronized observations. Use separate period selectors or clear visual-level labels when reference periods differ.

## 7. Visual design principles

- 16:9 canvas for desktop.
- Clear hierarchy: title, key metric, trend/comparison, source context.
- Keep color meaning consistent (e.g., one palette for economic, another for social metrics).
- Use conditional formatting sparingly and with an explicit legend.
- Avoid overloaded pages and excessive KPI cards.
- Use accessible contrast and readable labels.
- Display units in titles/subtitles and number formats.
- Show “data not available” rather than zero for missing observations.

## 8. Refresh strategy

Initial release:
1. Researcher/engineer downloads current BPS tables or publications.
2. ETL stores raw snapshot and records retrieval metadata.
3. Validation runs and generates a report.
4. Approved processed tables are loaded to Power BI.
5. Refresh timestamp and observation period appear in the report.

Automation is a future enhancement. Do not promise automatic refresh unless the BPS source access method, credentials, Power BI licensing, gateway, and refresh constraints are verified.
