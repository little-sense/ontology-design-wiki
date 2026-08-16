---
title: Formalize and Implement
description: Translate reviewed concepts into versioned, testable ontology artifacts.
tags: [workflow, rdf, owl, validation]
---

# Formalize and Implement

Formalization should make reviewed meaning executable without adding accidental
commitments.

## Establish conventions first

Define base IRIs, identifier persistence, labels and language tags, definition
properties, provenance, ontology metadata, imports, version IRIs, serialization,
and supported OWL profile. A style guide makes diffs reviewable and generation
repeatable.

## Implement in small modules

Use modules aligned to coherent concerns or CQ clusters. Import or align external
ontologies explicitly. Avoid a single generated file whose provenance and
review boundaries are unclear.

## Test continuously

- Parse every serialization.
- Run a reasoner and fail on unexplained inconsistency or unsatisfiable named
  classes.
- Execute expected-entailment and prohibited-entailment tests.
- Validate example data with SHACL where operational conformance matters.
- Execute competency queries against versioned fixtures.
- Track changes in entities, axioms, imports, and annotations.

## Generated Turtle is an intermediate artifact

LLMs can emit Turtle and OWL-like structures, but benchmark results show errors
in syntax correction, serialization, graph comprehension, and larger tasks.
Research ontology-generation systems also report variable modeling quality and
the need for multidimensional evaluation. Treat generated formal text as a
proposal that must parse, reason, test, and survive review. See
[LLM and Automation Sources](../literature/llm-sources.md).

## Definition of done

Formalization is complete for a slice when every introduced commitment has a
rationale, intended behavior has an executable check, failures are understood,
and the resulting documentation is intelligible to a reviewer who did not write
the code.

