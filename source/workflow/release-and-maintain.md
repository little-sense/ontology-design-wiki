---
title: Release and Maintain
description: Govern ontology versions, compatibility, provenance, and change.
tags: [governance, release, maintenance]
---

# Release and Maintain

An ontology becomes infrastructure when other artifacts depend on its
identifiers and semantics. Releases therefore need more than a version number.

## Release package

- canonical ontology artifacts and checksums;
- human-readable documentation;
- machine-readable metadata and license;
- version IRI and compatibility statement;
- change log and semantic diff;
- automated validation report;
- known issues, deprecations, and migration notes;
- source and decision provenance.

## Change classes

| Change | Typical risk | Control |
|---|---|---|
| Label/documentation | Reader or localization impact | Editorial review |
| Additive concept/relation | New inference and reuse impact | Semantic + test review |
| Strengthened axiom | Existing data may become inconsistent | Reasoner and migration review |
| Identifier replacement | Broken integrations | Deprecation and mapping policy |
| Meaning change | Silent semantic incompatibility | New identifier or major release |

## Deprecate; do not erase history

Preserve stable identifiers where possible, annotate deprecation, provide a
replacement or mapping, and specify a migration horizon. Removing terms without
context destroys the evidence needed to interpret old data.

## Maintenance signals

Track failed CQs, recurring SHACL violations, mapping disputes, unused terms,
reasoner performance, support questions, and external dependency changes. These
signals should create reviewable change requests, not automatic ontology edits.

## LLM-generated change proposals

Record input evidence, model and configuration, structured proposal, affected
pages or axioms, deterministic results, reviewer decision, and final diff. This
makes rejection and correction as valuable as acceptance for future iterations.

