---
title: From Generative AI to Trustworthy Hybrid AI
description: Operational lessons from Lenat and Marcus on combining LLM fluency with explicit knowledge, reasoning, context, and provenance.
tags: [llm, trustworthy-ai, cyc, hybrid-systems, governance]
---

# From Generative AI to Trustworthy Hybrid AI

Doug Lenat and Gary Marcus's 2023 position paper argues that fluent generation
is not enough for high-consequence work. It proposes combining statistical
language models with explicit knowledge and reasoning systems such as Cyc. The
paper is most useful as a requirements framework and architecture hypothesis,
not as an independent benchmark proving that Cyc or any hybrid already satisfies
those requirements.

## Trust Is a System Property

The paper distinguishes plausible output from warranted output. A response is
more trustworthy when the system can identify its evidence, expose a valid line
of reasoning, represent the context in which claims hold, revise defeasible
conclusions, state its limitations, and operate within the time and interaction
constraints of the task.

This reframes ontology-assisted generation. The ontology is not merely a source
of terms for a prompt. It can provide typed commitments, contextual boundaries,
validation targets, inference services, provenance identifiers, and an auditable
surface on which generated proposals can be challenged.

## Sixteen Desiderata, Grouped Operationally

Lenat and Marcus enumerate sixteen capabilities. Grouping them by engineering
responsibility makes them easier to test:

| Responsibility | Capabilities from the paper | Evidence to require |
| --- | --- | --- |
| Reasoning | Deduction, induction, analogy, abduction, quantifier and modal fluency | Labeled problems, intermediate steps, counterexamples, valid formal operations |
| Epistemic control | Explanation, defeasibility, pro/con arguments, contexts, meta-knowledge | Provenance, competing arguments, retraction behavior, context identifiers, confidence boundaries |
| Agent interaction | Theory of mind, explicit ethics, language and embodiment | User-model limits, inspectable policies, escalation behavior, modality-specific tests |
| Operational fitness | Sufficient speed and broad/deep knowledge | Task latency budgets, coverage measurements, abstention and retrieval tests |

Planning and learning draw on several of these capabilities rather than forming
isolated features. A system should therefore be evaluated on integrated tasks,
not credited merely because a component exists somewhere in the stack.

## Five Hybrid Roles

The paper proposes five ways an explicit knowledge system and an LLM might
cooperate.

### 1. Challenge Generated Claims

A reasoner can try to refute a generated claim, identify violated constraints,
or construct an argument for its negation. This is useful as a rejection gate,
but failure to find a contradiction is not proof of truth. Coverage of the
knowledge base and applicable rules must be reported.

### 2. Bias Training or Retrieval Toward Better-Supported Content

Explicit common-sense assertions and their entailments can supply training,
retrieval, or ranking signals that ordinary text corpora omit because people
rarely state obvious shared assumptions. Generated entailments remain
default-sensitive: they need context, provenance, and checks against exceptions
before being treated as training truth.

### 3. Generate Candidate Formal Knowledge

An LLM can translate prose into candidate axioms or rules. The paper's own
example looks superficially plausible while confusing argument roles, using
incorrect predicates, and losing a pronoun referent. The safe workflow is
proposal, vocabulary resolution, type checking, contextualization,
prove/disprove search, human review, and only then promotion.

### 4. Amplify Inference

A symbolic reasoner can derive consequences from the current conversation or
retrieved facts and return them to the language model for expression. This makes
the division of labor explicit: the LLM handles flexible language while the
reasoner handles only those formal operations it actually supports. Every
derived claim should retain its premise and rule identifiers.

### 5. Supply Explanation and Provenance

Formal systems can retain a step-by-step argument and the provenance of each
premise. The LLM can render that trace for a particular audience, but it must not
invent missing steps or replace a machine trace with a post-hoc narrative. Store
the trace separately and test that the explanation is faithful to it.

## Context and Defeasibility

The paper describes Cyc microtheories as first-class contexts whose shared
assumptions are factored out. It also describes most knowledge as true by default,
allowing exceptions, exceptions to exceptions, and competing pro/con arguments.

For contemporary ontology systems, this suggests three separate concerns:

1. **Logical ontology:** stable definitions and entailments appropriate to the
   selected formalism.
2. **Contextual assertions:** claims scoped by time, place, organization, belief,
   source, or operating scenario.
3. **Decision policy:** rules for preferring arguments, handling exceptions, and
   deciding when to abstain or escalate.

Collapsing these into one undifferentiated graph makes contradictions and policy
changes difficult to interpret.

## Expressiveness and Performance

Lenat and Marcus present Cyc's answer to the expressiveness/performance tradeoff:
an expressive epistemological representation combined with many specialized,
redundant heuristic reasoners and representations. Work is resource-bounded, and
the general theorem prover is reported as effectively unusable in practice.

The transferable lesson is not to reproduce CycL. It is to declare which semantic
layer is authoritative, which optimized projections or solvers are derived, where
each solver is sound and complete, and what happens when resource limits are
reached. A fast answer from a specialized component must carry its applicability
conditions.

## Controlled Ontology-Assisted Workflow

```text
user task + local context
        ↓
LLM proposes claims or formal changes
        ↓
resolve stable IDs, predicates, argument roles, and context
        ↓
schema, syntax, reasoning, constraint, and duplication checks
        ↓
construct pro/con evidence and provenance trace
        ↓
human approval or explicit automated policy
        ↓
publish answer/change with scope, trace, and abstention boundary
```

At each boundary, record whether the content is observed, inferred, proposed, or
ratified. A component's inability to reject a claim must never silently upgrade
that claim's status.

## Evaluation Requirements

A hybrid should be tested against the failure modes it claims to address:

- fabricated or unverifiable citations;
- invalid multi-step deductions and quantifier scope;
- context leakage across time, culture, belief, or fictional worlds;
- failure to retract conclusions after new evidence;
- unfaithful natural-language explanations of formal traces;
- ontology translations with correct syntax but wrong predicates or arguments;
- solver timeout, unsupported query, and incomplete-coverage behavior;
- disagreements between the LLM and reasoner, including cases where each is wrong.

Report denominators, abstentions, latency, coverage, and error severity. A few
compelling demonstrations do not establish trustworthiness.

## Evidence Limits

This is an advocacy and architecture paper coauthored by Cyc's principal creator,
not an independent evaluation. Its descriptions of Cyc's scale, reasoners, speed,
and application results should be treated as author-reported until corroborated.
Examples concern 2023-era systems and may not characterize later models. The
System 1/System 2 framing is an analogy, not a complete cognitive or software
architecture.

The durable contribution is the demand for explicit evidence, reasoning,
context, revision, provenance, and evaluation—and the proposal that language and
symbolic components should check and complement one another under controlled
interfaces.
