---
title: Taxonomy and OntoClean
description: Use identity, rigidity, unity, and dependence to diagnose subclass errors.
tags: [quality, taxonomy, ontoclean]
---

# Taxonomy and OntoClean

OntoClean evaluates whether a taxonomy's subclass links are ontologically
adequate. It uses meta-properties derived from identity, essence, unity, and
dependence to explain errors that experienced modelers often recognize but
cannot easily justify. See the [OntoClean literature note](../literature/foundational-sources.md#ontoclean).

## Rigidity exposes role errors

A property is **rigid** when it is essential to all its instances: a person
cannot cease being a person while remaining the same entity. A property is
**anti-rigid** when instances can cease to instantiate it: a person can stop
being a student or project manager.

An anti-rigid role should not subsume a rigid kind. Modeling `Person` as a
subclass of `Employee` implies that being an employee is essential to every
person represented there.

## Identity and unity

Identity criteria explain how instances are counted and reidentified. Unity
criteria explain what makes something a whole. A hierarchy that mixes entities
with incompatible identity or unity conditions may look linguistically natural
while supporting invalid inheritance.

## Dependence

Some entities exist only in relation to others: roles, boundaries, and certain
social objects are common examples. Explicit dependence helps distinguish a role
from its bearer and a relational situation from a standalone kind.

## Review procedure

1. Mark important classes as rigid, anti-rigid, or unresolved.
2. Record whether each supplies or carries an identity criterion.
3. Record unity and dependence where relevant.
4. Inspect subclass links for incompatible inheritance.
5. Rewrite roles, phases, collectives, and material objects using explicit
   patterns rather than forcing them into one hierarchy.

!!! note
    OntoClean does not determine the whole ontology. It is a disciplined test of
    taxonomic commitments, to be combined with CQs, definitions, logic, data,
    and domain review.

