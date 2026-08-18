---
title: Scope and Competency Questions
description: Turn purpose and domain needs into testable ontology requirements.
tags: [requirements, competency-questions]
---

# Scope and Competency Questions

Competency questions (CQs) are natural-language questions an ontology should be
able to support. They connect stakeholder needs to model elements and executable
tests, making them one of the strongest controls against ontology drift.

## Write scope as a contract

Capture purpose, users, covered phenomena, excluded concerns, granularity,
time/geography assumptions, intended inferences, and external models to reuse.
Uschold–Grüninger treats purpose and scope as early lifecycle decisions, while
Ontology Development 101 emphasizes iteration and use-driven modeling. See
[Foundational Sources](../literature/foundational-sources.md).

## A useful CQ has five properties

1. **Relevant:** a real user or system needs the answer.
2. **Concrete:** example inputs and answers can be supplied.
3. **Discriminating:** it exposes missing or incorrect distinctions.
4. **Traceable:** model elements and tests can point back to it.
5. **Bounded:** it does not silently require an adjacent ontology.

### Weak and stronger forms

| Weak | Stronger |
|---|---|
| What assets exist? | Which active assets are assigned to facility X on date Y? |
| Is a product compliant? | Which evidence supports product P's compliance with requirement R at release V? |
| Who owns this? | Which agent held which ownership role over object O during interval T? |

The stronger questions reveal role, time, provenance, identity, and versioning
requirements.

## CQ-to-test traceability

Maintain a table with CQ ID, rationale, example answer, required concepts and
relations, implementation query, fixture, expected result, and status. For
RDF/OWL systems, SPARQL queries often provide executable CQ tests; reasoning may
materialize or entail facts needed by the query.

## LLM assistance

LLMs can propose CQs from user stories and domain documents, cluster duplicates,
and identify missing perspectives. CQ-driven generation studies also use them to
incrementally produce ontology modules. But stakeholders must approve the
questions: a model cannot decide which organizational information needs matter.
See [Ontology generation from requirements](../literature/llm-sources.md#ontology-generation-from-requirements).

## Review questions

- Does each CQ have an owner and example?
- Does the set cover normal, boundary, temporal, and prohibited cases?
- Are unanswered CQs visible rather than quietly dropped?
- Can every proposed class or relation justify itself through a CQ, reuse
  commitment, or governance requirement?

