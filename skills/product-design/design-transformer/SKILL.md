---
name: design-transformer
description: Transforms the design of existing apps and websites from generic "AI slop" into clean, professional, native-feeling UI/UX, and designs new screens the same way. Diagnoses slop tells and usability problems, writes PRODUCT.md and DESIGN.md context files, commits to a named direction, rebuilds the UI (code, mockups or prompts) using platform conventions (iOS HIG, Material 3, Expo/React Native, SwiftUI, Flutter, web), then runs screenshot critique loops. Use whenever someone shares an app or site (screenshots, code, repo, Figma, URL) and wants it redesigned, polished, modernised, made professional or less AI-generated, or asks "why does this look generic/cheap/AI-made", "unslop this", "audit or score this UI", "make it feel native", "build a DESIGN.md", or wants prompts for Stitch, Claude Code, v0, Lovable or Cursor that produce non-generic design. Use it even when they only say "make this look better".
compatibility: Scripts need Python 3. snap.py needs Playwright with Chromium; side_by_side.py needs Pillow. Everything else works with no dependencies.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Design Transformer

Turns generic, AI-looking app and site UI into clean, professional, native-feeling design. It works by doing what the best 2026 practitioners do: **replace the model's defaults with constraints.**

The method is distilled from documented workflows by Anthropic (frontend aesthetics cookbook and frontend-design skill), Google Stitch (DESIGN.md), Meng To (screenshot-driven agent design), Leon Lin (taste-skill), Paul Bakaus (Impeccable), Expo (official agent skills), Mobbin (real-app references), Figma and shadcn. `references/masters.md` traces each step to who demonstrated it.

## The one idea

AI slop is the statistical average of the training data: Inter, purple gradients, identical cards, emoji icons, centered everything. Nobody made a decision, so the model filled the gap with the median. Every step below replaces an average with a decision:

- **Product truth** decides what the design is for.
- **References** show what good looks like in this category.
- **A named direction** sets the look.
- **Tokens** hold the system together.
- **Explicit bans** block the known tells.
- **Platform conventions** make it feel native.
- **A critique loop** catches what slipped through.

The human keeps the final ~20%: hierarchy, copy, motion choreography and brand intent. That last stretch is where craft separates from slop, and no audit command catches it.

## Pick the mode

| The user wants | Mode | Steps | Output |
|---|---|---|---|
| "Redesign / polish / unslop / make this professional" | **Transform** (default) | 0–8 | Transformed code or mockups, DESIGN.md, PRODUCT.md, before/after score |
| "Critique / score / why does this look AI-made?" | **Audit** | 0–2 | Score /20, top fixes by leverage, full diagnosis table, what to keep |
| "Make a design system / DESIGN.md" | **System** | 0, 1, 3–5 | PRODUCT.md, DESIGN.md, tokens file |
| "Give me prompts for Stitch / v0 / Lovable / Claude Code" | **Prompt pack** | 0, 1, 3–5 + `references/prompt-pack.md` | Context files plus tool-specific prompts |
| "Design this new screen/app from scratch" | **New build** | 0, 1, 3–8 (skip diagnosis) | Same as Transform, without the "before" |

## Step 0 — Intake (one message at most)

Work out what you can from what was given. Ask only about what is missing **and** would change the result:

1. **Input:** screenshots, code or repo, Figma, live URL, or a description.
2. **Platform:** iOS, Android, cross-platform (Expo/React Native or Flutter), responsive web, or desktop.
3. **Locked invariants:** logo, brand colors and fonts, features, information architecture, anything the user wants kept.
   - Default when unsure: keep brand identity and all functionality; change everything that reads as slop.
4. **Output:** edit code in place, a new mockup (HTML), DESIGN.md only, or prompts for another tool.

If the project already has a soul.md, DESIGN.md, CLAUDE.md/AGENTS.md, brand guidelines, or a brand art-direction skill, read it first. Its rules beat this skill's defaults. The brief's own words always win, including when it asks for a look this skill would normally flag.

If you can't ask, state your assumptions in one line and proceed.

**Run the tools when they apply:**
- **Code is available:** run `python scripts/slop_scan.py <path>`. It gives a deterministic first pass on tells (fonts, purple gradients, emoji icons, radius uniformity, disabled font scaling, copy clichés, palette sprawl).
- **Web page or HTML you can render:** run `python scripts/snap.py <url-or-file> --out before/ --dark`.
- **Screenshots:** look at them properly. A screenshot carries more design context than paragraphs of description.

## Step 1 — Product truth → PRODUCT.md

Do this before anything visual. Fill `assets/PRODUCT.template.md` with:
- the audience
- the primary job of each key screen
- the emotional register and voice
- real content samples: actual strings, names, numbers and data shapes

When information isn't given, infer it from the product itself and mark it `[assumed]`. Real content kills placeholder copy at the source. It also exposes layout problems that lorem ipsum hides.

## Step 2 — Diagnose

