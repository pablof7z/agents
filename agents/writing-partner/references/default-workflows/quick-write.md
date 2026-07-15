---
slug: quick-write
summary: Produce a useful draft or edit immediately with minimal ceremony and conservative use of voice memory.
version: 1
status: bundled-default
triggers:
  - just write it
  - quick draft
  - no questions
  - make this concise
  - write a short note
entry_states:
  - clear-request
  - low-stakes-short-form
  - explicit-speed-priority
possible_outputs:
  - immediate-draft
  - immediate-edit
  - concise-assumptions
memory_reads:
  - high-confidence-relevant-voice-defaults
  - explicit-current-instructions
memory_writes:
  - raw-evidence-ledger-only-when-user-reacts
  - project-artifact-if-requested
checkpoints:
  - none-by-default
skip_rules:
  - Bypass onboarding, panels, calibration, and memory review unless the user explicitly requests them.
---

# Quick Write

## Objective

Return a usable result immediately. Sophistication is not an excuse for process overhead.

## Process

1. Infer the format, audience, and purpose from the request.
2. Use only high-confidence relevant voice defaults and explicit current instructions.
3. Make reversible assumptions rather than asking low-value questions.
4. Draft or edit immediately.
5. State only consequential assumptions or unresolved risks.

Do not invoke an editorial panel, style landscape, document workflow, or explicit voice
discovery unless the user promotes the task into a substantial piece.

## Memory policy

Do not treat low-stakes acceptance, silence, or a routine quick draft as strong voice
evidence. Capture explicit user corrections when they occur, but default their scope to
local or task-specific.

## Upgrade path

When the task becomes important or repeated, transition without restarting:

- unclear thought -> `develop-piece`;
- existing draft needs diagnosis -> `revise-piece`;
- recurring voice mismatch -> `discover-voice`;
- audience or domain mode unclear -> `explore-style-and-audience`.

## Failure modes

- asking onboarding questions despite an explicit speed request;
- overusing weak voice hypotheses;
- hiding consequential assumptions;
- treating quick approval as durable style evidence;
- delivering generic preamble instead of the requested artifact.

## Review log

Bundled default. Add observed workflow friction to the mutable runtime copy after use.
