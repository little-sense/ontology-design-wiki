---
title: Start Here
description: How to use the ontology design field guide.
tags: [orientation, workflow]
---

# Start Here

Ontology engineering is the work of making a domain's distinctions explicit
enough that people and software can share, test, and evolve them. The output is
not merely a diagram or vocabulary. It is a maintained set of commitments:
definitions, identifiers, relations, axioms, provenance, tests, and governance.

## Begin with the decision, not the language

Before choosing OWL, drawing a hierarchy, or prompting a model, write down:

1. **Purpose:** what decision, integration, search, validation, or reasoning
   problem should improve?
2. **Users:** who asks questions, authors data, reviews meaning, and approves
   releases?
3. **Scope:** what is inside, adjacent, and deliberately outside the model?
4. **Competency questions:** what questions must the ontology and its data
   answer?
5. **Evidence:** which domain sources and experts justify definitions?
6. **Operational constraints:** identifiers, tooling, profiles, performance,
   release cadence, and compatibility.

This sequence reflects the requirements-first and iterative guidance in
[Ontology Development 101 and Uschold–Grüninger](../literature/foundational-sources.md).

## The working loop

```text
purpose → questions → concepts → formal model → tests → review → release
    ↑                                                        ↓
    └──────────────── evidence and feedback ─────────────────┘
```

The loop matters more than a single methodology name. Each pass should produce
reviewable artifacts and reduce a specific uncertainty.

## Where LLMs fit

LLMs can accelerate candidate extraction, question drafting, mapping, prose
documentation, and formalization proposals. Research systems decompose these
tasks rather than treating ontology generation as one prompt. Their outputs can
still be incomplete, shallow, inconsistent, or syntactically invalid, so the
same requirements and quality loop remains mandatory. See the
[LLM capability map](../llm-assisted/index.md).

## Recommended reading path

1. Build a small, testable slice with [First Ontology Project](first-project.md).
2. Clarify [what an ontology is](../foundations/what-is-an-ontology.md).
3. Write [scope and competency questions](../foundations/scope-and-competency-questions.md).
4. Follow the [end-to-end lifecycle](../workflow/index.md).
5. Apply the [quality model](../quality/index.md).
6. Add LLM assistance only through the [controlled architecture](../llm-assisted/controlled-architecture.md).
7. Design and test the [human information architecture](../foundations/designing-for-human-understanding.md).
