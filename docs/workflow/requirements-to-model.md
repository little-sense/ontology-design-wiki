---
title: Requirements to Model
description: Convert use cases and evidence into reviewed conceptual commitments.
tags: [workflow, requirements, modeling]
---

# Requirements to Model

This stage produces a conceptual model that domain experts can review before
formal syntax obscures disagreements.

## Inputs

- purpose and scope statement;
- prioritized competency questions;
- representative records and counterexamples;
- domain glossaries, policies, standards, and existing ontologies;
- identifier, licensing, and interoperability constraints.

## Work sequence

1. Extract candidate terms without assuming every term is a class.
2. Group synonyms, homonyms, and context-specific senses.
3. Draft definitions and positive/negative examples.
4. Identify identity, part–whole, participation, role, quality, and temporal
   distinctions.
5. Propose taxonomic and non-taxonomic relations separately.
6. Map concepts and relations back to CQs.
7. Compare candidates with reusable external commitments.
8. Review contested decisions and record rationales.

## Useful intermediate table

| Candidate | Kind | Definition status | CQ links | Source | Decision |
|---|---|---|---|---|---|
| Inspection event | Class | Reviewed | CQ-03, CQ-07 | Procedure A | Keep |
| Inspector | Role or person kind? | Contested | CQ-03 | Policy B | Model as role |

The table exposes uncertainty rather than encoding it prematurely.

## LLM assistance boundary

An LLM can extract candidates, normalize wording, detect apparent duplicates,
and suggest missing relations. It should attach evidence and confidence to each
proposal. A domain reviewer decides meaning; an ontology engineer decides the
formal commitment. The staged-task evidence from LLMs4OL supports decomposition,
not autonomous acceptance. See [LLM Research Systems](../methods/llm-research-systems.md).

