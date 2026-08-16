---
title: Checklists
description: Reusable review gates for ontology design, LLM proposals, and releases.
tags: [reference, checklist, quality]
---

# Checklists

## Requirements gate

- [ ] Purpose, users, and non-goals are explicit.
- [ ] Competency questions have examples, priority, and owners.
- [ ] Scope boundaries and adjacent models are named.
- [ ] Source, licensing, identifier, and interoperability constraints are known.

## Conceptual model gate

- [ ] Important concepts have definitions and boundary examples.
- [ ] Classes, individuals, roles, qualities, and values are distinguished.
- [ ] Subclass links state necessary “is a” relationships.
- [ ] Relations have intended direction, domain, range, and temporal meaning.
- [ ] Reuse decisions compare actual semantic commitments.

## Formal quality gate

- [ ] All serializations parse.
- [ ] OWL profile and imports are controlled.
- [ ] Reasoner reports no unexplained inconsistency or unsatisfiable class.
- [ ] Expected and prohibited entailments pass.
- [ ] SHACL and competency-query fixtures pass.
- [ ] Semantic diff and validation report are attached.

## LLM proposal gate

- [ ] Task and output schema are bounded.
- [ ] Every proposal has source evidence.
- [ ] Existing ontology context was retrieved.
- [ ] Model, prompt/workflow, budget, and retries are recorded.
- [ ] Invalid output falls back safely.
- [ ] Deterministic checks pass after any repair.
- [ ] Domain and ontology reviewers approve the semantic decision.

## Release gate

- [ ] Version, license, provenance, and checksums are present.
- [ ] Documentation and changelog match the artifact.
- [ ] Compatibility, deprecations, and migrations are explained.
- [ ] Canonical publication URLs resolve.
- [ ] The release can be rebuilt from version-controlled inputs.

## Ontology tooling gate

- [ ] Canonical records and derived projections are distinguishable.
- [ ] Stable IDs, lifecycle states, evidence, and contexts validate across files.
- [ ] Code extraction is deterministic, root-restricted, and observation-only.
- [ ] Grounding reports included, excluded, missing, and conflicting context.
- [ ] Read commands are non-mutating and proposal writes do not alter canonical knowledge.
- [ ] Review and promotion use capabilities distinct from proposal authorship.
- [ ] Canvas layout cannot change semantics or bypass governance.
- [ ] Labeled retrieval and end-to-end workflow cases publish denominators.
