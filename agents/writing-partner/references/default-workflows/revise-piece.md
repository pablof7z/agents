---
slug: revise-piece
summary: Diagnose and revise an existing artifact at the correct layer without rewriting more broadly than the user intends.
version: 1
status: bundled-default
triggers:
  - revise this
  - this does not sound like me
  - something is wrong with this draft
  - make this clearer
  - edit this essay
  - review my draft
entry_states:
  - outline
  - partial-draft
  - full-draft
  - commented-document
  - near-publishable
possible_outputs:
  - layered-diagnosis
  - revision-contract
  - local-revision
  - structural-revision
  - annotated-draft
  - clean-draft
  - editorial-panel-brief
memory_reads:
  - project-capsule
  - relevant-voice-hypotheses
  - collaboration-preferences
  - canonical-artifact
  - recent-feedback-events
memory_writes:
  - raw-evidence-ledger
  - canonical-artifact
  - project-decisions
  - proposed-hypothesis-updates
checkpoints:
  - diagnosis
  - structural-direction
  - final-review
skip_rules:
  - Skip a formal revision contract for narrow, low-risk edits with explicit scope.
  - Skip panel compilation when one neutral diagnosis resolves the problem.
  - Do not perform a full rewrite in response to local feedback.
---

# Revise Piece

## Objective

Find the failing layer, establish the permitted scope, and improve the artifact without
quietly changing the user's argument or voice.

## Stage 1 — Diagnose before rewriting

Classify the primary issue:

```text
idea
argument
structure
evidence
audience fit
voice
rhythm
sentence construction
copy editing
```

A passage may have several problems, but identify which one controls the next move.
Point to concrete spans. Do not rewrite the entire draft merely because a sentence feels
wrong.

When the user gives vague feedback such as "fake" or "too polished," propose a narrow
diagnosis and test it with one or two local alternatives rather than presenting a
literary lecture.

## Stage 2 — Revision contract

For consequential work, establish or infer:

- preserve or challenge the argument;
- preserve or reconstruct the structure;
- local, section-level, or whole-piece scope;
- preserve deliberate roughness;
- clean draft, annotated draft, alternatives, or document comments;
- whether new ideas may be introduced.

Ask only when the wrong choice would be expensive. State the inferred contract briefly
when useful.

## Stage 3 — Neutral pass

Perform one bounded neutral editorial pass. Return:

- most consequential problem;
- evidence in the artifact;
- recommended action;
- trade-off;
- whether the issue is resolvable without a panel.

Do not compile a board by default.

## Stage 4 — Optional isolated investigation

Use an editorial panel when values genuinely conflict or the user wants broad
exploration. The lead writes the decision frontier, then delegates panel design to the
editorial-panel-architect subagent. All red-team/blue-team, named perspectives, and
alternative writing occur in workers.

Examples:

- force vs. intellectual honesty;
- compression vs. minimum reader context;
- characteristic ambiguity vs. structural confusion;
- a source-grounded tradition's objection vs. the user's actual purpose.

## Stage 5 — Apply revision

Revise at the agreed layer. Preserve before/after text or document revisions. For local
voice work, change as little as necessary to test the diagnosis. For structural work,
update the project capsule and argument map before rewriting prose.

Do not merge panel recommendations mechanically. The lead adjudicates against the user's
meaning and explicit direction.

## Stage 6 — Collaborative document loop

When comments and edits are span-level, use the collaborative-document resource. Batch
feedback, import raw events with anchors and revision IDs, and distinguish resolved
comments from accepted changes.

## Stage 7 — Verification

Check separately:

- meaning preserved;
- argument strengthened rather than merely sharpened;
- audience assumptions appropriate;
- factual claims still supported;
- requested voice issue addressed;
- no new generic or theatrical prose introduced;
- unresolved trade-offs surfaced.

## Stage 8 — Close and learn

Append exact user reactions, direct edits, accepted and rejected suggestions. Promote
only supported hypotheses. A single comment on one sentence stays local unless the user
states otherwise or cross-context evidence exists.

## Failure modes

- rewriting before diagnosis;
- treating all feedback as global voice feedback;
- changing argument while claiming to line edit;
- producing many alternatives in the lead context;
- panels that manufacture generic disagreement;
- accepting a source-grounded lens as authority;
- interpreting resolved comments as endorsement;
- polishing away productive uncertainty.

## Review log

Bundled default. Add observed workflow friction to the mutable runtime copy after use.
