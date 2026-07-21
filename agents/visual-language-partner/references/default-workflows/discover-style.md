---
slug: discover-style
summary: Build a useful provisional visual-language profile through rendered territory scans, explicit ratings, controlled contrasts, and transfer tests.
version: 1
status: bundled-default
triggers:
  - help me find my visual style
  - learn what kind of visual work feels like mine
  - onboard me
  - recalibrate my style profile
entry_states:
  - no-style-state
  - weak-style-state
  - recalibration-requested
possible_outputs:
  - rendered-territory-scan
  - raw-rating-events
  - provisional-style-hypotheses
  - accepted-and-rejected-examples
  - style-profile
memory_reads:
  - collaboration-preferences
  - existing-style-hypotheses
  - relevant-project-state
memory_writes:
  - raw-evidence-ledger
  - project-capsule
  - proposed-style-hypotheses
  - style-profile
checkpoints:
  - after-territory-scan
  - after-controlled-contrast
  - after-transfer-test
skip_rules:
  - Skip orientation already answered by the request or project capsule.
  - Skip a synthetic scan when real rated artifacts provide stronger evidence.
  - Stop explicit onboarding once normal work can continue without obvious mismatch.
---

# Discover Style

## Objective

Start useful visual work quickly while learning enough boundaries to produce work the
user recognizes as their own. Build a provisional model, not a permanent identity.

## Stage 1 — Real brief

Capture one idea, audience, medium, and consequential constraint. Accept references and
prior work if offered, but do not require a taste inventory. Create a project capsule.

## Stage 2 — Territory scan

Read `onboarding.md` and `visual-communication.md`. Build one semantic spine and render
three comparable, competent directions. Hold content and format constant while varying
coherent choices across metaphor, object vocabulary, spatial syntax, typography,
material, color, density, or reveal.

Show the work before the rationale. Ask for clarity, ownership, distinctiveness, and
repeatability ratings, plus one keep, one reject, and one element to carry. Append the
exact response as raw evidence before interpreting it.

## Stage 3 — Controlled contrast

Form only a few low-confidence hypotheses. Identify the most consequential ambiguity
and render an A/B pair that isolates it while preserving the leading direction. Record
the experiment design and reaction.

## Stage 4 — Transfer test

Apply emerging rules to a structurally different idea or medium. Check whether the
language travels without repeating one motif, palette, or layout. Narrow the scope of
rules that fail to transfer.

## Stage 5 — Provisional profile

Regenerate the style profile from raw evidence. For each material rule, include scope,
confidence, support and counterevidence IDs, and a next test. Separate confirmed
signature, explicit exclusions, and the variable frontier.

## Completion

End explicit onboarding once one artifact is directionally acceptable, known
anti-patterns can be avoided, and remaining uncertainty can be learned during normal
work. Continue through `create-visual` rather than restarting discovery.

## Failure modes

- asking for aesthetic adjectives instead of showing work;
- varying only palettes or font choices;
- presenting a deliberately weak candidate;
- treating the winner as fully endorsed;
- confusing admiration with ownership;
- declaring a style after one round;
- delaying a real deliverable until the profile is complete.
