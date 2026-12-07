# Checklist rules

Read this every run. It turns audit data, token data and the screenshot into checklist items.

## Contents
1. Status, scoring and the "no design system" case
2. How to write an item
3. Designer checks (sections and keys)
4. Developer verification items
5. Sign-off section
6. Visual-review guide
7. Re-runs and the delta
8. Good vs bad items

---

## 1. Status, scoring and the "no design system" case

| status | Label | Meaning |
|---|---|---|
| `fail` | FIX | Blocks handoff. A developer or agent will build it wrong or have to guess. |
| `warn` | REVIEW | Likely to cause drift or questions. Fix it, or annotate it as intentional and re-run. |
| `pass` | OK | The check ran and found nothing. Use **one** OK line per clean section so the panel shows what was covered. Don't pad. |
| `todo` | VERIFY | Something the developer must confirm in the build. Developer and sign-off sections only. |

**Score:** `finalize` computes `max(0, 100 − 6 × FIX − 2 × REVIEW)`. Don't hand-edit it.

**No design system.** If the audit finds no variables and no styles in use (`tokens.variables` and `tokens.styles` both empty), raw values aren't "drift from tokens", because there are no tokens to drift from. In that case:

- Collapse the raw-colour, raw-spacing and raw-type checks into **one** FIX item, `colour.no-tokens`: "No colour, spacing or type tokens. Agents will invent values." Put the colours, spacing values and text specs actually used in the detail, so the designer can turn them into variables.
- Keep near-duplicate shades and off-scale spacing as separate items. They matter even without tokens.

**Annotated exceptions.** If an annotation on a node, or on its parent, explains the oddity, mark the item OK with "annotated as intentional".

---

## 2. How to write an item

| Field | Rule |
|---|---|
| `key` | `<section>.<check>`, stable across runs. Per-component items add a slug, e.g. `states.button-primary`. |
| `text` | What's wrong, how many, and where. At most 120 characters. Always contains a number, a value or a layer name. |
| `detail` | Evidence: up to 3 examples as `'Layer name' value`. Suggest the right token **only** if the token list actually has one (nearest by value); otherwise say "no matching token". Add "(visual review)" for screenshot-based items. |
| `fix` | Required for FIX, recommended for REVIEW. Imperative, at most 15 words, naming the action in the tool ("Fill → apply variable", "Shift+A to add auto layout"). |
| `nodeIds` / `nodeNames` | Up to 6 offending nodes, with names in the same order. These become clickable links in Figma. |

**Write like a senior designer leaving notes for a teammate:** plain, specific, no blame.

**Never use** "ensure", "make sure", "consistent" (unless followed by values), "as needed", "appropriate", "properly", "consider", "various", "some elements".

**Limits:** at most 30 designer items, 14 developer items and 5 sign-off items. If there are more problems, keep the ones that will break in code (FIX before REVIEW) and roll the rest into an item like "+ 9 minor naming issues".

---

## 3. Designer checks

Sections, in this order (owner `designer`), with these `id`s:

| id | Title |
|---|---|
| `colour` | Colour & tokens |
| `spacing` | Spacing, layout & alignment |
| `type` | Typography |
| `components` | Components & structure |
| `states` | States & edge cases |
| `motion` | Motion & interaction |
| `responsive` | Responsive & platform |
| `a11y` | Accessibility |
| `hygiene` | Handoff hygiene |

Leave out a section entirely if it doesn't apply. For example, drop `motion` for a static marketing banner.

In each check below, *Source* names the audit field (`findings.X` or `details.X`, see `references/figma.md` for what each field contains), the screenshot, or sibling frames. *Why* is the failure mode the item prevents, so you can explain it if asked.

### colour

#### `colour.raw-fills`
- **Source:** `findings.rawFills` + `findings.rawStrokes`.
- **Status:** FIX if the file has colour tokens. REVIEW if all hits are inside illustrations or charts.
- **Template:** "{n} fills/strokes use raw hex, not colour variables"
- **Why:** Agents copy hex literally or snap it to a Tailwind default. A bound variable reaches the agent as a token name.

