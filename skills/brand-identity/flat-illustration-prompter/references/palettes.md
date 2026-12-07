# Palettes — Colour Architecture and Fidelity

**Contents**
1. [Getting colours to actually land](#getting-colours-to-actually-land)
2. [Writing the palette into a prompt](#writing-the-palette-into-a-prompt)
3. [Ready-made schemes](#ready-made-schemes)
4. [Building a scheme from a brand colour](#building-a-scheme-from-a-brand-colour)
5. [Skin tone](#skin-tone)
6. [Dark mode](#dark-mode)
7. [Accessibility](#accessibility)

---

## Getting colours to actually land

**The honest position:** no current image model reproduces an exact hex. They approximate. Measured studies of colour-code adherence find real, perceptible deviation between a requested hex and the average colour actually rendered. Treat generated colour as a first pass, never as final brand colour.

Three levers, in increasing order of reliability:

**1. Hex + plain-language name (weakest, always do it).**
Models parse language more reliably than hex strings, and the two together outperform either alone. Write `deep navy #0F2B46`, never `#0F2B46` on its own. Pick the name carefully — "dusty rose", "electric lime", "warm charcoal" each steer differently.

**2. Swatch-card reference image (much stronger).**
Build a simple image of labelled colour blocks — one block per palette role, hex printed on each — and pass it as a reference with an explicit role instruction:

> "Image 1 is a colour swatch card. Sample every fill in the illustration from this card only. Use no colour that does not appear on it. The block labelled PRIMARY goes on [element]; the block labelled ACCENT goes on [element] and nowhere else."

Nano Banana Pro accepts up to 14 reference images and handles role-labelled references well; GPT Image supports multi-image input with indexed roles. This is the highest-leverage colour technique available at generation time and worth the two minutes it takes to make the card.

**3. Post-generation recolour (definitive).**
Trace to SVG → merge near-identical shades to the true palette count → set exact hex in Figma or Illustrator. This is where brand colour is actually *solved*. Everything before it is steering.

If the user needs exact brand colour and only has one shot, tell them plainly that step 3 is required — it's a two-minute job and it beats twenty regenerations.

## Writing the palette into a prompt

Never dump a list of hexes. Assign each colour a role, an element, and a coverage share — coverage is what makes the difference between "designed" and "coloured in".

```
COLOUR — use only these five, and no others:
- Background field: warm off-white #F7F5F0 (roughly 55% of the canvas)
- Ink (outlines, hair, shoes): deep navy #12263A (roughly 15%)
- Primary (the figure's jacket and the largest UI panel): confident mid-blue #2C6FD1 (roughly 20%)
- Tint (secondary panels and the chair): pale sky #CFE0F7 (roughly 8%)
- Accent (the single alert marker, and nothing else): warm amber #F2A93B (under 3%)
```

Rules:
- **ACCENT appears exactly once.** If it's on three elements it isn't an accent — it's a second primary, and the composition loses its focal point.
- **Cap PRIMARY around 30%.** Beyond that the eye stops registering it and the image goes muddy. Let PAPER carry the area instead.
- **State what the palette excludes** when it matters: "no greens, no purples anywhere in the image." Models freely invent a sixth colour otherwise.
- For Gemini, phrase the exclusion positively where you can — "every fill comes from the five colours listed" reads better than "no other colours".

## Ready-made schemes

Use when the user gives no palette. Present as a table and say you're proposing, not asking.

| Scheme | Paper | Ink | Primary | Tint | Accent | Fits |
|---|---|---|---|---|---|---|
| **Product Navy** | `#FFFFFF` | `#0F2B46` | `#1E6FD9` | `#CFE2F7` | `#FF7A4D` | B2B SaaS, dev tools, docs |
| **Warm Paper** | `#F7F3EC` | `#2A2620` | `#E2643C` | `#F5D9C4` | `#2F6B5E` | Community, education, editorial |
| **Mint Ledger** | `#F4FBF8` | `#123A32` | `#1FA97F` | `#C9EFE0` | `#F2C14E` | Fintech, health, sustainability |
| **Ink & Ice** | `#FBFCFE` | `#0B1220` | `#5B8DEF` | `#DCE8FB` | `#B8C4D6` | Enterprise, dashboards, infra |
| **Candy Soft** | `#FFF8F3` | `#3A2E4A` | `#8B7BE8` | `#F7C9DC` | `#57CFC4` | Consumer, social, creator products |
| **Mono Pop** | `#FFFFFF` | `#000000` | `#2F6BFF` | — | `#000000` masses | Blog headers, dev content, editorial |

`Mono Pop` intentionally runs three colours — the Monoline Duotone dialect breaks if you add a fourth.

## Building a scheme from a brand colour

Given one brand hex:

1. **PRIMARY** = the brand colour, unmodified.
2. **TINT** = same hue, lightness raised to roughly 85–92%, saturation dropped by about half. It must sit quietly under the primary, not compete.
3. **INK** = same hue pushed to very low lightness (10–18%) with saturation kept — a *hued* dark, not black. This is what makes a palette feel authored; pure `#000000` in a coloured system reads as a default.
4. **PAPER** = white, or the brand hue at ~97% lightness and very low saturation for warmth.
5. **ACCENT** = roughly opposite on the wheel, or a warm pop if the brand is cool. Its only job is to be findable.

Check: squint at the five. If two of them merge, the scheme has four colours, not five — rebuild the one that collapsed.

## Skin tone

An explicit decision, never a default. Unstated means the model produces a homogenous cast.

- **Naturalistic:** name the range — "a range of skin tones across the figures, from deep brown to light olive." For a single figure, name one specifically, or the model defaults.
- **Non-representational:** one flat palette colour for all figures — the Alegria convention. Genuinely useful for avoiding a cast, but be aware of the standing critique that it stages inclusivity rather than depicting it. It's a legitimate choice; make it knowingly.
- **Never** leave a multi-figure scene unspecified.

## Dark mode / dark schemes

**The failure this section exists to prevent:** asked for a dark scheme, the model makes *everything* dark — dark background, dark subject, dark props — and produces an unreadable murk. Dark mode is not "lower the lightness of every colour." It is a **role inversion**.

- **The INK role is retired.** In a dark scheme there is no dark structural colour, because the background already occupies that band. Replace INK with **LIGHT**: outlines, hair, hard edges and the darkest-mass elements all become the *lightest* colours in the palette.
- **The subject goes light.** On a dark field the figure must be rendered in the light or mid band. A dark silhouette on a dark ground is the single most common dark-scheme failure — this is exactly why the Ink Mass dialect is forbidden on dark backgrounds.
- **PAPER** becomes a deep *hued* dark (`#0E1520`-ish), never pure black. Pure black flattens everything above it.
- **PRIMARY** usually needs raising 10–15% in lightness; a mid-blue that sings on white goes muddy on dark.
- **ACCENT** usually needs slight desaturation, or it vibrates against the dark field.
- **Restate the value gap in the prompt**, explicitly: *"the figures are rendered in pale colours that stand out sharply against the dark background — high contrast between subject and background, never dark shapes on a dark field."*
- Generate dark mode as a **separate pass with its own palette block**. Asking a model to "make it dark mode" just dims everything uniformly, which is the bug.
- If the asset ships as SVG with tokenised fills, one traced file can serve both themes — that's the argument for the vector route.

**Dark-scheme role table** (note LIGHT replacing INK):

| Role | Dark-scheme value | Example |
|---|---|---|
| PAPER | deep hued dark, 8–15% L | `#0E1520` |
| LIGHT *(was INK)* | 88–97% L | `#F2F6FA` |
| PRIMARY | 55–70% L | `#5B8DEF` |
| TINT | 25–35% L | `#1E3050` |
| ACCENT | 60–72% L, slightly desaturated | `#E8A55C` |

## Accessibility

- Illustration is usually **decorative** — mark it so (`alt=""` / `aria-hidden`) so screen readers skip it. If it carries meaning the surrounding copy doesn't (a diagram, an error explainer), it needs real alt text.
- Don't let colour alone carry state. If an illustration distinguishes error from success only by red vs green, add a shape difference.
- Keep meaningful elements above ~3:1 contrast against their background — decorative shapes can go lower.
- Test the palette in greyscale. If the composition collapses, the value structure is wrong regardless of the hues.
- Check metaphors for cultural legibility: gestures, hand signs, currency symbols and idioms don't travel.
