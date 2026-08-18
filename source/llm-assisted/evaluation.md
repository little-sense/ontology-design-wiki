---
title: Evaluating LLM-Assisted Ontology Work
description: Measure artifact quality, workflow reliability, and human effort without collapsing them into one score.
tags: [llm, evaluation, benchmarks]
---

# Evaluating LLM-Assisted Ontology Work

Evaluation should match the actual task. Term typing, taxonomy discovery,
relation extraction, Turtle generation, ontology completion, and full lifecycle
support need different tests.

## Three evaluation layers

### Artifact correctness

- schema validation and parse rate;
- logical consistency and unsatisfiable classes;
- expected and prohibited entailments;
- precision/recall or ranking for bounded extraction tasks;
- competency-question coverage;
- expert-rated definitions, distinctions, and relations;
- redundancy, concision, and reuse quality.

### Workflow reliability

- completion, retry, and fallback rates;
- stability across repeated runs;
- sensitivity to prompt, source order, and model version;
- provenance completeness;
- cost, latency, and context truncation;
- proportion of proposals reaching each quality gate.

### Human outcome

- review time and correction effort;
- severe errors caught or missed;
- agreement among domain and ontology reviewers;
- ability to explain and reproduce accepted changes;
- maintenance burden after release.

## Gold standards and alternatives

Comparison with a reference ontology is useful when the task has a legitimate
target, but multiple valid conceptualizations may exist. Complement similarity
metrics with CQs, logical behavior, domain review, and explicit evaluation of
superfluous or missing elements. CQ-driven ontology-generation research uses
this multidimensional approach. See
[Ontology generation from requirements](../literature/llm-sources.md#ontology-generation-from-requirements).

## Baseline design

Compare against a no-LLM workflow, simple prompting, staged prompting, and—when
relevant—fine-tuned or retrieval-grounded variants. Use identical inputs and
gates, retain raw outputs, and report failures rather than excluding them.

