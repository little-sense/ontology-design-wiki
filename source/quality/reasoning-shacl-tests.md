---
title: Reasoning, SHACL, and Tests
description: Build deterministic gates for ontology logic, data constraints, and competency questions.
tags: [quality, owl, shacl, testing]
---

# Reasoning, SHACL, and Tests

Different validators answer different questions. A reliable pipeline combines
them instead of asking one tool to stand in for all quality.

## Recommended gate sequence

1. **Parse:** reject malformed RDF/Turtle or ontology syntax.
2. **Profile:** verify permitted OWL profile and unsupported constructs.
3. **Reason:** classify and detect inconsistency or unsatisfiable named classes.
4. **Entailment tests:** assert conclusions that must and must not follow.
5. **SHACL:** validate representative data against operational constraints.
6. **CQ queries:** execute competency questions over fixtures and inferred data.
7. **Structural checks:** detect missing annotations, cycles, disconnected terms,
   and known modeling pitfalls.
8. **Diff:** report semantic and annotation changes for review.

## Open-world reasoning versus validation

OWL generally does not infer falsity from missing information. If a person lacks
a recorded birth date, OWL does not conclude they have none. SHACL can report
that an application-required property is missing. Keep these semantics explicit
so application rules are not mistakenly encoded as ontological truths.

## Test design

Use small fixtures that isolate one behavior. Include positive, negative,
boundary, temporal, and migration cases. Give each test an owner and link it to
a CQ, requirement, or modeling decision.

## Generated artifacts

Never accept LLM-generated Turtle merely because it looks plausible. The
RDF/Turtle benchmark in the local corpus demonstrates variable performance
across parsing, correction, generation, and graph-analysis tasks. Deterministic
parsing is the first gate, not the last. See
[RDF and Turtle capability](../literature/llm-sources.md#rdf-and-turtle-capability).

