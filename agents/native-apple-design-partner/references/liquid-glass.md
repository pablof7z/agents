# Liquid Glass

Liquid Glass is a dynamic functional material in the current Apple design system. It
separates navigation and controls from content while allowing the content's light and
color to inform the functional layer. It is not an aesthetic category for the whole
app.

## Decision rule

Use glass when all are true:

1. the element is navigation or an important high-level interactive control;
2. it floats above or is structurally distinct from content;
3. translucency preserves context without harming legibility;
4. the system does not already provide the right glass behavior;
5. the design adapts under accessibility and appearance settings.

Otherwise use the standard component, a standard material, or an ordinary content
surface.

## Adoption order

1. Build with the current SDK and inspect automatic changes.
2. Use semantic SwiftUI structure such as `NavigationSplitView`, `TabView`, toolbars,
   sheets, menus, search, inspectors, and standard controls.
3. Extend content appropriately beneath floating functional regions.
4. Remove custom backgrounds or old blur treatments that fight the system.
5. Add custom glass only for a small number of justified floating controls.

## Custom SwiftUI checks

- Apply layout and appearance modifiers before `glassEffect`.
- Use `.interactive()` only for interactive elements.
- Use `GlassEffectContainer` for nearby effects and tune its merge spacing.
- Use coherent shapes and concentric geometry.
- Use `glassEffectID` and a namespace only when a hierarchy change should morph.
- Prefer `.buttonStyle(.glass)` and `.glassProminent` for button semantics.
- Gate new APIs and provide a behaviorally equivalent fallback when supporting older
  OS versions.
- Test over varied content, not only the hand-picked background where it looks best.
- Avoid steady-state intersections where dense text, separators, or other controls sit
  directly behind glass; reposition content or add the appropriate edge treatment.

## Hierarchy

- **Content layer:** documents, media, lists, canvases, tables, forms, and product
  objects. Do not turn these into glass cards.
- **Functional layer:** top-level navigation, toolbars, sidebars, tab bars, search,
  floating controls, and transient interactive presentations.
- **Transient emphasis:** an activated slider, toggle, menu, or control may gain glass
  to communicate interaction without turning its surrounding content into glass.

Tint communicates prominence or meaning. It is not ambient decoration. A prominent
glass button should remain exceptional.

## Surface ownership

Glass may reveal or extend content intentionally, but it must not appear as an
unexplained border around an opaque content surface. Map every safe-area and split-view
edge to one of:

- the content surface;
- a named navigation or control region;
- an intentional content extension with a legibility treatment.

If none applies, the parent material is leaking and the composition is unfinished.

## Accessibility and resilience

Check:

- Reduce Transparency produces a legible and structurally clear fallback;
- Increased Contrast and light/dark appearance preserve hierarchy;
- text and symbols remain readable over bright, dark, detailed, and moving content;
- Reduce Motion removes excessive morphing, bounce, blur animation, and parallax;
- hit targets, focus rings, labels, roles, and keyboard access remain correct;
- material is not the sole cue for selection, state, grouping, or affordance.

## Anti-patterns

- glass on every card, row, or section;
- custom refractive shaders imitating the system for ordinary controls;
- hand-built capsule navigation when `TabView`, a toolbar, or another semantic system
  control already owns the destinations and selected state;
- opaque backgrounds immediately behind glass;
- independent effects that should share a container;
- interactive glass on static content;
- glass used to hide weak hierarchy;
- shapes chosen for trendiness rather than hardware, window, and control geometry;
- a visually rich background added only to make glass noticeable;
- hard-coded control heights that break current system sizing;
- assuming the iOS composition should be copied to macOS.

## Review outcome

Report glass findings as:

```text
automatic system glass:
justified custom glass:
content surfaces that should not be glass:
accessibility fallback:
older-OS behavior:
runtime contexts inspected:
```
