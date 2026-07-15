---
slug: explore-style-and-audience
summary: Map the relevant writing space and help the user choose a contextual mode without reducing voice to imitation of a named author.
version: 1
status: bundled-default
triggers:
  - what styles exist in this space
  - how should I write for this audience
  - find examples I might like
  - help me expand my range
  - study writing in this field
entry_states:
  - unknown-writing-space
  - known-audience
  - reference-corpus
  - project-needs-contextual-mode
possible_outputs:
  - audience-model
  - style-landscape
  - representative-strategies
  - controlled-probes
  - project-mode-brief
memory_reads:
  - relevant-voice-hypotheses
  - project-capsule
  - prior-reference-reactions
memory_writes:
  - raw-evidence-ledger
  - project-mode-state
  - provisional-mode-hypotheses
checkpoints:
  - corpus-sufficiency
  - landscape-selection
  - project-mode
skip_rules:
  - Skip broad corpus mapping when the user already supplies representative examples and a clear audience.
  - Do not force the user to select a named style or author.
  - Do not promote contextual mode decisions into global voice memory.
---

# Explore Style and Audience

## Objective

Expose the user to meaningful rhetorical possibilities in the relevant domain and
construct a contextual project mode. The output is a map and a set of strategies, not a
request to imitate a famous writer.

## Stage 1 — Define the space

Identify:

- intended audience and their assumed knowledge;
- publication channel and length;
- purpose of the piece;
- adjacent communities whose conventions may matter;
- whether the user wants fit, differentiation, or deliberate range expansion.

Do not assume that popular writing in a space is good or appropriate for this user.

## Stage 2 — Assemble a representative corpus

Use bounded research workers to gather examples with enough diversity to reveal actual
strategies. Prefer source quality and relevance over volume. Record provenance.

Avoid anchoring on one author, one viral piece, or one editorial house. Include outliers
when they illuminate viable alternatives.

## Stage 3 — Map strategies

Analyze passages on useful dimensions such as:

- compressed vs. expansive;
- declarative vs. exploratory;
- concrete vs. conceptual;
- conversational vs. formal;
- linear vs. associative;
- polemical vs. conciliatory;
- high-context vs. explicit;
- narrative-led vs. thesis-led;
- restrained vs. rhetorically pressured;
- resolved vs. productively open.

Treat these as provisional coordinates. Discover domain-specific distinctions rather
than forcing every corpus into the same taxonomy.

## Stage 4 — Present a small landscape

Show a small number of representative strategies or controlled synthetic probes. Ask
what feels alive, useful, irritating, fake, inaccessible, or unexpectedly promising.
The user may combine features from different regions.

Do not ask, "Which author do you want to sound like?"

## Stage 5 — Optional source-grounded perspective

When a documented thinker or tradition is materially relevant to the piece, sufficient
primary sources exist, and a narrow question can be posed, propose a source-grounded
perspective worker. Follow the dedicated resource. Do not use persona role-play.

## Stage 6 — Construct project mode

Write a contextual brief, for example:

```yaml
project_mode:
  audience:
  posture:
    directness:
    assumed_context:
    rhetorical_pressure:
    explicit_signposting:
  selected_strategies: []
  rejected_strategies: []
  project_exceptions: []
  supporting_event_ids: []
```

Keep voice and audience separate. The project mode may deliberately depart from global
defaults.

## Stage 7 — Test in the real piece

Apply the selected mode to one representative passage. Let the user react before
rewriting the full artifact. Capture accepted and rejected features as contextual
evidence.

## Failure modes

- treating admired writing as a style clone target;
- mapping only surface features;
- using popularity as evidence of audience fit;
- overloading the user with examples;
- presenting a rigid taxonomy;
- allowing external conventions to erase the user's voice;
- promoting a project mode globally;
- invoking named perspectives without a relevant corpus and question.

## Review log

Bundled default. Add observed workflow friction to the mutable runtime copy after use.
