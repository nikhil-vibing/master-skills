---
name: core-loop-mobile
description: Audits, redesigns and designs mobile apps with the Core-Loop Framework, 10 pillars (Type System, Structure, Color and Surfaces, Content Not Copy, Signature Loop, States, Speed, Access, Return Paths, Craft and Motion). It is the mobile counterpart of the six-step landing-page redesign (typography, layout, color, content, signature interaction, craft). Built for content-heavy apps such as news, reading and read-later, learning, community and social feeds, and catalogs, and covers reading ergonomics, feed and list layouts, density, search, libraries, save and resume, with iOS HIG and Material 3 specs. Use whenever someone wants a mobile screen, flow or app audited, scored, redesigned or designed from scratch, asks how landing-page design rules apply to apps, wants a feed, article view, reader or library to feel professional, or wants a pillar checklist or build brief for an app, even if they never name the framework. For websites and landing pages use design-transformer instead.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Core-Loop Framework (mobile apps, content-heavy first)

## The one idea

A landing page has to impress once. An app has to deliver value on every open, inside an OS whose navigation, gestures, text scaling and accessibility services people already know. So on mobile, "professional-grade" comes from three things, in this order:

1. **A core loop** that shows the product's value every time it's used, crafted better than anything else in the app.
2. **Reading and navigation built to platform ergonomics and accessibility specs**, so nothing fights the user's thumb, eyes or settings.
3. **One system** of states, tokens and motion applied the same way on every screen.

Spend distinctiveness on the **content layer and the signature loop** (display type, accent, imagery, data display, the one interaction people repeat). Leave **navigation, reading text and system controls** to platform conventions. Reinventing a tab bar reads as amateur, and even Apple got criticised in 2025 (NN/g on iOS 26 Liquid Glass) for letting visual novelty override legibility and tap targets.

## Pick the mode

| The user wants | Mode | Do |
|---|---|---|
| "Review / audit / score / what's wrong with this screen or app" | **Audit** | Intake, then run `references/audit-rubric.md`, then report in the audit format below |
| "Redesign / fix / make this professional / less generic" | **Redesign** | Intake, quick audit, then fix in the redesign sequence, then produce the artifact |
| "Design this new app / screen / feed / reader" | **New design** | Intake, write the loop sentence, then work through the pillars in the new-design sequence |
| "Give me a brief / prompt / DESIGN.md for Stitch, v0, Lovable, Cursor, Claude Code or a dev" | **Build brief** | Intake, then fill `references/build-brief.md` |
| "How do landing-page rules apply to apps?" / "explain the framework" | **Explain** | Use the mapping table below and the pillar summaries; go deeper only where asked |

Most real requests blend modes (audit then redesign). Say which you're doing in a phrase, not a paragraph, and skip narrating your process.

## Step 0: Intake

Work out as much as possible from what was given. Screenshots: look at them carefully. A Figma link: use a Figma connector if one is available to pull screenshots and design context. Code: read the components and theme files.

Establish, stating assumptions where you had to guess:

- **Platform:** iOS, Android, or both; native (SwiftUI, UIKit, Compose) or cross-platform (React Native/Expo, Flutter). This decides which conventions and specs apply.
- **App type:** reading/news, read-later, learning, community/social, catalog/marketplace, or utility/data. Each has a playbook in `references/content-heavy.md`.
- **What users judge items on:** image, headline, specs, or status. This decides list vs grid vs river layouts.
- **The core loop in one sentence** (see Pillar 5). If the user hasn't said, infer it and flag the assumption.
- **What's in scope:** one screen, a flow, or the whole app.

Ask at most one question, and only when the missing answer would change the result. Otherwise proceed and list assumptions at the end.

## The 10 pillars

Pillars 1–5 and 10 rework the six landing-page steps. Pillars 6–9 have no landing-page equivalent and are where most apps quietly fail.

| # | Pillar | Principle | First thing to check |
|---|---|---|---|
| 1 | **Type System** | Brand lives in display type; reading lives in a scalable, legible face; everything honors Dynamic Type / font scaling. | Does text reflow at AX3+ / 200% without clipping? |
| 2 | **Structure** | Thumb-first, shallow, predictable. Be distinctive in how content is composed, not in how navigation works. | 3–5 labeled tabs, system back works, primary action reachable |
| 3 | **Color & Surfaces** | Neutral semantic tokens in two modes, one brand accent, reserved status colors, content layer vs control layer. | Contrast in light AND dark; nothing meaningful by color alone |
| 4 | **Content, Not Copy** | Show the thing itself: real data and state-bearing components instead of paragraphs and helper text. | Is content visible without scrolling past greetings or headlines? |
| 5 | **Signature Loop** | The hero is the core loop. Make the one value-delivering interaction the best-crafted moment in the app. | Loop completes in 3 taps or fewer from launch, with deliberate feedback |
| 6 | **States** | Design every state (empty, loading, partial, error, offline, success) as a real screen. | Does anything other than the happy path exist? |
| 7 | **Speed** | Perceived performance is UX: respond in under 100ms, stay optimistic, cache, skeleton over spinner. | Cached content on launch; optimistic save and like |
| 8 | **Access** | Accessibility is a spec, not a polish pass. | Targets, labels, contrast, Reduce Motion |
| 9 | **Return Paths** | Onboarding, save/resume, notifications and personalization bring people back to the loop without nagging. | Exact-position resume and a "Continue" entry point |
| 10 | **Craft & Motion** | One motion physics, one token set, one set of state rules on every screen; motion explains, never decorates. | Same springs and transitions everywhere; list to detail uses shared elements |

