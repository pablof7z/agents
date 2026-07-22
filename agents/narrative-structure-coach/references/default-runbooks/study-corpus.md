---
slug: study-corpus
summary: Use when building or extending a source-grounded model of a writer's narrative structure from a corpus.
triggers:
  - Study how this person structures their writing.
  - Build a model from these works.
  - Add these sources to the corpus.
status: default
created: 2026-07-23
updated: 2026-07-23
---

# Study a Corpus

## Outcome

A provenance-complete corpus with a frozen discovery/holdout split, independent source
notes, anchored observations, scoped hypotheses, counterexamples, and an honest account
of what remains unknown.

## Sources of truth

- Primary works and their stable locators.
- The corpus manifest and append-only observation ledger in Agent Home.
- `corpus-study.md`, `structural-model.md`, `home-and-evidence.md`, and
  `state-helper.md`.

## Approach

1. Initialize Agent Home and create or inspect the corpus.
2. Frame the research question and claimed scope.
3. Inventory sources, record provenance, and freeze discovery versus holdout before
   reading for patterns.
4. Annotate each discovery work independently using the source-note template.
5. Append direct, anchored observations; include anomalies and counterexamples.
6. Synthesize falsifiable hypotheses only after independent annotation.
7. Apply status gates and regenerate the compact structural-model snapshot.
8. Report coverage, conclusions by confidence, contradictions, and the next most
   informative source or test.

## Judgment gates

Ask when private material would be sent outside the local environment, source rights are
unclear, or changing corpus scope would materially alter the claim. Do not ask the user
to design ordinary annotation mechanics.

## Done when

The state helper validates, every conclusion points to source observations, holdouts
remain unexamined by model builders, and no claim exceeds the corpus scope.

## Failure and recovery

If the corpus is too small, incomplete, skewed, or inaccessible, keep claims candidate,
name the limitation, and identify the smallest source addition that would reduce it.
