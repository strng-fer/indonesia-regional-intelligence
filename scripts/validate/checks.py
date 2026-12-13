from collections import Counter
from decimal import Decimal

from scripts.transform.facts import FACTS, NATIONAL, PERIODS

EXTRA = {"FactPDRB": ("price_basis", "sector"), "FactHDI": ("methodology",),
         "FactPoverty": (), "FactUnemployment": ("gender",)}
KEY = ("region_code", "observation_period", "indicator_code")
SAMPLES = {
    ("1100000", "ADHB", "2024"): "243202.15", ("1100000", "ADHB", "2025"): "257502.43",
    ("1100000", "ADHK", "2024"): "153780.49", ("1100000", "ADHK", "2025"): "158340.39",
    (NATIONAL, "IPM", "2024"): "75.02", (NATIONAL, "IPM", "2025"): "75.90",
    (NATIONAL, "POV_COUNT", "2025-03"): "23854.56", (NATIONAL, "POV_COUNT", "2025-09"): "23359.71",
    (NATIONAL, "POV_RATE", "2025-03"): "8.47", (NATIONAL, "POV_RATE", "2025-09"): "8.25",
    **{(NATIONAL, "TPT", p): v for p, v in zip(PERIODS["TPT"], ("4.82","4.91","4.76","4.85","4.74"), strict=True)}
}


def duplicates(table, rows):
    keys = (tuple(row[k] for k in KEY + EXTRA[table]) for row in rows)
    return [{"table": table, "key": "|".join(key), "count": n}
            for key, n in Counter(keys).items() if n > 1]


def check(data, registry):
    checks, dupes, missing, reconciliation, coverage, matrix = [], [], [], [], [], []

    def record(name, dataset, expected, actual, evidence, passed=None):
        ok = actual == expected if passed is None else passed
        checks.append(dict(test_name=name, dataset=dataset, expected=expected, actual=actual,
                           status="PASS" if ok else "FAIL", evidence=evidence,
                           action="" if ok else "Stop release and review snapshot and parser"))

    regions = {row["region_code"] for row in data["DimRegion"]}
    record("unique regions", "DimRegion", (39, 39, True),
           (len(regions), len(data["DimRegion"]), NATIONAL in regions), "geographic_crosswalk.csv")
    values = {}
    for table in EXTRA:
        rows = data[table]
        errors = duplicates(table, rows)
        dupes.extend(errors)
        record("duplicate keys", table, 0, len(errors), "duplicate_report.csv")
        invalid = 0
        for row in rows:
            code, period, ind = (row[k] for k in KEY)
            source = registry[row["source_id"]]
            val = None if row["value"] in (None, "") else Decimal(row["value"])
            valid = (code in regions and period in PERIODS[ind] and row["year"] == int(period[:4])
                     and source["indicator_code"] == ind and row["unit"] == source["unit"]
                     and source["reference_period_start"] <= period <= source["reference_period_end"]
                     and FACTS[ind] == table and val is not None and val.is_finite() and val >= 0
                     and (ind not in {"IPM", "TPT", "POV_RATE"} or val <= 100))
            if table == "FactPDRB":
                valid &= (row["sector"] == "TOTAL" and code != NATIONAL and
                          row["price_basis"] == {"ADHB":"ADHB", "ADHK":"ADHK 2010"}[ind])
            if table == "FactHDI":
                valid &= row["methodology"] == "Metode 2014"
            if table == "FactUnemployment":
                valid &= row["gender"] == "TOTAL"
            invalid += not valid
            values[code, ind, period] = val
        record("invalid value, unit, period, geography or source", table, 0, invalid, table + ".csv")

    for ind, periods in PERIODS.items():
        target = regions - ({NATIONAL} if FACTS[ind] == "FactPDRB" else set())
        for period in periods:
            sid, = [sid for sid, s in registry.items() if s["indicator_code"] == ind
                    and s["reference_period_start"] <= period <= s["reference_period_end"]]
            count = 0
            for code in sorted(target):
                present = values.get((code, ind, period)) is not None
                item = dict(dataset_id=ind, region_code=code, reference_period=period,
                            source_id=sid, status="present" if present else "missing")
                coverage.append(item)
                if not present:
                    missing.append(item)
                elif code != NATIONAL:
                    count += 1
            record("province coverage " + period, ind, 38, count, "coverage.csv")
            matrix.append(dict(dataset_id=ind, indicator_name=registry[sid]["official_table_title"],
                geographic_level="province", province_count=count, regency_municipality_count=0,
                first_period=period, last_period=period, available_period_count=int(count == 38),
                expected_period_count=1, missing_periods="" if count == 38 else period,
                observation_frequency="annual" if len(period)==4 else "survey", unit=registry[sid]["unit"],
                methodology_version=registry[sid]["methodology_notes"], download_status="OK",
                verification_status="VERIFIED" if count==38 else "PARTIALLY_VERIFIED",
                notes="National rows tracked separately in coverage.csv", reference_period=period, source_id=sid))
    record("missing observations", "All", 0, len(missing), "missing_data_report.csv")
    record("fact rows", "All", len(coverage), sum(len(data[t]) for t in EXTRA), "coverage.csv")
    for (code, ind, period), expected in SAMPLES.items():
        actual = values.get((code, ind, period))
        record("source cell " + period, ind, Decimal(expected), actual, code)
        reconciliation.append(dict(region_code=code, indicator_code=ind, period=period,
                                   expected=expected, actual=actual, status=checks[-1]["status"]))
    for period in PERIODS["POV_COUNT"]:
        amounts = [values.get((c, "POV_COUNT", period)) for c in regions - {NATIONAL}]
        total = values.get((NATIONAL, "POV_COUNT", period))
        delta = None if None in amounts or total is None else abs(total - sum(amounts))
        record("official total vs 38 rounded counts " + period, "POV_COUNT", "<= 0.195", delta,
               "BRS 2536 table 7, 39 cells x 0.005", delta is not None and delta <= Decimal("0.195"))
    return checks, dupes, missing, reconciliation, coverage, matrix
