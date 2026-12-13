"""Validate IRI PBIR files against the Microsoft JSON schemas declared in them."""

import argparse
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urldefrag, urljoin

import requests
from jsonschema import validators
from jsonschema.exceptions import SchemaError
from referencing import Registry, Resource

DEFAULT = Path(__file__).resolve().parents[2] / "powerbi/IRI.Report/definition"
CACHE = Path(tempfile.gettempdir()) / "iri-pbir-schemas"
PREFIX = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/"
SCHEMA = re.compile(re.escape(PREFIX) + r"([A-Za-z]+)/([0-9]+\.[0-9]+\.[0-9]+)/schema\.json")


def files(root):
    yield root / "report.json", "report"
    yield root / "version.json", "versionMetadata"
    yield root / "pages/pages.json", "pagesMetadata"
    pages = sorted(path for path in (root / "pages").iterdir() if path.is_dir())
    if not pages:
        raise ValueError("No page directory found")
    for page in pages:
        yield page / "page.json", "page"
        for visual in sorted((page / "visuals").glob("*")):
            if visual.is_dir():
                yield visual / "visual.json", "visualContainer"


def references(node):
    if isinstance(node, dict):
        if "$ref" in node:
            yield node["$ref"]
        for value in node.values():
            yield from references(value)
    elif isinstance(node, list):
        for value in node:
            yield from references(value)


def load_schema(uri, offline):
    match = SCHEMA.fullmatch(uri)
    if not match:
        raise ValueError(f"Unexpected PBIR schema URI: {uri}")
    cache = CACHE / f"{match[1]}-{match[2]}.json"
    if cache.exists():
        body = cache.read_bytes()
    elif offline:
        raise FileNotFoundError(f"Missing cached schema {uri}. Run once without --offline.")
    else:
        response = requests.get(uri, timeout=30)
        response.raise_for_status()
        body = response.content
    schema = json.loads(body)
    if schema.get("$id") != uri:
        raise ValueError(f"Unexpected schema identity for {uri}")
    validators.validator_for(schema).check_schema(schema)
    if not cache.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(body)
    return schema


def validate(root=DEFAULT, offline=False):
    documents = {}
    for path, kind in files(root):
        try:
            doc = json.loads(path.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as error:
            raise ValueError(f"{path}: {error}") from error
        uri = doc.get("$schema") if isinstance(doc, dict) else None
        match = SCHEMA.fullmatch(uri) if isinstance(uri, str) else None
        if not match or match[1] != kind:
            raise ValueError(f"{path} requires a Microsoft {kind} $schema")
        documents[path] = doc

    # Preload the full schema graph so validation never silently skips external $refs.
    pending = {doc["$schema"] for doc in documents.values()}
    schemas = {}
    while pending:
        uri = pending.pop()
        schemas[uri] = load_schema(uri, offline)
        for ref in references(schemas[uri]):
            target, _ = urldefrag(urljoin(uri, ref))
            if target not in schemas:
                pending.add(target)

    registry = Registry().with_resources(
        (uri, Resource.from_contents(schema)) for uri, schema in schemas.items()
    )
    compiled = {
        uri: validators.validator_for(schema)(schema, registry=registry)
        for uri, schema in schemas.items()
    }
    errors = []
    for path, doc in documents.items():
        for error in compiled[doc["$schema"]].iter_errors(doc):
            errors.append(f"{path.relative_to(root)} {error.json_path}: {error.message}")
    if errors:
        raise ValueError("\n".join(errors))
    return len(documents), len(schemas)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=DEFAULT, help="PBIR definition directory")
    parser.add_argument("--offline", action="store_true", help="Use cached schemas only")
    args = parser.parse_args()
    try:
        count, schemas = validate(args.root, args.offline)
    except (ValueError, OSError, SchemaError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")
    print(f"PASS: {count} PBIR files, {schemas} Microsoft JSON schemas including references.")

