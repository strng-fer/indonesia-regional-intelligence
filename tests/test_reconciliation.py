"""Reconcile the first release against independently transcribed BPS observations."""

import csv
from decimal import Decimal
from pathlib import Path
import unittest


PROCESSED = Path(__file__).resolve().parents[1] / "data" / "processed"
# kode_wilayah in the province IPM tables for both 2024 and 2025.
PROVINCES = {
    code + "00000"
    for code in (
        "11 12 13 14 15 16 17 18 19 21 31 32 33 34 35 36 51 52 53 "
        "61 62 63 64 65 71 72 73 74 75 76 81 82 91 92 94 95 96 97"
    ).split()
}
INDONESIA = "0000000"
ACEH = "1100000"
JAKARTA = "3100000"
PAPUA = "9400000"
PAPUA_PEGUNUNGAN = "9700000"


class ReconciliationTests(unittest.TestCase):
    def check_fact(self, fact, regions, samples):
        """Check all keys and compare selected values without calling the ETL."""
        path = PROCESSED / f"{fact}.csv"
        actual = {}
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                key = (row["indicator_code"], row["observation_period"], row["region_code"])
                self.assertNotIn(key, actual, f"Duplicate observation in {fact}: {key}")
                actual[key] = row["value"]

        expected = {(metric, period, region) for metric, period in samples for region in regions}
        self.assertSetEqual(set(actual), expected)
        for (metric, period), values in samples.items():
            for region, value in values.items():
                with self.subTest(indicator=metric, period=period, region=region):
                    self.assertEqual(Decimal(actual[metric, period, region]), Decimal(value))

    def test_pdrb(self):
        # Miliar rupiah. In order: pdrb_series/0.html, pdrb/0.html,
        # pdrb_series/2.html and pdrb_series/1.html. None publishes a national row.
        self.check_fact("FactPDRB", PROVINCES, {
            ("ADHB", "2024"): {ACEH: "243202.15", JAKARTA: "3679708.72", PAPUA: "85914.33", PAPUA_PEGUNUNGAN: "26561.43"},
            ("ADHB", "2025"): {ACEH: "257502.43", JAKARTA: "3926153.30", PAPUA: "90513.18", PAPUA_PEGUNUNGAN: "28377.77"},
            ("ADHK", "2024"): {ACEH: "153780.49", JAKARTA: "2151198.76", PAPUA: "51587.16", PAPUA_PEGUNUNGAN: "13798.74"},
            ("ADHK", "2025"): {ACEH: "158340.39", JAKARTA: "2263237.04", PAPUA: "53634.65", PAPUA_PEGUNUNGAN: "14315.57"},
        })

    def test_ipm(self):
        # ipm/ipm_provinsi_{year}_*.html, value_raw by kode_wilayah.
        self.check_fact("FactHDI", PROVINCES | {INDONESIA}, {
            ("IPM", "2024"): {INDONESIA: "75.02", ACEH: "75.36", PAPUA: "73.83", PAPUA_PEGUNUNGAN: "54.43"},
            ("IPM", "2025"): {INDONESIA: "75.90", ACEH: "76.23", PAPUA: "74.69", PAPUA_PEGUNUNGAN: "54.91"},
        })

    def test_poverty(self):
        # BPS_BRS_2536_2025-09.pdf pp. 10–11. Tables 7 (thousands) and 8 (%),
        # columns (6) and (7) report official urban + rural totals.
        self.check_fact("FactPoverty", PROVINCES | {INDONESIA}, {
            ("POV_COUNT", "2025-03"): {INDONESIA: "23854.56", ACEH: "704.69", PAPUA: "171.38", PAPUA_PEGUNUNGAN: "337.32"},
            ("POV_COUNT", "2025-09"): {INDONESIA: "23359.71", ACEH: "703.33", PAPUA: "160.25", PAPUA_PEGUNUNGAN: "308.19"},
            ("POV_RATE", "2025-03"): {INDONESIA: "8.47", ACEH: "12.33", PAPUA: "19.16", PAPUA_PEGUNUNGAN: "30.03"},
            ("POV_RATE", "2025-09"): {INDONESIA: "8.25", ACEH: "12.22", PAPUA: "17.82", PAPUA_PEGUNUNGAN: "27.21"},
        })

    def test_tpt(self):
        # bps-brs-202511.pdf p. 14, Lampiran 2, columns (2) through (6), percent.
        self.check_fact("FactUnemployment", PROVINCES | {INDONESIA}, {
            ("TPT", "2024-02"): {INDONESIA: "4.82", ACEH: "5.56", PAPUA: "5.81", PAPUA_PEGUNUNGAN: "1.18"},
            ("TPT", "2024-08"): {INDONESIA: "4.91", ACEH: "5.75", PAPUA: "6.48", PAPUA_PEGUNUNGAN: "1.32"},
            ("TPT", "2025-02"): {INDONESIA: "4.76", ACEH: "5.50", PAPUA: "6.92", PAPUA_PEGUNUNGAN: "1.68"},
            ("TPT", "2025-08"): {INDONESIA: "4.85", ACEH: "5.64", PAPUA: "6.96", PAPUA_PEGUNUNGAN: "1.68"},
            ("TPT", "2025-11"): {INDONESIA: "4.74", ACEH: "5.60", PAPUA: "7.08", PAPUA_PEGUNUNGAN: "1.55"},
        })


if __name__ == "__main__":
    unittest.main()

