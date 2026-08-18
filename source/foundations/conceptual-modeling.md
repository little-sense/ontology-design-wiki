---
title: Conceptual Modeling
description: Move from terms to defensible concepts, definitions, relations, and identity conditions.
tags: [modeling, definitions, taxonomy]
---

# Conceptual Modeling

Conceptual modeling turns domain language into explicit distinctions. The main
risk is treating nouns as classes before deciding what they mean.

## Model definitions before hierarchies

For each important concept, record:

- a preferred term and aliases;
- an intensional definition stating necessary characteristics;
- positive, negative, and boundary examples;
- broader and narrower concepts;
- identity or persistence conditions where relevant;
- relationships and their domain/range intent;
- source and steward.

A definition such as “a person responsible for a project” does not establish
whether *Project Manager* is a kind of person, a time-indexed role, or an
assignment relation. Those alternatives produce different inheritance and
change behavior.

## Classes, individuals, roles, and values

- **Class:** a repeatable kind whose instances share defining conditions.
- **Individual:** a particular entity.
- **Role:** a context-dependent status borne by an entity, often temporary.
- **Quality/value:** a measurable or descriptive aspect, sometimes represented
  through a measurement pattern rather than a class hierarchy.

Confusing roles with rigid kinds is a classic taxonomic error addressed by
[OntoClean](../quality/taxonomy-and-ontoclean.md).

## Relations carry commitments

Define relation direction, inverse, domain, range, cardinality expectations,
temporality, transitivity, symmetry, and provenance. Avoid generic relations
such as `relatedTo` when users need a more specific meaning.

## Reuse with semantic due diligence

Reusing an identifier imports meaning, not merely a label. Compare the external
definition and axioms with local examples. Prefer a mapping relation over direct
identity when commitments differ. Record the version and rationale.

## Review technique

Use short scenarios and counterexamples. Ask whether two proposed instances can
be the same thing, whether an entity can stop satisfying a class while remaining
the same entity, and whether subclass statements hold necessarily or only
typically. These questions expose hidden assumptions before formalization.

## Design the human access layer too

The formal hierarchy is not automatically the best navigation system. Record
aliases, audience language, examples, microtheory, evidence, and nearby alternatives,
then provide task, facet, search, and contextual paths to the same stable concept.
Test whether representative users can find and explain it. See
[Designing Ontologies for Human Understanding](designing-for-human-understanding.md).
