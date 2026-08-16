#!/usr/bin/env python3
"""Run a small, deterministic retrieval evaluation over canonical Markdown."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STOP = {"a", "an", "and", "are", "between", "do", "for", "from", "how", "i", "in", "is", "of", "the", "to", "using", "what", "with"}


def tokens(text: str) -> list[str]:
    return [token for token in re.findall(r"[a-z0-9]+", text.lower()) if token not in STOP and len(token) > 1]


def main() -> int:
    catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))["pages"]
    suite = json.loads((ROOT / "tests/retrieval-cases.json").read_text(encoding="utf-8"))
    documents = []
    for page in catalog:
        body = (ROOT / page["path"]).read_text(encoding="utf-8")
        title_tokens = tokens(page["title"])
        body_tokens = tokens(body)
        documents.append((page["route"], title_tokens, body_tokens))

    passed = 0
    for case in suite["cases"]:
        query_tokens = tokens(case["query"])
        scored = []
        for route, title_tokens, body_tokens in documents:
            score = sum(8 * title_tokens.count(token) + min(body_tokens.count(token), 5) for token in query_tokens)
            scored.append((score, route))
        ranked = [route for score, route in sorted(scored, key=lambda item: (-item[0], item[1]))[:5] if score > 0]
        hit = any(route in ranked for route in case["expected_routes"])
        passed += int(hit)
        print(f"{case['id']}: {'PASS' if hit else 'FAIL'} expected={case['expected_routes']} top5={ranked}")

    total = len(suite["cases"])
    recall = passed / total if total else 0.0
    print(f"Retrieval recall@5: {passed}/{total} = {recall:.3f} (minimum {suite['minimum_recall']:.3f})")
    return 0 if recall >= suite["minimum_recall"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