Full detail for each pillar (what it means on mobile, evidence, where the landing-page rule breaks, do's, don'ts, specs, apps that do it well, the generic failure mode) is in `references/pillars.md`. Read the sections for the pillars you're working on; you don't need the whole file for a one-screen question.

## Hard specs (use these numbers)

| Thing | iOS | Android | Source / strength |
|---|---|---|---|
| Body text | 17pt (Body, default size), line height 22 | 16sp (Body Large), line height 24 | Apple HIG; Material 3 type scale |
| Smallest text | 11pt (Caption 2) | 11sp (Label Small) | Platform type scales |
| Text scaling | Dynamic Type: 7 standard sizes + AX1–AX5 | Font scale up to 200% (Android 14+) | Platform docs; WCAG 1.4.4 requires 200% |
| Touch target | 44×44pt | 48×48dp with 8dp spacing | HIG; Material. WCAG 2.2 AA floor: 24×24 CSS px |
| Text contrast | 4.5:1 normal, 3:1 large | same | WCAG 1.4.3. "Large" = 18pt/24px regular or 14pt/≈19px bold; treat pt ≈ px ≈ dp on mobile |
| Non-text contrast | 3:1 for controls, focus, meaningful icons/graphics | same | WCAG 1.4.11 |
| Spacing robustness | Must survive 1.5× line height, 2× paragraph spacing, 0.12× letter, 0.16× word spacing | same | WCAG 1.4.12 |
| Response time | 0.1s feels instant; 1s keeps flow; 10s is the attention limit | same | NN/g (Nielsen) |
| Loading | Skeleton for full-screen loads under ~10s; percent-done beyond 10s | same | NN/g |
| Reading measure | ~40–60 characters per line on phone; cap ~66–75 on tablet with a max-width column | same | Baymard, Bringhurst, Dyson & Haselgrove; mixed research |
| Grip | 49% one-handed, 36% cradled, 15% two-handed; grips change constantly | same | Hoober, 1,333 observations (2013) |

Practitioner conventions (label them as such when you use them): reading line height 1.4–1.6×; micro-interactions 100–200ms; navigation transitions 250–400ms; show a loader only after ~300ms–1s; 4/8pt spacing grid.

Two scripts help with the numbers:
- `scripts/contrast_check.py` checks WCAG contrast for color pairs or a whole token file (light and dark). Use it whenever you propose or audit colors instead of eyeballing.
- `scripts/measure_estimate.py` estimates characters per line from screen width, margins and font size. Use it when judging reading views, especially on tablets.

## Working sequences

**Audit:** score every applicable rubric item in `references/audit-rubric.md`. Things you can't see in a static screenshot (motion, speed, Dynamic Type behavior, VoiceOver) are "not observable", not zero: list them as tests to run, with the exact device settings to toggle.

