---
title: Phase 004 Tooling Knowledge Audit Demo
description: Acceptance walkthrough for the ontology tooling development guidance and its governed publication.
---

# Phase 004 Tooling Knowledge Audit Demo

## Setup and Commands

From `repos/ontology-design-wiki`, run knowledge validation, retrieval evaluation,
wiki lint, the strict site build, drift check, and HTTP smoke validation. From
`/code`, run the root validation and e2e scripts.

## Reader Walkthrough

1. Open **Ontology Tooling → Engineering Ontology Tooling**.
2. Inspect the five-gap audit table and architectural boundary.
3. Follow the contracts page to cross-record invariants.
4. Follow code evidence to the explicit included/excluded grounding bundle.
5. Verify the governance page separates proposal, review, and promotion.
6. Inspect canvas projection rules and the comparative evaluation sequence.
7. Search for “build proposal first ontology agent tooling” and “code evidence
   grounding microtheory” and confirm the tooling pages appear in the top five.

## Expected Evidence and Mapping

The canonical catalog should report six additional reader-facing pages and one
new topic. Retrieval must preserve the suite threshold. Strict builds and local
HTTP requests must pass. TKA-001 maps to the audit table; TKA-002 to the tooling
section; TKA-003 to taxonomy/catalog/retrieval/nav; TKA-004 to status correction
and generated publication.

## Observed Behavior and Artifacts

- Knowledge validation reported 15 sources, 16 topics, 41 canonical pages, and
  four schemas.
- Retrieval reported 14/14 cases at recall@5 1.0; every new tooling query found
  its intended route.
- Wiki lint reported zero issues.
- Strict MkDocs generation published 113 files; its repeat build matched the
  112-file content manifest.
- Three site integration tests and local HTTP requests passed.
- Root agent-surface validation passed; all 11 `llm_wiki` tests and its isolated
  e2e workflow passed.
- Generated artifacts include the six `/tooling/` routes, Phase 004 routes,
  search index, sitemap, and publication manifest at the repository root.

This is an editorial and publication phase, not a new UI phase. A new video would
duplicate the existing `repos/ontology-tools/demos/canvas-walkthrough.mp4`; the
observable acceptance artifact here is the built, navigable MkDocs section.

## Known Gaps

The pages describe a local pilot but do not claim production-scale performance.
Hosted collaboration, arbitrary-language extraction, graph databases, embeddings,
and direct canvas review remain evidence-gated extensions.
