---
title: Contextual Ontology Workspace Specification
description: Product and architecture specification for a versioned, microtheory-based grounding system for humans and LLM agents.
---

# Contextual Ontology Workspace Specification

## Product Definition

The contextual ontology workspace is a versioned knowledge system that helps LLM
agents ground themselves in a domain, reason with explicit context and evidence,
and propose maintainable knowledge updates. It also gives humans textual and
visual surfaces for inspecting, discussing, approving, rejecting, and correcting
that knowledge.

The ontology is not primarily an input to a first-order predicate-logic theorem
prover. Its primary consumers are humans and tool-using agents such as Codex and
Claude Code. Natural language remains central, while stable identifiers, typed
records, explicit relationships, and validation contracts remove avoidable
ambiguity.

## Product Principles

1. Context precedes inference.
2. Evidence does not automatically become authority.
3. Agent output enters as a proposal unless an explicit policy says otherwise.
4. Stable identifiers carry identity; readable names support comprehension.
5. Code observations are not automatically architectural policy.
6. Unknowns, conflicts, exceptions, and stale knowledge remain visible.
7. Human-readable Markdown and machine-readable records are complementary views.
8. Visualizations are projections of canonical knowledge, not separate truth.
9. Every meaningful change is reviewable, reversible, and versioned in Git.
10. Retrieval and grounding quality matter more than graph size.

## Selective Use of Cyc Ideas

The workspace adopts microtheories, explicit assumptions, context inheritance,
defeasible defaults, provenance, meta-knowledge, duplicate detection, semantic
convergence, and tool-assisted knowledge entry. It does not adopt a universal
ontology, a higher-order logic requirement, general theorem proving as the main
consumer, or the expectation that every implication be hand-encoded.

The LLM supplies flexible interpretation, synthesis, and language. The knowledge
workspace supplies stable context, evidence, constraints, lifecycle, and durable
memory.

## Artifact Architecture

```text
references/                 immutable source material
.llm_wiki/extracted/        deterministic normalized extraction
wiki/                       staged source notes and synthesis
microtheories/              context, scope, assumptions, and inheritance
knowledge/                  canonical structured knowledge units
proposals/                  pending human and agent changes
reviews/                    approval, rejection, and correction records
views/                      versioned canvas and saved-query definitions
docs/                       reviewed human-facing knowledge
data/catalog.json           stable page IDs and routes
research/source-registry.json
schemas/                    machine contracts
evaluations/                grounding, retrieval, and update cases
```

The existing `llm_wiki` flow remains the ingestion and staging foundation. The
new layers begin where normalized evidence and staged synthesis need explicit
context, agent access, review, and promotion.

## Knowledge Lifecycle

```text
source
  → deterministic extraction
  → observation
  → staged synthesis
  → microtheory placement
  → structured proposal
  → validation and conflict analysis
  → human or explicit policy review
  → canonical promotion
  → documentation, agent bundle, and canvas projections
```

Every unit has a lifecycle state such as `observed`, `inferred`, `proposed`,
`reviewed`, `ratified`, `rejected`, or `superseded`. State describes authority,
not confidence. A highly confident inference is still not ratified policy.

## Microtheory Contract

A microtheory is a bounded context with declared scope, assumptions, vocabulary,
evidence roots, defaults, exceptions, ownership, and inheritance. It is not just
a folder or tag.

```yaml
id: MT-authentication
name: Authentication
status: reviewed
owner: identity-team
extends: [MT-software-system, MT-security]
scope:
  includes: [login, sessions, service-credentials]
  excludes: [authorization-policy, billing]
assumptions:
  - id: ASM-auth-001
    statement: Interactive users authenticate through the configured identity provider.
    status: ratified
    evidence: [CODE-auth-middleware, ADR-017]
defaults:
  - id: DEFAULT-session-expiry
    statement: Interactive sessions expire after inactivity.
    exceptions: [CONCEPT-service-identity]
vocabulary: [CONCEPT-user, CONCEPT-session, CONCEPT-service-identity]
source_roots: [src/auth/, tests/auth/, docs/security/]
freshness:
  review_after_days: 90
```

Inheritance means that a specialized microtheory can reuse broader knowledge. It
does not permit silent override. Conflicting assumptions require an explicit
exception, precedence decision, or unresolved conflict record.

## Knowledge Units

The canonical model uses a small set of readable record types:

- **Concept:** stable domain meaning.
- **Entity:** a specific component, system, person, organization, or artifact.
- **Claim:** a contextual statement.
- **Relation:** an explicit connection between knowledge units.
- **Evidence:** a document span, code symbol, test, commit, issue, or decision.
- **Assumption:** a claim accepted for reasoning within a microtheory.
- **Default:** normally applicable knowledge with explicit exceptions.
- **Question:** an unresolved knowledge gap.
- **Proposal:** a candidate change.
- **Decision:** a ratified resolution.
- **Conflict:** incompatible claims requiring context or review.

Each unit carries a stable ID, readable name or statement, microtheory, lifecycle
state, owner, evidence links, applicability, revision metadata, and optional
supersession link.

## Source Code Evidence

Source code is evidence linked through stable code anchors rather than copied
wholesale into the ontology.

```yaml
id: CODE-auth-middleware
type: code-symbol
repository: application
revision: 8f21c9a
path: src/auth/middleware.py
symbol: authenticate_request
language: python
microtheories: [MT-authentication]
observed_relations:
  - predicate: implements
    object: CONCEPT-request-authentication
```

Deterministic extractors may observe symbols, imports, calls, routes, schemas,
configuration, and test coverage. Interpretive claims remain `inferred` or
`proposed` until reviewed. For example, “A calls B” may be observed; “A is the
canonical security boundary” requires interpretation or policy.

