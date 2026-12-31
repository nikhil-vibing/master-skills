---
name: "five-lens-ui"
description: "Audits or redesigns the UI of iOS and Android apps through five craft lenses (visual hierarchy, 8-point grid, a type scale of at most 4 sizes per screen, layered glass, ambient light and elevation), then delivers the finished result - rebuilt screens or code, tokens and a before/after score - or a brief another agent can build from. Rules trace to Apple HIG, Material 3, Refactoring UI, NN/g and others, with scripts that measure code and screenshots. Use whenever someone shares an app screen, wireframe, Figma or Pencil frame, or SwiftUI, Compose, React Native, Expo or Flutter code and wants its UI audited, scored, polished or redesigned; asks how to turn a wireframe into production UI; mentions hierarchy, spacing, 8pt grid, font sizes, type scale, glassmorphism, Liquid Glass, blur, shadows, glow or depth; says an app looks flat, messy, cheap or off, or should look premium; or wants UI rules for CLAUDE.md or AGENTS.md. Not for websites, or for flows, retention or information architecture."
license: "MIT. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing)."
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Five-Lens UI

## The one idea

A wireframe becomes a production screen when five systems are applied **in order**, because each one depends on the one before it:

1. **Hierarchy** decides what matters.
2. **Spacing** and 3. **Type** deliver that decision with a closed set of values.
4. **Light** says which surface sits above which.
5. **Glass** is the material of the top, floating layer only.

Lenses 1 to 3 are structural: every app needs them, and they can be checked by a script. Lenses 4 and 5 are materials: they are choices, and used wrongly they damage the first three. The most common failure, in human and AI work alike, is reaching for glow and glass to rescue a screen whose hierarchy is weak. When a screen feels flat, look for the missing hierarchy before adding an effect.

The five rules people usually quote need small corrections before they are safe to enforce:

| Often said | What to enforce |
|---|---|
| "Use an 8-point grid" | 8 for layout rhythm **plus 4** for component internals. System metrics (44 pt, safe areas, system margins) win over the grid. |
| "4 font sizes max" | At most 4 sizes **visible on one screen**, about 5 to 7 roles across the app, each mapped to a platform text style so it scales. No platform publishes a 4-size rule; it comes from community AI rule files. Keep it because it works as a constraint, not because it is a standard. |
| "Layered glass" | Glass on floating controls and navigation. Never on cards, rows or backgrounds. Content gets tonal surfaces or, on iOS, standard materials. |
| "Ambient light" | One light source and a small set of elevation levels. A colour glow is an optional extra with its own rules. |

## Pick the mode

| The person wants | Mode | Ends with |
|---|---|---|
| Review, score, "what's wrong with this" | **Audit** | Scorecard, blockers, ranked fixes with exact values |
| Redesign, improve, polish, "make it premium" | **Redesign** | The rebuilt screen, re-scored, with a change log |
| Wireframe to production | **Build** | Same as Redesign, but there is no "before" score |
| Rules or a brief for Claude Code, Cursor, Stitch, Pencil, Figma or a developer | **Agent brief** | Filled `assets/redesign-brief.md` plus `assets/agent-rules.md` and tokens |

"Improve this" means audit then redesign, in one go. Give the finished answer, not a plan for one. Stop after the audit only when that is what was asked.

## Step 0: Intake

Work out as much as you can from what you were given and state what you assumed. Ask one question at most, and only when a wrong guess would waste the work (usually: platform, when nothing hints at it).

- **Platform and stack:** iOS, Android or both; SwiftUI, UIKit, Compose, React Native/Expo, Flutter.
- **The screen's one job**, and the element that should be read first. Everything in lens 1 is judged against this, so write it down before looking for faults.
- **What must not change:** brand colours, typeface, features, copy. A redesign here changes how things look, not what the product does. If a state or element seems to be missing, list it as a suggestion; don't add it quietly.
- **The two dials.** Infer them from the brand and the content, and say which you chose:

