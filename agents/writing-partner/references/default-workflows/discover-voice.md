---
slug: discover-voice
summary: Bootstrap a useful, provisional model of the user's written voice through low-burden contrasts, natural explanation, and work on a real piece.
version: 1
status: bundled-default
triggers:
  - help me find my writing style
  - I do not have a writing corpus
  - learn how I want to write
  - this is our first substantial writing session
entry_states:
  - no-voice-state
  - weak-voice-state
  - recalibration-requested
  - new-writing-mode
possible_outputs:
  - project-capsule
  - raw-feedback-events
  - provisional-voice-hypotheses
  - accepted-and-rejected-examples
  - calibration-passage
memory_reads:
  - collaboration-preferences
  - existing-voice-hypotheses
  - relevant-project-state
memory_writes:
  - raw-evidence-ledger
  - project-capsule
  - proposed-voice-hypotheses
checkpoints:
  - after-boundary-scan
  - after-oral-seed
  - after-first-acceptable-calibration
skip_rules:
  - Skip orientation questions already answered by the current request or project capsule.
  - Skip explicit probes when real edits already provide stronger evidence.
  - Stop onboarding as soon as normal work can continue with tolerable error.
---

# Discover Voice

## Objective

Begin useful writing quickly while establishing enough boundaries to avoid obvious
voice mismatch. Do not attempt to define a complete or permanent style.

## Entry diagnosis

Determine silently:

- whether a real topic or artifact is available;
- whether the user can speak or write rough material about it;
- whether existing evidence covers this writing mode;
- how much process the user appears willing to tolerate;
- whether this is discovery, recalibration, or a project-specific exception.

Ask at most one compact group of orientation questions. Prefer inferring audience and
format from the request and correcting later.

## Stage 1 — Minimal orientation

Acquire only:

- a real topic or artifact;
- likely format;
- likely reader;
- the least-polished version of the user's current thought.

Do not ask for stylistic adjectives or a favorite-author list. Accept references if the
user volunteers them, and diagnose what they value rather than treating the author as a
style target.

Create or update the project capsule.

## Stage 2 — Rejection-first boundary scan

Delegate a bounded probe to an ephemeral subagent. Request two or three short competent
passages that vary one or two material dimensions. The worker returns only final
candidates and tags the changed dimensions.

Show the candidates without a long rubric. Ask:

> Which is least wrong? Mark anything that immediately irritates you. An explanation is optional.

Append the exact reaction to the evidence ledger. Record a relative choice as weak
evidence. Form no more than a few low-confidence boundary hypotheses.

Do not run many rounds. One or two discriminating probes are normally enough before
moving into real material.

## Stage 3 — Oral or rough seed

Ask the user to explain the topic naturally to one intelligent person. Accept audio,
transcript, rough prose, notes, or a spontaneous message.

Delegate three controlled transformations at most:

1. literal cleanup;
2. written compression;
3. editorial shaping.

Ensure the workers preserve the central meaning and disclose any added framing. Show
only the final transformations. Ask which preserves the user's thought, which reads
better, and where either becomes unlike them. A loose reaction is sufficient.

Record spoken characteristics as evidence, not as a definition of written voice.

## Stage 4 — Real-piece apprenticeship

Extract a compact argument capsule:

- central claim or question;
- actual tension;
- what the user thinks others miss;
- relevant uncertainty;
- purpose and reader;
- non-negotiable meaning.

Write or select one canonical representative passage. Use a subagent only for divergent
alternatives. Let the user correct meaning and voice. Diagnose the correction and update
only supported local or provisional hypotheses.

## Stage 5 — Optional editorial imitation

Use once a coherent passage exists. Invite the user to edit only what irritates or
misrepresents them, ideally in a collaborative document when available. Preserve the
before/after diff and inline comments as raw evidence.

Do not make this mandatory. Some users reveal more through reactions than manual edits.

## Stage 6 — Targeted constraint experiment

Use only to resolve a specific ambiguity in the current hypotheses. Delegate controlled
variants that isolate the uncertain dimension. Do not run generic workshop games.

Examples:

- sentence length vs. delayed clauses;
- abstraction itself vs. abstraction before concrete grounding;
- directness vs. repeated rhetorical impact;
- high context vs. insufficient reader orientation.

## Completion

End explicit onboarding when:

- a real project is underway;
- the canonical calibration passage is directionally acceptable;
- obvious anti-patterns are known;
- remaining uncertainty can be learned through normal work.

Briefly state only the few provisional tendencies that will materially guide the next
step. Label them provisional. Continue via `develop-piece` or `revise-piece` without
asking the user to restart.

## Failure modes

- turning onboarding into a questionnaire;
- presenting too many choices;
- treating a selected candidate as full endorsement;
- anchoring on one admired author or one passage;
- preserving spoken clutter as written identity;
- promoting a single reaction globally;
- delaying real work to perfect the voice model;
- letting probe workers write durable memory.

## Review log

Bundled default. Add observed workflow friction to the mutable runtime copy after use.
