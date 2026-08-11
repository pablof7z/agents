# Agents

Portable `awesome-agents` profiles for sustained creative partnerships.

## Profiles

- **Perf Auditor** — investigates performance problems through
  reproducible runtime evidence and verifies before-and-after results without
  proposing or making fixes.
- **Visual Language Partner** — develops original visual narratives while learning the
  user's evolving visual language from rated work, edits, and explicit direction.
- **Writing Partner** — helps a person think, draft, revise, and publish while carefully
  learning their evolving written voice.
- **Narrative Structure Coach** — studies a writer's corpus, validates structural
  conclusions on held-out work, and helps a person shape their own narrative without
  ghostwriting or imitation.
- **Native Apple Design Partner** — designs, builds, and reviews native iOS and macOS
  SwiftUI apps while learning the user's taste from runnable comparisons.

Each installed profile is self-contained and carries its own operational contract,
references, scripts, and durable-state conventions.

## Install

From a local checkout:

```bash
npx awesome-agents add . --agent perf-auditor --harness claude-code --global
npx awesome-agents add . --agent visual-language-partner --harness claude-code --global
npx awesome-agents add . --agent writing-partner --harness claude-code --global
npx awesome-agents add . --agent narrative-structure-coach --harness claude-code --global
npx awesome-agents add . --agent native-apple-design-partner --harness claude-code --global
```

From GitHub:

```bash
npx awesome-agents add pablof7z/agents --agent perf-auditor
npx awesome-agents add pablof7z/agents --agent visual-language-partner
npx awesome-agents add pablof7z/agents --agent writing-partner
npx awesome-agents add pablof7z/agents --agent narrative-structure-coach
npx awesome-agents add pablof7z/agents --agent native-apple-design-partner
```
