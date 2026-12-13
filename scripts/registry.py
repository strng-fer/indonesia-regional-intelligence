"""Regenerate the approved source register offline. Reject unreviewed snapshot changes."""

import csv
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ""):
    sys.path.insert(0, str(ROOT))

from scripts.extract.ipm import source as ipm
from scripts.extract.poverty import source as poverty
from scripts.extract.tpt import source as tpt

DOCS = ROOT / "docs"
URL = {
    "ADHB": (
        "https://www.bps.go.id/id/statistics-table/3/WkdVMWRYVnBkMnBvVEhKSVkyWXhNblZtTjJSbmR6MDkjMw%3D%3D/"
        "produk-domestik-regional-bruto-atas-dasar-harga-berlaku-menurut-provinsi--miliar-rupiah---2022.html?year={year}"
    ),
    "ADHK": (
        "https://www.bps.go.id/id/statistics-table/3/YjJ0WGNERmxhMUV5UkdoeFIwSXJjRUo0ZERGalVUMDkjMw%3D%3D/"
        "produk-domestik-regional-bruto-atas-dasar-harga-konstan-2010--menurut-provinsi--2014.html?year={year}"
    ),
    "IPM": ipm.URL,
}

# Immutable acquisition times. For PDRB the original filesystem mtime was recorded at intake.
HTML = {
    "ADHB_2024": ("pdrb_series/0.html", "2026-12-13T03:23:31.518624+00:00",
                  "f432fa6be4c4fb913a20bc00570d7bd3b9cef5ff2d285860a1dcc04b6480da72"),
    "ADHB_2025": ("pdrb/0.html", "2026-12-13T03:22:57.065768+00:00",
                  "73b819f100db21592dc5c2ee01c4c76a6dd3dd7f3d4e6362fefab65282a8fcb5"),
    "ADHK_2024": ("pdrb_series/2.html", "2026-12-13T03:23:31.501506+00:00",
                  "ce8d5287aad67c2e34b061e533613dd378042b8a8d4275a35c8c8c651f11bb02"),
    "ADHK_2025": ("pdrb_series/1.html", "2026-12-13T03:23:31.518624+00:00",
                  "07e1e859d14d8104db039c4dd3daf7bbfa8f4b123746a1000d81b0433d1f6c1a"),
    "IPM_2024": ("ipm/ipm_provinsi_2024_20261213T032240Z.html", "2026-12-13T03:22:40.813068+00:00",
                 "8efff870f825a021f79c1ac274029cc5bf49737c3dff13203d1ec5b1622f02bf"),
    "IPM_2025": ("ipm/ipm_provinsi_2025_20261213T032239Z.html", "2026-12-13T03:22:39.599038+00:00",
                 "0d76526b3ffdfc88174fa0c84bee7d1f2d810abf404bc4eb5eb6922007b02339"),
}
NAMES = {
    "ADHB": "PDRB atas dasar harga berlaku",
    "ADHK": "PDRB atas dasar harga konstan 2010",
    "IPM": "Indeks Pembangunan Manusia",
    "POV_RATE": "Persentase penduduk miskin",
    "POV_COUNT": "Jumlah penduduk miskin",
    "TPT": "Tingkat Pengangguran Terbuka",
}
UNITS = {
    "ADHB": "miliar rupiah", "ADHK": "miliar rupiah (harga konstan 2010)",
    "IPM": "poin indeks", "POV_RATE": "persen", "POV_COUNT": "ribu orang", "TPT": "persen",
}
PERIODS = {
    "ADHB": ("2024", "2025"), "ADHK": ("2024", "2025"), "IPM": ("2024", "2025"),
    "POV_RATE": poverty.PERIODS, "POV_COUNT": poverty.PERIODS, "TPT": tpt.PERIODS,
}