#### `colour.near-duplicates`
- **Source:** `usage.nearDuplicateColors`.
- **Status:** FIX.
- **Template:** "{n} near-identical shades: #6C5CE7 vs #6B5BE6 (ΔE 0.6)"
- **Why:** This is exactly the "shade is slightly off" bug. One of the pair gets used everywhere, or the two get used at random.

#### `colour.opacity`
- **Source:** `details.layerOpacity` on filled nodes, and raw fills with an `@%` alpha.
- **Status:** REVIEW.
- **Template:** "'Overlay' colour made with 40% layer opacity"
- **Why:** Layer opacity also fades children, and CSS `opacity` and `rgba()` give different results. Ask for an alpha token instead.

#### `colour.gradients`
- **Source:** `findings.rawGradients` + `details.gradients`.
- **Status:** REVIEW, or FIX if the same gradient is used 2 or more times without a style.
- **Template:** "Gradient on 'Hero bg' isn't a style: 135°, #7C5CFF 0% → #3B82F6 100%"
- **Why:** Gradient angle and stops are among the most commonly mis-built details.

#### `colour.palette`
- **Source:** the number of distinct colours in `usage.colors`.
- **Status:** REVIEW if there are more than 14 distinct solid colours on one screen (ignoring images).
- **Template:** "18 distinct colours on one screen"
- **Why:** A palette this large usually signals drift.

#### `colour.modes`
- **Source:** `tokens.collections` (more than one mode) plus `target[].explicitModes` and sibling frames.
- **Status:** REVIEW.
- **Template:** "Dark-mode tokens exist but no dark mock for this screen"
- **Why:** Without a dark mock, nobody has checked that the screen works in dark mode.

### spacing

#### `spacing.no-autolayout`
- **Source:** `findings.framesWithoutAutoLayout` + `findings.groupsAsContainers` (containers), or `findings.screensWithoutAutoLayout` (whole screens).
- **Status:** FIX for containers (cards, rows, lists, buttons). REVIEW for whole screens.
- **Template:** "{n} containers use absolute positioning, not auto layout"
- **Why:** Auto layout becomes flex or grid in code. Absolutely positioned layers become guessed margins or `position:absolute`.

#### `spacing.off-scale`
- **Source:** `findings.offScaleSpacing`.
- **Status:** FIX.
- **Template:** "{n} gaps/paddings off the {base}px scale: 'Card' padding 13"
- **Why:** The agent will round off-scale values, and it may round the wrong way.

#### `spacing.raw`
- **Source:** `findings.rawSpacing`.
- **Status:** REVIEW, and only if the file has spacing variables.
- **Template:** "Spacing not bound to tokens on {n} frames"
- **Why:** Unbound spacing reaches the agent as numbers with no link to the scale.

#### `spacing.fractional`
- **Source:** `findings.fractionalPositions` + `findings.fractionalSizes`.
- **Status:** REVIEW.
- **Template:** "{n} layers on half pixels: 'Divider' y 120.5"
- **Why:** Half-pixel positions cause blurry 1 px lines and off-by-one alignment in code.

#### `spacing.alignment`
- **Source:** screenshot.
- **Status:** FIX when a misalignment is clearly visible and you can name the layers.
- **Template:** "Left edges of 'Price' and 'Title' differ by ~2px (visual review)"

#### `spacing.rhythm`
- **Source:** screenshot plus `usage.spacing`.
- **Status:** REVIEW.
- **Template:** "Gaps between feed cards vary: 16 / 20 / 16"

#### `spacing.radii`
- **Source:** `findings.rawRadii` + `usage.radii`.
- **Status:** REVIEW.
- **Template:** "Similar cards use radii 10, 12 and 14"

### type

#### `type.raw-text`
- **Source:** `findings.rawText`.
- **Status:** FIX if the file has text styles.
- **Template:** "{n} text layers have no text style: 'Subtitle' Inter Medium/15/lh 22"
- **Why:** The agent picks the nearest default size, weight and line-height.

