#!/usr/bin/env python3
"""Validate knowledge contracts and their cross-file invariants offline."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_STATES = {"proposed", "reviewed", "promoted", "superseded"}
PROFILE_STATES = {"observed", "inferred", "ratified", "unknown"}


def load(relative: str) -> dict:
    with (ROOT / relative).open(encoding="utf-8") as handle:
        return json.load(handle)


def unique(records: list[dict], field: str, label: str, errors: list[str]) -> set[str]:
    values = [record.get(field) for record in records]
    missing = [index for index, value in enumerate(values) if not value]
    if missing:
        errors.append(f"{label}: missing {field} at records {missing}")
    duplicates = sorted({value for value in values if value and values.count(value) > 1})
    if duplicates:
        errors.append(f"{label}: duplicate {field}: {', '.join(duplicates)}")
    return {value for value in values if value}


def main() -> int:
    errors: list[str] = []
    taxonomy = load("data/taxonomy.json")
    registry = load("research/source-registry.json")
    catalog = load("data/catalog.json")
    profile = load("profiles/example-project.json")

    topics = taxonomy.get("topics", [])
    topic_ids = unique(topics, "id", "taxonomy", errors)
    for topic in topics:
        if not re.fullmatch(r"TOP-[a-z0-9-]+", topic.get("id", "")):
            errors.append(f"taxonomy: invalid ID {topic.get('id')!r}")
        parent = topic.get("parent_id")
        if parent is not None and parent not in topic_ids:
            errors.append(f"taxonomy: unknown parent {parent} for {topic.get('id')}")
        if parent == topic.get("id"):
            errors.append(f"taxonomy: self-parent {parent}")

    sources = registry.get("sources", [])
    source_ids = unique(sources, "id", "source registry", errors)
    registered_paths = unique(sources, "path", "source registry", errors)
    actual_paths = {path.relative_to(ROOT).as_posix() for path in (ROOT / "references").iterdir() if path.is_file()}
    if registered_paths != actual_paths:
        errors.append(f"source registry coverage differs: missing={sorted(actual_paths - registered_paths)}, extra={sorted(registered_paths - actual_paths)}")
    required_source = {"title", "publisher", "authority", "applicability", "license", "freshness", "owner", "conflicts", "topics"}
    for source in sources:
        missing = sorted(field for field in required_source if field not in source or source[field] in (None, ""))
        if missing:
            errors.append(f"source registry: {source.get('id')} missing {', '.join(missing)}")
        path = ROOT / source.get("path", "")
        if path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest != source.get("sha256"):
                errors.append(f"source registry: hash mismatch for {source.get('id')}")
        for topic in source.get("topics", []):
            if topic not in topic_ids:
                errors.append(f"source registry: {source.get('id')} has unknown topic {topic}")

    pages = catalog.get("pages", [])
    page_ids = unique(pages, "id", "knowledge catalog", errors)
    del page_ids
    unique(pages, "path", "knowledge catalog", errors)
    unique(pages, "route", "knowledge catalog", errors)
    for page in pages:
        if not (ROOT / page.get("path", "")).is_file():
            errors.append(f"knowledge catalog: missing page {page.get('path')}")
        if page.get("status") not in ALLOWED_STATES:
            errors.append(f"knowledge catalog: invalid state for {page.get('id')}")
        if not page.get("owner"):
            errors.append(f"knowledge catalog: missing owner for {page.get('id')}")
        for topic in page.get("topics", []):
            if topic not in topic_ids:
                errors.append(f"knowledge catalog: {page.get('id')} has unknown topic {topic}")
        for source_id in page.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"knowledge catalog: {page.get('id')} has unknown source {source_id}")

    for fact in profile.get("facts", []):
        if fact.get("status") not in PROFILE_STATES:
            errors.append(f"local profile: invalid state for {fact.get('key')}")
        if not fact.get("evidence"):
            errors.append(f"local profile: missing evidence for {fact.get('key')}")
        if fact.get("status") == "unknown" and fact.get("value") is not None:
            errors.append(f"local profile: unknown fact {fact.get('key')} must have null value")

    schema_files = sorted((ROOT / "schemas").glob("*.schema.json"))
    for schema_file in schema_files:
        schema = json.loads(schema_file.read_text(encoding="utf-8"))
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            errors.append(f"schema: {schema_file.name} does not declare draft 2020-12")

    if errors:
        print("Knowledge contract validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Knowledge contracts valid: {len(sources)} sources, {len(topics)} topics, {len(pages)} canonical pages, {len(schema_files)} schemas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
