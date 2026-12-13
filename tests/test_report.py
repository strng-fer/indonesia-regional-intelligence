"""Offline checks against the delivered Power BI project and PBIX."""
import base64
import json
import re
import unittest
import zipfile

from scripts.model import BI, MODEL, REPORT, OUTPUT


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((MODEL / "model.bim").read_text("utf-8"))["model"]
        self.definition = REPORT / "definition"

    def test_all_partitions_embed_current_csvs(self):
        self.assertEqual(len(self.model["tables"]), 7)
        for table in self.model["tables"]:
            query = "\n".join(table["partitions"][0]["source"]["expression"])
            token = re.search(r'Binary.FromText\("([^"]+)"', query).group(1)
            self.assertEqual(base64.b64decode(token, validate=True),
                             (OUTPUT / (table["name"] + ".csv")).read_bytes())

    def test_relationships_and_projection_targets(self):
        tables = {t["name"]: t for t in self.model["tables"]}
        links = self.model["relationships"]
        self.assertEqual(len(links), 12)
        self.assertEqual({(r["fromTable"],r["toTable"]) for r in links},
                         {(f,d) for f in tables for d in tables if f.startswith("Fact") and d.startswith("Dim")})
        for link in links:
            self.assertEqual(link["crossFilteringBehavior"], "oneDirection")
            for side in ("from", "to"):
                self.assertIn(link[side+"Column"], {c["name"] for c in tables[link[side+"Table"]]["columns"]})
        for path in self.definition.rglob("visual.json"):
            visual = json.loads(path.read_text("utf-8"))["visual"]
            for role in visual.get("query", {}).get("queryState", {}).values():
                for projection in role["projections"]:
                    (kind, spec), = projection["field"].items()
                    table = tables[spec["Expression"]["SourceRef"]["Entity"]]
                    self.assertIn(spec["Property"], {item["name"] for item in table[kind.lower()+"s"]})

    def test_pbix_contains_model_and_all_pages(self):
        with zipfile.ZipFile(BI / "Indonesia_Regional_Intelligence.pbix") as z:
            self.assertIsNone(z.testzip())
            self.assertGreater(z.getinfo("DataModel").file_size, 0)
            pages = {p for p in z.namelist() if p.endswith("/page.json")}
            self.assertEqual(len(pages), 6)
            for suffix in ("page.json", "visual.json"):
                expected = {"Report/definition/" + p.relative_to(self.definition).as_posix()
                            for p in self.definition.rglob(suffix)}
                self.assertEqual({p for p in z.namelist() if p.endswith("/"+suffix)}, expected)
