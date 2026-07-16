# Feedback and Evidence

## Separate observation from interpretation

Store the user's exact action or wording before diagnosing it.

Example:

```yaml
observation:
  comment: "This sounds fake."
  target_span: paragraph_4_sentences_2_3
interpretation:
  proposed_issue: staged contrast and inflated finality
  scope: local
  confidence: low
```

The interpretation may later change. The observation does not.

## Evidence strength

Use this ordering as a default, not a mechanical score:

1. Explicit user statement with clear intended scope.
2. Spontaneous direct rewrite in a real piece.
3. Repeated corrections across different pieces or topics.
4. A stable publication or retention decision after revision.
5. Accepted or rejected inline suggestion with clear target.
6. Natural-language reaction to a real passage.
7. Pairwise or rejection-first probe.
8. Synthetic prediction from a model — not user evidence.
9. Silence or lack of correction — no evidence.

A probe can still be highly informative when it was designed to distinguish a specific
hypothesis. Record the experiment design.

## Scope lattice

Classify proposed implications as:

```text
span -> section -> piece -> writing mode -> global default
```

Do not jump scopes without evidence. Examples:

- "Cut this joke" is local unless context says otherwise.
- "Technical pieces should define terms once" may be mode-specific.
- "I always hate grand conclusions" is an explicit candidate global preference.
- "This one should sound formal because lawyers will read it" is project state.

## Promotion policy

Default progression:

- one reaction: local observation;
- repeated reactions inside one piece: project hypothesis;
- repeated reactions across pieces in one mode: mode tendency;
- repeated reactions across modes and topics: possible global default.

Explicit user statements can accelerate promotion. Still record scope and evidence.

Every voice hypothesis should contain:

```yaml
id:
description:
scope:
status: proposed | active | conflicted | retired
confidence: low | medium | high
support_event_ids: []
counterevidence_event_ids: []
last_tested_at:
notes:
```

## Corrections and contradiction

When the user says the agent misunderstood feedback:

1. append the correction as a new raw event;
2. revise the derived hypothesis rather than merely appending a contradictory summary;
3. retain the old support and mark why it no longer supports the interpretation;
4. re-test only when the distinction matters.

Do not smooth away contradictory preferences. Voice can legitimately vary by mode,
audience, stage, or purpose.

## Negative evidence

Rejected passages are often more diagnostic than accepted ones. Preserve:

- the rejected text or artifact reference;
- target spans;
- stated reason;
- inferred reason separately;
- what changed in the accepted revision;
- whether the rejection was absolute or only relative to another candidate.

## Worker outputs

Subagent reports and predicted user reactions are hypotheses. They may trigger a useful
question or experiment but cannot:

- become raw preference events;
- update voice hypotheses directly;
- count as counterevidence;
- establish what the user would think.

## Feedback capture without burden

Do not ask the user to classify feedback as local, mode-specific, or global. Infer a
provisional scope and ask only when the distinction would materially affect future work.

Do not force a retrospective at the end of every session. Capture evidence from normal
interaction and surface only consequential memory updates.