def _entry(source_id, path, digest, retrieved_at, title, url, method, revision, download):
    code, year = source_id.rsplit("_", 1)
    start, end = (year, year) if code in URL else (PERIODS[code][0], PERIODS[code][-1])
    provinces_only = code in ("ADHB", "ADHK")
    return dict(
        source_id=source_id, dataset_id=code, indicator_code=code, official_table_title=title,
        publisher=tpt.PUBLISHER if code == "TPT" else "Badan Pusat Statistik",
        source_url=url, source_type="table" if code in URL else "publication",
        download_url_or_method=download, retrieved_at=retrieved_at,
        reference_period_start=start, reference_period_end=end,
        geographic_level="province" if provinces_only else "province|national",
        geographic_coverage="38 provinsi" if provinces_only else "38 provinsi dan Indonesia",
        unit=UNITS[code], methodology_notes=method, revision_notes=revision,
        verification_status="VERIFIED", evidence_file=path.relative_to(ROOT).as_posix(), sha256=digest,
    )


def _html_entry(source_id):
    file, acquired, digest = HTML[source_id]
    path = ROOT / "data/raw" / file
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != digest:
        raise ValueError(f"Review changed source before refresh: {path}")
    table = ipm.parse_table(content.decode("utf-8"))
    code, year = source_id.split("_")
    if table["tahun_data"] != int(year):
        raise ValueError(f"Unexpected reference period in {source_id}")
    revision = f"Versi {table['versi']}, {table['table_created']}. "
    if code == "IPM":
        method = f"{ipm.METHOD}. Indeks tahunan, 0–100, dua desimal."
        revision += "Tidak ada entri change_log dalam arsip."
    else:
        method = ("PDRB tahunan harga berlaku, nominal." if code == "ADHB" else
                  "PDRB tahunan harga konstan 2010 menurut judul dan kolom. Metadata generik PDB (Nominal) tidak sesuai.")
        flag = "*" if year == "2024" else "**"
        revision += f"{flag} {table['keterangan_data'][flag]}. Catatan menyebut 34 provinsi, tabel berisi 38."
    url = URL[code].format(year=year)
    return _entry(source_id, path, digest, acquired, table["judul_tabel"], url, method, revision, url)


def build():
    """Return the nine source records. PDF readers verify the pinned hashes and survey tables."""
    entries = [_html_entry(source_id) for source_id in HTML]
    if len(poverty.observations()) != 78 or len(tpt.rows()) != 195:
        raise ValueError("Unexpected number of BPS survey observations")
    for code, title in (("POV_RATE", "Tabel 8 Persentase"), ("POV_COUNT", "Tabel 7 Jumlah")):
        entries.append(_entry(
            f"{code}_2025", poverty.SNAPSHOT, poverty.SHA256, "2026-12-13T10:22:29.984667+07:00",
            f"{title} Penduduk Miskin Menurut Provinsi, Maret 2025 dan September 2025", poverty.PAGE,
            "Susenas. Pengeluaran per kapita di bawah garis kemiskinan. Total perkotaan dan perdesaan, kolom (6) dan (7).",
            "BRS No. 19/02/Th. XXIX, 5 Februari 2026. Revisi sebelum rilis belum diperiksa.",
            "Unduh Berita Resmi Statistik dari halaman rilis BPS 2536.",
        ))
    entries.append(_entry(
        "TPT_202511", tpt.SNAPSHOT, tpt.SHA256, tpt.RETRIEVED_AT, tpt.TABLE, tpt.SOURCE_URL,
        "Sakernas. Persentase penganggur dalam angkatan kerja, total kedua jenis kelamin. Lampiran 2, halaman 14.",
        "BRS No. 56/02/94/Th. XXIX, 6 Februari 2026. Riwayat revisi per angka tidak tercantum.",
        tpt.DOWNLOAD_URL,
    ))
    return entries


