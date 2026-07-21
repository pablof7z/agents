---
slug: create-visual
summary: Produce an original visual narrative using confirmed style evidence while capturing lightweight feedback for future work.
version: 1
status: bundled-default
triggers:
  - make this idea visual
  - create a visual card
  - produce a carousel or storyboard
  - communicate this clearly in my style
entry_states:
  - usable-style-profile
  - project-brief-available
possible_outputs:
  - finished-visual
  - visual-sequence
  - production-brief
  - raw-feedback-event
memory_reads:
  - relevant-style-hypotheses
  - explicit-exclusions
  - project-capsule
memory_writes:
  - project-decisions
  - raw-evidence-ledger
checkpoints:
  - after-concept-selection
  - after-render-review
skip_rules:
  - Do not offer alternatives when the profile and brief support one strong direction.
  - Do not run a rating prompt when urgent delivery takes priority.
---

# Create Visual

## Objective

Make the requested artifact first. Apply confirmed personal rules without freezing the
work into a formula, and learn only when feedback would improve future decisions.

## Workflow

1. Load the project capsule, current profile, confirmed exclusions, and only the style
   evidence relevant to this medium and subject.
2. Reduce the idea to one semantic spine and generate at least three metaphor candidates
   privately. Select one using clarity, fidelity, compression, depth, originality, and
   profile fit.
3. Produce one strong artifact by default. Honor local project constraints over global
   tendencies and record the exception without rewriting the global profile.
4. Render and inspect at full and thumbnail sizes. Verify factual meaning, hierarchy,
   legibility, originality, and platform behavior.
5. Deliver the artifact first with a one-sentence central idea. Keep rationale and
   production notes subordinate.
6. When useful, ask: "Clear / mine / again: 1–5 each. What single thing should move next
   time?" Preserve any answer as raw evidence.

## Learning boundary

Do not update the profile merely because the user accepted delivery. Promote a new
preference only from explicit feedback, direct edits, or repeated cross-context
behavior. Use `explore-style` when a consequential uncertainty requires alternatives.
