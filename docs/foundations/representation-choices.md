---
title: Representation Choices
description: Choose among SKOS, RDF, OWL, SHACL, and related artifacts by required behavior.
tags: [rdf, owl, shacl, skos]
---

# Representation Choices

Choose a representation from the behavior the product needs, not from the
prestige of the language.

| Need | Likely fit | What it does not guarantee |
|---|---|---|
| Controlled labels and broader/narrower navigation | SKOS | Rich logical class semantics |
| Interchangeable graph statements and identifiers | RDF | Domain correctness or closed-world validation |
| Formal class/property axioms and entailment | OWL 2 | Data completeness or application constraints |
| Operational graph constraints and validation reports | SHACL | Open-world inference equivalent to OWL |
| Queryable acceptance criteria | SPARQL tests | A complete conceptual model |

## RDF is the graph substrate

RDF represents statements as triples with globally usable identifiers. Turtle
is a compact serialization, not a separate semantics. A parser can establish
syntactic validity; it cannot establish that the graph expresses the intended
domain. The RDF/Turtle benchmark literature shows that fluent models can still
produce malformed or task-incorrect output. See
[LLM and Automation Sources](../literature/llm-sources.md#rdf-and-turtle-capability).

## OWL is for entailment

OWL axioms let a reasoner classify concepts, infer relationships, and expose
inconsistency or unsatisfiable classes. Select an OWL profile and expressivity
level that tooling and performance can support. Add an axiom because its
inference is intended—not merely because the syntax permits it.

## SHACL is for conformance

SHACL evaluates data graphs against explicit shapes: required properties,
cardinalities, datatypes, value sets, paths, and custom constraints. It is often
the right place for application-facing rules that are awkward or inappropriate
under OWL's open-world semantics.

## Combine deliberately

A robust stack often uses RDF for interchange, OWL for semantic commitments and
inference, SHACL for data-quality gates, SPARQL for competency tests, and prose
definitions for human review. Document which layer owns each rule so failures
are interpretable.

## Distinguish semantic and presentation representations

Navigation trees, faceted filters, search indexes, diagrams, and generated concept
pages are views of the ontology. They may group or order concepts differently for
an audience, but those choices must not create subclass semantics or change stable
identity. Keep preferred labels and aliases connected to formal IDs, and expose
the view's scope. See
[Designing Ontologies for Human Understanding](designing-for-human-understanding.md).
