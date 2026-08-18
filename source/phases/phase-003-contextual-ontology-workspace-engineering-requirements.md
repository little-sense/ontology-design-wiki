---
title: Phase 003 Contextual Ontology Workspace Requirements
description: Engineering requirements for the microtheory, code-evidence, agent, review, and visualization roadmap.
---

# Phase 003 Contextual Ontology Workspace Requirements

## Active User Goal

Create a microtheory-oriented ontology workspace that grounds LLM agents,
incorporates source-code evidence, supports governed agent updates, gives humans
inspectable text and canvas surfaces, and closely extends the `llm_wiki` pattern.

## Source of Truth

The source-of-truth product specification is
[Contextual Ontology Workspace Specification](../specs/contextual-ontology-workspace.md).
The Lenat–Guha large-KB synthesis and Lenat–Marcus trustworthy-hybrid-AI
synthesis are architectural inputs, not overriding requirements.

## Why This Phase Advances the Goal

Phase 002 established source provenance, lifecycle controls, stable IDs, and
deterministic publication. Phase 003 turns those controls into an operational
knowledge workspace for agents and human reviewers. Microtheories are the
prerequisite for code grounding, proposals, review, and visualization.

## Phase Goal

Deliver an incremental six-stage product track beginning with validated
microtheory contracts and ending with evaluated agent and human interfaces. The
first executable slice must prove the data model and grounding flow using three
real contexts from this repository before committing to a graph database or
complex UI framework.

## Requirements

- **COW-001:** Define schemas for microtheories, knowledge units, evidence,
  proposals, reviews, semantic diffs, grounding bundles, and canvas views.
- **COW-002:** Implement stable IDs and explicit lifecycle, authority, ownership,
  applicability, freshness, conflict, and supersession fields.
- **COW-003:** Seed at least three real microtheories with inheritance, scope,
  assumptions, defaults, exceptions, vocabulary, and source roots.
- **COW-004:** Extract source-code anchors deterministically at a pinned revision
  without converting observed structure into ratified policy.
- **COW-005:** Provide offline CLI read operations for search, get, context,
  neighborhood, sources, conflicts, questions, and revision diff.
- **COW-006:** Provide proposal-first write operations and prohibit silent agent
  promotion.
- **COW-007:** Produce deterministic grounding bundles with explicit included and
  excluded context, evidence, questions, and lifecycle states.
- **COW-008:** Record human reviews, comments, approval, rejection, correction,
  supersession, and promotion in Git-versioned records.
- **COW-009:** Generate semantic diffs and downstream impact summaries.
- **COW-010:** Provide a local visual canvas for contexts, concepts, evidence,
  conflicts, proposals, and revision comparisons.
- **COW-011:** Expose the stable CLI contract through an MCP-compatible adapter
  after local semantics are proven.
- **COW-012:** Evaluate agent grounding and update quality against labeled tasks,
  including negative, conflict, stale, and abstention cases.
- **COW-013:** Preserve the existing `references → extraction → wiki staging →
  reviewed docs` workflow and publication controls.

## Non-Goals

- Building a general theorem prover or CycL clone.
- Modeling all common-sense knowledge.
- Automatically treating code structure, LLM output, or prose as policy.
- Requiring RDF, JSON-LD, or a graph database as canonical storage.
- Allowing canvas layout to define semantics.
- Deploying a multi-tenant hosted service in the first three stages.
- Supporting arbitrary languages in the first code-extraction slice.

## Assumptions

- Git is the canonical version and audit mechanism.
- Markdown plus YAML/JSON is adequate for initial authoring.
- Python is available for deterministic validators and CLI prototypes.
- The existing `llm_wiki` engine remains the ingestion layer.
- A human reviewer is available for ratification decisions.
- MCP is an adapter over a stable domain API, not the domain model itself.

## Affected Layers and Modules

- Evidence: `references/`, `.llm_wiki/`, `wiki/`, source registry.
- Canonical knowledge: new `microtheories/` and `knowledge/` modules.
- Governance: new `proposals/`, `reviews/`, and semantic-diff records.
- Agent interface: new CLI library and later MCP adapter.
- Human interface: reviewed Markdown, generated review pages, and canvas app.
- Publication: MkDocs navigation, generated assets, manifests, and root output.
- Evaluation: grounding, retrieval, update, review, and UI fixtures.

