---
title: Foundational Sources
description: Editorial notes on the foundational ontology-engineering works in the local corpus.
tags: [literature, foundations, methods]
---

# Foundational Sources

## Ontology Development 101

Natalya Noy and Deborah McGuinness present an accessible, iterative method for
creating a first ontology: establish domain and scope, consider reuse, enumerate
terms, define classes and hierarchy, define properties and facets, then create
instances. Its practical importance is not a rigid recipe but disciplined
iteration around intended use.

**Editorial use:** first-project workflow, class/property decisions, and the
principle that modeling alternatives must be judged against purpose.

**Limitations:** it is introductory and predates current OWL, SHACL, CI, and LLM
workflows; modern projects need additional governance and automated quality
gates.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/ontology101.pdf) ·
[Canonical public PDF](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf)

## Ontologies: Principles, Methods and Applications

Mike Uschold and Michael Grüninger organize ontology development around purpose,
scope, capture, coding, integration, evaluation, documentation, and application.
The work is especially useful for connecting competency questions and informal
knowledge capture to formalization and evaluation.

**Editorial use:** lifecycle, requirements traceability, and documentation.

**Limitations:** the method is a high-level framework; teams must instantiate it
with current representations, tests, roles, and release tooling.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/96-ker-intro-ontologies.pdf) ·
[AIAI source](https://www.aiai.ed.ac.uk/project/pub/documents/1996/96-ker-intro-ontologies.pdf)

## A Translation Approach to Portable Ontology Specifications

Thomas Gruber's Ontolingua work frames an ontology as an explicit specification
of a conceptualization and emphasizes reusable, portable formal commitments
that can be translated into implementation representations.

**Editorial use:** definition of ontology, separation of conceptual commitment
from surface syntax, portability, and reuse.

**Limitations:** translation between formalisms does not solve disagreements in
meaning or guarantee equivalent operational behavior.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/ontolingua-kaj-1993.pdf) ·
[Author page](https://tomgruber.org/writing/ontolingua-kaj-1993/)

## OntoClean

Nicola Guarino and Christopher Welty present OntoClean as a methodology for
evaluating taxonomic choices through meta-properties grounded in essence,
identity, unity, and dependence. Its value is explanatory: it turns experienced
modelers' intuitions about roles and kinds into principled constraints.

**Editorial use:** rigidity, roles, identity, unity, dependence, and subclass
diagnostics.

**Limitations:** OntoClean evaluates taxonomy; it does not replace requirements,
relation design, logical verification, data validation, or governance.

[Local PDF](https://github.com/little-sense/ontology-design-wiki/blob/main/references/GuarinoWeltyOntoCleanv3.pdf) ·
[LOA-hosted PDF](https://www.loa.istc.cnr.it/old/Papers/GuarinoWeltyOntoCleanv3.pdf)

## Curated foundational resource inventory

The local source/access inventory catalogs books, papers, tools, living
resources, W3C standards, and access constraints. It recommends starting with
Ontology Development 101, Uschold–Grüninger, OntoClean, design patterns, public
W3C standards, OBO principles, IOF materials, and open BFO artifacts.

**Editorial use:** reading sequence, source access policy, and selection of
agent-friendly canonical materials.

**Evidence status:** curated engineering guidance, not an empirical study.

[Local Markdown](https://github.com/little-sense/ontology-design-wiki/blob/main/references/ontology_design_resources_agent_access.md)

## Building Large Knowledge-Based Systems

Douglas Lenat and R. V. Guha report on the Cyc project's effort to encode broad
common-sense knowledge, develop a global ontology, and support multiple knowledge
editors. The most transferable material concerns brittleness, semantic convergence,
representation choices, duplicate detection, edit-time constraint checking, and
common knowledge-entry mistakes.

**Editorial use:** large-scale ontology governance, class/instance distinctions,
representation economics, tooling, and LLM guardrails.

**Recovery limitation:** the local PDF is truncated. MuPDF repair recovered
145,847 words from 399 of 408 page slots, including the preface and all principal
chapter ranges, but nine pages are empty and some pages are noisy. Detailed use
must preserve that uncertainty and should be verified against a complete copy
when exactness matters.

[Reviewed synthesis](../methods/large-knowledge-base-engineering.md)

## Information Architecture and Human Understanding

Louis Rosenfeld, Peter Morville, and Jorge Arango frame information architecture
as designing information environments for findability and understandability.
Across 13 chapters, the fourth edition connects user and content research to
organization, labeling, navigation, search, controlled vocabulary, metadata,
strategy, and audience-specific documentation.

**Editorial use:** design the human-facing architecture around an ontology:
multiple access paths, audience language, placemaking on deep concept pages,
facets, search behavior, user research, and multiple semantic views.

**Transfer limitation:** this is practitioner guidance for information-rich
digital environments, not an ontology formalization method or empirical proof.
Navigation structures and labels must remain distinct from formal subclass
semantics and stable identity.

[Reviewed synthesis](../foundations/designing-for-human-understanding.md) ·
[Local EPUB](https://github.com/little-sense/ontology-design-wiki/blob/main/references/Information-Architecture.epub)
