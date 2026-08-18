---
title: Phase 002 Knowledge-System Hardening Backlog
description: Testable implementation slices for the governed knowledge-system enhancement.
---

# Phase 002 Knowledge-System Hardening Backlog

## Delivery Sequence

| ID | Slice | Acceptance evidence | Status |
| --- | --- | --- | --- |
| KSH-001 | Add source registry, taxonomy, knowledge catalog, schemas, and an example local-context profile | Contract validator accepts all records and immutable-source hashes | Complete |
| KSH-002 | Publish lifecycle, contribution, conflict, and local-context guidance | Strict MkDocs navigation build includes each page | Complete |
| KSH-003 | Add hashed publication manifest and non-mutating drift check | Two builds agree; a changed generated file makes check mode fail | Complete |
| KSH-004 | Add contract validation and labeled retrieval evaluation | Validation reports registry coverage and retrieval passed/total with recall@5 | Complete |
| KSH-005 | Integrate all checks into repository workflows | Wiki lint, site validation, root validation, and end-to-end checks pass | Complete |
| KSH-006 | Record demo evidence and final delivery status | Demo and status pages link requirements to observed results | Complete |

## Scope Boundaries

This phase strengthens the existing repository architecture. It does not move raw
sources, replace the `llm_wiki` staging engine, automatically promote generated prose,
or impose ontology guidance on another codebase. Automated semantic grading and a
full project-specific renderer remain later-phase candidates after the deterministic
contracts establish a trustworthy baseline.

## Verification Strategy

- Unit tests exercise publication collision, stale-file, manifest, and drift behavior.
- Contract validation checks JSON structure and cross-file invariants offline.
- Retrieval cases measure whether representative user questions find the intended
  canonical guidance in the first five results.
- MkDocs strict mode, local HTTP smoke checks, `llm-wiki lint`, and root harness checks
  provide integration and end-to-end evidence.