#### `type.mixed`
- **Source:** `findings.mixedTextStyles`.
- **Status:** REVIEW.
- **Template:** "Mixed styles inside one layer: 'Price ₹499/mo'"
- **Fix:** Split into separate layers, or annotate the span styles.

#### `type.fixed-boxes`
- **Source:** `findings.fixedTextBoxes`.
- **Status:** REVIEW.
- **Template:** "{n} fixed-height text boxes will clip longer content"
- **Fix:** Set the box to Auto height, or define truncation (max lines + ellipsis).

#### `type.small`
- **Source:** `findings.smallText`.
- **Status:** FIX if it's under 11 px on mobile. Otherwise REVIEW.
- **Template:** "{n} text layers under 12px: 'Meta' 10px"

#### `type.scale`
- **Source:** the number of distinct specs in `usage.type`.
- **Status:** REVIEW if there are more than 8.
- **Template:** "9 different text specs on one screen"

### components

#### `components.detached`
- **Source:** `findings.detachedInstances`.
- **Status:** FIX.
- **Template:** "{n} detached instances: 'Tab bar'"
- **Why:** Detached copies no longer update with the component, and the agent rebuilds them as one-offs.

#### `components.not-componentized`
- **Source:** `findings.interactiveFramesNotComponents`.
- **Status:** FIX.
- **Template:** "'Join button' is a plain frame, not a component"
- **Why:** Without a component to map to, the agent invents a new button every time.

#### `components.names`
- **Source:** `findings.defaultNames`.
- **Status:** REVIEW, or FIX if more than 25% of the containers have default names.
- **Template:** "{n} layers have default names (Frame 427, Rectangle 12)"
- **Why:** The MCP uses layer names for component and class names, and "Frame 427" tells the agent nothing.

#### `components.hidden`
- **Source:** `findings.hiddenLayers`.
- **Status:** REVIEW.
- **Template:** "{n} hidden layers. Delete them or annotate why they're kept."
- **Why:** Agents sometimes build hidden layers.

#### `components.icons`
- **Source:** `findings.iconsNotComponents`.
- **Status:** REVIEW.
- **Template:** "{n} icons are loose vectors, not icon components"

#### `components.missing-main`
- **Source:** `findings.missingMainComponent`.
- **Status:** FIX.
- **Template:** "{n} instances point to a deleted or unavailable component"

### states

#### `states.<component-slug>`
- **Source:** entries in `components[]` with `interactive: true`, checked against the required states for the platform.
- **Status:** FIX.
- **Template:** "'Button/Primary' has no hover, focus, pressed or disabled variant"
- **Required states:**
  - **web:** default, hover, focus, pressed/active, disabled. Inputs also need error and filled.
  - **ios/android:** default, pressed, disabled. Inputs also need focused, error and filled. Selectable items also need selected.

#### `states.screen`
- **Source:** sibling frame names plus the screenshot.
- **Status:** FIX for screens that load or list data; otherwise REVIEW.
- **Template:** "No empty, loading or error state for 'Community feed'"
- **How to check:** look for sibling frames named with *empty, loading, skeleton, error, offline, success* or *zero*.

#### `states.content`
- **Source:** screenshot.
- **Status:** REVIEW, and only when the screen shows dynamic content.
- **Template:** "Long names, 2-line titles and 5-digit counts not shown"

#### `states.focus`
- **Source:** screenshot.
- **Status:** REVIEW, web only, when the screen has forms.
- **Template:** "No visible focus style designed for form fields"

### motion

#### `motion.unspecified`
- **Source:** screenshot plus `details.motion`.
- **Status:** REVIEW.
- **Template:** "Toast entry/exit and skeleton shimmer have no motion spec"
- **When:** the UI implies motion (carousel, toast, sheet, skeleton, live indicator) but there's no prototype transition or annotation for it.

Motion that *is* specified becomes a developer VERIFY item (section 4).

