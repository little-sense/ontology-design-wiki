---
title: Phase 003 Contextual Ontology Workspace Backlog
description: Testable delivery slices for microtheories, code evidence, agent tools, review, canvas visualization, and evaluation.
---

# Phase 003 Contextual Ontology Workspace Backlog

## Delivery Order

| ID | Title | Dependency | Status |
| --- | --- | --- | --- |
| COW-001 | Microtheory and knowledge contracts | Phase 002 governance | Complete |
| COW-002 | Pilot microtheories | COW-001 | Complete |
| COW-003 | Code-evidence extraction | COW-001, COW-002 | Complete |
| COW-004 | Agent read and grounding CLI | COW-001–COW-003 | Complete |
| COW-005 | Proposal and semantic-diff workflow | COW-004 | Complete |
| COW-006 | Human review and promotion workflow | COW-005 | Complete |
| COW-007 | MCP-compatible agent adapter | Stable COW-004–COW-006 API | Complete |
| COW-008 | Versioned ontology canvas | COW-001, COW-005, COW-006 | Complete |
| COW-009 | Comparative evaluation and hardening | All prior slices | Complete |

## COW-001 — Microtheory and Knowledge Contracts

**Rationale:** All later agent and UI behavior depends on stable, understandable
semantics.

**Affected modules:** `schemas/`, `microtheories/`, `knowledge/`, validator,
catalog, documentation.

**Implementation:** define schema versions, record types, lifecycle states,
authority rules, inheritance, defaults, exceptions, conflicts, evidence, and
supersession; add readable valid/invalid fixtures; extend cross-reference and
cycle validation.

**Unit tests:** duplicate IDs, missing references, inheritance cycles, invalid
states, ratified claims without evidence, unknown exceptions, and unsafe paths.

**E2E tests:** validate a complete small workspace and demonstrate deterministic
failure after mutating each core invariant.

**Demo relevance:** foundation for inspecting a complete microtheory record and
its knowledge neighborhood.

**Acceptance criteria:** schemas and validator support all required unit types;
valid fixtures pass and every negative fixture fails with a stable error code.

**Status:** Complete in `repos/ontology-tools`.

## COW-002 — Pilot Microtheories

**Rationale:** Real contexts reveal whether the contracts are usable before APIs
and UI solidify them.

**Affected modules:** `microtheories/`, `knowledge/`, `docs/`, evaluation fixtures.

**Implementation:** model three repository contexts—knowledge ingestion,
canonical publication, and agent governance—with explicit scope, inheritance,
assumptions, defaults, exceptions, vocabulary, sources, owners, and questions.

**Unit tests:** record validation and context-resolution order.

**E2E tests:** request context for representative files and ensure correct
contexts are included while an unrelated context is excluded.

**Demo relevance:** first human-readable context map.

**Acceptance criteria:** three reviewed contexts validate, contain evidence, and
support at least six labeled context-selection cases.

**Status:** Complete in `repos/ontology-tools`.

## COW-003 — Code-Evidence Extraction

**Rationale:** Agents need grounded links to implementation without treating
code structure as domain policy.

**Affected modules:** extractor library, `knowledge/code/`, repository config,
schemas, tests.

**Implementation:** support one initial language used by the pilot repository;
extract files, symbols, imports/calls, tests, routes or configuration where
applicable; record revision and source spans; classify results as observations.

**Unit tests:** parser fixtures, renamed and deleted symbols, revision mismatch,
secret exclusion, symlink escape, and deterministic ordering.

**E2E tests:** index the selected repository twice and prove identical output;
change a fixture and report a semantic code-anchor diff.

**Demo relevance:** code-to-concept evidence trace.

**Acceptance criteria:** all anchors resolve to the pinned revision, no extractor
output is ratified automatically, and stale anchors are detected.

**Status:** Complete in `repos/ontology-tools`.

## COW-004 — Agent Read and Grounding CLI

**Rationale:** A stable local interface must precede MCP and graphical clients.

**Affected modules:** CLI, query/index library, grounding-bundle schema,
evaluation cases, operator documentation.

**Implementation:** add `search`, `get`, `context-for`, `neighborhood`, `sources`,
`conflicts`, `questions`, `diff`, and `ground` commands with versioned JSON and
human-readable output.

**Unit tests:** argument parsing, stable JSON, unknown IDs, ambiguous context,
filters, deterministic bundles, and no-result behavior.

**E2E tests:** ground representative code tasks and compare returned critical and
irrelevant context against labels.

**Demo relevance:** primary non-UI agent demonstration.

**Acceptance criteria:** read operations are offline and non-mutating; grounding
reports included, excluded, missing, stale, and conflicting context explicitly.

**Status:** Complete in `repos/ontology-tools`.

## COW-005 — Proposal and Semantic-Diff Workflow

