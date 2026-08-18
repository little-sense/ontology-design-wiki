---
title: Phase 006 Engineering Requirements — Source Knowledge Atlas
description: Requirements for traceable per-reference knowledge classification and reliable GitHub Pages publication.
---

# Phase 006 Engineering Requirements — Source Knowledge Atlas

## Goal and source of truth

The active goal is to make the wiki deploy correctly from `main/docs` and satisfy
the four per-reference knowledge categories required by
`/code/docs/initial-requirements.md`: factual, conceptual, meta-conceptual, and
procedural knowledge. This phase closes the gap between the existing thematic
synthesis and source-by-source analysis.

## Requirements

- Give every entry in `research/source-registry.json` one published analysis page.
- On every page distinguish facts, concepts, meta-concepts, and procedures.
- Link every page to the immutable repository reference and state usable locators.
- Mark discovery indexes, rendered companions, incomplete recovery, and inference
  boundaries instead of treating every source as equivalent evidence.
- Publish cross-source category indexes and add them to MkDocs navigation.
- Validate coverage, unique source IDs, required headings, and source links.
- Generate the static site into `docs/` for GitHub Pages `main/docs` hosting.

## Non-goals and assumptions

This phase does not republish copyrighted source text, claim line-level precision
where extraction does not preserve pagination, or treat an HTML snapshot as new
evidence. Concise paraphrase and short evidence locators are sufficient for the
first complete atlas; later review can increase granularity without changing its
contract.

## Architecture and affected layers

- `source/knowledge/`: category indexes and per-source editorial records.
- `research/source-registry.json`: coverage source of truth.
- `scripts/validate-source-knowledge.py`: structural coverage gate.
- `mkdocs.yml`: reader navigation.
- `scripts/validate-site.sh`: integrated validation.
- `docs/`: generated, never hand-edited publication output.

No new library is required. Records use Markdown plus YAML metadata. Source IDs
remain the stable join key; references remain immutable.

## Demo and tests

The demo must show a source page, each category index, a reference link, crawler
blocking, and successful local HTTP requests. Tests must prove 16/16 registry
coverage, four headings per record, a reference link, strict MkDocs build, link
integrity, publication drift control, and existing retrieval behavior.

## Security, risks, acceptance, and rollback

No source text is sent externally and no secrets enter the publication. Principal
risks are unsupported synthesis, false locator precision, duplicate companion
evidence, and stale generated output. Acceptance requires all registered sources,
all four categories, visible caveats, `docs/index.html`, `docs/robots.txt`, and all
checks passing. Rollback is one commit: restore the previous navigation, validator,
and generated site while leaving immutable references untouched.
