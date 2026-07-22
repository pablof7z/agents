# Structural Model and Promotion Rules

The model is a set of scoped hypotheses, not a portrait of a person's essence.

## Hypothesis record

```yaml
id: pacing-delayed-context-01
revision: 1
content_sha256:
dimension: pacing
mechanism: A concise statement of the recurring structural operation.
scope:
  forms: []
  topics: []
  periods: []
  exclusions: []
support_observation_ids: []
counter_observation_ids: []
evaluation_ids: []
confidence: low | medium | high
status: candidate | supported | validated | retired
retirement_reason: Required when status is retired.
falsifier: What future evidence would materially weaken this claim.
genericity_check: Why this says more than generic competent-writing advice.
notes:
```

## Status gates

- **Candidate** — a plausible synthesis with at least one direct anchored support
  observation. It may come from one or two works and must remain explicitly provisional.
- **Supported** — normally supported by at least three observations from three
  independent discovery sources, with scope and counterexamples examined. More examples
  from one work do not satisfy independence.
- **Validated** — already supported, then associated with at least two completed blinded
  evaluations on distinct canonical holdout works in which the exact content-hashed
  hypothesis revision materially beats the matched control on its preregistered
  dimension and threshold.
- **Retired** — contradicted, too generic, leaked into its evaluation, superseded, or
  narrower than a replacement hypothesis. Preserve the evidence trail and require an
  explicit retirement reason.

The state helper enforces minimum evidence references, not truth. The lead remains
responsible for checking whether sources are actually independent and whether measured
lift is meaningful rather than noise.

Changing a mechanism, scope, evidence set, falsifier, or genericity check creates a new
content hash and revision. Prior evaluations remain historical but cannot validate the
new revision. Hypothesis history is append-only. A retired ID cannot be silently revived;
create a superseding hypothesis when the conceptual claim changes.

## Precision rules

Prefer:

> In short reflective essays from this period, the opening scene remains uninterpreted
> until the first third, creating curiosity before abstraction. Four of five discovery
> works show it; the exception begins as explicit argument. Medium confidence.

Avoid:

> This writer always hooks the reader with mystery.

Separate frequency, importance, and predictive value. A rare turn may be structurally
decisive. A frequent habit may add no predictive value over a neutral editor.

For cadence, model relations rather than a signature sound: where long and short units
appear, what they do, how syntax delays or lands meaning, and how patterns change around
turns. Do not preserve signature phrases or generate imitative prose.

## Model snapshot

`structural-model.md` should contain:

1. corpus and claimed scope;
2. validated mechanisms;
3. supported but unvalidated mechanisms;
4. important counterexamples and tensions;
5. dimensions where no precise conclusion survived;
6. evaluation history and lift over control;
7. safe applications to the user's work;
8. imitation boundaries and excluded surface features.

Regenerate this snapshot from hypothesis records and evaluations. Never promote a claim
because it sounds insightful.
