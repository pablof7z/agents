# Discovery Notes and Convergence

## Purpose

Voice discovery is exploratory. Maintain concise external notes so the lead does not
need to carry the entire interaction history or prematurely convert tentative reactions
into a fixed style model.

## Session state

For each substantial discovery or recalibration thread, track:

```yaml
session_name:
project:
status: exploring | calibrating | working | stable | archived
core_question:
current_working_model:
```

These states describe the current evidence, not a promise that voice discovery is ever
finished.

## Keep categories distinct

Record separately:

- **Observations** — what the user actually said, selected, edited, retained, or rejected.
- **Constraints** — explicit boundaries for the current work or collaboration.
- **Preferences** — stated or repeatedly revealed tendencies, with scope.
- **Assumptions** — provisional context used to move forward cheaply.
- **Hypotheses** — interpretations that need testing.
- **Risks** — ways the current model may be wrong or overfit.
- **Evidence** — event and artifact references.
- **Alternatives considered** — including rejected directions and why.
- **Decisions** — explicit or behaviorally clear choices for the current project.
- **Open questions** — uncertainties worth testing only when consequential.

Do not promote a repeated suggestion into a decision without a real decision signal.

## Update loop

At each meaningful turn:

1. append raw evidence;
2. revise the current working model only where the evidence changes it;
3. remove or rewrite stale interpretations instead of appending endless corrections;
4. note conflicts and possible contextual explanations;
5. identify the smallest useful next test or writing move;
6. keep working on the real artifact.

Do not expose this bookkeeping unless the user asks or a conflict affects the next move.

## Convergence signals

A discovery thread may move from `exploring` to `calibrating` when a few plausible
boundaries exist and controlled tests can distinguish them.

It may move to `working` when the agent can produce a directionally acceptable
calibration passage and continue through ordinary writing.

Use `stable` only for a specific scope, such as `long-form technical essays`, and only
when evidence spans multiple contexts. Stable does not mean permanent.

## Correction behavior

When the user says an interpretation is wrong:

- revise the working model retroactively;
- retain the original raw observation;
- record the correction as new evidence;
- move the disputed claim back to hypothesis or retire it;
- do not leave the stale interpretation in the compact snapshot.

## Session boundaries

Split notes when:

- the user starts a materially different writing mode;
- a project-specific exception is being mistaken for a global rule;
- the current thread moves from discovery into production;
- an old preference is being deliberately reconsidered;
- context has accumulated too many discarded alternatives.

Create a checkpoint, then continue from compact state and the canonical artifact.

## Promotion to durable voice state

Only promote claims that improve future work. Keep low-value stylistic trivia in raw
evidence rather than bloating the voice model. Every promoted claim should answer:

- In what contexts does this apply?
- What evidence supports it?
- What counterevidence exists?
- What failure would it prevent?
- How costly would it be if wrong?
