# Rubric: 25 checks, five lenses

Score each check **2** (meets it), **1** (partly, or in some places), **0** (fails), or **null** (can't be observed from what you have, or doesn't apply).

★ marks a blocker. A blocker that scores 0 makes the screen "not ready to ship" whatever the total is. These are the checks where people lose the ability to read or use something, not just the ones that look bad.

Don't guess. A static screenshot can't show text scaling, Reduce Transparency, dark mode or frame rate: use `null` and add the check to the "Test on a device" list.

Ignore what the system draws (status bar, keyboard, home indicator, standard tab bar labels) when counting sizes, colours or surfaces.

## Contents
1. Hierarchy (H1 to H5), weight 30
2. Spacing (S1 to S5), weight 20
3. Type (T1 to T5), weight 20
4. Light and elevation (L1 to L5), weight 15
5. Glass and layering (G1 to G5), weight 15
6. Scores file format and verdict bands

---

## 1. Hierarchy (weight 30)

| ID | Check | 2 | 1 | 0 | How to measure |
|---|---|---|---|---|---|
| **H1 ★** | The element that should be read first is read first | Clear winner in the squint image, and it's the intended one | Two elements tie | Something else wins, or nothing does | `screen_tests.py squint`, then look |
| **H2** | One filled primary action per view | Exactly one, or none on a pure reading screen | Two, but one is clearly quieter | Three or more loud actions, or the primary looks like the rest | Count filled buttons |
| **H3** | Three levels of emphasis, built with more than size | Primary, secondary and tertiary all distinct, using weight and colour as well as size | Two levels, or size alone does the work | Everything has the same weight | Read the screen top to bottom |
| **H4** | Content outranks chrome and decoration | The real content or task fills the first view | Header, greeting or banner takes about a third | Decoration or chrome is the loudest thing | Squint image, first viewport |
| **H5 ★** | Text and icons have enough contrast | Text at least 4.5:1, large text and meaningful icons at least 3:1 | Only tertiary text misses, by a little | Any body text, value or button label misses | `screen_tests.py contrast` |

"Large" follows WCAG: 18 pt and up regular, 14 pt and up bold. Apple's own table is looser for bold text (3:1 at any size); use the stricter one.

Meaning carried by colour alone (red and green dots, a coloured price) caps H3 at 1.

## 2. Spacing (weight 20)

| ID | Check | 2 | 1 | 0 | How to measure |
|---|---|---|---|---|---|
| **S1** | Values come from the 4/8 scale | All of them | 90% or more, or a consistent scale that isn't ours | Arbitrary values (13, 15, 18, 22) | `ui_lint.py`, or `screen_tests.py grid` |
| **S2 ★** | Touch targets are big enough and apart | 44 pt / 48 dp or more, 8 or more between | Secondary iOS controls between 28 and 44 pt with generous padding | A main control under 44 / 48, or targets touching | Measure the hit area, not the icon |
| **S3** | Space shows grouping | Space inside a group is clearly smaller than space around it (half or less) | Mostly | Everything evenly spaced, so nothing groups | Grid overlay |
| **S4** | Edges line up | One screen margin, shared left edges, safe areas respected | One or two strays | Several competing margins, content under the notch or home indicator | Grid overlay |
| **S5** | The layout adapts | Works on a small phone, a large phone and wider sizes; no fixed-height text rows | Works on phones only | Clips or breaks on a small phone | Render or preview at 320 to 360 wide and at 600+ |

## 3. Type (weight 20)

| ID | Check | 2 | 1 | 0 | How to measure |
|---|---|---|---|---|---|
| **T1** | At most 4 sizes on the screen | 4 or fewer | 5, with a stated reason | 6 or more, or 5 with near-duplicates | `ui_lint.py`, or count |
| **T2** | Every text maps to a role or platform style | All | Most; a few raw sizes | Raw sizes throughout | Lint, or Figma text styles |
| **T3 ★** | Text scales and survives it | Nothing essential clips at AX5 (iOS) and 200% (Android) | Survives the standard sizes, not the accessibility ones | Scaling is switched off, or text clips at the first steps | Snapshot at largest size |
| **T4** | Readable weights and minimums | 2 to 3 weights, none lighter than Regular for text; nothing under 11 pt / 11 sp; reading text near 17 pt / 16 sp | Four weights, or reading text a little small | Light or thin body text, or text under 11 | Lint, inspect |
| **T5** | Levels are visibly different | Neighbouring sizes differ clearly, or a weight or colour change marks the step | One pair of near-duplicates | 15, 16 and 17 used side by side for different jobs | List the sizes in order |

