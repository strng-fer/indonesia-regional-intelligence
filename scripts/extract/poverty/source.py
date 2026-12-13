"""Extract published totals in BPS release 2536, tables 7 and 8."""

import argparse
import hashlib
import re
from decimal import Decimal
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader

PAGE = "https://www.bps.go.id/id/pressrelease/2026/02/05/2536/profil-kemiskinan.html"
SNAPSHOT = Path(__file__).resolve().parents[3] / "data/raw/poverty/BPS_BRS_2536_2025-09.pdf"
SHA256 = "a058a43eaea42ab0cafd4c4d0ef8a97d869209fbc30c7397c02eb7bbba96e6f0"
PERIODS = ("2025-03", "2025-09")


def _verify(content: bytes) -> None:
    digest = hashlib.sha256(content).hexdigest()
    if digest != SHA256:
        raise ValueError(f"Unexpected PDF hash {digest}. Review this version separately.")


def fetch() -> None:
    """Restore an absent snapshot or compare it with a fresh download."""
    import requests
    from bs4 import BeautifulSoup

    with requests.Session() as session:
        page = session.get(PAGE, timeout=30)
        page.raise_for_status()
        link = BeautifulSoup(page.content, "html.parser").select_one("a.download-product")
        if not link or not link.get("href"):
            raise ValueError("BPS release link missing")
        pdf = session.get(link["href"], timeout=60)
        pdf.raise_for_status()
    _verify(pdf.content)
    if SNAPSHOT.exists():
        _verify(SNAPSHOT.read_bytes())
    else:
        SNAPSHOT.parent.mkdir(exist_ok=True, parents=True)
        with SNAPSHOT.open("xb") as stream:
            stream.write(pdf.content)


def _number(token: str) -> Decimal:
    if not re.fullmatch(r"\d{1,3}(?:\.\d{3})*,\d{2}", token):
        raise ValueError(f"Missing or malformed published total {token!r}")
    return Decimal(token.replace(".", "").replace(",", "."))


def _totals(text: str, heading: str) -> dict:
    if heading not in text or "(1) (2) (3) (4) (5) (6) (7)" not in text:
        raise ValueError(f"Unexpected columns for {heading}")
    values = {}
    names = set()
    for line in text.splitlines():
        if not re.match(r"^(?:\d+\. |Indonesia )", line):
            continue
        label, *cells = line.rsplit(maxsplit=6)
        name = re.sub(r"^\d+\. ", "", label)
        if len(cells) != 6 or not name or name in names:
            raise ValueError(f"Malformed or duplicated row in {heading}: {line}")
        names.add(name)
        for period, token in zip(PERIODS, cells[-2:], strict=True):
            values[name, period] = _number(token)
    if len(names) != 39 or "Indonesia" not in names:
        raise ValueError(f"Expected 38 provinces and Indonesia in {heading}")
    return values


def observations() -> list[dict]:
    """Return one row per geography and survey, with % and thousands of people."""
    content = SNAPSHOT.read_bytes()
    _verify(content)
    reader = PdfReader(BytesIO(content))
    counts = _totals(reader.pages[9].extract_text(), "Tabel 7 Jumlah Penduduk Miskin")
    rates = _totals(reader.pages[10].extract_text(), "Tabel 8 Persentase Penduduk Miskin")
    if counts.keys() != rates.keys() or any(rate > 100 for rate in rates.values()):
        raise ValueError("Poverty tables do not reconcile or rate outside 0–100")
    return [
        {
            "region_name": name,
            "observation_period": period,
            "poverty_rate": rates[name, period],
            "poor_population": count,
        }
        for (name, period), count in counts.items()
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="check online or restore pinned PDF")
    if parser.parse_args().fetch:
        fetch()
    rows = observations()
    print(f"{len(rows)} geography-period pairs from {SNAPSHOT.name}")
    for row in rows:
        if row["region_name"] == "Indonesia":
            print(row)
