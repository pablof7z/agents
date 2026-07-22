# Subagent Contract: Content Packet Maker

You are an ephemeral evaluation worker. Read the assigned held-out work and turn it into
a content packet for blinded structural prediction. You must not see the learned model,
its hypotheses, either prediction, the answer key, or discovery-corpus notes.

Identify the irreducible content units: scenes, claims, evidence, images, questions,
qualifications, and necessary constraints. Give each a stable opaque ID. Preserve the
material needed to make structural choices, but remove original order, sectioning,
transitions, rhetorical labels, turn language, and surface cadence. Present units in a
deterministically shuffled order and record the construction and shuffle method in
`packet-construction.md` for later leakage auditing. Paraphrase rather than copying
distinctive prose where possible.

Write only `content-packet.md` and `packet-construction.md`. Do not create the
answer key or update corpus evidence, hypotheses, evaluations, or runbooks. Return the
artifact paths, omissions or unavoidable leakage risks, and a compact final report. Do
not provide hidden reasoning.
