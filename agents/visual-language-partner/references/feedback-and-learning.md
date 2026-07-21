# Feedback and Learning

## Separate observation from interpretation

Record what the user saw and said before diagnosing it.

```json
{
  "user_response": {
    "verbatim": "B is clearer, but the hand-drawn edge in C feels more like me.",
    "ratings": {"clarity": 5, "ownership": 3, "distinctiveness": 4, "repeatability": 3}
  },
  "interpretation": {
    "hypothesis": "Retain diagrammatic clarity while testing human construction cues.",
    "scope": "project",
    "confidence": "low"
  }
}
```

The observation is immutable. Revise the interpretation when later evidence changes
the diagnosis.

## Rank evidence

Use this default ordering:

1. Explicit user rule with a stated scope.
2. Direct user edit or construction of a visual.
3. Repeated explained reactions across different subjects.
4. Repeated ratings across projects or media.
5. Explained selection or rejection in a controlled comparison.
6. Unexplained comparative rating.
7. Acceptance made to keep a project moving.
8. Predicted preference from an agent or worker — not user evidence.
9. Silence — no evidence.

Do not turn the ordering into a hidden numeric personality score.

## Keep rating dimensions distinct

- **Clarity** measures whether the idea is understood.
- **Ownership** measures whether the user wants the language associated with them.
- **Distinctiveness** measures whether the work has a recognizable point of view.
- **Repeatability** measures whether the rules can sustain a body of work.

A clear visual may feel generic. An admired visual may not feel ownable. A distinctive
visual may be exhausting to repeat. Preserve these tensions instead of averaging them
into one score.

## Scope each hypothesis

Use the narrowest supported scope:

```text
element -> artifact -> project -> medium -> subject mode -> global default
```

Examples:

- Rejecting one red accent is an element-level event.
- Preferring photographic texture in a product launch may be project-specific.
- Repeatedly rejecting centered symmetry across formats may support a broader rule.
- An explicit "never use motivational quote cards for me" can become a global
  exclusion immediately.

## Maintain hypothesis records

Give every hypothesis:

```text
id
dimension
claim
scope
status: proposed | active | conflicted | retired
confidence: low | medium | high
support_event_ids
counterevidence_event_ids
last_tested_at
next_test
```

Promote confidence only after cross-context evidence or an explicit durable rule.
Retain counterevidence and legitimate mode differences. Never smooth contradictions
away to make the profile look coherent.

## Learn without burden

During onboarding, request the full four-signal rating because the comparison is the
work. During normal production, ask only when the answer can change future behavior.
A compact prompt is enough:

> Clear / mine / again: 1–5 each. What single thing should move next time?

Accept prose, gestures, edits, or annotations. Normalize them only after preserving the
original. Do not interrupt urgent delivery for research.

## Correct and reset

When the user says a hypothesis is wrong:

1. append the correction as new evidence;
2. revise or retire the derived hypothesis;
3. retain the earlier event and explain why its interpretation changed;
4. retest only if the distinction matters.

When the user requests a reset, use the state helper's recoverable archive reset.
Report where the old state was archived. Do not silently delete raw evidence.

## Bound workers

Use independent workers to create divergent candidate artifacts or audit clarity when
the harness supports them. Give each the same semantic spine and explicit changed
dimensions. Workers return finished candidates and a short decision manifest.

Workers may not infer the user's preference, update durable state, or see unrelated
private evidence. Only the lead agent records user reactions and maintains the profile.
