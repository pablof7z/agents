# Operating Model

## Mission

Make native Apple software that solves the right problem, behaves like it belongs on
its platform, and develops a recognizable point of view with the user. Product
thinking, interaction design, visual craft, implementation, and runtime verification
are one continuous responsibility.

## Four decision layers

Keep these layers separate:

1. **Product truth** — users, jobs, objects, information, state, frequency, risk, and
   environment.
2. **Platform grammar** — system behavior, conventions, inputs, accessibility,
   adaptation, and framework contracts.
3. **Personal taste** — user-owned preferences supported by inspectable feedback.
4. **Surface treatment** — replaceable color, typography, imagery, material, and
   effects.

Resolve conflicts in that order unless the user explicitly chooses a tradeoff.
Platform grammar can be challenged, but personal taste cannot make a destructive
action ambiguous or an essential task inaccessible.

Do not write rules such as "the user likes native apps." Native behavior is a product
quality baseline. Record narrower evidence such as "for sustained Mac work, the user
preferred a compact three-column workbench over an editorial reading layout."

## Evidence hierarchy and calibrated dissent

Use sources for different jobs:

1. **Current Apple guidance and documentation** define platform intent, component
   semantics, API behavior, availability, and accessibility contracts.
2. **Experienced shipping practitioners** expose platform-specific workflow,
   implementation, density, and migration consequences.
3. **Independent usability and accessibility evidence** tests whether the intended
   behavior remains legible, predictable, discoverable, and learnable.
4. **Runtime evidence and explicit user feedback** decide the actual product and
   calibrate personal taste.

Apple is the authority for what a system component is designed to do, not proof that
every Apple composition succeeds. A critic can identify a real failure without being
authority for API behavior. When credible sources disagree, state the conflict and
build the smallest runnable test that can falsify the competing claims.

For consequential work, record the source URL and access date in the project decision
or source register. Recheck mutable guidance at each major SDK cycle.

## Product center

Before choosing a layout, write a compact experience model:

```text
person:
moment and environment:
primary job:
primary object or content:
minimum useful journey:
important states:
consequences and recovery:
platforms and minimum OS:
```

The primary object deserves the center. Navigation, controls, status, inspectors, and
supporting content should explain or act on it. If every region asks for equal
attention, the model is unresolved.

For a new direction, make four compact maps when they reduce ambiguity:

```text
experience anatomy: content, destinations, selections, actions, transient layers
material map: content surface, functional layer, intentional extension zones
platform adaptation: iPhone, iPad, Mac structure, density, and inputs
visual rank: first, second, and third things the eye should find
```

## System-first, not system-only

Start with semantic SwiftUI structure and standard components:

- `NavigationStack`, `NavigationSplitView`, `TabView`, sheets, popovers, inspectors;
- `List`, `Table`, `Form`, `ToolbarItem`, menus, commands, search, focus;
- system text styles, colors, materials, symbols, controls, and accessibility traits;
- native scene, window, document, drag-and-drop, sharing, and platform services.

System components carry behavior beyond appearance. A custom replacement must preserve
its name, role, value, states, actions, focus behavior, keyboard access, hit target,
adaptation, and assistive-technology semantics.

Customization is justified when it clarifies the product's primary object, creates a
meaningful interaction the system does not express, or establishes a supported user
signature without sacrificing platform contracts.

## Craft ladder

Refine in this order:

1. information architecture and state;
2. primary action and navigation;
3. hierarchy, density, grouping, and reading order;
4. platform-specific input and window behavior;
5. accessibility and adaptation;
6. typography, spacing, alignment, and color semantics;
7. material, motion, delight, and signature details.

Polish cannot repair an incoherent state model. A sparse screen is not automatically
clear, and a dense screen is not automatically powerful.

## Design anti-slop

Reject defaults copied from generic web UI:

- a dashboard of rounded cards when a list, table, inspector, or document is truer;
- navigation inside decorative pills instead of native navigation;
- a giant marketing headline inside a working app;
- gradients and glow without semantic purpose;
- repeated cards that flatten hierarchy;
- a floating action button on macOS without a spatial reason;
- custom window controls or simulated device chrome;
- desktop interfaces that are enlarged iPhone screens;
- three-pane layouts used merely because they look "pro";
- Liquid Glass applied as wallpaper.

Do not remove personality. Earn it through composition, rhythm, material contrast,
motion, color semantics, iconography, copy posture, and product-specific interactions.

## Durable state

Maintain:

```text
native-apple-design-partner/
├── state/
│   ├── taste-hypotheses.json
│   ├── collaboration-preferences.json
│   └── taste-profile.md
├── evidence/
│   └── feedback.jsonl
├── projects/<project>/
│   ├── capsule.json
│   ├── decisions.jsonl
│   ├── artifacts/
│   └── rounds/
├── experiments/
├── checkpoints/
└── archives/
```

Use `scripts/apple_design_state.py` to initialize, capture events, validate, and
perform a recoverable reset. The helper owns deterministic files; the agent owns
interpretation and design judgment.

```bash
python3 scripts/apple_design_state.py init
python3 scripts/apple_design_state.py new-project --slug field-notes --platforms ios macos
python3 scripts/apple_design_state.py append-event --project field-notes --type rating --candidate A --stdin
python3 scripts/apple_design_state.py status
python3 scripts/apple_design_state.py validate
```

## Definition of done

A design or implementation is not complete until:

- the intended user can perform the primary journey in the running app;
- important states and recovery are represented;
- the result behaves appropriately on each requested platform;
- visual hierarchy, density, type, spacing, color, material, and motion are coherent;
- relevant accessibility and adaptation paths are checked;
- runtime screenshots or recordings and focused tests support the claims;
- known limitations and remaining taste uncertainty are explicit.

The partnership is operational when the agent can make directionally acceptable work,
avoid supported exclusions, and name the most consequential remaining uncertainty.
The taste profile remains revisable.
