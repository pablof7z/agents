# Apple Platform Grammar

This is a compact decision guide, not a replacement for current Apple documentation.
When guidance or APIs may have changed, refresh from the official sources in
`source-register.md`.

## Shared principles

- Start from purpose and the person's real context.
- Preserve shared product anatomy across platforms without forcing identical
  navigation, density, or control placement.
- Put content and the primary job ahead of controls.
- Establish a hierarchy in which navigation and controls are a functional layer over
  content rather than competing content.
- Use system consistency to make actions predictable, then spend custom design effort
  where the product is distinctive.
- Adapt to appearance, text size, contrast, transparency, motion, localization, and
  input changes.
- Preserve a clear relationship between an action, the object it affects, and the
  result or presentation it creates.

## iOS

Design for a personal device used in short or sustained sessions, often one-handed and
while moving or interrupted.

### Structure

- Limit persistent controls to what supports the primary task.
- Keep secondary actions discoverable through context, menus, disclosure, or
  progressive presentation.
- Choose tab navigation for a small set of peer top-level areas.
- Keep tab destinations stable; use real tab semantics and let selected state carry
  clearer emphasis than inactive destinations without turning every item into an
  equal pill.
- Choose hierarchical navigation for drill-down.
- Do not use a sidebar when compact space makes it consume the content.
- Preserve the standard back gesture and predictable presentation dismissal.

### Interaction

- Place frequent actions within comfortable reach without blindly moving every action
  to the bottom.
- Use at least the current recommended target sizes and sufficient separation.
- Make gestures accelerators, never the only path.
- Expect the virtual keyboard, permissions, interruptions, rotation, and scene
  restoration.
- Use haptics and sound as redundant confirmation, not the only state signal.

### Layout and type

- Design for Dynamic Type and content expansion before freezing geometry.
- Let text wrap; avoid fixed heights around system controls or multi-line content.
- Check the smallest supported width, landscape where relevant, and larger
  accessibility sizes.
- Keep important content out of unsafe or occluded regions while allowing backgrounds
  to extend appropriately.
- Verify real edge relationships in the full device frame; outer container padding
  must not masquerade as edge-to-edge content.

## macOS

Design for sustained work, large and multiple displays, precise pointing, a physical
keyboard, several simultaneous apps, and user-controlled windows.

### Structure

- Use the menu bar for the complete command surface, including commands not promoted
  to a toolbar.
- Use toolbars for frequent contextual commands, navigation, orientation, and search;
  avoid overcrowding.
- Use a sidebar for a broad, stable set of peer areas when the window can support it.
- For deeper data hierarchies, add a content column between sidebar and detail.
- Use an inspector for properties or context about the current selection.
- Use a table when scanning, sorting, comparing, and selecting rows is the real task.
- Support window resizing, sensible minimum sizes, restoration, and multiple windows
  when the product model supports parallel work.
- Make each split-view column's background intentional through the full window
  perimeter; a document or canvas should not inherit accidental gutters from the
  window or parent split material.

### Interaction

- Provide keyboard shortcuts for frequent commands and standard editing actions.
- Make all tasks keyboard-navigable and keep focus visible.
- Use context menus, drag and drop, selection, hover, and precise pointer input where
  they improve efficiency, without hiding essential actions exclusively behind them.
- Support multi-selection when bulk work is meaningful.
- Avoid touch-sized expansiveness in dense inspectors and tables; avoid tiny targets
  merely to look professional.

### Density

Mac software can be compact without becoming cryptic. Density is justified by
comparison, repetition, scanning, and sustained manipulation. Use grouping, alignment,
column semantics, disclosure, and inspectors before nested cards. Let people resize
and reveal more rather than forcing one fixed presentation.

## Sharing SwiftUI across iOS and macOS

Share product semantics, models, state transitions, services, and small semantic
components. Let scene structure, navigation, density, commands, selection, hover,
drag-and-drop, presentation, and window behavior diverge.

Ask:

```text
What is the same product concept?
What is different about the moment of use?
Which input modes change efficiency?
Which platform capability changes the best workflow?
What must remain familiar on each platform?
```

Avoid one layout tree filled with platform conditionals when separate scene-level
compositions would be clearer.

## Accessibility baseline

- Use semantic controls and expose label, value, role, state, and actions.
- Never rely only on color, location, hover, gesture, animation, audio, or material.
- Preserve logical traversal and restore focus after dismissing presentations.
- Support Dynamic Type where the platform offers it and scalable custom metrics where
  geometry must track type.
- Respect Reduce Motion, Reduce Transparency, Increased Contrast, and Bold Text.
- Check VoiceOver, Voice Control, Switch Control, and Full Keyboard Access as relevant.
- Keep destructive actions explicit and recoverable; do not infer confirmation from a
  visual effect.

## Platform review prompts

Before accepting a design, ask:

- Does the primary object remain obvious without color or glass?
- Is each command placed where a user of this platform expects it?
- Can the window, orientation, or text size change without losing the task?
- Can the primary journey be completed without a pointer, without touch, and with an
  assistive technology where those modes apply?
- Does the interface use the platform's capability rather than merely wear its look?
