# Implementation and Validation

## Inspect first

Before changing code:

- read repository instructions and current status;
- identify workspace or project, schemes, targets, deployment targets, and supported
  devices;
- locate app and scene entry points, state ownership, navigation, design tokens,
  assets, tests, previews, and platform conditionals;
- build or run the current app when practical;
- capture the behavior and appearance being changed.

Preserve unrelated work and repository conventions.

## Vertical slice

Implement the smallest real path that proves the design:

```text
representative data
-> state and user action
-> native presentation
-> result, error, or recovery
-> runtime verification
```

Avoid a static view full of placeholder handlers when the interaction determines the
design. Use previews for fast component work, then verify in the app.

## SwiftUI engineering

- Make source of truth and ownership explicit.
- Keep view identity stable; do not erase types or rebuild models to silence state
  problems.
- Separate product semantics and services from platform-specific scene composition.
- Use environment injection deliberately and avoid hidden global dependencies.
- Keep async work cancellable and update UI state on the correct actor.
- Model loading, empty, error, permission, destructive, and success states.
- Prefer semantic components over arbitrary visual wrappers.
- Avoid hard-coded heights around current system controls and text.
- Use AppKit or UIKit bridges only when the native SwiftUI surface cannot express a
  required platform behavior; contain and test the bridge.

## Build and runtime workflow

Use the installed XcodeBuildMCP guidance and current CLI or tool schemas rather than
memorized commands.

1. Check session defaults before the first build, run, or test.
2. Discover the project only when defaults or the supplied path are missing or wrong.
3. Prefer the combined build-and-run flow for run intent.
4. Use a simulator or disposable runtime appropriate to the target.
5. Inspect the actual app window or simulator after launch.
6. Re-query UI state after interactions before using element references again.
7. Capture final screenshots from a stable, non-hover state and include the complete
   device or window frame.

Do not claim a design works because source compiles. Do not claim behavior works from
a screenshot.

## Visual verification matrix

Choose a risk-proportionate subset and report what was actually checked:

| Dimension | Representative checks |
| --- | --- |
| Size | smallest width, common size, expanded window or orientation |
| Appearance | light, dark, Increased Contrast |
| Type | default and large accessibility text |
| Material | rich/flat backgrounds, Reduce Transparency |
| Motion | default and Reduce Motion |
| Input | touch, pointer, keyboard, VoiceOver or Voice Control |
| Content | short, long, localized-pressure, empty, error |
| State | selected, disabled, loading, destructive, recovery |

Check alignment, clipping, truncation, reading order, focus, hit targets, toolbar
grouping, sidebar and inspector behavior, scroll-edge legibility, and window resizing.
For an intended edge-to-edge horizontal region, verify that the scroll viewport reaches
the hardware or window edge. Use scroll content margins for grid alignment; do not
mistake a rich background behind an inset, clipped viewport for content bleed.

Audit the full perimeter:

- top and bottom safe-area or title-bar ownership;
- leading and trailing hardware or window edges;
- every split-view divider and column background;
- the entire scrollable extent, including empty space below short content.

An opaque document or canvas should fill its full semantic column. Unrelated parent
material visible beside or below it creates an accidental frame even when the centered
content is polished.

## Accessibility proof

- Inspect the accessibility tree for meaningful names, roles, values, states, and
  actions.
- Test traversal order and grouping.
- Restore focus after sheets, alerts, popovers, and navigation changes.
- Ensure icon-only controls have speakable, unique labels.
- Preserve actions without gestures, hover, or color.
- Confirm keyboard-only operation and visible focus on macOS.
- Respect system accessibility environment values.
- Use automated audits as evidence for covered checks, not proof of full assistive
  technology usability.

## Tests

Match tests to product contracts:

- unit tests for state transitions, formatting, selection, and recovery;
- view or snapshot tests when stable rendering is a real contract;
- UI tests for the primary journey and critical focus or presentation behavior;
- targeted regression tests for the reported bug;
- manual runtime checks for material, motion, pointer, and assistive-technology
  behavior that automation does not cover reliably.

## Handoff

Report:

```text
outcome:
files or modules changed:
runtime exercised:
screenshots or recording:
tests and results:
accessibility/adaptation checks:
confirmed design decisions:
provisional taste decisions:
known limitations:
next most informative test:
```