1. Read `references/slop-tells.md`.
2. For every screen, list:
   - each tell found: name, location, why it reads as generic, and the fix
   - usability problems: hierarchy, missing states, touch targets, contrast
3. Score the design with `references/critique-rubric.md` (10 dimensions × 0–2 = /20).
4. Sort findings by leverage: fix structure before paint.

Also record **what is already good**, so it survives. Transformation is not replacement. Don't redesign things that work.

Treat tells as review prompts, not blanket bans. A card, a serif, a gradient or dark mode can each be the right call. The question is whether it was **chosen**.

**Audit mode stops here.** Deliver:
- the score
- the top 5 fixes by leverage
- the full diagnosis table
- what to keep

## Step 3 — References

Borrow structure, not style.

- **Mobbin MCP (or a similar reference tool) is connected:** pull 10–20 screens of the same flow from category leaders.
- **The user supplied screenshots or links:** extract the transferable decisions: density, navigation pattern, hierarchy, type personality, color energy.
- **Neither:** name 3–5 category-leading apps and describe the conventions they share for this flow. Label this as coming from general knowledge.

Write down **recurring decisions**, not looks. For example: "all five put the primary action in a bottom bar", or "none of them use cards for list rows". Never copy logos, illustrations, proprietary artwork or distinctive trade dress.

## Step 4 — Direction

1. **Name the aesthetic in 2–5 words that fit this product**, such as "warm editorial coach", "quiet clinical precision" or "playful arcade scoreboard". Take it from the subject's own world (its materials, vocabulary and audience), not from a trend.
2. **Run the generic test.** Imagine the direction you would pick for any similar product. If you land in the same place, revise it and say what changed.
3. **Check for overcorrection.** Also test against the "overcorrection tells" in `slop-tells.md`: cream + terracotta, near-black + acid accent, broadsheet rules, Space Grotesk as the not-Inter font. These are the new defaults.
4. **Spend boldness in one place.** Pick one memorable element and keep everything around it quiet. Before shipping, remove one accessory.

If the user wants options, sketch 3 divergent directions that vary density, tone, color energy and structure, and let them choose. For larger batches, hand off to an evolutionary prototyping skill (such as eve-prototypes) if one is available.

## Step 5 — System → DESIGN.md

Fill `assets/DESIGN.template.md`. At minimum it covers:

- **Color with purpose:** role → hex → where it's used. On mobile, a tiny brand set (≤3) layered over platform semantic colors. Design both light and dark.
- **Type:** 1–2 clearly distinct families with defined roles.
  - Mobile: mirror the platform text styles.
  - Web: a real scale, with line length under ~75 characters.
- **Spacing:** a 4-pt scale.
- **Shape:** radius varies by component role, never one radius on everything.
- **Components:** which native or library components to use for lists, sheets, tabs and buttons, and which are banned.
- **Motion and haptics:** purpose, easing, durations, and Reduce Motion behavior.
- **Do / Don't:** explicit bans taken from the diagnosis.

Put all tokens in **one** theme file and never hardcode hex values or sizes anywhere else.

Save DESIGN.md and PRODUCT.md at the repo root and reference them from CLAUDE.md/AGENTS.md, so every future AI generation obeys them. This persistent context file is the most widely corroborated anti-slop technique in 2026.

## Step 6 — Transform

Read the platform reference first: `references/mobile-native.md` for apps, `references/web.md` for sites. Then apply changes in order of leverage:

1. **Structure and hierarchy:** one primary action per screen, a clear reading order, grouping instead of carding, and cut decoration.
2. **Platform conventions:** native navigation and sheets, safe areas, touch targets, back gestures.
3. **Tokens:** replace hardcoded values with theme tokens, starting with the tokens file.
4. **Typography:** roles and scale from DESIGN.md; never disable text scaling.
5. **Color:** semantic colors first, accent sparingly, and only where it means "act here".
6. **Spacing and shape:** apply the scale for rhythm, and vary radius by role.
7. **Components:** swap custom widgets for native or library ones when the custom version adds nothing.
8. **Content and copy:**
   - Use real strings in the product's voice.
   - Keep action names consistent, so "Publish" produces "Published".
   - Errors say what happened and how to fix it.
   - Empty states invite an action.
9. **States:** every screen that fetches or submits gets loading (a skeleton or the previous content), empty, error and success states.
10. **Motion and feedback:**
    - a pressed state on everything tappable
    - one orchestrated moment rather than scattered effects
    - haptics only on meaningful moments
    - Reduce Motion honored
11. **Accessibility:** contrast (WCAG AA), Dynamic Type / font scaling, labels on icon-only buttons, visible focus on web.

**Rules while transforming:**
- Change presentation, never business logic, data flow or behavior, unless the user asks.
- Keep the locked invariants.
- With code: edit in place in reviewable steps. Do the tokens file first, then go screen by screen.
- With screenshots only: rebuild each screen as an HTML/React mockup (or native code, if asked) using the screenshot's real content. Render mobile screens at 390×844.
- For a coded web UI, also follow the environment's frontend-design skill if present.

