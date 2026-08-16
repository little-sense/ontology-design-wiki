---
title: Controlled LLM Architecture
description: A reference pipeline for evidence-bound ontology proposals and governed releases.
tags: [llm, architecture, governance]
---

# Controlled LLM Architecture

The architecture separates source processing, semantic proposals, formal
generation, deterministic verification, and authority.

## Pipeline

```text
immutable sources
      ↓
extract + identify source spans
      ↓
structured proposals (terms, definitions, relations, CQs)
      ↓
deduplicate + align with existing ontology
      ↓
reviewed conceptual change set
      ↓
formal RDF/OWL proposal in an isolated branch/module
      ↓
parse → reason → SHACL → CQ tests → metrics → semantic diff
      ↓
domain + ontology review
      ↓
versioned release
```

## Proposal schema

Each proposal should include stable ID, proposed action, target artifact,
definition or axiom, evidence spans, confidence, alternatives, affected CQs,
expected entailments, expected constraints, and model/workflow provenance.

## Isolation boundaries

- Raw sources are immutable.
- Model output is stored as a plan, not written directly into production.
- Formal output lands in a candidate module or branch.
- Validation results are machine-readable and attached to the proposal.
- Only an approved change set reaches the release artifact.

## Recovery behavior

Invalid structured output gets one bounded retry. Persistent failures are saved
for diagnosis and fall back to a stub or human task. A parser or reasoner failure
never triggers silent repair in production; repair creates a new proposal and
re-runs all gates.

## Why this architecture

The local research corpus reports useful LLM performance in decomposed learning
tasks and staged generation, but also syntactic failures, shallow semantics,
missing axioms, inconsistent quality, and incomplete evaluation. The architecture
converts those limitations into explicit control points. See
[LLM and Automation Sources](../literature/llm-sources.md).

