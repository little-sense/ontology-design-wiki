---
title: Multi-phase Delivery Plan
description: Executable plan for the ontology design publication.
status: active
---

# Multi-phase Delivery Plan

## Active Goal and Track

Create and publish an editorially useful ontology-design knowledge site from the
existing local corpus. This is the active product track. New engine features and
additional corpus acquisition are deferred unless required by publication.

## Phase 1 — Publication Foundation

**Goal:** establish safe, reproducible MkDocs generation for GitHub Pages main
branch/root hosting.

- Add pinned documentation dependencies and installation notes.
- Configure Material navigation, search, tags, metadata, repository links, and
  project-relative canonical URLs.
- Add styling and a landing-page information architecture.
- Implement staged root publication with collision protection and a generated
  artifact manifest.
- Add strict build and local-link validation.

**Acceptance:** clean strict build; root artifacts publish without touching
sources; local project-root URLs resolve.

## Phase 2 — Foundational Editorial Core

**Goal:** give readers a coherent ontology-engineering path independent of LLMs.

- Publish orientation, ontology distinctions, scope and competency questions,
  conceptual modeling, representation choices, and the end-to-end workflow.
- Publish quality pages for OntoClean, reasoning/SHACL, review, and governance.
- Add glossary and operational checklists.

**Acceptance:** at least ten substantive pages, coherent navigation, explicit
cross-links, citations, and checklists.

## Phase 3 — LLM-assisted Ontology Engineering

**Goal:** synthesize the research corpus into a controlled LLM workflow.

- Map LLM tasks across requirements, term typing, taxonomy discovery, relation
  extraction, formal serialization, validation, and maintenance.
- Compare LLMs4OL, NeOn-GPT, CQ-driven generation, and RDF/Turtle benchmarks.
- Publish a reference architecture with proposal, deterministic validation,
  evidence, review, and release gates.
- Publish an evaluation framework covering syntax, logic, semantics, CQ
  coverage, stability, provenance, and reviewer effort.

**Acceptance:** claims are source-grounded; automation boundaries are explicit;
the architecture is usable as an implementation blueprint.

## Phase 4 — Literature and Source Traceability

**Goal:** make the local corpus discoverable and auditable.

- Create literature notes for each usable source and one visible partial-source
  record.
- Connect editorial pages to literature notes and repository source artifacts.
- Publish source/access policy and corpus coverage limitations.

**Acceptance:** all 14 manifest sources have a public disposition; all major
editorial claims have a traceable evidence path.

## Phase 5 — Quality, Build, and Handoff

**Goal:** prove the site can be served and maintained.

- Run strict MkDocs, editorial, link, generated-root, and HTTP smoke checks.
- Perform responsive HTML spot checks and search-index checks.
- Rebuild twice and confirm source/provenance stability.
- Record demo evidence, known gaps, GitHub Pages configuration steps, and
  repository state.

**Acceptance:** all automated checks pass; generated root contains a complete
project-relative site; no source files are mutated; documentation states the
exact remaining authenticated GitHub publication action.

## Phase 6 — Optional Expansion

Deferred until explicitly selected: credentialed LLM synthesis quality trials,
EPUB ingestion, third-party repository/dataset curation, richer diagrams, and
analytics. None is required for the initial public editorial release.

## Execution Status

The specifications were approved by the user's instruction to plan and execute.
Phases 1–5 completed on 2026-08-16. Phase 6 remains explicitly deferred.

| Phase | Status | Evidence |
|---|---|---|
| 1. Publication foundation | Complete | Strict staged build and guarded 86-file root publication |
| 2. Foundational editorial core | Complete | Start, foundations, workflow, and quality sections |
| 3. LLM-assisted engineering | Complete | Capability, architecture, evaluation, failure, and methods pages |
| 4. Literature traceability | Complete | Fourteen-source disposition and linked literature notes |
| 5. Quality and handoff | Complete | Strict/link/HTTP checks, repeat-build hashes, browser captures, video |
| 6. Optional expansion | Deferred | Requires a new explicit scope decision |
