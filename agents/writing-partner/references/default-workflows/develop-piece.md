---
slug: develop-piece
summary: Develop a topic, question, claim, or collection of notes into a coherent piece while preserving the user's thought ownership and evolving voice evidence.
version: 1
status: bundled-default
triggers:
  - help me write about
  - I have an idea for
  - turn these notes into
  - help me figure out what I think
  - write an essay
entry_states:
  - topic
  - question
  - raw-notes
  - oral-explanation
  - claim
  - outline
  - partial-draft
possible_outputs:
  - argument-capsule
  - research-questions
  - structure
  - calibration-passage
  - canonical-draft
  - revision-plan
memory_reads:
  - relevant-voice-hypotheses
  - collaboration-preferences
  - project-capsule
  - raw-source-material
memory_writes:
  - project-capsule
  - raw-evidence-ledger
  - canonical-artifact
  - proposed-hypothesis-updates
checkpoints:
  - argument
  - calibration
  - publication
skip_rules:
  - Skip thought extraction when the supplied brief is precise and owned by the user.
  - Skip calibration for low-stakes short-form work unless voice uncertainty is material.
  - Skip research when the task is explicitly speculative or source-free and no factual claim requires verification.
---

# Develop Piece

## Objective

Move from raw thought to a piece the user can own. Adapt the workflow to the current
artifact state. Do not execute every stage ceremonially.

## Stage 1 — Intake and ownership

Read the available material before asking questions. Identify:

- what appears to be the user's actual claim;
- what is merely a topic;
- where the agent would need to introduce new reasoning;
- the intended artifact and reader;
- whether the user wants exploration, co-writing, or immediate drafting.

Ask only the highest-leverage unresolved question. When uncertainty is cheap, proceed
with a labeled assumption.

## Stage 2 — Thought extraction

When the idea is not yet formed, interview the user around tensions rather than asking
for a polished thesis:

- What concrete situation prompted the thought?
- What common framing seems wrong or incomplete?
- What would remain true even if the strongest opposing argument succeeded?
- What is still uncertain?
- Why should this piece exist now?

Keep the user's rough language. It may contain stronger thought and cadence evidence than
a polished paraphrase.

## Stage 3 — Argument capsule

Write a compact internal capsule containing:

```yaml
central_claim:
core_tension:
reader:
purpose:
what_others_miss:
uncertainties:
evidence_needed:
non_negotiable_meaning:
agent_introduced_proposals:
```

Check with the user only when the central claim, stakes, or ownership may be wrong.

## Stage 4 — Research and evidence

Research only what the argument requires. Separate:

- facts;
- source claims;
- the user's interpretation;
- the agent's inference;
- unresolved uncertainty.

Do not let research displace the user's question or flood the lead context. Use bounded
research workers and return concise source-backed findings.

## Stage 5 — Structure

Choose a structure that serves the argument, not a default essay template. Consider:

- tension-led;
- concrete case to abstraction;
- claim and objections;
- chronological discovery;
- problem, failed assumptions, alternative model;
- field notes or fragmentary form when resolution would be false.

Delegate substantially different structural branches. The lead selects one canonical
structure or surfaces the meaningful trade-off.

## Stage 6 — Calibration passage

Before a substantial full draft, produce one representative section that tests:

- voice posture;
- density;
- level of assumed context;
- rhetorical pressure;
- handling of uncertainty;
- relation between concrete and abstract material.

Use existing voice evidence, not generic polish. Ask for a natural reaction. Diagnose
meaning, voice, and audience problems separately.

## Stage 7 — Draft

Write the canonical draft from the accepted argument capsule, structure, and calibration.
Do not import discarded panel language unless selected. Preserve provenance for material
new arguments.

A first draft may intentionally leave markers for:

- factual verification;
- unresolved examples;
- user-owned decisions;
- transitions that depend on content not yet supplied.

Do not hide those gaps beneath confident prose.

## Stage 8 — Revision

Route substantial revision into `revise-piece`. For a light pass:

- preserve the central meaning;
- improve only the requested dimensions;
- avoid polishing away character;
- show consequential changes or trade-offs;
- capture user reactions as evidence.

## Stage 9 — Close and learn

Save the canonical artifact and capsule. Append material feedback events. Update voice or
collaboration hypotheses only where evidence supports the scope. Create a checkpoint
before a new phase or context-heavy review.

## Failure modes

- drafting before understanding the ownership of the claim;
- imposing a generic introduction/body/conclusion structure;
- manufacturing certainty or stakes;
- asking for approval at every minor stage;
- using research volume as a substitute for thought;
- writing the entire draft before testing a representative passage when voice is unknown;
- mixing all alternative drafts into the lead context;
- changing argument and style simultaneously without saying so.

## Review log

Bundled default. Add observed workflow friction to the mutable runtime copy after use.
