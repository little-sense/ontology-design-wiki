---
title: Phase 005 Human-Understandable Ontology Backlog
description: Delivery slices for EPUB ingestion and information-architecture guidance.
---

# Phase 005 Human-Understandable Ontology Backlog

## HUA-001 — Deterministic EPUB support

**Rationale:** The standard pipeline previously skipped the selected source.
**Affected modules:** engine extensions, dispatch, extractor, tests.
**Implementation:** read container and OPF spine securely, transform content to
Markdown, preserve order and warnings. **Unit tests:** ordered chapters, stripped
script, unsafe package path. **E2E tests:** normal workspace ingestion.
**Demo relevance:** proves repeatable full extraction. **Acceptance:** valid book
extracts without warnings and malformed paths fail safely. **Status:** Complete.

## HUA-002 — Full-source review and staging

**Rationale:** Canonical guidance must reflect the whole book rather than selected
quotes. **Affected modules:** reference, manifest, extracted text, source page,
synthesis, log. **Implementation:** preserve bytes, ingest, measure sections and
words, audit preface through coda, update reviewed staging. **Unit tests:** source
hash and registry coverage. **E2E tests:** lint links and append-only log.
**Demo relevance:** chapter matrix. **Acceptance:** 26 sections and all 13 chapters
are represented with transfer limits. **Status:** Complete.

## HUA-003 — Canonical human-understanding guidance

**Rationale:** Readers need actionable ontology design practices.
**Affected modules:** foundations page and related modeling, representation,
checklist, start, canvas, and literature pages. **Implementation:** synthesize
access structures, labels, placemaking, search, facets, research, views, and
evaluation. **Unit tests:** editorial/link checks. **E2E tests:** strict site build.
**Demo relevance:** primary reader outcome. **Acceptance:** formal semantics remain
distinct from human presentation. **Status:** Complete.

## HUA-004 — Governed registration and publication

**Rationale:** New knowledge must be discoverable, testable, and versioned.
**Affected modules:** source registry, inventory, taxonomy, catalog, navigation,
retrieval suite, generated site, demo, status. **Implementation:** add stable IDs,
routes, retrieval cases, build and record evidence. **Unit tests:** knowledge and
retrieval validation. **E2E tests:** publication drift and HTTP smoke.
**Demo relevance:** complete pipeline. **Acceptance:** all checks pass and status
records commit evidence. **Status:** Complete.