**Rationale:** Agent knowledge updates need a safe state before canonical change.

**Affected modules:** `proposals/`, proposal CLI, semantic-diff engine, schemas,
tests, documentation.

**Implementation:** propose claims, relations, corrections, contexts, evidence,
and conflicts; validate base revision; compute stable semantic diffs and affected
records; prevent direct promotion.

**Unit tests:** stale base, duplicate proposal, invalid transition, conflicting
change, supersession, and deterministic diff rendering.

**E2E tests:** create a proposal from a simulated code change and reproduce its
diff from Git.

**Demo relevance:** current-versus-proposed overlay source.

**Acceptance criteria:** every proposal identifies author/agent, base revision,
evidence, microtheory, impact, and lifecycle; canonical knowledge remains unchanged.

**Status:** Complete in `repos/ontology-tools`.

## COW-006 — Human Review and Promotion Workflow

**Rationale:** Human feedback must be durable, attributable, and separate from
generation.

**Affected modules:** `reviews/`, review CLI, promotion service, audit records,
tests, generated review pages.

**Implementation:** comment, request revision, approve, reject, correct,
supersede, and promote; enforce role/capability boundaries; create promotion
commit metadata and rollback instructions.

**Unit tests:** authorization, state transitions, double review, stale proposal,
rejected promotion, and supersession preservation.

**E2E tests:** proposal → requested revision → revised proposal → approval →
promotion → rollback/supersession.

**Demo relevance:** completes the human-in-the-loop scenario.

**Acceptance criteria:** review history is append-only, promotion is reproducible,
and no proposal can promote itself without explicit policy evidence.

**Status:** Complete in `repos/ontology-tools`.

## COW-007 — MCP-Compatible Agent Adapter

**Rationale:** Codex and Claude Code need a standard tool surface once local
semantics are stable.

**Affected modules:** MCP server/adapter, tool schemas, capability configuration,
integration tests, agent instructions.

**Implementation:** map CLI/domain operations to MCP tools; expose read and
proposal capabilities by default; make review and promotion separately enabled;
return stable structured errors and revision metadata.

**Unit tests:** schema parity, capability denial, malformed requests, result size,
and redaction.

**E2E tests:** run an agent fixture that grounds, reads evidence, and creates a
proposal without receiving promotion capability.

**Demo relevance:** real agent-surface demonstration.

**Acceptance criteria:** adapter behavior matches CLI contracts and cannot bypass
workspace roots, lifecycle, or authorization.

**Status:** Complete in `repos/ontology-tools`.

## COW-008 — Versioned Ontology Canvas

**Rationale:** Humans need to understand relationships and proposed change impact
without reading raw records.

**Affected modules:** canvas application, projection API, `views/`, static build,
UI tests, accessibility documentation.

**Implementation:** microtheory and concept maps, filters, evidence drawer,
code links, conflicts, freshness, ownership, proposal overlay, revision compare,
comments, and review actions; store layouts separately from semantics.

**Unit tests:** projection correctness, filters, stable view schema, missing node,
and layout non-authority.

**E2E tests:** open a saved view, inspect evidence, compare revisions, review a
proposal, refresh, and verify durable state.

**Demo relevance:** required visual walkthrough and video.

**Acceptance criteria:** users can trace a claim to evidence, distinguish current
from proposed state, filter by context/status, and review without editing canonical
graph data directly.

**Status:** Complete in `repos/ontology-tools`.

## COW-009 — Comparative Evaluation and Hardening

**Rationale:** The product must demonstrate that grounding and governance improve
real agent and human outcomes.

**Affected modules:** `evaluations/`, security tests, performance harness,
documentation, demo, delivery status.

**Implementation:** compare agent tasks with and without grounding; measure
retrieval, task correctness, provenance, policy classification, update quality,
human review time, latency, abstention, and failure severity; test adversarial
sources and proposals.

**Unit tests:** metric calculations, denominators, fixture integrity, and report
reproducibility.

**E2E tests:** full ingest → context → grounding → code task → proposal → review →
promotion → publication → canvas flow.

**Demo relevance:** final outcome demonstration and phase evidence.

**Acceptance criteria:** reports include all cases and abstentions, grounded agents
meet agreed improvement thresholds without unacceptable irrelevant context or
unsafe promotions, and all security and workflow checks pass.

**Status:** Complete in `repos/ontology-tools`.

## Replanning Gates

- Do not select a database before filesystem fixtures exceed measured limits.
- Do not select a canvas framework before view contracts and interactions stabilize.
- Do not add embeddings before labeled lexical/structural failures justify them.
- Do not expose promotion through MCP before review authorization is tested.
- Stop and amend requirements if pilot microtheories cannot be read and edited
  comfortably by both humans and agents.