### responsive

#### `responsive.breakpoints`
- **Source:** sibling widths plus `target[].w`.
- **Status:** REVIEW, web only.
- **Template:** "Only a 1440 frame. No 375 mobile layout."

#### `responsive.touch-targets`
- **Source:** `findings.smallTouchTargets`.
- **Status:** FIX.
- **Template:** "{n} tap targets under 44×44pt: 'Close icon' 24×24"
- **Minimums:** 44 pt on iOS, 48 dp on Android, 24 px on web (WCAG 2.2 AA).

#### `responsive.safe-areas`
- **Source:** screenshot.
- **Status:** REVIEW, mobile only.
- **Template:** "Bottom CTA sits inside the home-indicator area"

### a11y

#### `a11y.contrast`
- **Source:** `findings.lowContrast`.
- **Status:** FIX.
- **Template:** "{n} text layers fail AA contrast: 'Caption' 3.1:1 (#9AA0A6 on #FFFFFF)"
- **Fix:** Suggest the nearest token that passes, if the token list has one.

#### `a11y.contrast-unverified`
- **Source:** `contrast.unverified`.
- **Status:** REVIEW.
- **Template:** "Contrast not verifiable on {n} layers over images or gradients"

#### `a11y.colour-only`
- **Source:** screenshot.
- **Status:** REVIEW.
- **Template:** "Error state shown by red colour only"

### hygiene

#### `hygiene.ready-for-dev`
- **Source:** `target[].devStatus` (Figma only).
- **Status:** FIX if null; OK if `READY_FOR_DEV`.
- **Template:** "Frame not marked Ready for dev"
- **Why:** Developers only build from sections marked Ready for dev.

#### `hygiene.annotations`
- **Source:** `details.annotations` plus the number of VERIFY details.
- **Status:** REVIEW if there are no annotations but the developer section has 3 or more tricky details.
- **Template:** "No annotations. Add notes for corner smoothing, blur and motion."
- **Why:** Annotations show up in Dev Mode for the developer, where they actually look.

---

## 4. Developer verification items

Use owner `developer` and section id `dev`, titled "Verify in build". Every item has status `todo`.

These items must be **specific to this design**: values come from the token data and the audit's `details`. Only include an item when there is data for it. Order:

1. **`dev.build-input`**: how to feed the design to the agent.
   - Figma: "Build from node {id}: get_design_context + get_variable_defs. No screenshots-only builds. No raw hex/px (lint)."
   - Pencil: the same idea using its read tools.
2. **`dev.colours`**: "Colour tokens on this screen: {n}". Detail: `name #hex` pairs (up to 10, then "+n more").
3. **`dev.type`**: "Text styles: {n}". Detail: `style name: family weight/size/line-height/letter-spacing`.
4. **`dev.spacing`**: "Spacing values: 4 · 8 · 12 · 16 · 24 (all on the 4px scale)". List any space-between layouts.
5. **`dev.radii`**: the radii in use. Add corner smoothing if present: "'Card' 16px with 60% corner smoothing (iOS continuous corners; CSS has no equivalent, so agree a fallback)".
6. **`dev.shadows`**: exact shadow specs, e.g. "'Card' 0 8 24 0 #101828 @8%". Mention when there are multiple shadows on one layer.
7. **`dev.gradients`**: angle plus stops, for each gradient.
8. **`dev.effects`**: blurs, blend modes, layer opacity, masks and rotations. These are the "glass", "glow" and "overlay" details most often lost.
9. **`dev.strokes`**: stroke weight and alignment. Inside strokes match CSS `border` with `box-sizing: border-box`; centre and outside strokes change the size, so call them out. Also dashed strokes.
10. **`dev.text-behaviour`**: truncation (ellipsis, max lines), text case, decoration, letter-spacing in %.
11. **`dev.states`**: the states to implement per component, using the variant names from the file.
12. **`dev.motion`**: triggers, duration and easing from the prototype, e.g. "'Card' tap → push, smart animate 300 ms ease-out".
13. **`dev.layout`**: widths and breakpoints, fill vs hug behaviour, safe areas, sticky or fixed elements.
14. **`dev.images`**: aspect ratios and fit (Figma FILL = `object-fit: cover`, FIT = `contain`, CROP = a custom crop: export it or annotate).

