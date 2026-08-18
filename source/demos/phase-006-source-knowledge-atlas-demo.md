---
title: Phase 006 Demo — Source Knowledge Atlas
description: Walkthrough and validation evidence for source-classified knowledge.
---

# Phase 006 Demo — Source Knowledge Atlas

## Walkthrough

1. Open `/knowledge/` and follow the factual, conceptual, meta-conceptual, and
   procedural indexes.
2. Open `/knowledge/sources/src-lenat-guha/`; inspect the four categories, damaged
   PDF caveat, recovery locator, and immutable-reference link.
3. Open `/knowledge/sources/src-llm-rdf-bench/`; confirm benchmark conclusions are
   scoped to the evaluated setup.
4. Open an HTML companion record and confirm it is not counted as independent
   evidentiary support.
5. Fetch `/robots.txt` and confirm `User-agent: *` plus `Disallow: /`.

## Observed evidence

`scripts/validate-source-knowledge.py` reports 16/16 registry coverage with all
four categories and evidence links. `scripts/validate-site.sh` passes knowledge
contracts (16 sources, 17 topics, 42 catalog pages, four schemas), all 16 retrieval
cases at recall@5 1.0, three publication unit tests, strict MkDocs, generated-link
checks, and local HTTP smoke requests. `scripts/build-site.sh --check` reports 143
generated files matching the publication manifest.