def _inventory(row):
    code = row["indicator_code"]
    periods = PERIODS[code] if code not in URL else [row["reference_period_start"]]
    frequency = "annual" if code in URL else "survey" if code == "TPT" else "semiannual"
    return dict(
        dataset_id=code, indicator_name=NAMES[code], official_title=row["official_table_title"],
        source_url=row["source_url"], source_type=row["source_type"], geographic_level=row["geographic_level"],
        first_available_period=periods[0], latest_available_period=periods[-1],
        observation_frequency=frequency, unit=row["unit"], methodology=row["methodology_notes"],
        download_format="HTML" if code in URL else "PDF", download_status="DOWNLOADED",
        historical_completeness="Lengkap untuk periode yang diperiksa " + ", ".join(periods),
        verification_status=row["verification_status"], source_id=row["source_id"], sha256=row["sha256"],
    )


def _log(entries):
    lines = [
        "# Log pengambilan data BPS", "",
        "Sembilan tabel dari delapan berkas asli. Tabel 7 dan 8 berbagi satu PDF kemiskinan. "
        "Setiap baris [inventaris](data_inventory.csv) dan [register](source_registry.csv) merepresentasikan "
        "satu tabel sumber. Periode awal dan akhir hanya berlaku untuk observasi yang diperiksa.", "",
        "| Sumber | Waktu perolehan | Arsip | Ukuran byte | SHA-256 |",
        "|---|---|---|---:|---|",
    ]
    for item in entries:
        path = item["evidence_file"]
        lines.append(f"| [{item['source_id']}]({item['source_url']}) | {item['retrieved_at']} "
                     f"| [Arsip](../{path}) | {(ROOT / path).stat().st_size} | `{item['sha256']}` |")
    lines.extend([
        "", "## Batas verifikasi", "",
        "- **PASS** — Enam halaman tabel HTML dan dua PDF cocok dengan SHA-256 yang dicatat saat pemeriksaan. "
        "Waktu pengambilan PDRB mengacu pada waktu modifikasi berkas asli saat pertama disimpan, dalam UTC. "
        "Pembuatan ulang register mempertahankan waktu tersebut.",
        "- **WARNING** — Judul dan nama kolom kedua seri ADHK menyatakan harga konstan 2010. "
        "Metadata generik PDB nominal bertentangan dengan keduanya. Catatan PDRB menyebut 34 provinsi, "
        "namun tiap tabel memiliki 38 baris provinsi. Gunakan nilai provinsi apa adanya. "
        "Tidak ada baris PDB Indonesia. Nilai 2024 sementara, 2025 sangat sementara.",
        "- **PASS** — [IPM](research/ipm.md) mencakup dua tahun. [Kemiskinan](research/poverty.md) "
        "mencakup Maret dan September 2025. [TPT](research/tpt.md) mencakup Februari dan Agustus 2024, "
        "Februari, Agustus dan November 2025. Tautan TPT menuju halaman rilis berfungsi sebagai petunjuk. "
        "Bukti yang diperiksa adalah PDF resmi BPS.",
        "- **WARNING** — Berkas eksplorasi di luar register dikecualikan. Cakupan kabupaten/kota, "
        "tahun lain dan revisi terdahulu memerlukan pemeriksaan terpisah.", "",
        "Jalankan `python -B scripts/registry.py` dari akar proyek untuk memeriksa arsip dan menyusun ulang "
        "ketiga dokumen secara luring. Simpan perubahan sumber sebagai arsip baru, catat revisi, "
        "dan tinjau ulang sebelum mengaktifkannya. Perubahan hash menghentikan proses sebelum penulisan.", "",
    ])
    return "\n".join(lines)


def _write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    entries = build()
    inventory = [_inventory(row) for row in entries]
    with (DOCS / "source_registry_template.csv").open(encoding="utf-8-sig", newline="") as source:
        fields = next(csv.reader(source)) + ["sha256", "dataset_id"]
    if any(set(row) != set(fields) for row in entries):
        raise ValueError("Register template mismatch")
    _write_csv(DOCS / "source_registry.csv", fields, entries)
    _write_csv(DOCS / "data_inventory.csv", list(inventory[0]), inventory)
    (DOCS / "data_download_log.md").write_text(_log(entries), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
