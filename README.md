# Agents

Portable `awesome-agents` profiles for sustained creative partnerships.

## Profiles

- **Visual Language Partner** — develops original visual narratives while learning the
  user's evolving visual language from rated work, edits, and explicit direction.
- **Writing Partner** — helps a person think, draft, revise, and publish while carefully
  learning their evolving written voice.

Each installed profile is self-contained and carries its own operational contract,
references, scripts, and durable-state conventions.

## Install

From a local checkout:

```bash
npx awesome-agents add . --agent visual-language-partner --harness claude-code --global
npx awesome-agents add . --agent writing-partner --harness claude-code --global
```

From GitHub:

```bash
npx awesome-agents add pablof7z/agents --agent visual-language-partner
npx awesome-agents add pablof7z/agents --agent writing-partner
```
