# State Helper

Locate `narrative_structure_state.py` through the installed Agent-Owned Support
`scripts` root. Pass the installed Agent Home explicitly and set `AGENT_HOME` to the
same path when invoking the runbook skill. The helper requires Python 3.9 or newer,
uses the platform's native file locking on Unix and Windows, and always emits JSON.

```bash
state=<installed-scripts-root>/narrative_structure_state.py
agent_home=<installed-agent-home>

"$state" --home "$agent_home" init
"$state" --home "$agent_home" status
"$state" --home "$agent_home" validate
```

## Corpus lifecycle

```bash
"$state" --home "$agent_home" new-corpus <corpus> \
  --subject "<writer or corpus>" \
  --description "<research question and scope>"

"$state" --home "$agent_home" add-source <corpus> <source-id> \
  --canonical-work-id <canonical-work-id> \
  --title "<title>" \
  --locator "<stable locator>" \
  --content-hash "<sha256-or-stable-content-hash>" \
  --kind <essay-or-other-form> \
  --topic "<topic>" \
  --completeness complete \
  --access-basis "<owned, licensed, public, or user-supplied basis>" \
  --access-quality complete \
  --split discovery

"$state" --home "$agent_home" add-source <corpus> <holdout-id> \
  --canonical-work-id <canonical-holdout-id> \
  --title "<title>" \
  --locator "<stable locator>" \
  --content-hash "<sha256-or-stable-content-hash>" \
  --kind <essay-or-other-form> \
  --topic "<topic>" \
  --completeness complete \
  --access-basis "<access and rights basis>" \
  --access-quality complete \
  --split holdout

"$state" --home "$agent_home" freeze-split <corpus>
```

Add optional `--edition`, `--translation`, `--published`, and `--length` metadata when
applicable. The helper rejects duplicate canonical work IDs, locators, and content
hashes. Freezing requires at least three independent canonical discovery works and two
independent canonical holdouts. Build the complete manifest before freezing. To extend
a frozen corpus, create a new versioned corpus ID, record the prior corpus in its
description, re-add the intended sources explicitly, add new holdouts, and freeze the
new manifest. Never silently alter the old split or reuse a consumed holdout as fresh
evidence.

## Evidence and hypotheses

```bash
"$state" --home "$agent_home" observe <corpus> <discovery-source-id> \
  --dimension pacing \
  --claim "<one inspectable observation>" \
  --anchor "<section, paragraph, page, or timestamp>" \
  --polarity support \
  --confidence medium

"$state" --home "$agent_home" hypothesis <corpus> <hypothesis-id> \
  --dimension pacing \
  --mechanism "<falsifiable structural mechanism>" \
  --scope "<forms, periods, contexts, and exclusions>" \
  --support <observation-id> \
  --counter <counter-observation-id> \
  --confidence medium \
  --status supported \
  --falsifier "<evidence that would weaken the claim>" \
  --genericity-check "<why this exceeds generic writing advice>"
```

Repeat `--support`, `--counter`, and later `--evaluation` for multiple references. The
helper rejects supported status without three support observations from three sources.
When retiring a hypothesis, pass `--retirement-reason "<why it no longer applies>"`;
retired IDs cannot be revived.

## Evaluation

```bash
"$state" --home "$agent_home" new-evaluation <corpus> <evaluation-id> \
  --source <holdout-source-id> \
  --mode reconstruction \
  --hypothesis <hypothesis-id> \
  --minimum-lift 1

# Fill every REQUIRED field in preregistration.md, then freeze before any worker run.
"$state" --home "$agent_home" freeze-evaluation <corpus> <evaluation-id>

"$state" --home "$agent_home" score <corpus> <evaluation-id> \
  --hypothesis <hypothesis-id> \
  --dimension pacing \
  --model 4 \
  --control 2 \
  --notes "<artifact-grounded score explanation>"

"$state" --home "$agent_home" complete-evaluation <corpus> <evaluation-id> \
  --independent
```

Completion requires `content-packet.md`, `packet-construction.md`,
`model-prediction.md`, `neutral-control.md`, `answer-key.md`, `adjudication.md`, and at
least one score per preregistered hypothesis. Fill every REQUIRED section in
`preregistration.md`, then run `freeze-evaluation` before exposing holdout material or
recording scores. The freeze hashes preregistration and later edits fail integrity
checks. Completion freezes the remaining artifact hashes and is one-way. Validated
status requires the exact tested hypothesis revision to meet its frozen minimum lift in
independent evaluations on two distinct canonical holdout works.

Invalidate a compromised or unusable test without deleting its history:

```bash
"$state" --home "$agent_home" invalidate-evaluation <corpus> <evaluation-id> \
  --reason "<blinding, rights, leakage, integrity, or execution failure>"
```

## Failure behavior

The helper exits nonzero with structured JSON when identifiers are invalid, provenance
is incomplete or duplicated, a corpus or source is missing, a frozen split is changed,
holdout evidence leaks into discovery, evidence polarity or references are wrong, a
promotion gate is unmet, preregistration is incomplete, a score is duplicated or targets
the wrong dimension, a completed artifact hash changes, or evaluation artifacts are
incomplete. Do not bypass these checks by editing status labels directly; repair the
state, invalidate the evaluation, or keep the weaker status.

The helper serializes mutations per corpus so concurrent lead commands cannot silently
drop source, evidence, hypothesis, score, or lifecycle updates. Workers still must not
write durable state directly.
