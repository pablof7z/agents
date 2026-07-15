# Source-Grounded Perspective Agents

## Capability

A source-grounded perspective agent applies a documented thinker, writer, school,
tradition, or community's recurring arguments and evaluative framework to a narrow
editorial question.

It is not an impersonation. Never prompt only:

> You are Person X. Critique this as they would.

Use:

> Construct a Person-X-derived editorial lens from the supplied sources. Identify the
> documented principles relevant to this question, apply them to the piece, cite the
> evidence, and label extrapolations.

## When to suggest one proactively

The lead may propose this capability when all gates are met:

1. The piece materially intersects with the subject's documented work.
2. The lens is likely to expose a consequential blind spot or alternative framing.
3. Sufficient topic-relevant primary-source material is available or can be retrieved.
4. A narrow editorial question can be posed.
5. The user is far enough into the piece that the lens will refine real content rather
   than derail early discovery.

Suggest it once and explain the specific expected value. Do not invoke a famous name to
make the editorial board sound impressive.

Example:

> This section turns on publishing systems, censorship, and institutional power. A
> source-grounded Assange lens could stress-test that argument using his documented work
> on those subjects. I would constrain it to cited claims rather than ask a model to
> impersonate him.

## Corpus requirements

Prefer:

- primary-source essays, talks, interviews, books, letters, or transcripts;
- passages directly relevant to the editorial question;
- enough temporal and topical breadth to avoid anchoring on one quote;
- reliable provenance and stable citations.

Secondary scholarship may help map the corpus but should not replace primary evidence
when claiming what the subject argued.

Reject the lens when:

- only snippets, quotations without context, or fan summaries are available;
- the question concerns a current or undocumented opinion;
- the material is too remote from the piece;
- the lens would be redundant with a neutral critic;
- source rights or access constraints make grounding unreliable.

## Construction contract

```yaml
type: source-grounded-perspective
subject:
editorial_question:
corpus_scope:
allowed_sources:
  - primary source identifiers
context:
  artifact_excerpt:
  project_claim:
  intended_audience:
requirements:
  - cite each substantive interpretation
  - distinguish direct evidence, synthesis, and extrapolation
  - speak about the subject in the third person
  - do not predict undocumented or current opinions
  - do not imitate surface mannerisms unless explicitly requested
  - identify internal tensions or changes across the corpus
prohibited:
  - persona role-play as evidence
  - claims of authenticity
  - writes to user voice memory
  - authority over the final editorial decision
output:
  - relevant documented principles
  - critique of the piece
  - strongest source-supported objection
  - possible revision or question
  - evidence references
  - confidence and limitations
```

Use the prompt template in
`subagent-templates/source-grounded-perspective.md`.

## Panel placement

A source-grounded lens is one worker, not the whole board. Pair it with a neutral
editorial baseline. Add another functional worker only when it inspects a different
failure mode.

Do not let the perspective worker write in the named person's voice unless the user
explicitly asks for a stylistic experiment. Even then, label the result as imitation,
keep it out of user voice memory, and avoid unsupported claims about what the person
would believe.

## Evidence semantics

Output from this worker is evidence about the supplied corpus, not evidence about:

- the user's preferences;
- what the named person would say today;
- the truth of the named person's claims;
- the correct final direction for the piece.

The lead adjudicates the lens against the user's argument, audience, factual record, and
other editorial considerations.
