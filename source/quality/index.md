---
title: Ontology Quality Model
description: Evaluate syntax, logic, semantics, requirements, operations, and governance separately.
tags: [quality, evaluation]
---

# Ontology Quality Model

Ontology quality is multidimensional. A single score or “valid” label hides
different failure modes.

| Dimension | Core question | Evidence |
|---|---|---|
| Syntactic | Can tools parse the artifact? | Parser result |
| Logical | Are commitments consistent and intended inferences produced? | Reasoner and entailment tests |
| Taxonomic | Do subclass relations respect identity and dependence? | OntoClean-style review |
| Semantic | Do definitions and axioms represent the domain faithfully? | Expert review and examples |
| Requirements | Can prioritized competency questions be answered? | SPARQL/CQ test results |
| Data conformance | Does operational data satisfy explicit constraints? | SHACL report |
| Structural | Is the model concise, connected, and free of obvious pitfalls? | Metrics and pitfall scans |
| Governance | Can decisions, sources, changes, and approvals be traced? | Provenance and release records |
| Usability | Can intended users understand and apply it? | Documentation and user evaluation |

Ontology-generation research increasingly uses multiple evaluation settings
because structural metrics alone miss semantic and requirement failures. See
[LLM and Automation Sources](../literature/llm-sources.md#ontology-generation-from-requirements).

## Build a quality argument

A release should state which dimensions matter for its purpose, which tests
cover them, what thresholds apply, who reviews exceptions, and which dimensions
remain unmeasured. This is stronger than claiming universal quality.

## Avoid proxy collapse

- Parsing is not semantic correctness.
- Consistency is not completeness.
- CQ coverage is not maintainability.
- Similarity to a gold ontology is not the only valid conceptualization.
- Expert approval without executable tests is difficult to reproduce.

Use [taxonomy review](taxonomy-and-ontoclean.md),
[reasoning and constraint tests](reasoning-shacl-tests.md), and
[governance controls](review-and-governance.md) together.

