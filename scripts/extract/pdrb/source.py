"""BPS annual provincial GRDP. Keep current and constant prices distinct."""
from decimal import Decimal
import re

from scripts.extract.ipm.source import read_table


def rows(path, basis, year):
    table = read_table(path)
    price = {"ADHB": "Harga Berlaku", "ADHK": "Harga Konstan 2010"}[basis]
    (key, column), = table["kolom"].items()
    title = " ".join(table["judul_tabel"].split())
    if (table["tahun_data"] != year or table["lingkup_id"] != "Provinsi"
            or table["wilayah"] != "Indonesia"
            or title != f"Produk Domestik Regional Bruto Atas Dasar {price} Menurut Provinsi (miliar rupiah), {year}"
            or not column["nama_variabel"].endswith("Atas Dasar " + price)):
        raise ValueError(f"Review basis, geography or period of {path}")
    flag = {2024: "*", 2025: "**"}[year]
    for item in table["data"]:
        cell = item["variables"][key]
        raw = cell["value_raw"]
        if cell["value_code"] != flag or not re.fullmatch(r"\d{1,3}(?:\.\d{3})*,\d{2}", raw):
            raise ValueError(f"Review number or revision of {item['label']} in {path}")
        yield (str(item["kode_wilayah"]), item["label"],
               Decimal(raw.replace(".", "").replace(",", ".")), table["keterangan_data"][flag])