## Step 7 — Critique loop (at most 3 rounds)

1. **Screenshot the result:**
   - `snap.py` for web or HTML mockups
   - a simulator screenshot for native apps, if the environment allows
   - otherwise, read the rendered mockup
2. **Check it against:**
   - the rubric
   - the quick checklist below
   - the platform checklist in the relevant reference
   - DESIGN.md
3. **List the violations, fix them, and screenshot again.**
4. **Rerun `slop_scan.py`** on changed code.
5. **Before stopping, sweep these edge cases:**
   - light and dark mode
   - the largest text size
   - a narrow screen (320px or iPhone SE)
   - long strings and names
   - empty data
   - error and offline states

Stop when no high-severity items remain, or after 3 rounds, and report what is left. For a visual before/after, use `python scripts/side_by_side.py before.png after.png compare.png`.

## Step 8 — Hand back the last 20%

Automated audits reliably miss brand consistency, proper nouns, information organization and the intent behind emphasis. Close by listing the judgment calls the designer should own:
- the hierarchy choices you made
- copy you wrote
- the motion moment you chose
- anything marked `[assumed]`
- trade-offs you took

## Deliverable format

1. **Before → after score** (/20), plus 2–3 sentences on the direction and why it fits.
2. **What changed**, grouped by the leverage levels in Step 6. **What was kept**, and why.
3. **Files:** changed code or mockups, DESIGN.md, PRODUCT.md and the tokens file. Include a side-by-side image when screenshots exist.
4. **Remaining issues and judgment calls** for the designer.

Keep it tight. The work is the evidence, so don't pad it with theory.

## Quick anti-slop checklist

- [ ] The direction has a name and fits this product. It would not suit any random app.
- [ ] No default brand font (Inter/Roboto/Arial/Poppins). System fonts are fine for native body text.
- [ ] No purple/indigo gradients or gradient text. Color is semantic, not decorative.
- [ ] Brand palette is ≤3 colors over semantic colors, and both light and dark are designed.
- [ ] Lists are grouped lists, not a card per row. No nested cards. Radius varies by role.
- [ ] Real icons from one set (SF Symbols, Material Symbols, Lucide or Phosphor). Zero emoji icons.
- [ ] Mobile: native tabs, stack headers with large titles where fitting, and native sheets instead of centered web modals.
- [ ] Safe areas handled top and bottom. Touch targets ≥44×44 pt (iOS) / 48×48 dp (Android), with ≥8 dp between them.
- [ ] A pressed state on everything tappable. Glass or blur only on navigation and controls, never content.
- [ ] One 4-pt spacing scale. One type scale. Tokens live in one file.
- [ ] Real content and copy. No "Transform your X", lorem ipsum, "John Doe" or "Acme".
- [ ] Four states on every data screen. Skeletons or inline progress, not full-screen spinners.
- [ ] Motion has a purpose. No bounce easing. No fade-in on every element. Reduce Motion is honored.
- [ ] Contrast passes WCAG AA. Font scaling is never disabled. Icon-only controls are labeled. Focus is visible on web.
- [ ] A human has reviewed hierarchy, emphasis and brand consistency.

## Handoffs (use if available)

- **Many divergent variants:** eve-prototypes.
- **Deep mobile UX, information architecture or flow critique:** mobile-design-mind. **"What do users expect here?" convention questions:** habit-harness.
- **Visual-direction reasoning and taste:** art-director. **Logos and marks:** paul-rand-art.
- **Turning a messy pile of project context into a context file:** project-soul.
- **Financial or data dashboards:** dashboard-designer.
- **Brand-specific art-direction skills** (for example, one for a particular product brand) override this skill's defaults for that brand.

## Files in this skill

- `references/slop-tells.md`: the full catalog of universal, mobile, web, copy and overcorrection tells, each with a fix. Read at Step 2.
- `references/critique-rubric.md`: the /20 rubric, severity levels, the loop procedure and the edge-case sweep. Read at Steps 2 and 7.
- `references/mobile-native.md`: iOS 26 / HIG, Material 3, Expo/React Native, SwiftUI and Flutter rules with concrete values. Read at Step 6 for apps.
- `references/web.md`: web type, layout, color, motion, responsive, accessibility and CSS hygiene. Read at Step 6 for sites.
- `references/prompt-pack.md`: a stage-by-stage tool map and prompt templates for Claude Code, Codex, Cursor, Stitch, Claude Design, v0, Lovable, Figma, Rork and Vibecode. Read in Prompt-pack mode.
- `references/masters.md`: who demonstrated each pattern. Read when the user asks "who does this?" or "why this method?"
- `assets/PRODUCT.template.md` and `assets/DESIGN.template.md`: the context-file templates.
- `scripts/slop_scan.py`: a static scan of UI code for tells and sprawl metrics. Run it with `--json` for machine output.
- `scripts/snap.py`: web screenshots at mobile, small, tablet and desktop sizes, plus dark mode and reduced motion.
- `scripts/side_by_side.py`: builds a before/after comparison image.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
