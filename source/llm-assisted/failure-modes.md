---
title: LLM Failure Modes
description: Recognize and contain common failures in ontology-oriented model output.
tags: [llm, risk, quality]
---

# LLM Failure Modes

## Fluent but unsupported claims

A plausible definition or relation may not occur in the source. Require evidence
spans and reject proposals that cannot be traced.

## Valid syntax, shallow semantics

NeOn-GPT's evaluation illustrates that generated ontologies can be logically
valid yet contain fewer axioms and weaker subject–relation structure than a gold
ontology. Parsing and consistency are necessary, not sufficient. See
[NeOn-GPT](../literature/llm-sources.md#neon-gpt).

## Serialization errors

RDF/Turtle benchmarks find varying success across correction, generation, and
graph tasks; outputs may remain unparseable or fail task constraints. Always
parse before semantic review.

## Taxonomic shortcuts

Models often follow lexical similarity and may turn roles, phases, attributes,
or instances into subclasses. Apply definitions, counterexamples, and
[OntoClean-style review](../quality/taxonomy-and-ontoclean.md).

## Duplicate concepts and unstable identifiers

Independent generation can create near-duplicates or new names for existing
concepts. Retrieve the current ontology, require a create/update decision, and
resolve candidates against stable identifiers before formalization.

## Missing negative knowledge

Generated models may omit disjointness, exclusions, inverse constraints, and
prohibited entailments. Add negative examples and tests explicitly.

## Evaluation leakage

If prompts expose gold answers or benchmark-specific structure, results may not
generalize. Preserve train/test boundaries and report context supplied.

## Automation bias

Reviewers may approve polished output too quickly. Present evidence, diffs,
failed tests, confidence, and alternatives—not just final prose or Turtle.

