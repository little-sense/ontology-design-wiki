#!/usr/bin/env python3
"""Validate complete, traceable source-analysis coverage."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "source" / "knowledge" / "sources"
REQUIRED_HEADINGS = (
    "## Factual knowledge",
    "## Key concepts",
    "## Meta-conceptual knowledge",
    "## Procedural knowledge",
    "## Evidence boundary",
)


def main() -> int:
    registry = json.loads((ROOT / "research/source-registry.json").read_text(encoding="utf-8"))
    expected = {source["id"] for source in registry["sources"]}
    found: list[str] = []
    errors: list[str] = []
    for path in sorted(RECORDS.glob("src-*.md")):
        text = path.read_text(encoding="utf-8")
        match = re.search(r"(?m)^source_id: (SRC-[A-Z0-9-]+)$", text)
        if not match:
            errors.append(f"{path.relative_to(ROOT)}: missing source_id")
            continue
        source_id = match.group(1)
        found.append(source_id)
        for heading in REQUIRED_HEADINGS:
            if heading not in text:
                errors.append(f"{path.relative_to(ROOT)}: missing {heading}")
        if "github.com/little-sense/ontology-design-wiki/blob/main/references/" not in text:
            errors.append(f"{path.relative_to(ROOT)}: missing immutable reference link")
        if "Evidence locator" not in text:
            errors.append(f"{path.relative_to(ROOT)}: missing evidence locator")
    duplicates = sorted(source_id for source_id, count in Counter(found).items() if count > 1)
    missing = sorted(expected - set(found))
    extra = sorted(set(found) - expected)
    if duplicates:
        errors.append(f"duplicate source records: {', '.join(duplicates)}")
    if missing:
        errors.append(f"missing source records: {', '.join(missing)}")
    if extra:
        errors.append(f"unregistered source records: {', '.join(extra)}")
    if errors:
        print("Source knowledge validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Source knowledge valid: {len(expected)}/{len(expected)} references have all four knowledge categories and evidence links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
