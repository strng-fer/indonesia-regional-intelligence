"""Capture and read the BPS province-level IPM table without executing page scripts."""

import argparse
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re

URL = (
    "https://www.bps.go.id/id/statistics-table/3/"
    "V25GaFNHaExaMnhITm1sWmRrUlJZelJzYUc1SGR6MDkjMw%3D%3D/"
    "indeks-pembangunan-manusia-menurut-provinsi--2022.html?year={year}"
)
RAW_DIR = Path(__file__).resolve().parents[3] / "data" / "raw" / "ipm"
METHOD = "Indeks Pembangunan Manusia (Metode 2014)"


def parse_table(html):
    """Decode the one public BPS type 3 table embedded in an HTML response."""
    chunks = re.findall(r"<script[^>]*>self\.__next_f\.push\((\[1,.*?\])\)</script>", html, re.S)
    payload = "".join(json.loads(chunk)[1] for chunk in chunks)
    marker = '{"status":"OK","data-availability":"available","data":['
    if payload.count(marker) != 1:
        raise ValueError("Expected exactly one available BPS table")
    result, _ = json.JSONDecoder().raw_decode(payload, payload.index(marker))
    page, table = result["data"]
    if page["pages"] != 1 or page["total"] != 1 or table["status"] != 200:
        raise ValueError("Unexpected BPS response or incomplete table")
    return table


def read_table(path):
    return parse_table(Path(path).read_text(encoding="utf-8"))


def _rows(table):
    year = table["tahun_data"]
    if (table["judul_tabel"] != f"Indeks Pembangunan Manusia Menurut Provinsi, {year}"
            or table["wilayah"] != "Indonesia" or table["lingkup_id"] != "Provinsi"):
        raise ValueError("Unexpected title or geography")
    (key, column), = table["kolom"].items()
    if column["metadata_indikator"] != METHOD or column["angka_desimal_dibelakang_koma"] != 2:
        raise ValueError("Review IPM methodology and precision before importing")
    rows = []
    for entry in table["data"]:
        code = str(entry["kode_wilayah"])
        name = entry["label"]
        if not re.fullmatch(r"[0-9]{2}00000", code) or (code == "0000000") != (name == "Indonesia"):
            raise ValueError(f"Unexpected BPS region {code} / {name}")
        variables = entry["variables"]
        value = None
        if variables:
            cell = variables[key]
            raw = cell["value_raw"]
            if cell["value_code"] is not None:
                raise ValueError(f"Review BPS annotation for {name} in {year}")
            if raw not in (None, "", "...", "NA"):
                if not re.fullmatch(r"[0-9]{1,3},[0-9]{2}", raw):
                    raise ValueError(f"Unexpected IPM value for {name}: {raw!r}")
                value = raw.replace(",", ".")
                if Decimal(value) > 100:
                    raise ValueError(f"IPM outside index scale for {name}")
        rows.append(dict(region_code=code, region_name=name, year=year, value=value))
    codes = {row["region_code"] for row in rows}
    if len(rows) != 39 or len(codes) != 39 or "0000000" not in codes:
        raise ValueError("Review coverage, duplicates or changes to BPS geography")
    return rows


def read_rows(path):
    """Preserve 7-digit text codes and decimal precision, including trailing zeroes."""
    return _rows(read_table(path))


def capture(year):
    import requests

    url = URL.format(year=year)
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    content = response.content
    now = datetime.now(timezone.utc)
    table = parse_table(content.decode("utf-8"))
    if table["tahun_data"] != year:
        raise ValueError("BPS returned a different reference year")
    rows = _rows(table)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DIR / f"ipm_provinsi_{year}_{now:%Y%m%dT%H%M%SZ}.html"
    with path.open("xb") as output:
        output.write(content)
    print(json.dumps(dict(source_url=url, retrieved_at=now.isoformat(), file=path.name,
                          sha256=hashlib.sha256(content).hexdigest(), rows=len(rows),
                          missing=sum(row["value"] is None for row in rows))))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("years", type=int, nargs="+", help="Years to download as new snapshots")
    for requested in cli.parse_args().years:
        capture(requested)
