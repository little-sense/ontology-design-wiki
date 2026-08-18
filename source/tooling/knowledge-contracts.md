---
title: Knowledge Contracts and Filesystem Architecture
description: Design stable, readable contracts for microtheories, knowledge units, evidence, proposals, reviews, and views.
tags: [tooling, schemas, microtheories, architecture]
---

# Knowledge Contracts and Filesystem Architecture

Build the contract before the interface. A canvas or agent tool created over an
ambiguous record model will make ambiguity faster and harder to see.

## Canonical and derived artifacts

A useful initial layout keeps authoring formats simple:

```text
references/       immutable source material
wiki/             extracted and synthesized staging
microtheories/    context, scope, inheritance, assumptions
knowledge/        concepts, claims, relations, evidence, questions
proposals/        candidate operations against a base revision
reviews/          append-only human decisions and comments
views/            saved filters and layout preferences
schemas/          versioned machine contracts
evaluations/      labeled cases and expected outcomes
```

JSON or YAML records work well for a pilot because Git can version them and both
humans and agents can inspect them. A database may later accelerate queries, but
it should be a projection unless migration evidence justifies changing the
authoritative format.

## Minimum semantics

Each canonical unit needs a stable identifier, type, readable name or statement,
schema version, lifecycle state, owner, applicable microtheories, evidence links,
and supersession metadata where relevant. Lifecycle state expresses authority:
`observed`, `inferred`, `proposed`, `reviewed`, `ratified`, `rejected`, and
`superseded` must not collapse into a confidence score.

A microtheory needs more than a tag. Record its included and excluded scope,
parent contexts, assumptions, defaults, exceptions, vocabulary, source roots,
questions, evidence, owner, and review horizon. Inheritance must be acyclic and
deterministic. A child context may refine a broader one, but a contradiction
requires an explicit exception, precedence decision, or conflict record.

## Validate the graph, not only each file

JSON Schema can check shape, but the most important failures cross files:

- duplicate stable IDs;
- unknown microtheories, evidence, subjects, or objects;
- inheritance cycles;
- illegal lifecycle transitions;
- ratified claims without evidence;
- exceptions that name nothing;
- unsafe absolute or parent-traversal paths;
- a supersession chain that loses the replaced record;
- a proposal whose base revision no longer matches the workspace.

Assign stable error codes to these failures. Human prose is useful for diagnosis;
agents and tests need a durable code such as `UNKNOWN_REFERENCE`,
`INHERITANCE_CYCLE`, or `STALE_BASE`.

## Authoring ergonomics are a quality attribute

Large-KB practice warns that formal precision can become unusable without entry
tools and readable neighborhoods. Keep fixtures short enough to understand in a
review. Prefer explicit fields over compact encodings. Show the inherited context
and edit consequences before promotion. If a knowledgeable person cannot add one
bounded claim without studying internal implementation details, revise the
contract before adding storage or UI complexity.

## Implementation case

`repos/ontology-tools` uses filesystem-backed JSON, versioned schema files, and
a validator that combines record checks with cross-reference and cycle checks.
That is an intentionally small baseline. The durable lesson is the separation of
canonical semantics from replaceable indexes and clients, not the choice of JSON.