Item text should read as a checkbox, for example: "Shadows match exactly: 2 specs". The values go in `detail`.

---

## 5. Sign-off section

Use owner `signoff`, section id `signoff`, titled "Sign-off". Every item is `todo`. Use up to 5 of these:

- **`signoff.overlay`**: "Designer overlays the build at {widths} px: spacing, colour and type match 1:1 (~15 min)"
- **`signoff.screens`**: "Dev attaches build screenshots at {widths} px + preview link to the ticket"
- **`signoff.lint`**: "Token lint passes: no raw colours or arbitrary values"
- **`signoff.link`**: "Ticket links to this exact node ({url}), not the whole file"
- **`signoff.gate`**: the gate sentence, phrased as a checkbox

---

## 6. Visual-review guide

Open the screenshot at full size and scan it in this order, writing down only what you can point to.

1. **Edges.** Do the left edges of stacked blocks line up? Are icons and their labels vertically centred? Do text baselines line up across columns?
2. **Rhythm.** Are the gaps between repeated items (cards, list rows, chips) the same? Are the paddings inside similar cards the same?
3. **Consistency.** Do similar elements have the same radius, shadow, border and icon size?
4. **Optical tweaks.** Things that are deliberately off (a play icon nudged right, overshooting round shapes) need an annotation, or the developer will "fix" them.
5. **Content.** Will long names, translations (Hindi/Hinglish text runs longer) or large numbers wrap or clip? Do images have a defined crop?
6. **Platform.** Is anything under the status bar, notch or home indicator? Are tap targets big enough? Is the keyboard case covered for forms?
7. **Implied states.** Do forms show error states? Do lists have an empty state? Do async screens have a loading state? Do toggles show selected?
8. **Feel.** List the details that carry the aesthetic: layered depth, glass or blur, gradients, grain or noise, overlaps, illustrations, motion cues. Each one needs an exact spec in the developer section. If you can't read the spec from the data, add a REVIEW item asking the designer to annotate it.

Don't estimate pixel values from the image when a canvas read can give you the real number. Mark screenshot-only findings "(visual review)".

---

## 7. Re-runs and the delta

If the audit returns `previous` (data from an earlier panel), save it to a file and pass it to `finalize --prev`. `finalize` then works out which keys are fixed, new or still open. The panel shows "Since last run: X fixed · Y new · Z still open".

For a key that was FIX or REVIEW last time and is clean now, add an OK item with the detail "Fixed since last run". Do this for at most 5 keys, so the designer sees their progress.

---

## 8. Good vs bad items

**Bad:** "Ensure consistent colours across the design."
**Good:**
- **Text:** "3 near-identical greys: #F5F5F5, #F4F4F5, #F2F2F2"
- **Detail:** "'Card bg', 'Input bg', 'Sheet bg'. Only #F4F4F5 is a token (color/surface/subtle)."
- **Fix:** "Bind all three to color/surface/subtle."

**Bad:** "Check spacing."
**Good:**
- **Text:** "'Post card' padding 13/15 is off the 4px scale"
- **Fix:** "Set padding to 12/16 (space/3, space/4)."

**Bad:** "Add states."
**Good:**
- **Text:** "'Join' button has no pressed or disabled variant"
- **Detail:** "Used 3× on this screen; only State=Default exists."
- **Fix:** "Add State=Pressed and State=Disabled variants."

**Bad (developer):** "Implement shadows correctly."
**Good (developer):**
- **Text:** "Shadows match exactly: 2 specs"
- **Detail:** "'Card' 0 8 24 0 #101828 @8% · 'FAB' 0 4 12 0 #7C5CFF @35% + 0 1 2 0 #000 @10%"
