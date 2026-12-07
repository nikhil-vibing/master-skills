# Build Brief Template

Use this when the user wants a prompt or spec for an AI UI generator (Google Stitch, v0, Lovable, Cursor, Claude Code, Figma Make) or a developer handoff. AI generators fill every gap with the median app, so the brief's job is to leave no gaps on the things that make an app look generic: the loop, real content, states, tokens and bans.

Fill every section. Write decisions, not adjectives ("Body 17pt, scales with Dynamic Type" rather than "clean readable type"). Keep the finished brief tight enough to paste into a tool; move long token tables into a separate DESIGN.md if the tool supports context files.

---

## 1. Product truth (3–5 lines)
- What the app is, for whom, on which platform(s) and framework.
- App type (reading/news, read-later, learning, community, catalog, utility).
- What users judge items on (image, headline, specs, status).

## 2. The core loop
- Loop sentence: *[trigger] → open → [see state] → [act] → [feedback / done]*
- Taps from launch to done: target 3 or fewer.
- Completion moment: the motion, haptic and state change that confirm it.
- System surfaces it extends to: widget / Live Activity / notification / share sheet.

## 3. Screens in scope
For each screen: its job in one line, the real content it shows (with 2–3 realistic sample items, never lorem ipsum), and its primary action.

## 4. Structure
- Top-level destinations (3–5, labeled) and their order.
- Where the primary action lives (bottom toolbar, FAB, inline).
- List layout per list (river, dense rows, grid, spec list) and why.

## 5. Type tokens
| Role | iOS style | Android style | Face | Notes |
|---|---|---|---|---|
| Display | Large Title / Title 1 | Display S / Headline L | brand display face | titles, section fronts |
| Title | Headline | Title M | | list item titles |
| Body-Reading | Body 17pt | Body L 16sp | reading face | user-adjustable |
| Body-UI | Body / Callout | Body L / M | system | controls |
| Meta | Footnote / Subhead | Body S / Label L | system | source, time |
| Label | — | Label L | system | buttons, tabs |
All styles scale with Dynamic Type / sp and are tested at AX3+ and 200%.

## 6. Color tokens (light / dark)
List each token with both values: surface, surface-raised, label-primary, label-secondary, label-tertiary, separator, accent, accent-on-dark, success, warning, error, info. Run `scripts/contrast_check.py` on the text/background and control/background pairs in both modes and include the ratios.

## 7. Spacing, shape, elevation, motion
- Spacing scale (4/8pt), layout margins (16–24pt), radius scale, elevation or tonal levels.
- Motion: one spring family (snappy for direct manipulation, default for navigation, gentle for large surfaces); shared-element transition list → detail; no overshoot on color, opacity or progress; Reduce Motion fallback to fades.
- Haptics: selection, success, warning; none on scroll.

## 8. State inventory (per screen)
Empty (first use), empty (no results), loading (cached → skeleton → progress), partial, offline, error (with retry, input preserved), success (inline, with undo). Describe what each looks like and says.

## 9. Accessibility requirements
Targets 44pt / 48dp; contrast 4.5:1 text, 3:1 large text and controls; every icon button labeled; feed items as single focusable elements with custom actions; layouts reflow at AX5 / 200%; Reduce Motion and Reduce Transparency honored.

## 10. Bans (paste as-is, then add product-specific ones)
- No greeting header ("Welcome back, Name") above content.
- No gradients on headers, buttons or backgrounds.
- No identical card for every content type; no drop shadows on flat lists.
- No icon-in-a-rounded-square feature tiles; no icon-only tab bars.
- No lorem ipsum or invented marketing copy; use the sample content from section 3.
- No spinner where cached content or a skeleton can show.
- No decorative looping animation, staggered fade-in on every load, or confetti for routine actions.
- No onboarding carousel before the first use of the core loop.
- No custom navigation replacing the platform tab bar, back gesture or sheets.
- No hard-coded font sizes.

## 11. Acceptance checks
The output passes the ★ items in `audit-rubric.md`, shows at least the empty, loading and error states for each list screen, and renders at a real device size (390×844pt iPhone or 412×915dp Android) with the sample content.

---

## Tool notes
- **Stitch / Figma Make / v0 / Lovable:** paste sections 1–4, 10 and short versions of 5–8 in the prompt; attach a DESIGN.md with full tokens if supported. Ask for one screen at a time, starting with the loop screen, then its states.
- **Claude Code / Cursor:** put tokens in the theme or design-system file first, then build screens against them; ask for the state variants and a Dynamic Type preview in the same pass.
- **Developer handoff:** include the full token tables, the state inventory and the accessibility requirements; the bans list can shrink to the items relevant to the codebase.