## Dependency and Library Choices

- Start with Python standard-library JSON/YAML handling already available in the
  project; use JSON Schema contracts without requiring a database.
- Reuse `llm_wiki` extraction rather than creating a second ingestion engine.
- Select a source parser only per supported language and record its installation.
- Defer frontend framework and graph-layout library selection until canvas data
  contracts and expected interaction counts are proven.
- Defer vector-store selection until lexical and structural baselines have labeled
  failures demonstrating the need.

## Architecture Notes

Canonical records remain filesystem-backed and Git-versioned. Indexes, graph
projections, search structures, rendered pages, and canvas layouts are derived.
Read APIs expose authority and evidence; write APIs create proposals. Review and
promotion are separate operations with separate authorization boundaries.

Microtheory inheritance is explicit and acyclic. Overrides require a recorded
exception or precedence rule. The validator fails closed on duplicate IDs,
unknown references, cycles, ambiguous promotion state, missing evidence for
ratified claims, unsafe paths, and stale code anchors.

## Data, API, and Configuration Changes

- Add schema-versioned records under the directories named in the specification.
- Extend catalog and provenance validators to cover the new record graph.
- Add a CLI configuration defining workspace root, repository roots, public/private
  boundary, supported languages, and review policy.
- Emit versioned JSON responses with stable error codes for agent operations.
- Add view definitions that reference stable IDs but contain only projection state.

## Demo Requirements

The final product-track demo must show an agent grounding on a code-change task,
retrieving the correct microtheories, proposing a claim and code relation,
surfacing a conflict, and receiving a human review. The canvas must show current
and proposed states, evidence, lifecycle, and Git revision. Each stage must also
have a non-UI CLI demonstration.

## Test Requirements

- Schema unit tests with valid and invalid fixtures.
- Cycle, duplicate, missing-reference, state-transition, and path-safety tests.
- Code-anchor extraction fixtures pinned to a known repository revision.
- CLI contract and deterministic-output tests.
- Grounding evaluation with precision, recall, irrelevant-context, and missing-
  critical-context metrics.
- Proposal/review/promotion end-to-end tests with rollback.
- Canvas route, filtering, evidence, overlay, accessibility, and revision tests.
- Root validation, `llm_wiki` lint, publication drift, and HTTP smoke checks.

## Security and Sandbox Considerations

Source and proposal text is untrusted. Tools operate only inside configured roots,
do not execute referenced code, reject traversal and symlink escape, redact or
exclude secrets, and separate public from private knowledge. Reviewer identity is
recorded without storing credentials. MCP operations default to read-only or
proposal-only; promotion requires an explicit capability.

## Risks

- Excessive schema complexity could make authoring hostile.
- Microtheory inheritance could recreate opaque logic if precedence is implicit.
- Code extraction may create noisy graphs that obscure domain knowledge.
- Agents may over-trust retrieved context or confuse absence with falsity.
- Review burden may exceed the value of proposed updates.
- Canvas work may dominate before the knowledge model is stable.
- Git may become unwieldy if generated indexes or proposals are too granular.

Mitigations include three-context pilots, readable fixtures, explicit unknown and
conflict states, labeled evaluations, derived indexes, and phase gates before UI
or storage expansion.

## Acceptance Criteria

1. The specification and all four Phase 003 governance artifacts are published.
2. Each backlog slice has a stable ID, scope, implementation and test expectations,
   demo relevance, acceptance criteria, and status.
3. The first-stage schemas and three pilot microtheories can be implemented without
   a database or hosted service.
4. Agent reads, proposals, reviews, promotion, canvas projections, and evaluation
   have explicit trust boundaries and phase ordering.
5. Existing `llm_wiki`, source registry, catalog, lifecycle, and publication
   contracts remain authoritative and compatible.
6. Strict MkDocs build, knowledge validation, retrieval evaluation, wiki lint,
   root validation, and publication drift checks pass after documentation.

## Rollback Plan

Phase 003 adds new versioned directories and documentation without migrating
existing canonical knowledge. Any implementation slice can be rolled back by
removing its derived indexes and reverting its records and navigation entries.
Stable IDs already promoted must be superseded rather than recycled. Existing
`docs/`, `wiki/`, and `llm_wiki` workflows remain usable throughout.
