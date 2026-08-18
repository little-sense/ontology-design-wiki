---
title: Product Requirements
description: Requirements for the public Ontology Design Knowledge Base.
status: approved
---

# Product Requirements

## Product Goal

Publish a durable, source-grounded guide to ontology design and LLM-assisted
ontology engineering. The site must turn the repository's research corpus into
an editorially coherent learning and reference experience while preserving the
underlying ingestion record and immutable sources.

## Audiences

1. Engineers beginning an ontology project who need a reliable sequence of
   decisions, artifacts, and quality gates.
2. Knowledge engineers who need concise comparisons among methods, languages,
   validation techniques, and LLM-assisted approaches.
3. Technical leads evaluating where LLMs help, where deterministic tooling is
   mandatory, and where human governance remains decisive.
4. Future editors and agents who need explicit provenance and maintenance rules.

## Functional Requirements

- Provide a guided path from purpose and competency questions through modeling,
  formalization, validation, release, and maintenance.
- Publish method pages for Ontology Development 101, Uschold–Grüninger,
  OntoClean, design patterns, and staged LLM workflows.
- Distinguish conceptual ontology design, OWL/RDF representation, SHACL data
  validation, and ABox population.
- Explain LLM capabilities through evidence from LLMs4OL, NeOn-GPT, ontology
  generation studies, systematic-review findings, and RDF/Turtle benchmarks.
- Include practical checklists, decision tables, failure modes, and review gates.
- Provide curated literature notes linked to repository source artifacts.
- Include full-text search, responsive navigation, stable URLs, source links,
  and visible repository/edit links.
- Build reproducibly with MkDocs and emit a self-contained static site.
- Support GitHub Pages configured to serve the `main` branch `/docs` folder.

## Editorial Requirements

- Every research-derived claim must link to a literature note or canonical
  source; synthesis must not imply unsupported empirical precision.
- Separate reported evidence, editorial synthesis, recommendations, and open
  questions.
- Prefer direct, operational prose over encyclopedic accumulation.
- Define specialized terms at first use and maintain a shared glossary.
- State limitations and disagreements, especially for LLM evaluation.
- Do not reproduce long source passages; summarize and attribute.
- Keep immutable files under `references/` unchanged and preserve `wiki/log.md`
  as append-only provenance.

## Technical Requirements

- Use `source/` as the authored MkDocs source and `mkdocs.yml` as configuration.
- Build into an isolated staging directory, never directly into the repository
  `docs/` where MkDocs cleanup could delete or mix with source files.
- Publish only manifest-controlled generated artifacts into `docs/`.
- Make repeated builds deterministic and remove stale generated artifacts only
  when they were recorded by the prior build manifest.
- Run `mkdocs build --strict`, internal-link checks, editorial checks, and a
  local HTTP smoke test.
- Keep deployment free of secrets and external runtime services.

## GitHub Pages Requirements

- Target repository: `little-sense/ontology-design-wiki`.
- Publication source: `main` branch, `/docs` folder.
- `docs/index.html`, section directories, assets, search index, `404.html`, and
  `.nojekyll` are generated artifacts.
- Source Markdown, references, build scripts, and provenance remain available in
  the same branch without being exposed in primary navigation.
- This phase prepares and validates the branch contents. Pushing and changing
  GitHub Pages repository settings are separate external actions and require an
  authenticated publication step.

## Quality Attributes

- Source-grounded and auditable.
- Navigable on desktop and mobile.
- Fast, static, and JavaScript-optional except for enhanced search/navigation.
- Accessible semantic headings, descriptive links, and adequate contrast.
- Maintainable by humans and agents without regenerating editorial prose from
  scratch.

## Non-Goals

- Publishing the raw extracted corpus as if it were edited knowledge.
- A database, CMS, vector store, or server-side search service.
- Automated acceptance of LLM-generated ontology changes.
- A complete reproduction of books, papers, or standards.
- Circumventing publisher or standards-body access restrictions.

## Acceptance Criteria

1. A new reader can follow a coherent start-to-finish ontology workflow.
2. At least ten substantive editorial pages and a literature section are live.
3. Every substantive page has sources, related reading, or an explicit editorial
   status.
4. The site builds with `mkdocs build --strict` and passes automated checks.
5. Generated root artifacts work under the project URL
   `/ontology-design-wiki/` and from a local HTTP server.
6. A second publish build produces no unintended source-file changes.
7. The repository records technical, editorial, and operational maintenance
   guidance.
