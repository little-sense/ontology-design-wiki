---
title: Ontology Design Knowledge Base
description: A source-grounded field guide to ontology design and controlled LLM-assisted engineering.
tags:
  - orientation
---

<div class="od-hero" markdown>

<span class="od-kicker">Field guide</span>

# Design ontologies that survive contact with reality

Move from a vague domain idea to an explicit, testable, governed ontology. This
knowledge base combines foundational ontology-engineering methods with current
evidence about LLM-assisted generation—without confusing fluent output with a
validated model.

[Start with the orientation](start/index.md){ .md-button .md-button--primary }
[See the controlled LLM architecture](llm-assisted/controlled-architecture.md){ .md-button }
[Trace knowledge by source](knowledge/index.md){ .md-button }

</div>

<div class="od-grid" markdown>

<div class="od-card" markdown>

### Frame the problem

Define purpose, users, boundaries, and competency questions before naming
classes. Learn the [requirements discipline](foundations/scope-and-competency-questions.md).

</div>

<div class="od-card" markdown>

### Build the model

Turn domain distinctions into definitions, relations, constraints, and formal
commitments. Follow the [end-to-end lifecycle](workflow/index.md).

</div>

<div class="od-card" markdown>

### Test what matters

Separate taxonomy quality, logical consistency, data conformance, and fitness
for use. Apply the [quality model](quality/index.md).

</div>

<div class="od-card" markdown>

### Use LLMs under control

Let models propose and explain; let parsers, reasoners, tests, evidence, and
review gates decide. Explore the [capability map](llm-assisted/index.md).

</div>

</div>

## The central idea

An ontology is not successful because it has many classes or valid Turtle. It is
successful when its commitments are explicit, its intended questions are
answerable, its inferences are correct, its changes are reviewable, and its
users can maintain it. Foundational methods emphasize scope, iterative capture,
formalization, evaluation, and documentation; contemporary LLM research adds
useful proposal mechanisms but does not remove those responsibilities. See the
[foundational literature](literature/foundational-sources.md) and
[LLM research synthesis](literature/llm-sources.md).

!!! tip "A practical rule"
    Let an LLM draft terms, candidate relations, competency questions, and
    explanations. Only reviewed evidence plus deterministic gates should modify
    a production ontology.

## Choose your route

| If you need to… | Go to… |
|---|---|
| Start a small ontology | [First ontology project](start/first-project.md) |
| Decide between SKOS, RDF, OWL, and SHACL | [Representation choices](foundations/representation-choices.md) |
| Repair a confused class hierarchy | [Taxonomy and OntoClean](quality/taxonomy-and-ontoclean.md) |
| Make an ontology findable and understandable to people | [Designing for human understanding](foundations/designing-for-human-understanding.md) |
| Design CI quality gates | [Reasoning, SHACL, and tests](quality/reasoning-shacl-tests.md) |
| Evaluate an ontology-generating LLM | [Evaluation framework](llm-assisted/evaluation.md) |
| Compare ontology methods | [Method comparison](methods/index.md) |
| Build tools for contextual knowledge and coding agents | [Engineering ontology tooling](tooling/index.md) |
| Trace claims to sources | [Corpus guide](literature/index.md) |

## Evidence and editorial status

The site is an editorial synthesis of 16 locally preserved sources plus curated
links to public standards and tools. Research claims link to literature notes;
recommendations combine those sources with explicit engineering judgment. The
raw ingestion record remains under `wiki/` and `.llm_wiki/`. Read the
[source and access policy](reference/source-policy.md) for boundaries.
