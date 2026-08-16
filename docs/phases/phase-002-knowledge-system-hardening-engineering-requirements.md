---
title: Phase 002 Knowledge-System Hardening Requirements
description: Engineering requirements derived from the cross-domain knowledge-system case study.
---

# Phase 002 Knowledge-System Hardening Requirements

## Goal

Turn the published ontology guide into a governed knowledge system whose evidence,
review state, retrieval behavior, and generated output can be inspected and reproduced.
The existing editorial pages remain the canonical human-readable knowledge product.

## Source Learning

The comparison with `docs/building-domain-knowledge-systems.md` showed that a useful
site needs controls beneath the interface. The applicable lessons are stable source
identifiers, explicit boundaries between raw, staged, canonical, and generated
artifacts, lifecycle and ownership metadata, machine-readable taxonomy, deterministic
publication, retrieval evaluation, and a deliberate path for adapting general guidance
to a specific project context.

## Functional Requirements

- **KSR-001 — Provenance registry:** Every immutable source has a stable ID, path,
  digest, authority class, applicability, freshness policy, license note, owner, and
  conflict note.
- **KSR-002 — Knowledge catalog:** Every canonical editorial page has a stable ID,
  route, lifecycle state, owner, taxonomy topics, and supporting source IDs.
- **KSR-003 — Taxonomy contract:** Navigation concepts and knowledge topics are
  represented in a machine-readable, hierarchically valid taxonomy.
- **KSR-004 — Lifecycle governance:** The repository documents extraction, proposal,
  review, promotion, rejection, supersession, and correction rules. Generated model
  output is never treated as approved knowledge by default.
- **KSR-005 — Deterministic publication:** Root publication emits a manifest containing
  input and output hashes plus generator provenance. A check mode detects drift without
  changing the repository.
- **KSR-006 — Contract validation:** Offline validation verifies registries, schemas,
  cross-references, immutable-source hashes, route coverage, and publication safety.
- **KSR-007 — Retrieval evaluation:** A labeled query set reports an explicit
  denominator and recall-at-five, and fails below the agreed threshold.
- **KSR-008 — Local adaptation:** A documented context-profile contract distinguishes
  observed, inferred, ratified, and unknown project facts before general guidance is
  rendered as local policy.
- **KSR-009 — Contributor safety:** Human-edit preservation, ownership, conflict
  handling, and correction procedures are runnable from repository documentation.

## Quality Requirements

- All governance and validation paths must work without network credentials.
- Validation must fail closed for unknown source IDs, invalid parent topics, missing
  canonical pages, changed source bytes, duplicate IDs or routes, and unsafe generated
  paths.
- Publication checks must be deterministic: repeated builds from identical inputs
  produce identical tracked output hashes.
- Existing editorial prose and immutable references must not be rewritten as a side
  effect of introducing machine contracts.
- New automation must use the Python standard library unless an existing documented
  dependency already supplies the capability.

## Acceptance Criteria

1. The source registry covers all files under `references/` and validates their hashes.
2. The catalog covers every reader-facing page selected by its documented scope and all
   catalog routes exist in the generated site.
3. Taxonomy, catalog, source registry, and local-context profile have checked schemas.
4. Lifecycle, contribution, conflicts, and local-context guidance are published pages.
5. Retrieval evaluation reports passed cases over total cases and meets its threshold.
6. `scripts/build-site.sh --check`, `scripts/validate-site.sh`, the wiki lint command,
   and the repository-level validation and end-to-end scripts pass.
7. Demo evidence and delivery status record the exact verification commands and any
   consciously deferred work.
