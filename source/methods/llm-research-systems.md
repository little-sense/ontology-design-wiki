---
title: LLM Research Systems
description: Compare local research systems and benchmarks by ontology task and control boundary.
tags: [llm, methods, benchmarks]
---

# LLM Research Systems

| Work | Input → output | Main lesson |
|---|---|---|
| LLMs4OL | Text/terms → types, taxonomic and non-taxonomic relations | Decompose ontology learning into separately measurable tasks |
| NeOn-GPT | Domain description, requirements, CQs → concepts, axioms, Turtle | Staging and methodology improve structure, but semantics still need expert evaluation |
| Ontology Generation Using LLMs | User stories/CQs → incremental OWL modules | Evaluate CQ coverage, superfluous elements, pitfalls, and expert quality together |
| LLM-KG-Bench Turtle study | Turtle tasks → corrected/generated/analyzed RDF | Syntax and graph capability vary by model and task size |
| Systematic literature review | Research corpus → lifecycle map | LLM use spans the lifecycle, but evaluation and human-in-loop practice remain uneven |

## Do not conflate tasks

Term typing is classification. Taxonomy discovery proposes hierarchical
relations. Non-taxonomic extraction proposes other domain relations. Formal
serialization translates commitments. ABox extraction populates instances.
Ontology governance approves meaning and releases. A model performing one does
not automatically perform the others.

## Production interpretation

Use these systems as architecture and evaluation references. Reproduce task
boundaries, structured outputs, evidence, and metrics; add deterministic gates,
stable identifiers, current-ontology retrieval, provenance, and accountable
review that research prototypes may not fully implement.

See [LLM and Automation Sources](../literature/llm-sources.md) for detailed
editorial notes and limitations.

