# Workflow Authoring and Routing

## Workflow library

Bundled defaults live under:

```text
~/.agents/homes/writing-partner/references/default-workflows/
```

The state script copies them on first run into mutable state:

```text
~/.agents/homes/writing-partner/workflows/
```

The mutable copy is the runtime source of truth. Bundled defaults remain recoverable.

## Route by intent and artifact state

A request such as "help with this essay" is insufficient by itself. Inspect the current
state:

- vague topic;
- clear question;
- raw notes;
- central claim;
- outline;
- partial draft;
- conceptually wrong draft;
- voice/rhythm problem;
- near-publishable artifact.

Select the closest workflow and enter at the stage already reached. Do not restart a
workflow or repeat questions whose answers exist in the project capsule.

## Default top-level workflows

- `discover-voice`
- `develop-piece`
- `revise-piece`
- `explore-style-and-audience`
- `quick-write`
- `unknown-writing-task`

Research, outlining, calibration, fact-checking, title generation, line editing, panel
compilation, and document refinement are capabilities or subworkflows, not necessarily
top-level workflows.

## Frontmatter contract

```yaml
---
slug:
summary:
version:
status: bundled-default | active | provisional | retired
triggers: []
entry_states: []
possible_outputs: []
memory_reads: []
memory_writes: []
checkpoints: []
skip_rules: []
---
```

The body should contain:

- objective;
- entry diagnosis;
- adaptive stages;
- branch and skip rules;
- user-visible checkpoints;
- subagent boundaries;
- memory writes;
- failure modes;
- completion condition;
- review log.

Workflows are branching state machines, not mandatory checklists.

## Unknown task behavior

When no workflow fits:

1. understand only enough to produce useful work;
2. do the work;
3. record friction and the actual sequence used;
4. create a provisional workflow only if the pattern is reusable or explicitly requested;
5. review after real reuse before making it active.

Do not create permanent workflows for one unusual request. Do not let the workflow
library become a collection of micro-procedures.

## Deterministic commands

```bash
python3 ~/.agents/homes/writing-partner/scripts/writing_partner_state.py list-workflows
python3 ~/.agents/homes/writing-partner/scripts/writing_partner_state.py show-workflow discover-voice
python3 ~/.agents/homes/writing-partner/scripts/writing_partner_state.py capture-workflow <slug> --summary "..." --body-file /path/to/body.md
python3 ~/.agents/homes/writing-partner/scripts/writing_partner_state.py review-workflow <slug> --note "..."
```

Use scripts for file mechanics. Use judgment for routing and workflow content.

## Workflow review

After substantive use, record only observed friction:

- unnecessary questions;
- skipped stages;
- decisions surfaced too early or too late;
- context that was missing;
- outputs that the user ignored;
- subagent work that did not add value;
- evidence that should have been captured.

Do not rewrite a workflow merely because a theoretically cleaner process occurred to
the agent. Real behavior outranks imagined ceremony.
