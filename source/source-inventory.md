---
title: Ontology Source Inventory
description: Provenance, hashes, selection policy, and exclusions for the local corpus.
---

# Ontology Source Inventory

## Selection Policy

This phase snapshots the supported, top-level research and resource files from
`/code/repos/references/`. Files below `ref_repos/` are excluded because they
are a large third-party implementation/dataset corpus that needs a separate
licensing and relevance review. One user-selected EPUB from `/code/references/`
is included after adding deterministic package-spine extraction to `llm_wiki`.

The files under `references/` are immutable inputs. Refreshing a snapshot must
be an explicit operation accompanied by an updated hash and ingest review.

## Provenance

- Snapshot source: `/code/repos/references/`
- Additional user-supplied source: `/code/references/Getting-from-Generative-AI-to-Trustworthy-AI-What-LLMs-might-learn-from-Cyc.pdf`
- Additional user-supplied source: `/code/references/Information-Architecture.epub`
- Snapshot dates: 2026-08-16 and 2026-08-18
- Selected files: 16
- Supported types: PDF, HTML, Markdown, EPUB

## SHA-256 Inventory

The machine-readable authority for these records is
`research/source-registry.json`. In addition to the hashes shown here, it assigns stable
source IDs and records authority, applicability, license notes, freshness, ownership,
topics, and known conflicts. `scripts/validate-knowledge.py` checks the registry against
the immutable files.

```text
490c97650bd08cba50b992406e48575e1f3c84488aa7f84e8bc0bf4b70fb4240  references/Information-Architecture.epub
579731f14bd9dab0b326b1d1a54a04f1b5c927933a88c869f057e5216058c881  references/Getting-from-Generative-AI-to-Trustworthy-AI-What-LLMs-might-learn-from-Cyc.pdf
10baa0da4acc1894dff6963ae924436bf7f7bc37891cd646cc72409f0fb6e42a  references/ontology_design_resources_agent_access.md
288230eedd57be087143c36981f644d2007483e61e19d15efeedc2ae7ea3fa15  references/GuarinoWeltyOntoCleanv3.pdf
2d0403f16e5a5492fdff2c6feb460c24012727c133c0d213fc033b85d82cc68c  references/Benchmarking-the-Abilities-of-Large-Language-Models-for-RDF-Knowledge-Graph-Creation-and-Comprehension-How-Well-Do-LLMs-speak-turtle.pdf
572ec9dedcca05708ac1462531e407c43595896c3eab9159f81d056bbce6a2f6  references/llm-ontology-development-resources.html
586ea4a177d57a8e2893afafdec6b4004f7dd0b5047f07c534dd174b2fd623a7  references/LLMs4OL-Large-Language-Models‌-for-Ontology-Learning.pdf
68b551c49e5c2d7d6c8abb049cb2db3d631e44d52bbd84e8ca646a0b2e7702bb  references/Ontology-Generation-using-Large-Language-Models.pdf
702d57f1cf544e4a634ac719cccec7516a53c14b2308c21f97429b446bb8ef26  references/llm-ontology-development-resources.md
747b15db5b13aad3a362357fc1175b60e1f08ad2087f3670097eb9554504a7d0  references/ontology_design_resources_agent_access.html
81a3b9f794ad4944847d7c833b9f492bb4d74b4a53b4d79dcfa5aadf5fa0fda5  references/NeOn-GPT.pdf
9ee0388bfff64804b45b75062c27e863621329842a62bf3e20935ef435a5d50a  references/building-large-knowledge-based-systems-lenat-guha.pdf
c12f569b074710cf6a794948881bb8bb1b7196c768ec090f7c4229056b3ff334  references/96-ker-intro-ontologies.pdf
c449234c3d54c2151008e98d7ac88c8f03c7013c2eefa0e7a503ac7c81c70d35  references/li-et-al-2026-large-language-models-for-ontology-engineering-a-systematic-literature-review.pdf
f7b4ecf125ca0bed5f39cf5586a7ee2f3237a7f851cf799e229a4b3fcc1ebc1d  references/ontology101.pdf
ffa4b4476a1f95a5572e741c7a7cafb0d7793d2139c5268c8b4071c45906459e  references/ontolingua-kaj-1993.pdf
```

## Exclusions

- `building-ontologies-with-basic-formal-ontology.epub`
- `handbook-on-ontologies.epub`
- `semantic-web-for-the-working-ontologist.epub`
- `ref_repos/` and all nested datasets and implementation repositories

## EPUB Extraction Evidence

`Information-Architecture.epub` is a valid 2015 EPUB package. Deterministic
ingestion followed the OPF spine and recovered 114,341 words from 26 readable
sections with no warnings. The complete extraction remains under
`.llm_wiki/extracted/`; only reviewed synthesis is published.
