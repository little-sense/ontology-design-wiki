---
title: End-to-End Ontology Lifecycle
description: A staged lifecycle from requirements through maintained releases.
tags: [workflow, governance]
---

# End-to-End Ontology Lifecycle

The strongest recurring idea across foundational methods is iterative movement
from purpose to capture, formalization, evaluation, documentation, and reuse.
No single linear process eliminates feedback; each stage produces evidence for
revisiting earlier decisions. See the [method comparison](../methods/index.md).

## Lifecycle and gates

| Stage | Main artifact | Exit gate |
|---|---|---|
| Frame | Purpose, scope, stakeholders | Boundaries and owners approved |
| Require | Competency questions and examples | Questions are testable and prioritized |
| Research | Reuse/source inventory | Candidate commitments assessed |
| Conceptualize | Definitions and conceptual model | Domain review passes |
| Formalize | Versioned ontology source | Parses and intended semantics are explicit |
| Verify | Reasoning, shapes, queries, metrics | Automated gates pass |
| Validate | Expert review and application trial | Fitness and meaning accepted |
| Publish | Documentation and release artifacts | Version, provenance, and compatibility recorded |
| Maintain | Change requests and telemetry | Changes repeat the relevant gates |

## Two feedback loops

The **semantic loop** asks whether the model captures intended meaning. The
**operational loop** asks whether it behaves correctly in tools and products.
Passing one does not imply passing the other.

## Minimum viable governance

Every change should identify a rationale, evidence, affected CQs, semantic diff,
automated results, reviewer, and release impact. LLM-generated proposals need the
same record plus model/prompt configuration and an explicit human decision.

## Continue

- [Requirements to model](requirements-to-model.md)
- [Formalize and implement](formalize-and-implement.md)
- [Release and maintain](release-and-maintain.md)

