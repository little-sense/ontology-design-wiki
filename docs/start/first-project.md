---
title: Your First Ontology Project
description: A deliberately small, test-driven ontology project recipe.
tags: [workflow, competency-questions, validation]
---

# Your First Ontology Project

Start with one bounded use case and enough formal structure to test it. A useful
first release is usually smaller than the initial domain brainstorm.

## Deliverables for version 0.1

- one purpose statement and one explicit non-goal;
- 5–10 competency questions with example answers;
- a glossary of 15–30 candidate terms;
- stable namespace and identifier policy;
- a class hierarchy with definitions and a few essential relations;
- example individuals or fixture data;
- parser, reasoner, SHACL, and competency-query checks as appropriate;
- a decision log and release note.

## A six-step recipe

### 1. Write a boundary statement

Use the form: “This ontology represents **X** for **Y**, so that **Z**; it does
not attempt to represent **N**.” Boundaries prevent adjacent domain concerns from
silently expanding the model.

### 2. Write competency questions

Each question should name a real information need and include an example answer.
Avoid questions that merely restate a proposed class name. A question such as
“Which inspections establish that a component met a requirement at release?”
reveals entities, relations, time, evidence, and provenance.

### 3. Reuse before inventing

Search relevant standards, reference ontologies, and identifier systems. Reuse
is a semantic commitment, not a copy-paste exercise: verify definitions and
constraints against your use case.

### 4. Model one coherent slice

Write intensional definitions, distinguish classes from individuals, and name
relations in both directions where that aids review. Add axioms only when their
inferences are intended and testable.

### 5. Test at four levels

| Level | Question |
|---|---|
| Syntax | Does the serialization parse? |
| Logic | Is the ontology consistent and are intended entailments produced? |
| Constraints | Does example data conform to operational requirements? |
| Fitness | Can the competency questions be answered correctly? |

### 6. Review the diff, not just the file

Ask a domain expert to review definitions and examples, and an ontology engineer
to review commitments and inference. Release only when failures have owners and
the change can be explained. This human/technical division is reinforced by the
[LLM-assisted ontology engineering literature](../literature/llm-sources.md).

## Exit criteria

- [ ] Every class has a useful definition or an explicit draft marker.
- [ ] Every competency question maps to a test or documented gap.
- [ ] No unsatisfiable named classes remain unexplained.
- [ ] Example data demonstrates intended and prohibited cases.
- [ ] The release can be rebuilt from version-controlled source.

