---
title: Review and Governance
description: Assign semantic authority, evidence, approvals, and release responsibility.
tags: [governance, review, provenance]
---

# Review and Governance

Ontology governance decides who may make semantic commitments and how those
decisions remain explainable.

## Distinct review roles

| Role | Primary responsibility |
|---|---|
| Domain expert | Meaning, examples, exclusions, fitness for real use |
| Ontology engineer | Formal commitments, patterns, reuse, inference |
| Data/application owner | Operational constraints, mappings, performance |
| Release steward | Versioning, compatibility, provenance, publication |
| LLM or automation | Proposals, analysis, drafting, repeatable checks—not approval |

The systematic review of LLM-supported ontology engineering reports relatively
limited explicit human participation across surveyed studies and highlights
domain experts, ontology engineers, and evaluators where humans are involved.
That is a warning against treating automated output as governed knowledge. See
[Systematic review](../literature/llm-sources.md#systematic-review).

## Proposal record

Every material change should capture:

- problem and affected competency questions;
- source evidence and alternatives considered;
- proposed semantic and annotation diff;
- automated validation results;
- domain and ontology review decisions;
- compatibility and migration impact;
- final release identifier.

For LLM proposals, also record provider/model, prompt or workflow version,
context sources, structured output, retry/failure state, and reviewer edits.

## Decision rule

Automation may reject a change for a deterministic failure. Automation should
not approve a contested meaning. Approval belongs to accountable reviewers with
the evidence and authority to make the commitment.

