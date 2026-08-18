---
title: Editorial Specification
description: Voice, evidence, structure, taxonomy, and maintenance rules.
status: approved
---

# Editorial Specification

## Editorial Promise

The site helps readers make defensible ontology-design decisions. It is neither
a glossary dump nor an automated paper-summary archive. Each page should answer
one practical question, reveal the assumptions behind its answer, and lead the
reader to the next decision or deeper source.

## Voice and Stance

- Write as a rigorous technical editor: direct, calm, specific, and skeptical of
  easy automation claims.
- Use “should” for recommendations, “must” for hard workflow gates, and “may” for
  options.
- Prefer concrete artifacts—competency questions, definitions, axioms, shapes,
  tests, diffs—over abstract process language.
- Name trade-offs. Avoid declaring one upper ontology, methodology, reasoner, or
  prompting pattern universally best.
- Treat an LLM as a proposal generator and analyst, never as the authority that
  approves production ontology changes.

## Evidence Labels

Use these conceptual categories consistently:

- **Source finding:** a claim reported by a cited work.
- **Editorial synthesis:** a conclusion drawn across multiple cited works.
- **Practice recommendation:** an actionable rule justified by evidence and
  engineering judgment.
- **Open question:** unresolved evidence or a context-dependent decision.

The prose need not prefix every sentence with a label, but must make category
boundaries clear through phrasing and citation placement.

## Canonical Page Pattern

Substantive pages should normally contain:

1. A concise statement of why the topic matters.
2. A decision model, workflow, or conceptual explanation.
3. A practical checklist, example, or table.
4. Failure modes or boundary conditions.
5. A “Sources and further reading” section.
6. Related internal pages.

## Information Architecture

- **Start here:** orientation and a minimal first project.
- **Foundations:** what ontologies are, scopes, commitments, and representation.
- **Workflow:** requirements through release and maintenance.
- **Quality:** taxonomic, logical, data, and governance quality.
- **LLM-assisted engineering:** capability map, architecture, evaluation, and
  control boundaries.
- **Methods:** focused method cards and comparisons.
- **Literature:** editorial notes for the local corpus.
- **Reference:** glossary, checklists, and source/access policy.

## Terminology Rules

- Distinguish ontology (conceptualization/formal specification), taxonomy
  (primarily hierarchical classification), thesaurus/concept scheme, knowledge
  graph, TBox/schema, and ABox/instances.
- Distinguish OWL entailment from SHACL constraint validation.
- Distinguish syntactic validity, logical consistency, semantic adequacy,
  competency-question coverage, and operational fitness.
- Use “LLM-assisted” rather than “automatic” unless the cited system actually
  removes the named human decision.

## Citation Rules

- Cite literature notes with ordinary Markdown links, normally at paragraph or
  table-row granularity.
- Cite the specific source most directly supporting a statement; do not attach a
  long undifferentiated bibliography to unsupported prose.
- When synthesizing across papers, cite at least two distinct relevant works.
- Clearly identify local resource inventories as curated engineering guidance,
  not peer-reviewed empirical evidence.
- Do not quote more than needed to identify a term or definition.

## Source-Note Rules

Each literature note includes bibliographic identity, contribution, useful
ideas, limitations, how it informs practice, and links to the local source and
canonical location when known. A partial extraction must be visibly marked and
must not support detailed editorial claims.

## Review Checklist

- Does the page answer a practical reader question?
- Are empirical claims cited near the claim?
- Are recommendations distinguishable from reported results?
- Are OWL, SHACL, RDF, taxonomy, and knowledge-graph roles kept distinct?
- Are LLM limitations and human approval gates explicit?
- Are links descriptive and functional?
- Is there exactly one H1 and a useful page description?
- Does the page avoid duplicate coverage better handled elsewhere?

## Maintenance

Editorial pages are durable human/agent-maintained artifacts. New ingestion may
suggest edits but must not overwrite them. Update pages through reviewed diffs;
record material evidence changes in a changelog; run the site and wiki linters;
and keep the generated root build synchronized through the publication script.

