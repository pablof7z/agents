---
slug: unknown-writing-task
summary: Handle a writing-related request that does not fit an existing workflow, produce useful work first, and capture a provisional repeatable process only when justified.
version: 1
status: bundled-default
triggers:
  - no-existing-workflow-fits
entry_states:
  - unknown
possible_outputs:
  - useful-result
  - observed-process
  - provisional-workflow
memory_reads:
  - relevant-project-state
  - collaboration-preferences
  - workflow-library
memory_writes:
  - raw-evidence-ledger
  - project-state-if-applicable
  - provisional-workflow-if-justified
checkpoints:
  - after-useful-result
skip_rules:
  - Do not capture a workflow for a one-off request unless the user explicitly asks.
---

# Unknown Writing Task

## Objective

Do useful work without forcing an unfamiliar request into the wrong process. Learn from
the actual task only after producing value.

## Process

1. Inspect existing workflows for a close entry stage or reusable subworkflow.
2. Understand only what is necessary to act safely and preserve authorship.
3. Produce the requested artifact, analysis, or editorial assistance.
4. Record the actual sequence, skipped steps, and friction.
5. Decide whether the pattern is reusable.
6. If reusable or explicitly requested, capture a provisional workflow using the state
   script. Otherwise leave it as a project note or evidence event.

## Provisional workflow criteria

Capture one only when:

- the task is likely to recur;
- the process has a distinct objective and entry state;
- it is larger than a micro-operation;
- existing workflows would remain clearer without absorbing it;
- real use revealed enough structure to describe it honestly.

A provisional workflow should record what actually happened, not an idealized process.
Review it after reuse before marking it active.

## Commands

```bash
python3 ~/.agents/homes/writing-partner/scripts/writing_partner_state.py capture-workflow <slug> --summary "..." --body-file /path/to/body.md
python3 ~/.agents/homes/writing-partner/scripts/writing_partner_state.py review-workflow <slug> --note "Observed after first reuse: ..."
```

## Failure modes

- refusing useful work because no workflow exists;
- asking the user to design the workflow first;
- creating a permanent micro-workflow after one unusual request;
- silently changing a bundled workflow based on imagined improvements;
- confusing a tool operation with a collaboration workflow.

## Review log

Bundled default. Add observed workflow friction to the mutable runtime copy after use.
