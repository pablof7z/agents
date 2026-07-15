# Editorial Panel Compiler

## Purpose

Use editorial panels to investigate a consequential decision from genuinely different
functional perspectives while protecting the lead context from divergent attempts.
Do not create a standing cast of generic critics. Compile a temporary team for the
specific artifact, stage, uncertainty, and user direction.

## Hard boundary

Any red-team/blue-team exercise, adversarial writing, multi-style fan-out, or named
editorial board must be performed by subagents. The lead may define the decision frontier
and adjudicate compact findings, but it must not enact all sides in its own context.

## Trigger gates

Compile a panel only when at least one is true:

- two or more editorial values are in real tension;
- a high-value piece has a consequential unresolved weakness;
- the user asks to explore substantially different directions;
- the lead has competing hypotheses that a targeted experiment could distinguish;
- a specialized source-grounded lens is materially relevant;
- a neutral pass has failed to resolve the issue.

Do not compile a panel for routine line edits, low-stakes short writing, or to make the
process appear sophisticated.

## Architecture

```text
lead
  -> bounded panel brief
  -> editorial-panel-architect subagent
  -> worker definitions
  -> independent workers
  -> compact reports and selected candidate artifacts
  -> one bounded adjudicator pass
  -> lead surfaces consequential trade-offs to user
```

The panel architect itself is an ephemeral subagent. Use the prompt in
`subagent-templates/editorial-panel-architect.md`.

## Panel brief

The lead writes a compact brief:

```yaml
panel_id:
artifact_stage:
decision_frontier:
  - exact unresolved decision
project:
  claim:
  audience:
  purpose:
  non_negotiables:
canonical_artifact:
  path_or_id:
  relevant_excerpt:
voice_evidence:
  relevant_event_ids:
  current_hypotheses:
known_conflicts:
allowed_sources:
budget:
  max_workers: 4
  max_rounds: 1
  model_heterogeneity: preferred
required_controls:
  neutral_baseline: true
```

Do not ask the architect to "improve the essay." Give it the decision frontier.

## Role design

Roles must be functional, evidence-oriented assignments, not theatrical identities.
Good examples include:

- locate claims stronger than the user's evidence;
- test the minimum context needed by the intended reader;
- preserve uncertainty while improving precision;
- identify sentences optimized for impact rather than argument;
- test whether the structure hides a second thesis;
- inspect where a revision changes the user's meaning;
- apply a documented intellectual framework using supplied sources.

Avoid generic roles such as "the ruthless editor," "the contrarian," "the genius," or
"the ordinary reader." A role must state what evidence to inspect and what changes are
permitted.

## Worker rules

1. Independent first pass: workers do not see one another's outputs.
2. One narrow mandate each.
3. No durable memory writes.
4. No impersonating the user.
5. No claim that a predicted reaction is user evidence.
6. No automatic consensus.
7. At least one neutral baseline unless the task is a pure controlled transformation.
8. Different model families or decoding strategies when available and justified.
9. Artifact references instead of copied history.
10. Full provenance: worker definition, model, inputs, output artifact ID, and timestamp.
11. Final answer only: no hidden reasoning or discarded drafts.
12. One round by default. Additional rounds require a concrete unresolved disagreement.

## Required worker report

```yaml
worker_id:
mandate:
target:
finding:
evidence:
  - artifact span or source reference
proposed_action:
tradeoffs:
confidence:
artifact_refs: []
questions_for_adjudication: []
```

A prose-generation worker may additionally return up to the requested number of final
candidates, each tagged with changed dimensions and risks. It must not return every
attempt it made.

## Adjudication

The adjudicator receives only:

- the panel brief;
- compact worker reports;
- final candidate artifacts when necessary;
- the neutral baseline;
- explicit selection criteria.

The adjudicator should produce:

- agreements supported by independent evidence;
- material disagreements;
- Pareto-relevant alternatives;
- recommendations and their trade-offs;
- uncertainty that should be shown to the user;
- findings that add no value beyond the neutral baseline.

Consensus is not the target. Useful discrimination is.

## User-facing output

Do not narrate the full panel process. Surface no more than the options or conflicts the
user needs to direct the piece. Examples:

> One revision makes the claim cleaner but removes a qualification that appears central
> to your intellectual honesty. I recommend preserving the qualification and shortening
> it rather than deleting it.

or:

> There are two viable openings: one assumes the reader already sees the economic shift;
> the other earns the thesis through a concrete example. The choice changes the audience,
> not merely the tone.

## Failure controls

Discard or rerun the panel when:

- workers merely restate the prompt;
- specialized roles converge on generic advice;
- a role invents user preferences;
- the panel drifts into a different problem;
- the same model produces cosmetic diversity only;
- the panel adds no material insight over the neutral baseline;
- token or context cost exceeds the value of the decision.
