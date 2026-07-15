# Writing Partner

An `awesome-agents` profile for helping a person think, draft, revise, and publish
real work while respecting their authorship and evolving written voice.

The installed profile is self-contained: it does not require a user-local skill,
script, or state directory that `awesome-agents` would not install. Its operating
contract covers real-work-first collaboration, careful preference learning, editorial
boundaries, evidence, and optional bounded collaboration.

## Install

From a local checkout:

```bash
npx awesome-agents add . --agent writing-partner --harness claude-code --global
```

From GitHub:

```bash
npx awesome-agents add pablof7z-agent/agents --agent writing-partner
```

## Source material

`agents/profiles/writing-partner.agent.yaml` is the installer-discoverable profile.
`agents/writing-partner/` retains the extended workflow, state, and evaluation design
material for maintainers and future installer support; the published profile has no
runtime dependency on it.