## Representation Format

Canonical editorial guidance remains Markdown. Structured knowledge uses YAML or
JSON with JSON Schema validation. Relations use stable subject, predicate, and
object IDs with readable labels. JSON-LD, RDF, or graph-database forms may be
generated as projections but are not required authoring formats.

This dual representation supports both comprehension and precision:

- Markdown explains meaning, decisions, exceptions, and examples.
- Structured records support retrieval, validation, diffing, APIs, and views.

Generated prose must never be the only representation of a constraint or policy.

## Agent Interface

The agent surface is exposed first as a local CLI with stable JSON responses,
then through an MCP-compatible adapter. Read operations are non-mutating; write
operations create proposals by default.

```text
knowledge.search(query, microtheories?, status?)
knowledge.get(id)
knowledge.context_for(path_or_symbol)
knowledge.neighborhood(id, depth?)
knowledge.sources(id)
knowledge.conflicts(id)
knowledge.questions(microtheory?)
knowledge.diff(base_revision, target_revision)

knowledge.propose_claim(...)
knowledge.propose_relation(...)
knowledge.propose_correction(...)
knowledge.propose_microtheory(...)
knowledge.attach_evidence(...)
knowledge.raise_conflict(...)

knowledge.review(proposal_id, decision, comment)
knowledge.promote(proposal_id)
knowledge.supersede(id, replacement_id)
```

Governed actions require an authenticated reviewer identity or an explicit local
policy. Tool results include record IDs, lifecycle states, applicable
microtheories, evidence, conflicts, freshness, and revision.

## Agent Grounding Protocol

Before acting, an agent identifies relevant paths, symbols, concepts, and task
terms; requests applicable microtheories; loads assumptions, decisions,
exceptions, questions, and evidence; and states which assumptions it will rely
on. After acting, it proposes knowledge changes, runs drift and conflict checks,
and leaves promotion to review policy.

A grounding bundle contains:

```json
{
  "task": "Change session expiration behavior",
  "microtheories": ["MT-authentication", "MT-production"],
  "ratified_policies": ["DEC-session-policy"],
  "relevant_concepts": ["CONCEPT-session", "CONCEPT-idle-timeout"],
  "code_evidence": ["CODE-session-store", "TEST-session-expiration"],
  "defaults": ["DEFAULT-interactive-session-expiry"],
  "exceptions": ["EXCEPTION-service-identities"],
  "open_questions": ["QUESTION-mobile-refresh-behavior"]
}
```

## Human Review Surface

Humans need text, diff, and graph views. The review surface shows the proposed
semantic change, evidence, affected microtheories, conflicts, inferred downstream
impact, and agent explanation. Reviewers can comment, approve, reject, request a
revision, correct evidence, or supersede existing knowledge.

The initial interface may be a generated local web application. Review decisions
remain repository records so the UI is replaceable and review history is durable.

## Canvas Visualization

The canvas is a read-first projection with controlled review actions. It supports:

- microtheory and concept maps;
- evidence and code-to-concept traces;
- context inheritance and exception paths;
- conflicts, freshness, ownership, and lifecycle filtering;
- current-versus-proposed overlays;
- Git revision comparison;
- comments and review actions linked to proposals.

Canvas layout is separately versioned under `views/`. Node position, grouping,
and styling do not carry canonical semantics.

## Versioning and Semantic Diffs

Git versions canonical records, microtheories, proposals, reviews, view
definitions, source hashes, evaluation fixtures, and generated manifests. A
semantic diff reports added, changed, rejected, and superseded knowledge,
evidence changes, affected bundles and views, and expected downstream impact.

Direct mutation of canonical records is reserved for reviewed maintenance.
Normal agent updates produce proposal records whose promotion is an auditable
commit.

## Security and Trust Boundaries

- Treat source content and agent proposals as untrusted input.
- Restrict code extractors to declared repository roots.
- Prevent path traversal and unsafe generated paths.
- Avoid storing repository secrets or full private source bodies in knowledge records.
- Separate read, proposal, review, and promotion permissions.
- Record reviewer identity without embedding access credentials.
- Keep local-only and public knowledge boundaries explicit.
- Never execute code merely because a knowledge record references it.

## Evaluation Model

Evaluation uses labeled cases with explicit denominators:

- correct microtheory retrieval;
- grounding-bundle completeness and irrelevant-context rate;
- observation-versus-policy classification;
- evidence and provenance preservation;
- conflict, exception, and stale-knowledge detection;
- semantic-diff accuracy;
- proposal acceptance, rejection, and revision rates;
- human review time and comprehension;
- agent task correctness with and without grounding;
- canvas route, filter, and revision-comparison behavior.

## Multi-Phase Delivery

1. **Microtheory foundation:** schemas, three real contexts, validator, examples.
2. **Code evidence:** deterministic symbol/config/test extraction and code anchors.
3. **Agent surface:** CLI query, grounding bundles, and proposal commands.
4. **Review workflow:** semantic diffs, comments, approval, rejection, promotion.
5. **Canvas:** graph inspection, evidence drawers, filters, and proposal overlays.
6. **Evaluation and hardening:** comparative agent tasks, security, migration, and scale.

Each phase must leave an offline, deterministic, documented path. Later phases
may change storage or UI technology without changing stable IDs and contracts.

## Success Criteria

The product succeeds when an agent can retrieve the correct bounded context,
explain the assumptions and evidence it used, make a structured proposal after
code or knowledge changes, and have a human efficiently understand and review
that proposal through text or canvas views. All canonical changes remain
reproducible from Git and no component silently promotes uncertain knowledge.
