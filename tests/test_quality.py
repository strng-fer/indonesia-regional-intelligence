"""Exercise the release gates offline without writing to project outputs."""

from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import pipeline, registry
from scripts.extract.pdrb import source as pdrb
from scripts.extract.tpt import source as tpt
from scripts.transform.facts import transform
from scripts.validate.checks import check, duplicates


class QualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {item["source_id"]: item for item in registry.build()}
        cls.original, cls.crosswalk = transform(registry.ROOT, cls.sources)

    def setUp(self):
        self.data = deepcopy(self.original)

    def test_duplicate_region_even_if_number_of_rows_is_unchanged(self):
        regions = self.data["DimRegion"]
        regions[-2] = regions[0].copy()
        checks = check(self.data, self.sources)[0]
        self.assertIn(("DimRegion", "unique regions", "FAIL"), {
            (c["dataset"], c["test_name"], c["status"]) for c in checks
        })

    def test_repeated_business_key_with_different_value(self):
        rows = self.data["FactUnemployment"]
        rows.append(dict(rows[0], value="0.00"))
        checks, dupes, *_ = check(self.data, self.sources)
        self.assertEqual([(d["table"], d["count"]) for d in dupes], [("FactUnemployment", 2)])
        self.assertTrue(any(c["test_name"] == "duplicate keys" and c["status"] == "FAIL" for c in checks))

    def test_incorrect_month_within_the_source_date_range(self):
        row = self.data["FactUnemployment"][0]
        old_period = row["observation_period"]
        row["observation_period"] = "2024-03"  # No March Sakernas column in this release.
        checks, _, missing, *_ = check(self.data, self.sources)
        self.assertTrue(any(c["dataset"] == "FactUnemployment" and c["status"] == "FAIL" for c in checks))
        self.assertEqual([(m["region_code"], m["reference_period"]) for m in missing],
                         [(row["region_code"], old_period)])

    def test_null_is_missing_zero_is_present(self):
        # Use a province outside the pinned national reconciliation cells.
        row = next(r for r in self.data["FactUnemployment"] if r["region_code"] == "1800000")
        for value, absent in ((None, True), ("", True), ("0.00", False)):
            with self.subTest(value=value):
                row["value"] = value
                checks, _, missing, _, coverage, _ = check(self.data, self.sources)
                entries = [item for item in coverage if item["region_code"] == row["region_code"]
                           and item["reference_period"] == row["observation_period"]
                           and item["dataset_id"] == "TPT"]
                self.assertEqual([e["status"] for e in entries], ["missing" if absent else "present"])
                self.assertEqual(missing, entries if absent else [])
                self.assertEqual(any(c["status"] == "FAIL" for c in checks), absent)
                self.assertEqual(row["value"], value)

    def test_distinct_price_bases_are_valid_but_conflicting_label_is_not(self):
        rows = self.data["FactPDRB"]
        pair = [r for r in rows if r["region_code"] == "1100000" and r["observation_period"] == "2025"]
        self.assertCountEqual([r["indicator_code"] for r in pair], ["ADHB", "ADHK"])
        self.assertEqual(duplicates("FactPDRB", pair), [])
        next(r for r in pair if r["indicator_code"] == "ADHB")["price_basis"] = "ADHK 2010"
        checks = check(self.data, self.sources)[0]
        self.assertTrue(any(c["dataset"] == "FactPDRB" and c["status"] == "FAIL" for c in checks))

    def test_source_rejects_wrong_price_basis_or_year(self):
        path = registry.ROOT / self.sources["ADHB_2025"]["evidence_file"]
        for basis, year in (("ADHK", 2025), ("ADHB", 2024)):
            with self.subTest(basis=basis, year=year), self.assertRaises(ValueError):
                list(pdrb.rows(path, basis, year))

    def test_revised_pdf_fails_hash_check_even_when_table_is_unchanged(self):
        with TemporaryDirectory() as folder:
            changed = Path(folder) / "revised.pdf"
            changed.write_bytes(tpt.SNAPSHOT.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "revision"):
                tpt.rows(changed)

    def test_failed_validation_cannot_publish(self):
        self.data["FactHDI"][0]["value"] = None
        with TemporaryDirectory() as folder:
            root = Path(folder)
            with (patch.multiple(pipeline, OUTPUT=root, LOGS=root, DOCS=root),
                  patch.object(registry, "DOCS", root),
                  patch.object(registry, "build", return_value=list(self.sources.values())),
                  patch.object(pipeline, "transform", return_value=(self.data, self.crosswalk)),
                  self.assertRaisesRegex(ValueError, "Validation failed")):
                pipeline.run()
            self.assertIn("FAIL", (root / "validation_results.csv").read_text(encoding="utf-8"))
            self.assertFalse(list(root.glob("Fact*.csv")))

    def test_publish_rejects_changed_file_before_creating_other_tables(self):
        with TemporaryDirectory() as folder, patch.object(pipeline, "OUTPUT", Path(folder)):
            table = "FactHDI"
            path = Path(folder) / "FactHDI.csv"
            existing = {table: self.data[table]}
            pipeline.publish(existing)
            content = path.read_bytes()
            pipeline.publish(existing)  # An identical replay must be safe.
            self.data[table][0]["value"] = "0.00"
            with self.assertRaisesRegex(ValueError, "FactHDI"):
                pipeline.publish({"FactPoverty": self.data["FactPoverty"], **existing})
            self.assertEqual(path.read_bytes(), content)
            self.assertFalse((Path(folder) / "FactPoverty.csv").exists())


if __name__ == "__main__":
    unittest.main()

