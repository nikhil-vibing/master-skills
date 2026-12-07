# Critique Rubric and Loop

Score every screen, or the whole product, before and after the transformation. There are 10 dimensions, each scored 0–2, for a maximum of **20**.

- **0:** default or broken. No decision was made, or it fails users.
- **1:** acceptable. Competent, but you could swap it into any product.
- **2:** intentional and right. A clear choice that fits this product and platform.

Scores are a floor measure, not a taste verdict. An independent test of an audit-style skill moved a design from 13 to 18 out of 20, yet still missed brand consistency, proper nouns, information organization and emphasis intent. Always pair the score with the human judgment calls from Step 8.

## The 10 dimensions

| # | Dimension | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | **Intent and distinctiveness** | No discernible direction; template look | Coherent but generic | A named direction drawn from the subject's world; one memorable element |
| 2 | **Hierarchy and layout** | Everything equal weight; no clear primary action | Readable, but competing emphases | One primary action per screen; obvious reading order; grouping carries the structure |
| 3 | **Platform conventions** | Web patterns in an app, or broken navigation, safe areas or back gesture | Mostly native, with some custom oddities | Native navigation, sheets, headers and gestures; feels at home on the OS or browser |
| 4 | **Typography** | Default font as the voice; sizes sprawl; scaling disabled | Consistent but bland scale | Deliberate families and roles; a real scale; line length and scaling respected |
| 5 | **Color** | Purple gradients, palette sprawl, or decorative color | Tidy but meaningless palette | Semantic roles; accent marks action; light and dark both designed |
| 6 | **Spacing, shape and components** | Flat rhythm, one radius, cards everywhere, custom widgets | Consistent but monotonous | Scale-based rhythm; radius by role; native or library components where they fit |
| 7 | **Content and copy** | Placeholders, clichés, vague CTAs | Plain but inconsistent | Real content; consistent action names; direct errors; empty states that invite action |
| 8 | **States and feedback** | Missing loading, empty or error states; no pressed state; spinner blink | Some states present | All four states; pressed feedback everywhere; optimistic or inline progress |
| 9 | **Motion** | Scattered entrances, bounce, or decorative loops | Minimal, but no intent | Purposeful motion answering actions; one orchestrated moment; Reduce Motion honored |
| 10 | **Accessibility** | Contrast failures, scaling disabled, unlabeled icon buttons, no focus | Partial | AA contrast; scaling works at the largest size; labels, roles and focus complete |

### Reporting format

```
Score: 11/20 → 18/20
Intent 0→2 · Hierarchy 1→2 · Platform 1→2 · Type 1→2 · Color 0→2
Spacing/shape 1→2 · Copy 1→2 · States 2→2 · Motion 2→1 · A11y 2→1
Biggest gains: color (purple wash → semantic accent), intent (named direction)
Watch: motion — record-button pulse needs a Reduce Motion variant
```

## Severity (for individual findings)

- **H (high):** blocks or harms users (accessibility failures, broken navigation, missing error state on submit, content under the home indicator), or dominates the first impression (purple gradient hero, emoji icons).
- **M (medium):** a visible repeated pattern that makes it read as generic.
- **L (low):** polish.

## The critique loop

Run at most 3 rounds per screen:

1. **Capture.**
   - Web or mockup: `python scripts/snap.py <target> --out after/ --dark`.
   - Native: simulator or emulator screenshots, where the environment allows.
   - With neither, render an HTML mockup at 390×844 and capture that.
2. **Look.** Actually view the images. Check them against:
   - this rubric
   - the SKILL.md quick checklist
   - the platform checklist (`mobile-native.md` or `web.md`)
   - DESIGN.md
3. **List violations** in the diagnosis-table format, highest severity first.
4. **Fix them**, one batch per round.
5. **Rescan.** Run `python scripts/slop_scan.py <changed paths>` and recapture.
6. **Stop** when no H items remain, or after round 3. Report whatever is left instead of looping forever.

## Edge-case sweep (before calling it done)

- [ ] Light **and** dark mode.
- [ ] Largest Dynamic Type / font scale (and 200% browser zoom on web).
- [ ] Narrow width: 320 px web, or iPhone SE / small Android.
- [ ] Long strings: names, titles, translations (German runs ~30% longer), large numbers.
- [ ] Empty data, a single item, and many items.
- [ ] Loading, error, and offline.
- [ ] Reduce Motion on.
- [ ] RTL layout, if the product ships to RTL locales.
- [ ] Keyboard open (mobile forms), and keyboard-only navigation (web).

## Self-critique prompts (ask of every screen)

- What is the one thing this screen is for? Is that the most prominent element?
- If I removed the logo, could this be any other app? If so, where should the product's character live?
- Which element is the "one bold thing"? Is everything else quiet enough to let it land?
- Is any element only decoration? Cut it, or make it carry information.
- Would a native iOS or Android user feel anything is "off"? What exactly?
- Which choices here did I make, and which did the model's defaults make?
