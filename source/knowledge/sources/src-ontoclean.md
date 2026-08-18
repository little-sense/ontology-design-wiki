---
title: OntoClean — Source Analysis
source_id: SRC-ONTOCLEAN
evidence_status: reviewed extraction
---

# OntoClean — Source Analysis

[Immutable reference](https://github.com/little-sense/ontology-design-wiki/blob/main/references/GuarinoWeltyOntoCleanv3.pdf) · Evidence locators: sections defining identity, unity, rigidity, dependence, and taxonomic constraints.

## Factual knowledge

OntoClean introduces formal meta-properties and constraints for evaluating
taxonomic `is-a` relations. Its examples show how apparently plausible hierarchies
can violate identity or rigidity conditions.

## Key concepts

Rigidity, identity, unity, dependence, type, role, phase sortal, and subsumption are
used to classify properties and test inheritance. Roles are anti-rigid; types are
typically rigid and supply identity criteria.

## Meta-conceptual knowledge

Taxonomy quality cannot be judged from labels alone. The method assumes that
philosophical distinctions can expose modeling errors while remaining separate
from domain-specific truth.

## Procedural knowledge

Assign justified meta-properties to candidate classes, compare parent and child
constraints, flag prohibited subsumption, and resolve violations with domain
experts rather than mechanically accepting the checker’s diagnosis.

## Evidence boundary

The method is a quality lens, not a complete ontology-development lifecycle.
