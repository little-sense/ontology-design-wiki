---
title: Procedural Knowledge Catalog
description: Source-grounded methods, decision processes, validation steps, and failure controls.
---

# Procedural Knowledge Catalog

## Design an ontology

1. State purpose, users, scope, and competency questions.
2. Inspect reusable ontologies and enumerate domain terms.
3. Define classes, hierarchy, properties, constraints, and representative instances.
4. Test the model against competency questions and revise with stakeholders.

Source: [Ontology Development 101](sources/src-ontology101.md).

## Audit a taxonomy

1. Assign justified identity, unity, rigidity, and dependence meta-properties.
2. Test each subsumption edge against OntoClean constraints.
3. Diagnose type/role and identity mistakes with domain experts.
4. Record the modeling decision rather than blindly accepting a tool result.

Source: [OntoClean](sources/src-ontoclean.md).

## Maintain contextual knowledge

1. Declare the context or microtheory in which an assertion holds.
2. Reuse shared concepts and make defaults/exceptions explicit.
3. Preview inherited consequences, duplicates, and constraint violations.
4. Promote only reviewed assertions; version every change.

Source: [Building Large Knowledge-Based Systems](sources/src-lenat-guha.md).

## Use an LLM as an ontology collaborator

1. Select a bounded lifecycle task and retrieve relevant evidence.
2. Ask for structured candidates with source references and uncertainty.
3. Parse output and validate syntax, semantics, constraints, and competency questions.
4. Compare with baselines, inspect errors, obtain expert review, and promote by diff.

Sources: [NeOn-GPT](sources/src-neon-gpt.md), [RDF benchmark](sources/src-llm-rdf-bench.md), [ontology generation](sources/src-llm-generation.md).

## Curate the evidence corpus

1. Inventory candidate sources and access status.
2. Resolve originals, licenses, duplicates, editions, and rendered companions.
3. Register immutable bytes and analyze each source independently.
4. Synthesize only after provenance and evidence roles are explicit.

Source: [ontology-design resource inventory](sources/src-design-resources-md.md).