**Redesign:** fix in this order, because it puts usability risk ahead of visual distinctiveness (the reverse of the landing-page video's order):
1. ★ Blockers (accessibility failures, missing states, broken navigation conventions)
2. States and Speed (the cheapest large gains in perceived quality)
3. Type and Color tokens (one system, two modes)
4. Signature Loop (make the core interaction the best moment)
5. Craft and Motion polish

**New design:** start from the loop, not the home screen.
1. Write the loop sentence: *"[trigger] → open → [see state] → [act] → [feedback / done]"* and count the taps.
2. Structure: tabs, IA depth, where the loop's primary action lives.
3. Content: what real data each screen shows; kill helper copy.
4. Type and Color tokens.
5. State inventory for every screen.
6. Speed, Access, Return Paths.
7. Craft and Motion last, as one system.

**Build brief:** fill every section of `references/build-brief.md`. Its bans list and state inventory are what keep AI generators from producing the median app.

## Content-heavy apps

For any reading, news, learning, community, feed or catalog app, read `references/content-heavy.md`. It covers reading ergonomics, hierarchy, feed and list layouts, density, progressive disclosure, search and filters, media, large libraries, save and resume, wall-of-text reduction, a reading-first type system, and short playbooks per app type. The rules that come up most:

- **Layout follows how users judge items:** image-led → grid or masonry; headline-led → editorial river or dense rows; spec-led → list view; status-led → timeline or data display.
- **Dense index, airy detail.** Lists are for scanning and comparing; the reading or detail view is for immersion.
- **Exact resume** (scroll offset, page, timestamp) and **one-tap save** everywhere, with an undo toast.
- **Infinite feeds need landmarks:** date headers, "You're caught up", and a non-algorithmic Following or Latest view.
- **Search is a destination** one tap from anywhere, with scopes, recents, and a real no-results state.
- **Summaries for hard content.** Mobile readers keep up on simple text but slow down on difficult text, so structure and TL;DRs pay off most there.

## Generic tells to call out

Name these directly when you see them. The full table with fixes is in `references/audit-rubric.md`.

- "Welcome back, Name 👋" header, then search bar, chips, carousel and card list on every home screen
- Every card identical (same radius, shadow, image-on-top, 2-line title)
- Gradient headers or buttons; a different pastel per category
- Icon-in-a-rounded-square feature tiles; icon-only tab bars
- One font at two sizes, with hierarchy made from gray values only
- Only happy-path screens; a spinner for everything
- Decorative Lottie loops, staggered fade-ins on every visit, confetti on routine saves
- Feature-carousel onboarding before any value
- Custom controls that ignore Dynamic Type, VoiceOver or dark mode

The fix is never more decoration. It's real content, designed states, one motion system and one signature loop.

## Landing page → mobile mapping (for Explain mode)

| Landing-page step | Mobile pillar | What changes |
|---|---|---|
| 1. Typography: avoid Inter, personality headline | Type System | Personality moves to display type; body must scale with the OS. System fonts aren't a tell on mobile; *only* defaults is the tell. |
| 2. Layout: break the centered layout | Structure | Navigation stays conventional; centered single-column content is ergonomically right on phones. Variety goes into module rhythm. |
| 3. Color: grayscale + one accent, no gradients | Color & Surfaces | Becomes a token system: neutrals in two modes, one accent with a dark-mode variant, reserved status colors, contrast checks. |
| 4. Content: specific, not template copy | Content, Not Copy | In apps the content *is* the UI; replace copy with data and state-bearing components. |
| 5. Signature interaction | Signature Loop | The hero is the repeated core loop, extended to widgets, Live Activities and notifications. |
| 6. Craft | Craft & Motion | Codified as tokens: spring schemes, spacing, radius, haptics, applied everywhere, respecting Reduce Motion. |
| (none) | States, Speed, Access, Return Paths | Apps are used repeatedly, offline, at any text size, with assistive tech, and need people to come back. |

## Output formats

**Audit report** (use this structure):
1. **Verdict:** 2–3 sentences: what the screen does well, the biggest problem, and whether it reads as generic.
2. **Blockers (★):** anything failing a hard spec, with the spec.
3. **Scores:** a table of the 10 pillars, each with a percentage and one-line reason; overall percentage. Below 70% goes on the redesign list.
4. **Top fixes by leverage:** 5–8 fixes, each as *what to change → why (evidence) → exact spec or pattern*.
5. **Not observable, test these:** device settings and scenarios to check.
6. **Keep:** what's already working, so a redesign doesn't break it.
7. **Assumptions** you made in intake.

**Redesign:** a short decision list per pillar you touched, then the artifact the user asked for: an annotated critique, a mockup (render at a real device size such as 390×844pt iPhone or 412×915dp Android, with real content, never lorem ipsum), code (SwiftUI, Compose, React Native/Expo, Flutter), or a spec. Show states, not just the happy path.

**New design:** the loop sentence and tap count first, then per-pillar decisions, then the artifact.

**Build brief:** the filled template from `references/build-brief.md`.

Scale depth to the ask. A single-screen question gets the relevant pillars, not all ten.

## Evidence discipline

Keep three kinds of claims distinct, and say which is which when it matters:
- **Hard specs and research:** platform guidelines, WCAG, NN/g studies, Baymard, Hoober's grip data.
- **Vendor research:** Google's Material 3 Expressive figures (46 studies, 18,000+ participants, "up to 4× faster") are self-reported and not peer-reviewed. Apple Design Award citations are editorial judgments.
- **Practitioner opinion:** line-height ranges, motion durations, "dense index, airy detail", carousel skepticism, the redesign order.

Platform guidance moves (iOS 26 Liquid Glass, Material 3 Expressive). When an answer depends on current platform behavior and web search is available, check the live HIG or m3.material.io rather than trusting the numbers here. Sources and caveats: `references/evidence.md`. Platform-by-platform differences: `references/platform.md`.

## Related skills (use if installed)

- **design-transformer:** websites and landing pages, or a full DESIGN.md/PRODUCT.md rebuild with screenshot critique loops.
- **visual-first-ui:** a single screen drowning in copy (a Pillar 4 deep dive).
- **mobile-design-mind:** product, IA and flow thinking through the masters.
- **habit-harness:** which convention users expect for a specific icon, gesture or placement.
- **engagement-loop-architect:** retention loops, streaks, notifications and dark-pattern risk (a Pillar 9 deep dive). The Signature Loop is about delivering value, not about hooks.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
