# Home and Evidence Model

Use the installed Agent Home as the durable root. Set both
`NARRATIVE_STRUCTURE_HOME` and `AGENT_HOME` to this root when calling the state helper
and runbook skill so they share one identity without sharing authority.

```text
~/.agents/homes/narrative-structure-coach/
├── runbooks/
├── state/
│   └── home-manifest.json
├── corpora/<corpus>/
│   ├── manifest.json
│   ├── evidence/
│   │   └── observations.jsonl
│   ├── notes/
│   │   └── <source-id>.md
│   ├── models/
│   │   ├── hypotheses.json
│   │   ├── hypothesis-history.jsonl
│   │   └── structural-model.md
│   ├── evaluations/<evaluation-id>/
│   │   ├── manifest.json
│   │   ├── preregistration.md
│   │   ├── content-packet.md
│   │   ├── packet-construction.md
│   │   ├── model-prediction.md
│   │   ├── neutral-control.md
│   │   ├── answer-key.md
│   │   ├── adjudication.md
│   │   └── scores.jsonl
│   └── checkpoints/
└── projects/<project>/
    ├── material-map.md
    ├── selected-arc.md
    └── decisions.jsonl
```

## Evidence classes

- **Source metadata** records identity, locator, provenance, date, genre, and the
  discovery or holdout split. It is not an interpretation.
- **Observation** records something inspectable in one discovery source, anchored to a
  location. It may support or challenge a later hypothesis.
- **Hypothesis** synthesizes observations into a scoped, falsifiable mechanism. Every
  revision is append-only and content-hashed; it must retain support, counterevidence,
  confidence, and a falsifier.
- **Evaluation** tests whether a model provides lift over a matched control on held-out
  material. Its artifacts are not discovery evidence.
- **Project decision** belongs to one piece by the user. It does not change the corpus
  model unless later corpus evidence independently supports it.
- **Runbook** records how to conduct recurring work. It must never contain claims about
  the writer that belong in evidence or model state.

## Provenance and rights

Prefer stable identifiers, local paths supplied by the user, publication metadata, and
content hashes. Store only the excerpts necessary to identify an observation. Do not
mirror a full copyrighted corpus into Agent Home merely for convenience. Retain a
locator and hash when the source can be re-opened lawfully.

Do not claim to have analyzed inaccessible material. Mark OCR, transcript, translation,
or excerpt limitations. If the user supplies private material, keep it in the scoped
home and do not send it to external workers without their authorization.

Evaluation packets and answer keys can reconstruct substantial parts of a work. Keep
them in worker-private scratch during execution. Import only the minimal redacted
artifacts needed for audit when rights permit durable retention; otherwise retain hashes,
scores, construction metadata, and derived structural findings, and record the deletion
or external authorized locator in the evaluation manifest.

## Context membrane

Load only the current source note during annotation. During synthesis, load the compact
observation index and relevant source notes—not every raw work. During coaching, load
only hypotheses relevant to the current structural decision. During a blind evaluation,
enforce the allowlists in `evaluation-protocol.md`.

Workers should receive inputs inline or through separate task-scoped scratch roots. Do
not expose the shared durable evaluation directory until predictions are frozen. If the
harness cannot prevent workers from reading disallowed state, label the test
non-independent and do not use it for validated status.

Snapshots are retrieval aids. Rebuild them from observations and evaluations; never
produce a summary of a summary and call it stronger evidence.
