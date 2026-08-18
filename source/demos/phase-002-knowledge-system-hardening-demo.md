---
title: Phase 002 Knowledge-System Hardening Demo
description: Reproducible command evidence for provenance, retrieval, and publication controls.
---

# Phase 002 Knowledge-System Hardening Demo

## Setup

Run from `/code/repos/ontology-design-wiki` with the versions pinned in
`requirements-docs.txt`. The demonstration is offline and requires no credentials.

## Commands

```bash
python3 scripts/validate-knowledge.py
python3 scripts/evaluate-retrieval.py
python3 -m unittest discover -s tests -p 'test_*.py'
bash scripts/build-site.sh
bash scripts/build-site.sh --check
bash scripts/validate-site.sh
```

From `/code`, complete the integrated checks:

```bash
bash scripts/llm-wiki.sh lint
bash scripts/validate.sh
bash scripts/e2e.sh
```

## Expected and Observed Behavior

The contract validator should report complete, internally consistent registries. The
retrieval suite should report its numerator and denominator and meet recall@5 = 1.0.
Publication unit tests should prove that collisions and tampering fail closed. A normal
build should update the root output and its SHA-256 manifest; immediate check mode should
report no drift. Strict MkDocs and local HTTP smoke checks should pass.

Observed local evidence before integrated closeout: 14/14 immutable sources registered,
15 taxonomy topics, 33 canonical pages, four schemas, retrieval 8/8 at recall@5, three
publication tests passing, 92 hashed public files current, strict MkDocs checks passing,
and HTTP 200 responses for the home and controlled-architecture routes.

## Tamper Demonstration

`tests/test_publication.py` publishes into an isolated temporary repository, changes the
generated `index.html`, and verifies that `--check` exits nonzero with a publication
drift error. It also verifies stale-file cleanup and refusal of a generated `docs/`
collision. The test does not mutate this repository.

## UI Evidence

This phase changes governance and build controls rather than the established visual
design. A new video would not show the acceptance behavior, so command-output evidence
and the generated `publication-manifest.json` are the appropriate demo artifacts. The
existing interface walkthrough remains at `demos/ontology-design-wiki-walkthrough.mp4`.

## Requirement Mapping

| Requirements | Evidence |
| --- | --- |
| KSR-001–KSR-003 | Source registry, taxonomy, catalog, schemas, contract-validator counts |
| KSR-004, KSR-009 | Published lifecycle, contribution, and conflict pages |
| KSR-005 | Publication manifest, build check mode, publication unit tests |
| KSR-006 | Contract validator and strict site validation |
| KSR-007 | Eight labeled cases and reported recall@5 |
| KSR-008 | Context-profile schema, example, and published adaptation guidance |

## Known Gaps

The evaluator is a deterministic lexical baseline, not a semantic search benchmark.
The local-context contract deliberately stops before automatic project-policy rendering.
Both are candidates for later phases after more labeled queries and a real target project
exist.
