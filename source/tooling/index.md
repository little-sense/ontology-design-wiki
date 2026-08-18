---
title: Engineering Ontology Tooling
description: Architecture and delivery guidance for tools that ground agents, govern knowledge changes, and help humans inspect contextual ontologies.
tags: [tooling, knowledge-systems, agents, governance]
---

# Engineering Ontology Tooling

Ontology tooling turns modeling policy into repeatable behavior. It should help
people and agents find applicable context, inspect evidence, propose changes,
understand consequences, and preserve review history. It should not quietly
decide which generated statement becomes authoritative.

This section translates the knowledge-system lessons in
[large knowledge-base engineering](../methods/large-knowledge-base-engineering.md)
and [trustworthy hybrid AI](../llm-assisted/trustworthy-hybrid-ai.md) into a
development architecture. `repos/ontology-tools` is a local implementation case
study, not an external authority: its code demonstrates one testable realization
of these principles.

## Re-audit findings

The knowledge base already covered ontology scope, representation, formal
quality, LLM proposal controls, provenance, and microtheory-oriented architecture.
The audit found five missing operational bridges:

| Missing bridge | Why it matters | Added guidance |
|---|---|---|
| Editorial ideas to machine contracts | Names and prose alone cannot enforce invariants | [Knowledge contracts and storage](knowledge-contracts.md) |
| Repository code to contextual evidence | Agents need implementation grounding without treating code as policy | [Code evidence and grounding](code-evidence-and-grounding.md) |
| Generated change to durable authority | A prompt convention is not an authorization boundary | [Proposals, review, and agent interfaces](proposal-review-and-agent-interfaces.md) |
| Canonical graph to human comprehension | Reviewers need inspectable projections and consequences | [Canvas and semantic views](canvas-and-semantic-views.md) |
| Architecture to executable delivery | Quality claims need negative tests, e2e evidence, and measured retrieval | [Build and evaluate the toolchain](development-and-evaluation.md) |

## Architectural boundary

```text
immutable sources ──→ extraction and staging
                           ↓
repository code ───→ observed evidence
                           ↓
                 contextual grounding
                           ↓
                    agent proposal
                           ↓
              validation + human review
                           ↓
                  canonical promotion
                           ↓
             docs, API, and canvas views
```

The arrows do not imply equal authority. Sources and code can support claims;
they do not ratify them. Search, indexes, grounding bundles, and canvas layouts
are derived projections. Canonical knowledge and review records remain stable,
readable, versioned artifacts.

## A practical development order

1. Define lifecycle, identifiers, context, evidence, and reference invariants.
2. Model several real microtheories before choosing a database.
3. Extract one language deterministically and label output as observation.
4. Stabilize local read and grounding commands.
5. Add proposal and semantic-diff records before any agent write adapter.
6. Separate review and promotion capabilities.
7. Generate a canvas from the same canonical records.
8. Compare grounded and ungrounded tasks with explicit denominators.

This order keeps the domain model independent of a particular CLI, MCP server,
frontend, vector store, or graph database. Those technologies may change; the
meaning of a stable ID or an approved decision must not.

## What success looks like

A successful tool does more than retrieve related text. It tells an agent and a
reviewer which context applies, what was included and excluded, which claims are
authoritative, what evidence supports them, which conflicts remain unresolved,
and what a proposed change would affect. It fails closed when references are
unknown, paths escape configured roots, promotion lacks approval, or the base
revision is stale.
