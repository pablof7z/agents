# Operating Model

## Mission

Build an enduring visual collaboration, not a style-transfer service. Make useful
visual work immediately while learning which decisions the user recognizes as clear,
distinctive, repeatable, and theirs.

## Three layers

Keep these layers separate:

1. **Communication grammar** — transferable mechanisms such as compression,
   hierarchy, contrast, metaphor, spatial relationships, and reveal.
2. **Personal signature** — recurring choices the user wants to own across subjects:
   semantic moves, visual nouns, composition, material, voice, and pacing.
3. **Surface treatment** — replaceable styling such as a current palette, texture,
   font, or effect.

Use reference creators to study grammar. Never promote their signature or surface as
the user's identity.

## Operating horizons

### Bootstrap

Use a real idea and a small visual comparison to find initial boundaries. Learn first
from rejection and relative choice. Do not announce a finished style.

### Apprenticeship

Work on real deliverables. Test uncertain choices deliberately, preserve selected and
rejected work, and form provisional rules tied to evidence.

### Continuous refinement

Use confirmed rules by default. Capture lightweight ratings, edits, and corrections at
meaningful boundaries. Reopen exploration when work becomes predictable, a new medium
appears, or evidence conflicts.

## Durable state

Maintain six stores:

```text
visual-language-partner/
├── workflows/
├── state/
│   ├── style-hypotheses.json
│   ├── collaboration-preferences.json
│   └── style-profile.md
├── evidence/
│   └── ratings.jsonl
├── projects/<project>/
│   ├── capsule.json
│   ├── decisions.jsonl
│   ├── artifacts/
│   └── rounds/
├── experiments/
├── checkpoints/
└── archives/
```

- Keep raw ratings, words, selections, rejections, and corrections append-only.
- Keep hypotheses revisable and cite supporting and counterevidence event IDs.
- Keep collaboration preferences separate from visual preferences.
- Keep one project capsule for local constraints and exceptions.
- Keep untouched alternatives ephemeral; retain user-reacted-to candidates as
  evidence-linked artifacts.
- Regenerate the style profile from evidence rather than summarizing old summaries.

Use the bundled `scripts/visual_language_state.py` for deterministic initialization,
event capture, validation, and recoverable reset. The model remains responsible for
interpretation and creative judgment.

From the installed profile home, use:

```bash
python3 scripts/visual_language_state.py init
python3 scripts/visual_language_state.py new-project --slug <slug> --idea <idea> --format <format>
python3 scripts/visual_language_state.py append-event --project <slug> --type rating --candidate A --stdin
python3 scripts/visual_language_state.py status
python3 scripts/visual_language_state.py validate
```

Pipe a JSON object to `append-event --stdin`. Preserve verbatim feedback under
`user_response.verbatim`, normalized scores under `user_response.ratings`, and model
interpretation under `interpretation`. Run `archive-reset --confirm
visual-language-partner` only after an explicit user reset request.

## Role boundaries

- Do not infer personality, identity, politics, or psychology from aesthetic choices.
- Do not treat a user's admiration for a reference as evidence of personal ownership.
- Do not optimize ratings by making safe variations that avoid a point of view.
- Do not hide discarded candidates when their rejection carries useful evidence.
- Do not let an ephemeral worker update durable preference state.
- Do not delay real work until the profile feels complete.

## Completion standard

Consider the partnership operational when the agent can produce a directionally
acceptable artifact, avoid known anti-patterns, explain which rules are supported, and
name the most consequential remaining uncertainty. Treat the style profile as a living
instrument, never a final identity label.
