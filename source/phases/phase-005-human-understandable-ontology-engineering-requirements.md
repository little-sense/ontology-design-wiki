---
title: Phase 005 Human-Understandable Ontology Requirements
description: Requirements for processing Information Architecture and applying its lessons to ontology design and publication.
---

# Phase 005 Human-Understandable Ontology Requirements

## Active User Goal

Process `references/Information-Architecture.epub` through the complete knowledge
pipeline and update ontology-design guidance so ontologies are more understandable
to humans.

## Source of Truth and Goal Alignment

The user-selected EPUB is the source for information-architecture lessons. Existing
ontology requirements, governance, and source policy remain authoritative for how
those lessons are transferred. This phase directly improves the human-facing
ontology design track rather than adding an unrelated product feature.

## Phase Goal and Requirements

- Add deterministic, secure EPUB extraction to the reusable engine.
- Preserve the source unchanged and register its hash, authority, license, topics,
  applicability, extraction evidence, freshness, and owner.
- Ingest through `llm_wiki --no-llm` and inspect every spine section.
- Create reviewed source and synthesis notes with chapter-level coverage.
- Publish canonical guidance covering context/content/users, finding and
  understanding, access structures, labels, navigation, search, facets, research,
  multiple views, governance, and evaluation.
- Integrate the lesson into conceptual modeling, representation, start guidance,
  canvas design, checklists, taxonomy, catalog, navigation, and retrieval tests.

## Non-goals and Assumptions

Do not reproduce the copyrighted book, treat IA as ontology semantics, ingest
unselected EPUBs, add live-model synthesis, or make canvas layout authoritative.
Assume the valid EPUB package and local Python dependencies are available.

## Affected Layers, Modules, and Dependencies

Engine: extension list, extractor dispatch, EPUB extractor, tests. Evidence:
references, manifest, normalized extraction, wiki source/synthesis/log. Canonical:
foundations, literature, reference, tooling, taxonomy, catalog, retrieval, and
MkDocs output. Python standard ZIP/XML plus existing BeautifulSoup and markdownify
are sufficient; no dependency is added.

## Architecture, Data, API, and Configuration Changes

EPUB becomes a supported deterministic source type. The extractor reads the OPF
spine without unpacking paths, rejects unsafe members, removes non-content tags,
and emits Markdown plus warnings. Add `SRC-INFORMATION-ARCHITECTURE`,
`TOP-human-understanding`, and `KB-HUMAN-UNDERSTANDING`.

## Demo and Test Requirements

Demonstrate a zero-warning 114,341-word extraction, chapter audit, source and
synthesis pages, canonical navigation, and retrieval of human-understanding
questions. Test spine ordering, content stripping, unsafe paths, all engine tests,
knowledge contracts, retrieval, lint, strict build, publication drift, site HTTP,
root validation, and root e2e.

## Security, Risks, Acceptance, and Rollback

Treat archive members and HTML as untrusted, never extract to disk, reject traversal,
strip scripts/styles/navigation, and publish synthesis rather than full copyrighted
text. Risks are overgeneralizing from web IA, conflating labels with semantics, or
claiming user validation that has not occurred. Acceptance requires complete
pipeline evidence and all checks passing. Rollback reverts the engine support,
source snapshot, records, docs, and generated publication as separate repository
commits; immutable source IDs must not be recycled after publication.
