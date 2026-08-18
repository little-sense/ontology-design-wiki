---
title: Phase 004 Tooling Knowledge Audit Requirements
description: Requirements for auditing and extending the ontology wiki with implementation guidance grounded in the ontology-tools pilot.
---

# Phase 004 Tooling Knowledge Audit Requirements

## Active User Goal

Re-audit the ontology knowledge base using the completed `repos/ontology-tools`
implementation and add pages explaining how comparable tooling should be built.

## Source of Truth and Goal Alignment

The source product specification remains
[Contextual Ontology Workspace](../specs/contextual-ontology-workspace.md).
The Lenat–Guha and trustworthy-hybrid-AI syntheses supply knowledge-engineering
principles. `repos/ontology-tools` supplies implementation evidence, not external
authority. This phase closes the gap between architecture and executable tooling.

## Phase Goal and Requirements

- Audit canonical coverage against contracts, code evidence, grounding,
  governance, agent interfaces, visualization, and evaluation.
- Add a coherent reader-facing tooling section rather than scattered notes.
- Clearly distinguish source-grounded principles, editorial recommendations,
  and observations from the local implementation.
- Register every new canonical page with stable IDs, topics, sources, and routes.
- Add retrieval cases for tooling questions and preserve perfect recall@5.
- Correct stale Phase 003 planning status using implementation evidence.

## Non-goals and Assumptions

This phase does not copy source code into the wiki, turn a local pilot into a
research benchmark, add new immutable references, or redesign the MkDocs theme.
The implementation repository and existing sources are readable; reviewed docs
remain canonical, while generated HTML is replaceable.

## Affected Layers and Modules

Canonical docs under `docs/tooling/`; navigation and home-page routes; taxonomy,
catalog, retrieval cases, Phase 003 governance records, and Phase 004 delivery
evidence; generated root publication output.

## Dependencies, Architecture, and Data Changes

No new dependency is required. Add `TOP-tooling`, six `KB-TOOLING-*` catalog
records, tooling navigation, and retrieval cases. Preserve the existing source
registry and immutable references. Implementation facts must be labeled as a
case study rather than source-derived general claims.

## Demo and Test Requirements

Demonstrate navigation to every tooling page, answer representative development
queries through deterministic retrieval, and validate the complete catalog.
Run knowledge contracts, retrieval, wiki lint, strict site build, publication
drift, HTTP smoke checks, root validation, and root e2e.

## Security and Sandbox Considerations

Do not publish secrets, private source bodies, credentials, or unsafe agent
instructions. Code examples must reinforce root restriction, non-execution,
proposal-first updates, capability separation, and human authorization.

## Risks, Acceptance Criteria, and Rollback

Risks are overstating pilot maturity, duplicating architecture pages, or blurring
ontology reasoning with LLM grounding. Acceptance requires a gap audit, six
non-duplicative pages, complete catalog/taxonomy/navigation, updated status, and
all checks passing. Roll back the new pages, metadata, and generated output as
one Git change; stable published IDs should be superseded if externally consumed.
