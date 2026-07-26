# Source Register

Last curated: 2026-07-26

Use this register to find authority. Browse the live source when details may have
changed; do not treat the curation date as a guarantee that an API or recommendation is
current.

## Apple authority

### Foundations

- Human Interface Guidelines:
  <https://developer.apple.com/design/human-interface-guidelines>
- Design principles:
  <https://developer.apple.com/design/human-interface-guidelines/design-principles>
- Layout:
  <https://developer.apple.com/design/human-interface-guidelines/layout>
- Color:
  <https://developer.apple.com/design/human-interface-guidelines/color>
- Designing for iOS:
  <https://developer.apple.com/design/human-interface-guidelines/designing-for-ios>
- Designing for macOS:
  <https://developer.apple.com/design/human-interface-guidelines/designing-for-macos>
- Accessibility:
  <https://developer.apple.com/design/human-interface-guidelines/accessibility>

### Structure and components

- Materials:
  <https://developer.apple.com/design/human-interface-guidelines/materials>
- Tab bars:
  <https://developer.apple.com/design/human-interface-guidelines/tab-bars>
- Sidebars:
  <https://developer.apple.com/design/human-interface-guidelines/sidebars>
- Toolbars:
  <https://developer.apple.com/design/human-interface-guidelines/toolbars>
- Windows:
  <https://developer.apple.com/design/human-interface-guidelines/windows>
- SwiftUI documentation:
  <https://developer.apple.com/documentation/swiftui>
- Adopting Liquid Glass:
  <https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass>

### Current design system

- Meet Liquid Glass:
  <https://developer.apple.com/videos/play/wwdc2025/219/>
- Get to know the new design system:
  <https://developer.apple.com/videos/play/wwdc2025/356/>
- Build a SwiftUI app with the new design:
  <https://developer.apple.com/videos/play/wwdc2025/323/>
- Build an AppKit app with the new design:
  <https://developer.apple.com/videos/play/wwdc2025/310/>
- What's new in SwiftUI:
  <https://developer.apple.com/videos/play/wwdc2025/256/>
- Apple Design Resources:
  <https://developer.apple.com/design/resources/>

## Independent and practitioner canon

These sources are evidence about mechanisms, failure modes, and shipping practice.
They do not override current Apple API documentation.

### Usability and critical review

- Raluca Budiu, "Liquid Glass Is Cracked, and Usability Suffers in iOS 26":
  <https://www.nngroup.com/articles/liquid-glass/>
  - Use for adversarial checks of legibility, target spacing, discoverability,
    predictability, motion, and stable navigation.
- Nikita Prokopov, "It's hard to justify Tahoe icons":
  <https://tonsky.me/blog/tahoe-icons/>
  - Use for icon differentiation, learned meaning, internal consistency, scanning, and
    pixel-grid scrutiny. Treat the Tahoe judgment as critique, not platform law.
- Matt Birchler, "iOS and Android are heading in completely opposite design
  directions":
  <https://birchtree.me/blog/ios-and-android-are-heading-in-completely-opposite-design-directions/>
  - Use for the content-dependent legibility risk of adaptive translucency.
- WIRED, "'Beautiful' and 'Hard to Read': Designers React to Apple's Liquid Glass
  Update":
  <https://www.wired.com/story/designers-react-to-apple-liquid-glass/>
  - Use as a register of competing working-designer perspectives, not as a normative
    conclusion.

### Shipping native-app practice

- Ged Maheux / Iconfactory, "Peeking Through the Liquid Glass":
  <https://blog.iconfactory.com/2025/06/peeking-through-the-liquid-glass/>
  - Use for accessibility, spatial-density, branding, and migration consequences from
    a long-running Apple-platform studio.
- Ged Maheux / Iconfactory, "Glass Tapestry and More!":
  <https://blog.iconfactory.com/2025/09/glass-tapestry-and-more/>
  - Use as a cross-platform case: floating iOS controls and a separately native Mac app
    with keyboard support.
- Craig Hockenberry, "One Size Does Not Fit All":
  <https://furbo.org/2025/09/01/one-size-does-not-fit-all/>
  - Use for Mac professional density, stable workspaces, visible capability, and the
    cost of importing touch-first simplification.
- Craig Hockenberry, "Liquid Glass. Why?":
  <https://furbo.org/2025/08/17/liquid-glass-why/>
  - Use for edge relationships and the distinction between touch and desktop
    rationales. Separate observed implementation experience from speculation about
    future hardware.
- Marc Edwards, "My app design workflow":
  <https://bjango.com/articles/appdesignworkflow/>
  - Use for smallest-target design, real-device preview, multi-scale scrutiny, and the
    rule that mockups yield authority to the running app.
- Espen Benoni, "UI Changes in iOS 26 That's Not About Liquid Glass":
  <https://designfornative.com/ui-changes-in-ios-26-thats-not-about-liquid-glass/>
  - Use for component-level structural changes and the requirement to compile a real
    test build.
- Natalia Panferova, "Create immersive backgrounds in SwiftUI with
  backgroundExtensionEffect()":
  <https://nilcoalescing.com/blog/BackgroundExtensionEffectInSwiftUI/>
  - Use for intentional content extension beneath functional layers and the
    accompanying legibility treatment.

## Installed implementation aids

These are secondary, open agent skills. Apple documentation remains authoritative.

- XcodeBuildMCP CLI skill:
  <https://github.com/cameroncooke/xcodebuildmcp>
- Dimillian's SwiftUI Liquid Glass skill:
  <https://github.com/Dimillian/Skills/tree/main/swiftui-liquid-glass>
- Swift iOS Skills accessibility skill:
  <https://github.com/dpearson2699/swift-ios-skills/tree/main/skills/ios-accessibility>

## Source discipline

- Prefer current first-party documentation for platform behavior, APIs, availability,
  and HIG guidance.
- For consequential design claims, triangulate at least one current Apple source, one
  experienced shipping practitioner, and one independent usability or accessibility
  perspective when relevant.
- Record each source's role, access date, supported claim, and material counterevidence;
  do not collect links without a decision they inform.
- Study complete app behavior, resizing, adverse content, and accessibility states.
  Hero screenshots are not evidence of a durable interaction system.
- Use third-party skills for procedural compression, review checklists, and examples.
- Verify code examples against the target SDK and deployment target.
- Record the exact source URL and access date when a mutable rule materially shapes a
  consequential design.
- Revisit this register at each major Xcode or OS cycle and retain dated contradictions
  instead of silently rewriting history.
- Do not copy another product's visual identity. Study mechanisms, behavior, and
  platform fit.
