---
title: Designing Ontologies for Human Understanding
description: Apply information-architecture principles so people can find, interpret, navigate, and review ontology knowledge without weakening formal semantics.
tags: [foundations, information-architecture, understandability, findability]
---

# Designing Ontologies for Human Understanding

An ontology can be logically consistent and still be unusable to people. Formal
commitments answer what a concept means to a machine reasoner or validator;
information architecture determines whether a person can find that concept,
recognize why it matters, understand its context, and move to the next useful
piece of knowledge.

The fourth edition of *Information Architecture: For the Web and Beyond* treats
findability and understandability as coupled goals. Its lessons about organization,
labels, navigation, search, controlled vocabularies, research, strategy, and
documentation transfer directly to ontology documentation and inspection tools.
They complement rather than replace conceptual analysis and formal semantics.

## Design an information environment, not only a graph

Begin with three interacting concerns:

- **Context:** organizational goals, policies, channels, constraints, and ownership.
- **Content:** concepts, claims, relations, examples, evidence, code anchors, and granularity.
- **Users:** domain experts, newcomers, implementers, reviewers, data stewards,
  and agents with different tasks and vocabulary.

A single canonical model can support different presentations. A domain expert may
want axioms and edge cases; a newcomer may need examples and a path through the
core concepts; a reviewer may need evidence, lifecycle, and semantic diffs. Do not
force every audience through the same graph view or definition density.

## Separate semantic structure from access structure

An ontology's subclass hierarchy expresses semantic commitments. A navigation
hierarchy groups information for a task. They may overlap, but neither should be
silently derived from the other.

Use complementary access paths:

| Access structure | Appropriate use |
|---|---|
| Formal hierarchy | Inspect necessary type relationships and inheritance |
| Facets | Filter by microtheory, owner, status, evidence, artifact type, or audience |
| Task guides | Follow a workflow such as model, validate, review, or integrate |
| Contextual links | Move to related concepts, exceptions, examples, and code evidence |
| Alphabetical index | Find a known term or alias |
| Search | Express a need in the user's own language |

Multiple paths are not duplication when they lead to one stable concept ID.
They acknowledge that people enter with different knowledge and information needs.

## Make every concept page establish place

Search and agent links often send users directly to a deep concept page. Each page
must work without a journey from the homepage. Show:

- stable ID, preferred label, aliases, and definition;
- applicable microtheory and broader context;
- parents, children, associative relations, and nearby alternatives;
- positive, negative, and boundary examples;
- evidence, owner, lifecycle, freshness, and conflicts;
- defaults and exceptions;
- links to relevant tasks, decisions, tests, and implementation anchors.

This is placemaking for a knowledge system: the user can tell where they are,
what the local organizing principle is, and where they can go next.

## Govern labels as an interface

Stable identifiers carry identity; labels carry communication. Record preferred
terms, synonyms, abbreviations, deprecated terms, language, audience, and scope.
Use the vocabulary of intended users while retaining domain precision in the
definition.

Good labels are consistent in style and granularity, distinguish siblings, and
make sense outside their original menu or diagram. Avoid encoding meaning only in
CamelCase names. Do not create a new concept for every phrase: synonym rings and
search mappings can connect user language to one concept.

Test labels rather than settling them by committee intuition. Search queries,
support questions, interviews, and open card sorts reveal the words people use.
Closed card sorts and tree tests reveal whether they predict where concepts live.

## Use controlled vocabulary and facets deliberately

A thesaurus-like layer can connect:

- **equivalence:** preferred term, synonym, abbreviation, former term;
- **hierarchy:** broader and narrower concepts;
- **association:** related concepts that are not in a type hierarchy.

Facets describe independent dimensions instead of forcing everything into one
taxonomy. Useful ontology-workspace facets include topic, microtheory, record
type, lifecycle state, owner, source, implementation component, and freshness.
The canonical relations remain explicit; facets determine how users browse and
narrow the environment.

## Treat search as part of the architecture

Search cannot repair an incoherent vocabulary or missing metadata. Decide which
fields and artifact types are searchable, how aliases expand queries, how results
show context, and what happens when nothing matches. Search results should expose
the label, definition excerpt, type, context, status, and reason for the match.

Support distinct behaviors:

- known-item lookup by ID or term;
- exploratory browsing when the user cannot name the concept;
- exhaustive research for every relevant claim or source;
- “more like this” movement through shared relations, evidence, or facets.

Record no-result and reformulation behavior. A failed query is vocabulary research,
not merely a search-engine metric.

## Combine top-down and bottom-up design

Top-down work begins with purpose, competency questions, core concepts, and
governance. Bottom-up work studies actual sources, code, data, user queries, and
existing labels. Human-understandable ontology design needs both.

Top-down design without content analysis produces elegant categories that do not
fit real artifacts. Bottom-up extraction without organizing principles produces a
large index with weak meaning. Reconcile them through explicit mappings, conflict
records, examples, and iterative review.

## Research before redesigning

Use a small evidence portfolio:

1. Inventory concepts, pages, labels, aliases, queries, evidence, and owners.
2. Interview stakeholders about goals and constraints.
3. Observe representative users performing real tasks through contextual inquiry.
4. Analyze search queries, no-result terms, selected results, and abandoned paths.
5. Run open card sorts to discover groupings and language.
6. Run closed card sorts or tree tests against a proposed organization.
7. Test whether users can find, explain, compare, and challenge a concept.

Separate observation, conclusion, and architectural implication. “Users searched
for customer” is evidence; “rename `PartyRole`” is only one possible response.

## Provide multiple views

No single diagram can communicate a multidimensional ontology. Create views for
specific needs:

- a domain map for shared orientation;
- a formal hierarchy for inheritance review;
- a microtheory map for context and exceptions;
- an evidence trace for provenance review;
- a code-to-concept view for implementers;
- a proposal overlay for change review;
- a task guide for newcomers.

Every view should reveal its scope and underlying stable IDs. Layout, proximity,
color, and generated prose are presentation—not canonical semantics.

## Evaluate findability and understanding

Pair formal tests with human-centered tasks. Give participants representative
questions and measure:

- success and time to find the intended concept;
- wrong turns and query reformulations;
- ability to explain the concept in context;
- ability to distinguish it from a sibling or near-duplicate;
- recognition of lifecycle, evidence, conflicts, defaults, and exceptions;
- confidence calibrated to correctness;
- success after entering on a deep page rather than the homepage.

Segment results by audience and experience. A design that works for ontology
engineers may still fail domain reviewers.

## Definition of done

Human understanding is not achieved by adding more prose. A slice is ready when
representative users can find and correctly explain its concepts, multiple access
paths converge on stable identities, labels and aliases reflect user evidence,
deep pages establish context, views expose rather than hide authority, and
maintenance rules preserve coherence as the ontology changes.

## Evidence and transfer limits

This guidance draws on the complete local extraction of *Information Architecture:
For the Web and Beyond*. The book is practitioner guidance about information-rich
digital environments, published in 2015. It does not establish ontology semantics,
identity criteria, or logical correctness. The transfer is architectural: design
the human information environment around the formal model and validate both.
See [Foundational Sources](../literature/foundational-sources.md#information-architecture-and-human-understanding).
