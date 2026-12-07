# DESIGN.md — [Product name]

> Design rules for humans and AI agents. These override model defaults.
> Tokens live in ONE file: [src/theme/ | tokens.css | tailwind theme]. Never hardcode values elsewhere.

## Direction
- Aesthetic: "[2–5 words that fit THIS product]"
- The one bold thing: [the single memorable element — e.g. oversized score typography]
- Never: [e.g. generic SaaS, neon-on-dark, glassmorphism on content, cream + terracotta]
- Platform strategy: [iOS-first HIG | platform-adaptive iOS + Material 3 | unified brand system | responsive web]
- Stack: [Expo + Expo Router | SwiftUI | Flutter | Next.js + Tailwind + shadcn | …]

## Color (purpose first, then value)
| Token | Light | Dark | Use for | Never for |
|---|---|---|---|---|
| accent | #______ | #______ | primary action, active state | decoration, backgrounds |
| accentContrast | #______ | #______ | text/icons on accent | — |
| (surfaces, text, separators) | platform semantic colors / named neutrals | | | |
| success / warning / error | #______ | #______ | status only | branding |
Brand set ≤3. All text pairs pass WCAG AA in both themes.

## Typography
| Role | Family | Size / line-height | Weight | Notes |
|---|---|---|---|---|
| Display | [deliberate face] | | | used only for [large titles, scores] |
| Body | [system text style / text face] | | | scales with Dynamic Type / font scale |
| Caption | | | | minimum 11pt / 11sp / 12px |
Mobile: mirror platform text styles. Web: modular scale [1.2–1.333], line length ≤75ch.

## Spacing & shape
- Spacing scale (4-pt): 4, 8, 12, 16, 24, 32, 48, 64
- Screen edge padding: [16]
- Radius by role: controls [8–12] · containers [16] · sheets [20+] · chips [capsule] · corners [continuous on iOS]
- Elevation: [tokenized levels, or none — borders/surface tints instead]

## Components
- Navigation: [native tabs + stack per tab | M3 navigation bar | top nav + …]
- Lists: [inset grouped lists with separators — cards only for media/products/people]
- Secondary tasks: [native sheets with detents] · Alerts: [destructive confirmations only]
- Buttons: [one primary per view; label says exactly what happens]
- Icons: [SF Symbols | Material Symbols | Lucide | Phosphor] — one set, never emoji
- States: every data screen has loading (skeleton / keep previous) · empty (with action) · error (what + fix) · success

## Motion & haptics
- Gestures: springs · State changes: ease-out [200–300ms] · No bounce on UI state
- The one orchestrated moment: [e.g. score reveal after a session]
- Haptics on: [confirm, success, milestone, record start/stop] — never on every tap
- Reduce Motion: crossfade instead of slide/scale

## Accessibility
- Contrast AA (4.5:1 body, 3:1 large/UI) in light and dark
- Font scaling always on; test at largest size
- Labels + roles on icon-only controls; visible focus on web
- Targets ≥44pt (iOS) / 48dp (Android) / 44px (touch web), ≥8dp apart

## Do
- [real content from PRODUCT.md] · [lead with the task] · [four states per screen] · […]

## Don't
- [Inter/Roboto as brand face] · [purple/indigo gradients, gradient text] · [a card per row, nested cards]
- [emoji icons] · [centered custom modals] · [full-screen spinners] · [fade-in on everything]
- [placeholder or cliché copy] · [anything from this product's diagnosis: …]
