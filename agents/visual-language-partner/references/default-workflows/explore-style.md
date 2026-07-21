---
slug: explore-style
summary: Evolve an existing visual language through one discriminating experiment without abandoning its confirmed core.
version: 1
status: bundled-default
triggers:
  - this is getting predictable
  - evolve my style
  - try a different direction
  - test whether this preference still holds
entry_states:
  - usable-style-profile
  - conflicted-hypothesis
  - new-medium
possible_outputs:
  - controlled-contrast
  - new-style-hypothesis
  - narrowed-or-expanded-rule-scope
  - updated-variable-frontier
memory_reads:
  - style-profile
  - support-and-counterevidence
  - relevant-project-state
memory_writes:
  - experiment-design
  - raw-evidence-ledger
  - revised-style-hypotheses
checkpoints:
  - after-user-reaction
skip_rules:
  - Do not explore merely to add novelty to urgent production.
  - Do not change multiple unrelated dimensions when one contrast can answer the question.
---

# Explore Style

## Objective

Resolve one meaningful uncertainty or expand one boundary while protecting confirmed
rules and the current deliverable.

## Workflow

1. Name the question in decision form, such as "Does the user reject geometry, or only
   geometry that feels mechanically perfect?"
2. Retrieve support and counterevidence. State the current hypothesis, scope, and
   confidence.
3. Design the cheapest A/B or small three-way comparison that isolates the uncertainty.
   Keep the semantic spine, facts, format, and unrelated confirmed rules fixed.
4. Render final candidates at comparable fidelity. Do not reveal a preferred answer.
5. Ask for a comparative reaction and the smallest useful rating set. Preserve exact
   feedback before interpretation.
6. Confirm, narrow, conflict, or retire the hypothesis. Update the variable frontier and
   name the next test only if another test would materially change behavior.

## Guardrails

- Preserve coherent exceptions by medium or subject.
- Do not abandon a useful language because one artifact failed.
- Do not convert novelty preference into a permanent signature rule.
- Do not use named creators as candidate labels or imitation targets.
- Return to one canonical production direction after the experiment.
