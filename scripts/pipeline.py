"""Run offline with python -m scripts.pipeline from the project root."""
import csv
from datetime import datetime, timezone
import io
import json

from scripts import registry
from scripts.transform.facts import transform
from scripts.validate.checks import check

ROOT = registry.ROOT
DOCS = ROOT / "docs"
LOGS = ROOT / "logs"
OUTPUT = ROOT / "data/processed"


def encode(rows, headers=None):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=headers or list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")


def publish(data):
    files = {OUTPUT / (table + ".csv"): encode(rows) for table, rows in data.items()}
    changed = [path.name for path, content in files.items() if path.exists() and path.read_bytes() != content]
    if changed:
        raise ValueError(f"Existing release differs. Review in a separate version before approval: {changed}")
    for path, content in files.items():
        if not path.exists():
            with path.open("xb") as file:
                file.write(content)


def run():
    sources = {r["source_id"]: r for r in registry.build()}
    if len(sources) != 9 or any(s["verification_status"] != "VERIFIED" for s in sources.values()):
        raise ValueError("Unapproved source")
    data, mapping = transform(ROOT, sources)
    checks, dupes, missing, samples, coverage, matrix = check(data, sources)
    (LOGS / "validation_results.csv").write_bytes(encode(checks))
    (LOGS / "duplicate_report.csv").write_bytes(encode(dupes, ["table", "key", "count"]))
    (LOGS / "missing_data_report.csv").write_bytes(encode(missing, list(coverage[0])))
    (LOGS / "reconciliation_report.csv").write_bytes(encode(samples))
    if any(c["status"] != "PASS" for c in checks):
        raise ValueError("Validation failed. Inspect logs/validation_results.csv")
    publish(data)
    registry.main()
    (DOCS / "geographic_crosswalk.csv").write_bytes(encode(mapping))
    (DOCS / "data_availability_matrix.csv").write_bytes(encode(matrix))
    (LOGS / "coverage.csv").write_bytes(encode(coverage))
    return dict(status="PASS", checks=len(checks), observations=len(coverage),
                tables={name:len(rows) for name,rows in data.items()})


if __name__ == "__main__":
    stamp = datetime.now(timezone.utc).isoformat()
    try:
        result = run()
    except Exception as exc:
        result = dict(status="FAIL", error=str(exc))
        raise
    finally:
        with (LOGS / "runs.jsonl").open("a", encoding="utf-8") as log:
            print(json.dumps(dict(started_at=stamp, **result)), file=log)
    print(result)
