"""Map BPS tables to separate, long-form facts without aggregating."""
from scripts.extract.ipm import source as ipm
from scripts.extract.pdrb import source as pdrb
from scripts.extract.poverty import source as poverty
from scripts.extract.tpt import source as tpt

NATIONAL = "0000000"
FACTS = {"ADHB": "FactPDRB", "ADHK": "FactPDRB", "IPM": "FactHDI",
         "POV_RATE": "FactPoverty", "POV_COUNT": "FactPoverty", "TPT": "FactUnemployment"}
PERIODS = {"ADHB": ("2024", "2025"), "ADHK": ("2024", "2025"), "IPM": ("2024", "2025"),
           "POV_RATE": poverty.PERIODS, "POV_COUNT": poverty.PERIODS, "TPT": tpt.PERIODS}


def transform(root, registry):
    def evidence(sid):
        return root / registry[sid]["evidence_file"]

    records = {table: [] for table in FACTS.values()}
    names = {}
    crosswalk = []

    def add(sid, name, period, value, code=None, revision="", **details):
        source = registry[sid]
        indicator = source["indicator_code"]
        canonical = {"D.I. Yogyakarta": "DI Yogyakarta"}.get(name, name)
        region = names[canonical]
        if code is not None and code != region:
            raise ValueError(f"Conflicting code for {name}: {code} vs {region}")
        mapping = dict(source_id=sid, source_name=name, region_code=region, region_name=canonical)
        if mapping not in crosswalk:
            crosswalk.append(mapping)
        records[FACTS[indicator]].append(dict(
            region_code=region, observation_period=period, year=int(period[:4]), indicator_code=indicator,
            value=value, unit=source["unit"], source_id=sid, revision=revision, **details))

    for period in PERIODS["IPM"]:
        sid = f"IPM_{period}"
        rows = ipm.read_rows(evidence(sid))
        if not names:
            names = {row["region_name"]: row["region_code"] for row in rows}
        for row in rows:
            if str(row["year"]) != period:
                raise ValueError(sid)
            add(sid, row["region_name"], period, row["value"], row["region_code"], methodology="Metode 2014")

    for basis in ("ADHB", "ADHK"):
        for period in PERIODS[basis]:
            sid = f"{basis}_{period}"
            for code, name, value, note in pdrb.rows(evidence(sid), basis, int(period)):
                add(sid, name, period, value, code, note,
                    price_basis="ADHB" if basis == "ADHB" else "ADHK 2010", sector="TOTAL")

    for row in poverty.observations():
        for sid, field in [("POV_COUNT_2025", "poor_population"), ("POV_RATE_2025", "poverty_rate")]:
            add(sid, row["region_name"], row["observation_period"], row[field])
    for name, period, value in tpt.rows(evidence("TPT_202511")):
        add("TPT_202511", name, period, value, gender="TOTAL")

    records["DimRegion"] = [dict(region_code=code, region_name=name,
                                 region_level="National" if code == NATIONAL else "Province",
                                 first_year=2024, last_year=2025) for name, code in names.items()]
    records["DimYear"] = [dict(year=y) for y in (2024, 2025)]
    fields = ("source_id", "official_table_title", "source_url", "retrieved_at", "publisher",
              "unit", "methodology_notes", "evidence_file")
    records["DimSource"] = [{k: s[k] for k in fields} for s in registry.values()]
    return records, crosswalk
