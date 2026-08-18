---
title: Phase 005 Human-Understandable Ontology Demo
description: Pipeline and publication evidence for the Information Architecture synthesis.
---

# Phase 005 Human-Understandable Ontology Demo

## Setup and Commands

Copy the user-supplied EPUB unchanged into workspace `references/`, confirm both
SHA-256 hashes, then run deterministic ingestion with
`scripts/llm-wiki.sh ingest references/ --no-llm`. Run engine tests, wiki lint,
knowledge and retrieval validation, strict build, publication drift, HTTP smoke,
root validation, and root e2e.

## Reader Walkthrough

Open **Foundations → Designing for Human Understanding**. Compare formal and
access structures; inspect concept-page placemaking, label governance, facets,
search behaviors, top-down/bottom-up design, research methods, multiple views,
and evaluation. Follow the evidence link to the foundational source note and the
chapter-by-chapter staging matrix.

## Expected and Observed Behavior

Expected: safe full EPUB extraction, explicit transfer limits, new canonical route,
and retrieval for human-understanding queries. Observed:

- Source and workspace hashes match
  `490c97650bd08cba50b992406e48575e1f3c84488aa7f84e8bc0bf4b70fb4240`.
- Extraction recovered 26 sections and 114,341 words across every chapter with
  zero warnings.
- Engine suite passed 13/13 tests, including EPUB spine order and path safety.
- Knowledge validation passed with 16 sources, 17 topics, 42 canonical pages,
  and four schemas.
- Retrieval passed 16/16 cases at recall@5 1.0.
- Wiki lint reported zero issues.
- Strict generation published 118 files; the repeat build matched the 117-file
  content manifest.
- Three site integration tests, local HTTP smoke, root validation, all engine
  tests, and root e2e passed.

Generated artifacts include the normalized extraction, reviewed staging pages,
the `/foundations/designing-for-human-understanding/` route, search index, sitemap,
and publication manifest.

## Known Gaps and Requirement Mapping

No user study was conducted; the page specifies methods and measures rather than
claiming validated usability. HUA-001 maps to engine support, HUA-002 to source
staging, HUA-003 to canonical guidance, and HUA-004 to governed publication.

This is an editorial and pipeline phase, not a new UI phase. Video is not
applicable; command evidence and the built navigable wiki are the direct artifacts.
