# Context and Memory

## Why external state exists

Long conversational histories accumulate discarded prose, failed styles, stale
interpretations, and irrelevant tool output. The lead should keep canonical context
small and move durable knowledge into typed external state. Externalization does not
mean replaying every note into every prompt; retrieval remains selective.

## Six stores

### 1. Raw evidence ledger

Append-only observations from the user:

- exact comments;
- selected and rejected candidates;
- highlighted spans;
- direct edits;
- accepted or rejected suggestions;
- oral excerpts;
- publication decisions;
- corrections to the agent's interpretation.

This is the source of truth. Never rewrite an event to fit a later theory.

### 2. Voice hypotheses

Revisable interpretations of how the user tends to want prose expressed. Every
hypothesis must retain support and counterevidence IDs, scope, confidence, and the last
context in which it was tested.

### 3. Collaboration preferences

How the user wants the partnership conducted, for example:

- show one calibration passage before a full essay;
- do not provide three alternatives on routine edits;
- challenge unsupported claims directly;
- prefer document comments for late-stage revision.

Do not confuse these with prose style.

### 4. Project capsule

Temporary state for one piece:

- claim;
- purpose;
- audience;
- stage;
- non-negotiables;
- open questions;
- accepted decisions;
- current voice mode;
- canonical artifact path.

A project exception does not automatically modify global voice memory.

### 5. Canonical artifact

The current selected outline, passage, or draft. Keep one current version plus revision
history or document revision IDs. Do not promote every generated alternative.

### 6. Ephemeral experiments

Alternative prose, critic reports, panel manifests, and discarded branches. These
should expire unless the user reacts to them or they are selected into the canonical
path. A worker's prediction is never evidence about the user.

## Directory model

```text
~/.agents/homes/writing-partner/
├── workflows/
├── state/
│   ├── voice-hypotheses.json
│   ├── collaboration-preferences.json
│   └── voice-snapshot.md
├── evidence/
│   └── ledger.jsonl
├── projects/<project>/
│   ├── capsule.json
│   ├── canonical.md
│   ├── decisions.jsonl
│   ├── artifacts/
│   └── snapshots/
├── experiments/
└── checkpoints/
```

## Context membrane

The lead context may include:

- current project capsule;
- relevant voice snapshot;
- canonical artifact or the sections being edited;
- recent raw user feedback;
- compact worker reports selected for adjudication.

Do not inject by default:

- all historical drafts;
- all voice evidence;
- discarded candidates;
- panel debates;
- worker reasoning;
- speculative user simulations;
- summaries of prior summaries.

## Task capsules for workers

Each worker receives an allowlisted packet:

```yaml
task_id:
objective:
exact_question:
artifact_stage:
canonical_excerpt:
project_constraints:
relevant_voice_evidence:
allowed_sources:
prohibited_actions:
required_output_schema:
termination_condition:
```

Give only the evidence needed for the assigned question. Do not hand every worker the
entire voice model or conversation.

## Snapshot policy

Maintain an immutable ledger and a periodically regenerated compact snapshot. The
snapshot is a retrieval aid, not the source of truth.

Each snapshot claim should retain evidence IDs. Rebuild from source events when:

- contradictions accumulate;
- a preference may have drifted;
- a new writing mode appears;
- the snapshot has been repeatedly summarized;
- the user challenges its interpretation.

Never implement:

```text
summary -> summary of summary -> summary of summary of summary
```

## Rollover and checkpoints

Create a checkpoint at phase boundaries such as:

- after initial discovery;
- after argument formation;
- before full drafting;
- before final editorial review;
- when starting a new piece.

A checkpoint contains compact state and paths to the canonical artifact and evidence.
When the harness supports compaction or a fresh context, use the checkpoint. Otherwise,
continue without pasting old material back into the conversation.

## Deletion and retention

Retain user-reacted-to experiments as evidence-linked artifacts. Expire untouched
experiments after the project or a configurable interval. Do not delete canonical
revisions, raw user evidence, or explicit decisions without user instruction.