| Dial | 0 | 1 (default) | 2 |
|---|---|---|---|
| **Glass** | None. Opaque or tonal chrome. | System. Platform bars and sheets only. | Expressive. Custom floating controls, usually over media. |
| **Light** | Flat. Tone and space only. | Elevation. Tonal lift plus a soft shadow on things that float. | Atmosphere. Elevation plus one ambient colour source. |

If someone explicitly asks for glass or ambient light, set that dial to 2 and do it well inside the gates. Don't lecture them out of it. Finance, health, productivity and dense-data screens usually belong at 1 or below; music, video, photo, travel and games can carry 2.

## Step 1: Gather evidence before judging

Measure what can be measured, so the audit isn't an opinion.

| You have | Do |
|---|---|
| Code | `python scripts/ui_lint.py <path>`: off-scale spacing, raw sizes, size count per screen, glass in content, shadow directions, glow, disabled text scaling |
| Screenshot or exported frame | `python scripts/screen_tests.py squint img.png` (blurred greyscale plus likely first reads), `... grid img.png` (8 pt overlay, `--fine` for 4s), `... contrast img.png --box x,y,w,h` (typical and worst case; add `--text "#FFFFFF"` over photos or glass) |
| Colour values | `python scripts/screen_tests.py contrast "#5B5F66" "#FFFFFF"` |
| Figma or Pencil link | Use the connected tool for a screenshot plus variables and styles, then treat it as both rows above |
| Only a description | Audit what is stated, mark the rest "not observable" |

Look at the images the scripts produce; the numbers narrow down where to look, they don't decide. The lint is pattern matching, so confirm a finding in the code before reporting it. Pass `--device-width` in points (390 for most iPhones, 412 for most Android phones) so values come out in pt/dp rather than pixels.

## Step 2: Score the five lenses

Read `references/rubric.md` and score each check 0, 1 or 2. It has 25 checks, five per lens, with what earns each score. Things a still image can't show (text scaling, dark mode, Reduce Transparency, frame rate) are `null`, never 0, and go in a "test these" list with the exact setting to toggle.

Then run `python scripts/scorecard.py scores.json` for the weighted total and verdict. Weights are 30 hierarchy, 20 spacing, 20 type, 15 light, 15 glass: structure outranks material. A failed blocker (★) means "not ready to ship" whatever the total says, because an 85 with unreadable text on glass is not an 85.

## Step 3: Redesign in dependency order

Do the lenses in sequence and don't move on until the gate passes. Read the matching section of `references/lenses.md` for the method, values and fixes, and `references/implementation.md` for the platform code.

| # | Do | Gate |
|---|---|---|
| 1 | **Hierarchy, in grey.** Name primary, secondary, tertiary. Quieten competitors before making the primary louder. | Squint test: the intended element is read first. At most one filled primary action. |
| 2 | **Spacing.** Snap everything to 4, 8, 12, 16, 24, 32, 48, 64. Space inside a group is smaller than space around it. | No off-scale values. Targets at least 44 pt / 48 dp. |
| 3 | **Type.** Assign every text to a role. Merge near-duplicates. | At most 4 sizes on screen. Nothing clips at AX5 / 200%. |
| 4 | **Colour check.** Semantic roles in light and dark. This isn't one of the five lenses, but light and glass can't be judged without it. | Text 4.5:1, large text and icons 3:1, both modes. |
| 5 | **Light.** Pick 3 or 4 levels, one direction. Lift by tone in dark mode. Then the ambient source, if the dial is 2. | One shadow direction. Surfaces still separate in dark mode with shadows off. |
| 6 | **Glass.** Platform components first, custom only on what floats. Add the opaque fallback at the same time. | No glass in content or on glass. Labels readable over the brightest and busiest content. |
| 7 | **Re-run Step 1 and Step 2** on the result. | Every blocker cleared. Score is up in each lens you touched. |

If a gate fails twice, the cause is usually an earlier lens. Go back rather than patching.

**Resist adding.** Most screens improve by subtraction: fewer sizes, fewer surfaces, fewer borders, one accent. For each surface use one separator, choosing the first that works: space, then tone, then a hairline, then a shadow.

