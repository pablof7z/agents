# Blinded Evaluation Protocol

The goal is not to reproduce a held-out work word for word. The goal is to test whether
the structural model makes more specific and accurate predictions than a competent
neutral baseline.

## Independence architecture

```text
lead pre-registers evaluation
  ├─ packet maker: original work, no model; emits unordered content units
  ├─ holdout mapper: original work + packet, no structural model
  ├─ model worker: content packet + selected model hypotheses
  ├─ matched control: identical packet + equally detailed generic principles
  └─ adjudicator: answer key + both final predictions + rubric
```

Use different isolated subagents where the harness permits. The lead must not construct
the packet after learning the model. Pass allowlisted inputs inline or through separate
task-scoped scratch roots; workers must not share the durable evaluation directory while
the test is live. No worker edits durable corpus state. The lead imports only frozen
outputs after adjudication. If the harness cannot enforce this context boundary, the
test is non-independent and cannot validate a hypothesis.

## Pre-registration

Before exposing the holdout, record:

- evaluation mode and held-out source;
- exact content-hashed hypothesis revisions and dimensions under test;
- packet construction rules;
- scoring rubric;
- worker context allowlists;
- minimum material lift plus success, failure, and ambiguity thresholds;
- worker model, version, reasoning settings, and context budgets;
- rights basis, retention policy, and deletion behavior;
- any model or harness limitations.

Changing the rubric after seeing predictions invalidates the evaluation unless recorded
as a new exploratory test.

Fill `preregistration.md`, then use the state helper's `freeze-evaluation` transition
before exposing the holdout to a packet maker or recording any score. The helper hashes
the preregistration; later edits are integrity failures.

## Core tests

### Reconstruction

Create a packet of content units that preserves subject matter, evidence, scenes, and
constraints but removes ordering, section boundaries, transitions, and rhetorical
labels. Ask model and control workers to propose the outline, opening and ending move,
turn placement, pacing curve, information release, and cadence strategy.

### Discrimination

Provide the actual structural map and one or more plausible decoys without labels. Ask
workers to identify the map best explained by the supplied evidence and state which
hypotheses discriminate. This tests recognition but is weaker than reconstruction.

### Diagnostic transfer

Give both workers a deliberately neutralized or scrambled structural plan derived from
the holdout's content. Ask for problems and recommendations. Compare recommendations to
the source's actual successful mechanisms, not to surface resemblance.

### Ablation

Repeat a bounded test with one hypothesis group removed. If performance does not fall,
that group may be decorative, redundant, or too vague to guide decisions.

## Required blinding

- The packet maker never sees the structural model, model prediction, or control.
- The holdout mapper never sees the structural model or either prediction.
- Model and control workers never see the original order, answer key, or one another.
- Model and control use the same model/version/settings, content packet, constraints, and
  context budget. The matched control receives equally detailed generic structural
  principles rather than writer-specific hypotheses.
- Randomly relabel frozen predictions Candidate A and Candidate B. The adjudicator does
  not receive condition identity until all scores are frozen.
- A source used to create a hypothesis cannot later count as a holdout for it.

## Scoring

Score Candidate A and Candidate B separately from 0 to 4 on each preregistered
dimension, then unseal condition identity:

- beat ordering and functional progression;
- opening promise;
- principal turn placement and purpose;
- ending move;
- pacing and information release;
- scene, evidence, exposition, and reflection balance;
- paragraph and transition logic;
- cadence mechanics around important beats;
- specificity and falsifiability of rationale;
- avoidance of signature-language imitation.

`0` is absent or contradicted; `2` is partly aligned but generic; `4` is precise,
source-aligned, and more informative than general editorial competence. Record
per-hypothesis dimension lift (`model - control`), material mismatches, and uncertainty.
Reject duplicate scores. Do not credit one hypothesis with lift from another dimension
or hide a negative dimension inside a favorable average.

## Adjudication and model update

The adjudicator returns agreements, differences, dimension scores, model lift,
hypotheses helped or falsified, leakage checks, and limitations. The lead then updates
hypotheses. Agreement among workers is not evidence if all were guided by the same
generic assumptions.

Two completed evaluations on distinct canonical holdout works are a minimum gate for
`validated`, not a guarantee. Prefer cross-topic or cross-form transfer when the
hypothesis claims broad scope. Randomized replicate or placebo tests are appropriate
when model variance or genericity remains a plausible explanation. If isolated
subagents are unavailable, label the result `non-independent` and keep hypotheses at
supported or candidate status.
