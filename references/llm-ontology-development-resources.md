# Resources for Automatic LLM Ontology Development

> Updated August 16, 2026. “Ontology development” here means creating or refining the schema/TBox—classes, properties, relations, and axioms. Ontology-guided knowledge extraction primarily populates instances or the ABox; the distinction is noted below.

| Resource | Type | Ontology stage | Best use | Important caveat | Links |
|---|---|---|---|---|---|
| Large Language Models for Ontology Engineering: A Systematic Literature Review | Survey | Entire lifecycle | Mapping the field: requirements, learning, matching, completion, validation, and maintenance | Broad overview rather than an implementation | [Journal article](https://journals.sagepub.com/doi/abs/10.1177/22104968261465514) |
| Ontology Generation Using Large Language Models | Paper + supplementary materials | Requirements → OWL/TBox generation | Generating OWL drafts from user stories and competency questions; introduces Memoryless CQ-by-CQ and Ontogenia | Generated drafts still exhibit modeling mistakes and variable quality | [Paper](https://arxiv.org/abs/2503.05388) |
| NeOn-GPT | Paper + artifacts | Domain description → concepts, axioms, Turtle | A staged, domain-independent prompt pipeline grounded in the NeOn methodology | Demonstrated ontologies can be logically valid yet semantically shallow | [Paper](https://2024.eswc-conferences.org/wp-content/uploads/2024/05/77770034.pdf) · [Artifacts](https://zenodo.org/records/11221931) |
| LLMs4OL | Framework + code + challenge datasets | Term typing, taxonomy discovery, relation extraction | Building modular ontology-learning components with separately measurable tasks | Does not by itself solve end-to-end ontology governance or release management | [Paper](https://arxiv.org/abs/2307.16648) · [Code](https://github.com/HamedBabaei/LLMs4OL) · [Challenge](https://sites.google.com/view/llms4ol2025) |
| MASEO | Research prototype | Competency questions → explainable ontology | Multi-agent ontology generation with recorded rationales for generated entities | Research-oriented; inspect maturity before production adoption | [GitHub](https://github.com/oeg-upm/maseo) |
| OntoGPT | Python library | Text → grounded structured instances/ABox | Schema-constrained extraction and grounding extracted terms in existing ontologies | Primarily ontology-guided extraction, not full TBox induction | [GitHub](https://github.com/monarch-initiative/ontogpt) |
| OntoLearner | Python library | Ontology loading, learning, prediction, evaluation | Experimenting with modular ontology-learning tasks and models | Verify task and domain coverage against your intended ontology | [GitHub](https://github.com/sciknoworg/OntoLearner) |
| Automatic KG Creation with LLMs | Reference pipeline | Competency questions → TBox → ABox/KG → evaluation | Studying an end-to-end experimental workflow with limited expert involvement | Treat it as a research baseline, not a production control framework | [GitHub](https://github.com/fusion-jena/automatic-KG-creation-with-LLM) |
| OntoGenix | Application/prototype | CSV → OWL ontology + RML mappings | Bootstrapping semantic models and mappings from tabular data | Narrower, CSV-centered use case; requires model/API configuration | [GitHub](https://github.com/tecnomod-um/OntoGenix) |
| CQ2Onto | Benchmark | Competency questions → complete OWL ontology | Evaluating generated TBoxes against competency-question-aligned gold ontologies | Gold alignment may not capture every valid alternative conceptualization | [GitHub](https://github.com/oeg-upm/cq4oe-benchmark) |
| Text2KGBench | Benchmark | Ontology-guided text → ABox/KG | Measuring fact extraction constrained by an existing ontology | Evaluates KG population rather than ontology-schema generation | [GitHub](https://github.com/cenguix/Text2KGBench) |
| LLM-KG-Bench: How Well Do LLMs Speak Turtle? | Benchmark + paper | RDF/Turtle parsing and generation | Testing whether a model reliably understands and emits formal RDF serializations | Syntax success does not establish semantic or domain correctness | [Paper](https://arxiv.org/abs/2309.17122) |
| OWL 2 Primer | Standard primer | Formal modeling | Learning the classes, properties, restrictions, axioms, and semantics an LLM must emit | OWL’s open-world semantics differ from database validation | [W3C](https://www.w3.org/TR/owl2-primer/) |
| SHACL | W3C standard | Constraint validation | Deterministically validating RDF instance graphs against explicit shapes | Complements OWL reasoning; it is not a substitute for it | [W3C](https://www.w3.org/TR/shacl/) |
| Protégé + HermiT | Editor + reasoner | Inspection and logical validation | Reviewing generated OWL, classifying it, and identifying inconsistent or unsatisfiable classes | Interactive tooling should be complemented by automated CI checks | [Protégé](https://protege.stanford.edu/) · [Getting started](https://protegeproject.github.io/protege/getting-started/) |
| ROBOT | CLI/library | Automated ontology QA and release | Reproducible reasoning, reports, diffs, merges, queries, and CI pipelines | Optimized around OBO/biomedical workflows, though many commands apply more broadly | [Documentation](https://robot.obolibrary.org/) |

## Recommended prototype stack

| Layer | Recommended approach |
|---|---|
| Requirements | Versioned user stories, domain documents, and 10–20 competency questions |
| Generation | NeOn-GPT-style staged workflow plus Ontogenia/CQ-by-CQ incremental generation |
| Representation | OWL 2 serialized as Turtle; use persistent IRIs and explicit provenance |
| Deterministic gates | RDF parser, OWL profile checks, HermiT reasoning, SHACL validation, and SPARQL competency tests |
| Governance | MASEO-style decision rationales, confidence/evidence per proposal, human approval, and versioned diffs |
| Evaluation | Syntactic validity, logical consistency, CQ answerability, domain coverage, reuse/alignment, redundancy, stability, and provenance completeness |

## Suggested workflow

1. Assemble a representative corpus and identify existing ontologies to reuse.
2. Write user stories and competency questions before generating classes.
3. Extract candidate terms, definitions, taxonomic relations, and non-taxonomic relations as separate stages.
4. Generate a versioned OWL/Turtle draft rather than allowing direct edits to the production ontology.
5. Run parsing, OWL reasoning, SHACL validation, and SPARQL competency-question tests.
6. Present proposed changes, evidence, confidence, and diffs for domain-expert review.
7. Release only validated and approved changes; feed reviewer decisions back into the next proposal cycle.

**Practical rule:** let the LLM propose ontology changes, but allow only deterministic checks and reviewable approvals to modify the production ontology.
