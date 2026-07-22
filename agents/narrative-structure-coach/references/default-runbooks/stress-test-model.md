---
slug: stress-test-model
summary: Use when testing whether a supported structural model predicts held-out narrative choices better than a neutral editorial baseline.
triggers:
  - Stress-test the structural model.
  - Check whether these conclusions are real.
  - Validate the model on held-out work.
status: default
created: 2026-07-23
updated: 2026-07-23
---

# Stress-Test a Structural Model

## Outcome

A blinded, reproducible evaluation with frozen worker artifacts, dimension-level scores,
lift over a matched control, leakage checks, and explicit hypothesis updates.

## Inputs

- A supported model with evidence-linked hypotheses.
- A source assigned to holdout before discovery analysis.
- Isolated subagents when validated status is sought.

## Sources of truth

- The frozen holdout source.
- `evaluation-protocol.md`, `state-helper.md`, and the bundled subagent templates.
- The evaluation directory in Agent Home.

## Approach

1. Pre-register exact hypothesis revisions, mode, packet rules, rubric, worker settings,
   material-lift threshold, rights, retention, and context allowlists.
2. Create the evaluation record, fill its preregistration, and freeze it with the state
   helper before opening the holdout in any worker context.
3. Spawn a packet maker without model access to create unordered, unlabeled content
   units.
4. Spawn a separate holdout mapper with the original and packet to create the answer
   key and check packet leakage or omissions.
5. Spawn independent model and matched-control workers using the same model settings,
   packet, constraints, and context budget.
6. Freeze both predictions, randomly label them Candidate A/B, then spawn a
   condition-blind adjudicator with the answer key and rubric.
7. Record per-dimension scores, lift, mismatches, leakage checks, and limitations.
8. Complete the evaluation and narrow, downgrade, validate, split, or retire hypotheses.

## Done when

All required artifacts are nonempty and hash-frozen, the state helper validates, no
worker crossed its context boundary, and model changes reflect failures as well as
successes.

## Failure and recovery

If blinding, rights, or artifact integrity fails, invalidate the test with a reason and
do not reuse it as held-out evidence. If the harness cannot isolate workers, run an
exploratory non-independent test and keep status below validated.
