"""Reproducible, offline Power BI import model. Run via python -m scripts.report."""
import base64
import csv
import json
from pathlib import Path
import uuid

from scripts.pipeline import OUTPUT, ROOT, encode
from scripts.transform.facts import FACTS, PERIODS

BI = ROOT / "powerbi"
MODEL = BI / "IRI.SemanticModel"
REPORT = BI / "IRI.Report"
LABELS = {"ADHB": "PDRB ADHB", "ADHK": "PDRB ADHK 2010", "IPM": "IPM",
          "POV_RATE": "Kemiskinan", "POV_COUNT": "Penduduk miskin", "TPT": "TPT"}
SOCIAL = {"IPM", "POV_RATE", "POV_COUNT", "TPT"}
UNITS = {"ADHB":"miliar Rp", "ADHK":"miliar Rp", "IPM":"poin", "POV_RATE":"%",
         "POV_COUNT":"ribu orang", "TPT":"%"}
COLUMNS = {"region_name":"Wilayah", "region_level":"Tingkat", "year":"Tahun",
           "observation_period":"Periode", "source_id":"Sumber", "source_url":"URL BPS",
           "retrieved_at":"Diunduh", "official_table_title":"Tabel resmi",
           "unit":"Satuan", "publisher":"Penerbit", "evidence_file":"Arsip"}


