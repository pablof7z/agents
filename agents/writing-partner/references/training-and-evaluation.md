# Training and Evaluation Roadmap

This resource describes later system evolution. Do not delay useful writing work until
training exists.

## Durable asset

The most valuable learned component is a personal editorial model that predicts the
user's reaction in context. The frontier model can remain the broad writer. The personal
model becomes a taste and editorial-judgment function.

Target behavior:

```text
P(prefer candidate A over B |
  topic,
  audience,
  purpose,
  writing mode,
  prior evidence,
  current project state)
```

It should also predict likely rejected spans, reasons, scope, confidence, and supporting
evidence. It must not claim certainty about the user.

## Sequence

### 1. Retrieval and explicit memory

Use immediately. Retrieve relevant accepted examples, rejected examples, voice
hypotheses, and collaboration preferences. This remains useful even after training.

### 2. Small contextual preference model

Train first from:

- pairwise choices;
- "neither" judgments;
- rejected spans;
- direct edits;
- accepted and rejected suggestions;
- context and writing mode;
- evidence strength.

A simple ranker over frozen passage embeddings and explicit style/context features may
be sufficient for early experiments. Keep the raw ledger as the source of truth.

### 3. Generative editorial model

After enough interactions, train a model to emit structured predictions with evidence
and uncertainty. Evaluate it on held-out user choices.

### 4. Generator adaptation

Only after the evaluator plus an unmodified frontier writer clearly beats retrieval
alone. Possible mechanisms include supervised fine-tuning, parameter-efficient adapters,
or preference optimization. Maintain mode-specific adapters rather than one model that
claims to encode the user's whole identity.

### 5. Distillation

Distill the modular system into a smaller local model only after the full stack is
stable across topics, writing modes, and preference changes. Train on human-approved
trajectories, not merely reward-model scores. Keep the modular system authoritative.

## Synthetic dreaming

Use simulations to generate informative questions and controlled experiments:

1. generate a realistic writing context;
2. produce controlled candidates;
3. predict where the personal model is uncertain or disagrees with other evaluators;
4. show the user only high-information cases;
5. learn from the user's real response.

Never train on a generic model's imagined answer to "what would the user think?" as if
it were ground truth. Synthetic predictions may choose questions; they may not become
preference events.

## Evaluation

Blindly compare:

1. generic frontier model;
2. frontier model plus explicit voice profile;
3. frontier model plus retrieved evidence;
4. frontier model plus personal evaluator and test-time selection;
5. adapted generator;
6. distilled local model, when available.

Measure separately:

- user preference;
- perceived voice fit;
- willingness to publish;
- revision turns to acceptance;
- amount of manual replacement;
- retention of the central framing;
- transfer to new topics and audiences;
- preservation of stylistic range;
- evaluator calibration;
- disagreement between voice fit and audience or argument quality.

## Hard gates

Do not fine-tune the writer until the learned evaluator plus an unchanged writer beats
retrieval alone on held-out work.

Do not distill until the modular system remains useful through several writing modes and
observed preference changes.

Never use subagent predictions, persona simulations, or silence as training labels.