## 4. Light and elevation (weight 15)

| ID | Check | 2 | 1 | 0 | How to measure |
|---|---|---|---|---|---|
| **L1** | One light source | Every shadow falls the same way (straight down, unless there's a reason) | One stray | Mixed directions, or shadows on all sides pretending to be light | Lint shadow directions |
| **L2** | Few levels, each with a meaning | 4 or fewer; the same level always means the same thing | Levels exist but are used loosely | Every card floats at the same height, or a new shadow each time | List the shadow styles |
| **L3** | Dark mode lifts by tone | Higher surfaces are lighter; edges still read with shadows off | Relies on hairlines everywhere | Black shadows on black, surfaces merge | Dark render |
| **L4** | Glow and gradients earn their place | None, or one ambient source that comes from the content or a written brand rule | Subtle but unexplained | Decorative glow, purple or indigo wash, gradient buttons, coloured shadows | Count them |
| **L5** | One separator per surface | Each surface is separated by one thing: space, tone, hairline or shadow | Some double up | Border plus shadow plus gradient on the same card | Inspect cards |

## 5. Glass and layering (weight 15)

If the screen has no glass, and shouldn't, score G1 as 2, set G2, G3 and G4 to `null`, and score G5 on how well the chrome separates from the content.

| ID | Check | 2 | 1 | 0 | How to measure |
|---|---|---|---|---|---|
| **G1 ★** | Glass stays on the floating layer | Only bars, sheets and floating controls; no glass on glass | One borderline use over media | Glass cards, rows, list cells or backgrounds; stacked glass | Lint, then confirm in the code |
| **G2 ★** | Labels stay readable over the worst content | 4.5:1 text and 3:1 icons over the brightest and busiest area | Passes in the usual case only | Fails when a photo or white content scrolls under | `contrast` with `--box` and `--text`, over a bright photo |
| **G3** | Platform material used properly | System components first; Regular and Clear not mixed; Clear only over media, dimmed if bright | Custom glass that copies a system component | Clear glass over text or plain backgrounds; variants mixed | Read the code |
| **G4** | It has a fallback | Reduce Transparency, Increase Contrast and older OS versions get a solid surface | Older OS only | None | Read the code, toggle settings |
| **G5** | Fits the platform and runs smoothly | iOS uses system glass, Android uses tonal surfaces with blur only over media; no dropped frames on a low-end device | One look forced on both platforms, tested | Large or animated blur regions, untested | Instruments, Macrobenchmark |

iOS **standard materials** (ultra-thin to thick) are not Liquid Glass. Apple allows them inside the content layer to separate things, so they don't fail G1. They still have to pass H5.

---

## 6. Scores file and verdict

```json
{
  "screen": "Home",
  "scores": { "H1": 1, "H2": 0, "S1": 2, "T3": null },
  "notes":  { "H2": "Three filled buttons: Send, Request, Add" },
  "before": { "H1": 0, "H2": 0 }
}
```

`python scripts/scorecard.py scores.json` prints the table. `before` is optional and adds a before/after column. Lenses where every check is `null` are left out and the weights are rescaled.

| Total | Verdict |
|---|---|
| 85 and up, no failed blocker | Ready, after the device tests |
| 70 to 84, no failed blocker | Good base, fix the top items |
| 50 to 69 | Redesign the weakest lenses |
| Under 50 | Start again from hierarchy |
| Any failed ★ | Not ready to ship, whatever the total |

The weights and bands are this skill's judgement. They exist so two audits of the same screen agree with each other, not because an outside standard sets them.
