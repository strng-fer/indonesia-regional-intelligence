"""Read BPS Papua BRS 56/02/94/Th. XXIX, Appendix 2, using pypdf 6.21.1."""

import hashlib
import re
from decimal import Decimal
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader

TITLE = "Keadaan Ketenagakerjaan Papua Pegunungan November 2025"
TABLE = "Lampiran 2 Tingkat Pengangguran Terbuka Menurut Provinsi (persen), Februari 2024-November 2025"
PUBLISHER = "Badan Pusat Statistik Provinsi Papua"
SOURCE_URL = "https://papua.bps.go.id/id/pressrelease/2026/02/06/1426/keadaan-ketenagakerjaan-provinsi-papua-pegunungan--november-2025.html"
DOWNLOAD_URL = "https://webapi.bps.go.id/download.php?f=AQABV5s8QkWxON5RjAEHR5WUXYz6jUIQUdtfd8LGBC9BwXvyRyvIUssFHSBpdQ8jgQb5qRnUFn9WPu1Ni6HMAmayblzO5QaN0Qi7kvLZ8UpYiyZnF1rrYSiQMHb2ZhhPnSsRR-Ut1momS__N1Swt0cuHucMhkDC0AynkqqKTtq-T51_MbmKBbcFGj-UW7OkpI09_vrFNykPEzsxX6r7YNuqxXWEnfEzAvKyypmvgSm6Uryg8sOc9vQx7FH2hna1aUiYjYfSSyJ10rSeudlRqcj2cUrZXFExF3qrzJUf0"
RETRIEVED_AT = "2026-12-13T10:22:39.629136+07:00"
SHA256 = "8af97b3b74e2578a558b00046f9c48e51ccd46b655deaf4d20da24de32a617db"
SNAPSHOT = Path(__file__).resolve().parents[3] / "data/raw/tpt/bps-brs-202511.pdf"
PERIODS = ("2024-02", "2024-08", "2025-02", "2025-08", "2025-11")
HEADER = "Provinsi Februari 2024 Agustus 2024 Februari 2025 Agustus 2025 November 2025"


def rows(path: str | Path = SNAPSHOT) -> list[tuple[str, str, Decimal]]:
    """Return (BPS region label, survey month, percentage on a 0–100 scale)."""
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Review TPT source revision before importing a new PDF.")
    text = PdfReader(BytesIO(raw)).pages[13].extract_text()
    if HEADER not in " ".join(text.split()) or "Lampiran 2" not in text:
        raise ValueError("Unexpected TPT survey columns or appendix.")
    result = []
    regions = set()
    for line in text.splitlines():
        cells = line.rsplit(None, len(PERIODS))
        if len(cells) != 6 or not all(re.fullmatch(r"\d{1,3},\d{2}", s) for s in cells[1:]):
            continue
        region = cells[0].strip()
        if region in regions:
            raise ValueError(f"Repeated TPT region: {region}")
        regions.add(region)
        for period, number in zip(PERIODS, cells[1:], strict=True):
            value = Decimal(number.replace(",", "."))
            if not 0 <= value <= 100:
                raise ValueError(f"TPT outside percentage range: {region} {period}")
            result.append((region, period, value))
    if len(regions) != 39 or "Indonesia" not in regions:
        raise ValueError("Expected 38 provinces and the official national series.")
    return result


if __name__ == "__main__":
    import argparse
    from urllib.request import urlopen

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="Restore the original snapshot only if missing.")
    args = parser.parse_args()
    if args.download and not SNAPSHOT.exists():
        with urlopen(DOWNLOAD_URL, timeout=60) as response:
            content = response.read()
        if hashlib.sha256(content).hexdigest() != SHA256:
            raise ValueError(f"Unexpected download. Review the source page at {SOURCE_URL}")
        SNAPSHOT.parent.mkdir(parents=True, exist_ok=True)
        with SNAPSHOT.open("xb") as target:
            target.write(content)
    records = rows()
    print(f"{len(records)} TPT observations from {SNAPSHOT.name}")
    for name, month, rate in records:
        if name == "Indonesia":
            print(name, month, rate)

