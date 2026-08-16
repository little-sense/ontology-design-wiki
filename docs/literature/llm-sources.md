---
title: LLM and Automation Sources
description: Editorial notes on LLM ontology learning, generation, benchmarks, and systematic evidence.
tags: [literature, llm, benchmarks]
---

# LLM and Automation Sources

## LLMs4OL

LLMs4OL decomposes ontology learning into term typing, type-taxonomy discovery,
and non-taxonomic relation extraction. It evaluates prompting and fine-tuning
across datasets rather than claiming one opaque end-to-end generation step.

**Practice implication:** define bounded tasks with task-specific inputs,
outputs, and metrics. Success at classification or pairwise relation discovery
does not establish a governed ontology lifecycle.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/LLMs4OL-Large-Language-Models%E2%80%8C-for-Ontology-Learning.pdf) ·
[arXiv](https://arxiv.org/abs/2307.16648) ·
[Code](https://github.com/HamedBabaei/LLMs4OL)

## NeOn-GPT

NeOn-GPT applies a staged, domain-independent prompt workflow inspired by the
NeOn methodology: requirements and competency questions lead through concept
and axiom elaboration to Turtle formalization and validation. Its wine-ontology
evaluation reports an ontology that is logically valid and consistent but has
fewer axioms and weaker relation structure than the reference ontology.

**Practice implication:** methodology and staging improve control, but logical
validity can coexist with semantic shallowness and missing commitments.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/NeOn-GPT.pdf) ·
[Artifacts](https://zenodo.org/records/11221931)

## Ontology generation from requirements

*Ontology Generation Using Large Language Models* studies generation from user
stories and competency questions, comparing Memoryless CQ-by-CQ and Ontogenia
across models. Its evaluation combines pitfall detection, modeled-CQ coverage,
superfluous elements, and expert qualitative assessment.

**Practice implication:** incremental CQ-aligned modules are more inspectable
than monolithic generation, and evaluation must be multidimensional.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/Ontology-Generation-using-Large-Language-Models.pdf) ·
[arXiv](https://arxiv.org/abs/2503.05388)

## RDF and Turtle capability

The LLM-KG-Bench study evaluates model performance on Turtle connection
explanation, syntax-error correction, sample generation, graph counting, and
fact extraction/serialization. Commercial models improved over earlier models,
but errors include failing to correct input, returning unparseable Turtle, and
degrading on task demands.

**Practice implication:** separate graph comprehension, formal serialization,
and semantic correctness; put a real parser and task-specific tests immediately
after generation.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/Benchmarking-the-Abilities-of-Large-Language-Models-for-RDF-Knowledge-Graph-Creation-and-Comprehension-How-Well-Do-LLMs-speak-turtle.pdf) ·
[arXiv](https://arxiv.org/abs/2309.17122)

## Systematic review

Li and colleagues map LLM applications across ontology requirements,
conceptualization, formalization, integration, evaluation, documentation,
publication, and maintenance. The review identifies broad activity but uneven
benchmarks, domain adaptation, reproducibility, and explicit human involvement.
It describes domain experts, ontology engineers, and human evaluators in the
studies that include people.

**Practice implication:** evaluate the whole sociotechnical workflow—sources,
model, artifacts, deterministic gates, human roles, and release decisions—not
just model output similarity.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/li-et-al-2026-large-language-models-for-ontology-engineering-a-systematic-literature-review.pdf)

## Trustworthy AI and Cyc

Doug Lenat and Gary Marcus propose sixteen desiderata for trustworthy general
AI and five possible roles for combining LLMs with explicit knowledge and
reasoning. Their central proposal is complementary architecture: use language
models for linguistic breadth and candidate generation while symbolic machinery
provides context, inference, challenge, provenance, and auditable explanation.

**Practice implication:** treat generated formal knowledge as a proposal; resolve
vocabulary and context, validate types and constraints, search for supporting and
opposing arguments, preserve provenance, and evaluate the integrated workflow.

**Evidence status:** position and architecture paper, coauthored by Cyc's
principal creator. Cyc capability and performance descriptions are
author-reported rather than independent comparative results.

[Reviewed synthesis](../llm-assisted/trustworthy-hybrid-ai.md) ·
[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/Getting-from-Generative-AI-to-Trustworthy-AI-What-LLMs-might-learn-from-Cyc.pdf)

## Curated automation landscape

The local resource inventory compares research and tools including LLMs4OL,
NeOn-GPT, MASEO, OntoGPT, OntoLearner, OntoGenix, CQ2Onto, Text2KGBench,
Protégé/HermiT, ROBOT, OWL, and SHACL. Its central engineering recommendation is
to let models propose while deterministic checks and reviewable approvals
control production changes.

**Evidence status:** curated engineering guidance, not a peer-reviewed
comparison.

[Local Markdown](https://github.com/little-sense/ontology-design-wiki/blob/main/references/llm-ontology-development-resources.md)
