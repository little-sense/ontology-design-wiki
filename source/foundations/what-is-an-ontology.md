---
title: What an Ontology Is
description: Distinguish ontologies from taxonomies, schemas, vocabularies, and knowledge graphs.
tags: [foundations, modeling]
---

# What an Ontology Is

An ontology is an explicit specification of a conceptualization: a deliberate
account of the kinds of things a community recognizes, how they relate, and
which statements follow from those commitments. The wording originates in the
portable-ontology tradition represented by Gruber and is developed into a
practical engineering process by Uschold, Grüninger, Noy, and McGuinness. See
[Foundational Sources](../literature/foundational-sources.md).

## Nearby artifacts are not interchangeable

| Artifact | Primary job | Typical structure |
|---|---|---|
| Glossary | Stabilize terms and definitions | Terms, definitions, aliases |
| Taxonomy | Organize kinds hierarchically | Broader/narrower or subclass links |
| Thesaurus / SKOS scheme | Support terminology and retrieval | Concepts, labels, semantic relations |
| Data schema | Constrain data shape and storage | Fields, types, cardinalities |
| Ontology | State domain meaning and formal commitments | Classes, relations, axioms, definitions |
| Knowledge graph | Represent claims about particular things | Entities and linked statements |

An ontology may contain a taxonomy and guide a knowledge graph, but neither
alone guarantees clear identity criteria, relation meaning, or inference.

## TBox and ABox

The **TBox** is schema-level knowledge: classes, properties, constraints, and
axioms. The **ABox** is assertional knowledge about individuals. Many systems
called “ontology generation” actually perform ontology-guided extraction into an
ABox. This distinction matters when selecting research, benchmarks, and quality
tests; the [LLM methods comparison](../methods/llm-research-systems.md) marks it explicitly.

## Ontological commitment

Every model chooses what to treat as the same, different, essential, temporal,
dependent, or measurable. Those choices affect interoperability and inference.
A good ontology therefore minimizes unnecessary commitment while making the
commitments required by its purpose explicit.

!!! warning "Formal does not mean correct"
    A document can be valid RDF, consistent OWL, and still model the domain
    poorly. Semantic adequacy and fitness for use require definitions, examples,
    competency tests, evidence, and review.

## Practical test

If changing a term's meaning would change what data is valid, what conclusions
follow, or how systems integrate, you are dealing with an ontological decision—not
just documentation.

