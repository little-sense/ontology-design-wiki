---
title: Corpus Guide
description: Coverage and disposition of the local ontology-design research corpus.
tags: [literature, provenance]
---

# Corpus Guide

The repository preserves 14 supported top-level source files selected from the
local ontology-design corpus. This publication groups them into foundational
ontology engineering, LLM-assisted ontology work, and curated resource
inventories. Source files remain immutable under `references/`; normalized
extractions and ingestion history remain under `.llm_wiki/` and `wiki/`.

## Source disposition

| Local source | Topic | Editorial use |
|---|---|---|
| `ontology101.pdf` | Practical ontology development | Core workflow |
| `96-ker-intro-ontologies.pdf` | Principles, methods, applications | Lifecycle and CQs |
| `ontolingua-kaj-1993.pdf` | Portable formal specifications | Definition and reuse |
| `GuarinoWeltyOntoCleanv3.pdf` | Taxonomic evaluation | OntoClean guidance |
| `LLMs4OL…pdf` | Modular ontology learning | Capability decomposition |
| `NeOn-GPT.pdf` | Staged ontology generation | Architecture and limitations |
| `Ontology-Generation…pdf` | CQ-driven generation | Evaluation and incremental generation |
| `Benchmarking…Turtle.pdf` | RDF/Turtle benchmark | Serialization controls |
| `Getting-from-Generative-AI-to-Trustworthy-AI…pdf` | Hybrid LLM/symbolic trustworthy-AI position paper | Trust requirements and controlled integration |
| `li-et-al-2026…pdf` | Systematic literature review | Lifecycle coverage and research gaps |
| `llm-ontology-development-resources.md` | Tool/research inventory | Practice landscape |
| `llm-ontology-development-resources.html` | HTML form of same inventory | Duplicate-format provenance only |
| `ontology_design_resources_agent_access.md` | Foundational source/access inventory | Source selection and access policy |
| `ontology_design_resources_agent_access.html` | HTML form of same inventory | Duplicate-format provenance only |
| `building-large-knowledge-based-systems-lenat-guha.pdf` | Large knowledge-base engineering and Cyc | **Recovered 145,847 words from 399/408 pages; reviewed with explicit gaps** |

The exact hashes and exclusions are recorded in the repository's
[`source/source-inventory.md`](https://github.com/little-sense/ontology-design-wiki/blob/main/source/source-inventory.md).

## Read next

- [Foundational Sources](foundational-sources.md)
- [LLM and Automation Sources](llm-sources.md)
- [Source and Access Policy](../reference/source-policy.md)