def dump(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def measure(ind, period=None, card=False):
    table, label = FACTS[ind], LABELS[ind]
    value = f"'{table}'[value]"
    code = f"'{table}'[indicator_code]"
    date = f"'{table}'[Periode]"
    # Count eligible observations before returning a scalar, even for equal values.
    tests = [f'KEEPFILTERS({code} = "{ind}")']
    if period:
        tests.append(f'KEEPFILTERS({date} = "{period}")')
        label += " " + period
    if card:
        label = "Kartu " + label
        tests.append("""KEEPFILTERS('DimRegion'[region_code] =
            IF(ISCROSSFILTERED('DimRegion'[region_code]),
               SELECTEDVALUE('DimRegion'[region_code]), "0000000"))""")
    elif ind in SOCIAL and period:
        tests.append("""KEEPFILTERS('DimRegion'[Tingkat] = "Province")""")
    # For an unfiltered card use the published Indonesia row. Multiple regions yield blank.
    expr = f"CALCULATE(IF(COUNTROWS('{table}') = 1, MAX({value})), " + ", ".join(tests) + ")"
    fmt = '#,0.00"%"' if ind in {"TPT", "POV_RATE"} else "#,0.00"
    return dict(name=label, expression=expr, formatString=fmt, displayFolder="Indikator")


def measures():
    for ind, periods in PERIODS.items():
        yield ind, measure(ind)
        for period in periods:
            yield ind, measure(ind, period)
        if ind in SOCIAL:
            yield ind, measure(ind, periods[-1], card=True)
    yield "ADHB", dict(name="Peringkat", expression="""IF(NOT ISBLANK([PDRB ADHB 2025]),
        RANKX(FILTER(ALLSELECTED('DimRegion'[Wilayah]), NOT ISBLANK([PDRB ADHB 2025])),
        [PDRB ADHB 2025], , DESC, DENSE))""", formatString="0")
    yield "IPM", dict(name="Jumlah provinsi", expression="""COUNTROWS(FILTER(
        VALUES('DimRegion'[region_code]), NOT ISBLANK([IPM 2025]) &&
        NOT ISBLANK([Kemiskinan 2025-09])))""", formatString="0")
    yield "TPT", dict(name="Observasi", expression=" + ".join(
        f"COUNTROWS('{f}')" for f in sorted(set(FACTS.values()))), formatString="#,0")
    yield "TPT", dict(name="TPT survei", expression="""IF(
        ISCROSSFILTERED('DimRegion'[region_code]), [TPT],
        CALCULATE([TPT], 'DimRegion'[region_code] = "0000000"))""", formatString='0.00"%"')
    yield "ADHB", dict(name="Profil ekonomi", expression="""IF(
        ISBLANK([PDRB ADHB 2025]), "38 provinsi   /   Pilih satu provinsi untuk melihat PDRB ADHB 2025",
        SELECTEDVALUE('DimRegion'[Wilayah]) & "    /    PDRB ADHB 2025    Rp " &
        FORMAT([PDRB ADHB 2025], "#,0.00") & " miliar **")""")


def table(name, metrics):
    path = OUTPUT / (name + ".csv")
    with path.open(encoding="utf-8", newline="") as handle:
        fields = next(csv.reader(handle))
    columns, conversions = [], []
    for field in fields:
        dtype, mtype = {"year":("int64","Int64.Type"), "value":("double","type number")}.get(
            field, ("string", "type text"))
        col = dict(name=COLUMNS.get(field, field), sourceColumn=COLUMNS.get(field, field), dataType=dtype,
                   summarizeBy="none", isHidden=field not in COLUMNS or
                   (name.startswith("Fact") and field != "observation_period"))
        if field == "source_url":
            col["dataCategory"] = "WebUrl"
        columns.append(col)
        conversions.append('{"' + field + '", ' + mtype + '}')
    # Embed approved CSV bytes for portable refresh without gateway or local user paths.
    payload = base64.b64encode(path.read_bytes()).decode("ascii")
    rename = ", ".join('{"'+f+'", "'+COLUMNS[f]+'"}' for f in fields if f in COLUMNS)
    query = ["let", f'    Snapshot = Binary.FromText("{payload}", BinaryEncoding.Base64),',
             '    Rows = Csv.Document(Snapshot, [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),',
             '    Headers = Table.PromoteHeaders(Rows, [PromoteAllScalars=true]),',
             '    Typed = Table.TransformColumnTypes(Headers, {' + ', '.join(conversions) + '}, "en-US")',
             'in', '    Table.RenameColumns(Typed, {' + rename + '})']
    partition = dict(name=name, mode="import", source=dict(type="m", expression=query))
    return dict(name=name, columns=columns, partitions=[partition],
                measures=[m for ind,m in metrics if FACTS[ind] == name])


def build():
    metrics = list(measures())
    tables = [table(t, metrics) for t in sorted(set(FACTS.values()) | {"DimRegion","DimYear","DimSource"})]
    rels = []
    for f in sorted(set(FACTS.values())):
        for dim, key in [("DimRegion","region_code"), ("DimYear","year"), ("DimSource","source_id")]:
            column = COLUMNS.get(key,key)
            rels.append(dict(name=str(uuid.uuid5(uuid.NAMESPACE_URL, f + dim)),
                fromTable=f, fromColumn=column, toTable=dim, toColumn=column,
                crossFilteringBehavior="oneDirection"))
    model = dict(culture="en-US", defaultPowerBIDataSourceVersion="powerBI_V3",
                 sourceQueryCulture="en-US", tables=tables, relationships=rels,
                 annotations=[dict(name="__PBI_TimeIntelligenceEnabled",value="0")])
    dump(MODEL / "model.bim", dict(name="IRI", compatibilityLevel=1567, model=model))
    dump(MODEL / "definition.pbism", dict(version="1.0", settings={}))
    dump(REPORT / "definition.pbir", dict(version="4.0",datasetReference=dict(byPath=dict(path="../IRI.SemanticModel"))))
    dump(BI / "IRI.pbip", dict(version="1.0", artifacts=[dict(report=dict(path="IRI.Report"))],
                              settings=dict(enableAutoRecovery=True)))
    docs = ROOT / "docs"
    dax = ["# DAX v1 · 38 provinsi", "", "Sumber aktif ada di model.bim. Kartu memakai angka resmi Indonesia saat wilayah tidak difilter. Pilihan ganda tanpa satu observasi sah menghasilkan kosong. Angka persen disimpan dalam skala 0–100. Tidak ada penjumlahan antarsurvei.", ""]
    catalog = []
    with (docs / "source_registry.csv").open(encoding="utf-8") as stream:
        sources = list(csv.DictReader(stream))
    for ind, m in metrics:
        dax.extend(["## " + m["name"], "", "~~~dax", m["name"] + " = " + m["expression"], "~~~", ""])
        if m["name"] == LABELS[ind]:
            catalog.append(dict(kpi_id=ind, kpi_name=m["name"], definition=LABELS[ind] + " resmi BPS",
                formula=m["expression"], unit=UNITS[ind], aggregation_method="one observation",
                valid_grain="region × period × indicator", reference_period_rule=", ".join(PERIODS[ind]),
                source_id="|".join(s["source_id"] for s in sources if s["indicator_code"] == ind),
                limitations="2024 sementara, 2025 sangat sementara" if ind not in SOCIAL else "Tanpa rata-rata daerah",
                approval_status="APPROVED_V1"))
    (docs / "DAX_CATALOG.md").write_text("\n".join(dax), encoding="utf-8")
    (docs / "kpi_catalog.csv").write_bytes(encode(catalog))