## Step 4: Deliver the finished thing

Match the output to the input, so the person can use it straight away:

- **Code in, code out.** Edit the actual files, move raw values into tokens (`assets/tokens/` has Swift, Kotlin, TypeScript, CSS and DTCG JSON starters), and keep behaviour intact.
- **Screenshot or wireframe in, screen out.** Rebuild it with the person's real content from `assets/mockup.template.html`, render it with `scripts/render.py`, and give a before/after using `scripts/screen_tests.py compare`. CSS blur only approximates Liquid Glass, so say so, and include the native code for the glass parts. Add `--solid` to render the Reduce Transparency fallback, and test glass labels with the brightest artwork scrolled underneath.
- **Figma or Pencil in, canvas out,** when a connected tool can write to it. Bind values to variables, not raw numbers.
- **For another agent:** the filled brief plus the rules block. Every value explicit. Adjectives like "premium" or "airy" don't survive the hand-off; "24 between groups, 8 inside" does.

Show light and dark, and at least one large-text view when type changed.

### Audit report format

1. **Verdict:** two or three sentences. What works, the biggest problem, ready to ship or not.
2. **Scorecard:** the table from `scorecard.py`, with a one-line reason per lens.
3. **Blockers (★):** what fails, where, and the exact value that fixes it.
4. **Top fixes,** 5 to 8, ranked by effect on the screen's one job: *what → change to → why (whose rule)*.
5. **Keep:** what already works, so the redesign doesn't break it.
6. **Test on a device:** the checks you couldn't observe, with the settings to toggle.

### Redesign format

1. The new screen or code, first.
2. Before and after score per lens.
3. **Change log:** one line per change with old value, new value and lens.
4. Dials chosen, and why.
5. Suggestions you deliberately did not add (missing states, features), and device tests still to run.

Say plainly when something wasn't verified. "Passes in the mockup, not tested on a device" is useful; "production-ready" without a device run is not true.

## When to bend a rule

- **More than 4 sizes:** dashboards, editorial screens with a display size, or where a system bar brings its own. Say so, and keep the extra size to one job.
- **Off the grid:** optical alignment (1 to 2 pt nudges on icons), hairlines, system-provided metrics.
- **iOS targets under 44 pt:** Apple lists 28 pt as the minimum. Only for secondary controls with generous space around them. On Android stay at 48 dp.
- **Glass outside the bars:** controls over video, photos or maps. Always with dimming and a fallback.
- **Android and iOS looking different** is correct, not a defect. Share the hierarchy, spacing and type roles; let each platform supply its own material.

## Reference files

- `references/rubric.md`: the 25 checks and how to score them. Read for every audit.
- `references/lenses.md`: method, numbers, fixes and anti-patterns per lens. Read the lenses you're fixing.
- `references/implementation.md`: SwiftUI, Compose, React Native/Expo, Flutter and mockup code, with minimum OS versions. Read before writing code.
- `references/evidence.md`: who each rule comes from, how sure we are, and what is this skill's own judgement. Read when someone asks "says who?" or challenges a rule.
- `references/worked-example.md`: one screen from audit to redesign. Read it before your first report, to match the detail and format.
- `assets/agent-rules.md`: paste-ready block for CLAUDE.md, AGENTS.md, Cursor rules or DESIGN.md.
- `assets/redesign-brief.md`: fill-in brief for a builder agent or a developer.

Platform guidance moves quickly, especially glass. If web search is available and the answer depends on a current API or OS behaviour, check it. Apple's HIG pages have readable versions if you add `.md` to the URL.

## Related skills, if installed

- **core-loop-mobile:** the wider audit (states, speed, core loop, return paths). Use it for the whole app, this one for the visual craft of its screens.
- **visual-first-ui:** when the real problem is too much text.
- **design-scope-guard:** when a builder agent keeps adding things nobody asked for.
- **design-handoff-checklist:** after the redesign, to prepare the file for developers.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · MIT License*
