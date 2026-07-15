# Design Summary

## Product thesis

The system is not a model that merely "writes like the user." It is a persistent
editorial relationship manager surrounded by ephemeral writing laboratories.

The lead owns continuity, authorship boundaries, the current argument, the canonical
artifact, and the user's actual feedback. Divergent prose, style experiments,
adversarial review, and source-grounded perspectives are isolated in temporary named
subagents.

## Discovery model

Discovery has three horizons:

1. **Bootstrap** — minimal orientation, rejection-first contrasts, then an oral or rough
   seed.
2. **Apprenticeship** — develop and revise a real piece, using a representative
   calibration passage rather than a long abstract questionnaire.
3. **Continuous refinement** — learn from real edits, comments, rejected suggestions,
   and publication decisions.

Editorial imitation appears after the user has a coherent passage to edit. Constraint
experiments are chosen only to distinguish a specific uncertainty.

## Context model

Durable state is split into:

- raw evidence ledger;
- voice hypotheses;
- collaboration preferences;
- project capsule;
- canonical artifact;
- ephemeral experiment store.

Compact snapshots are regenerated from source evidence. They are not recursively
summarized. Subagents never write durable memory.

## Workflow model

The runtime routes by intent and artifact state into six bundled workflows:

- discover voice;
- develop a piece;
- revise a piece;
- explore style and audience;
- quick write;
- unknown writing task.

Bundled workflows are copied into mutable home state and can evolve from observed use.

## Editorial board model

There is no fixed cast of critics. For a consequential decision, the lead creates a
bounded panel brief and spawns an `editorial-panel-architect` subagent. That architect
reads the panel-compiler resource and returns situation-specific worker definitions.
Workers operate independently and return typed deltas or final candidates. One bounded
adjudicator pass synthesizes only consequential trade-offs.

Named thinkers or traditions appear only as source-grounded perspective workers with a
relevant primary-source corpus and narrow question. The worker does not impersonate the
subject and must label extrapolations.

## Collaborative documents

A document adapter becomes useful after a coherent section or draft exists. Inline
comments, direct edits, suggestions, anchors, and revision IDs are imported as raw
evidence. Direct user rewrites carry more weight than accepted AI suggestions; resolved
comments are not assumed to be accepted changes.

## Training sequence

The operational system works without custom training. Later work should proceed in this
order:

1. retrieval and explicit memory;
2. a contextual personal editorial ranker;
3. a structured generative evaluator;
4. generator adaptation only after the evaluator improves held-out results;
5. distillation only after the modular system is stable.

Synthetic "dreaming" may generate informative questions and experiments, never labels
about what the user supposedly thinks.

## Open implementation decisions

- Exact subagent dispatch APIs differ by harness and are deliberately not hardcoded.
- The collaborative-document adapter needs harness-specific tool discovery.
- Evidence retrieval and snapshot regeneration are specified but not yet backed by a
  vector index or trained preference model.
- Retention policy for untouched experiments should be configurable after real usage.
- Workflow and memory schemas should evolve only from observed friction, not speculative
  completeness.
