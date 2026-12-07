---
name: flat-illustration-prompter
description: "Turns an idea plus a colour scheme into a production-ready image-gen prompt for flat vector / SaaS-style illustration — the Corporate Memphis, unDraw-blue, monoline, duotone and isometric dialects used across software. Use WHENEVER the user wants an illustration prompt or art in this style: 'write me a prompt for Nano Banana / Gemini / GPT Image', 'I need art for my empty state / 404 / hero / onboarding / blog', 'make an image of X in flat vector style', 'illustration in these brand colours', or when they share a reference illustration and want more like it. Also for feature graphics, docs and changelog spot art, app-store screenshots, and icon or spot-illustration SETS that must stay consistent. Trigger it even when they only say 'make me an image of…' and mention a product, a palette, or a hex code — the art direction, palette lock, model-specific prompt shaping and run settings are the whole value. Not for photorealism, 3D, logos (use paul-rand-art) or full identity systems (use brand-builder-v2)."
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Brand Identity & Art Direction"
---

# Flat Illustration Prompter

Turn `idea + colour scheme` into a prompt that produces a **usable design asset**, not a pretty picture.

The gap this skill closes: image models are tuned for photorealism. Left alone they will add soft shadows, ambient occlusion, rim light, gradient fills and a faint 3D sheen to anything — which is exactly what makes AI "flat" illustration look cheap and unusable next to a real unDraw or Storyset asset. Getting genuine flatness requires *actively fighting* the model's defaults, and the official prompting guides (which teach lighting design and camera control) push in the wrong direction here.

So this skill does three things stock prompting doesn't: it **art-directs first** (finds the one idea before any styling), it **locks the palette by role and coverage** (not just a list of hexes), and it **writes a different prompt shape per model**, because Gemini and GPT Image want opposite things.

## Pipeline

```
1 INTAKE     idea, use case, palette, model, format — infer what you can, ask only what changes the output
2 ANCHOR     find the ONE organizing idea; refuse the generic metaphor
3 DIALECT    pick the visual dialect and lock its spec sheet
4 PALETTE    assign colours to roles with coverage percentages
5 BUILD      write the prompt(s) — model-shaped, with the rendering law
6 SHIP       run settings + a 3-step iteration ladder + the route to a usable file
```

Never skip 2. A prompt with no anchor produces the generic result the user could have gotten themselves.

## 1 — Intake

Infer aggressively from what the user gave you. Ask **at most two** questions, and only when the answer changes the output. Missing information is not a reason to stall — state your assumption inline and produce the prompt.

| Need | Infer it from | Only ask if |
|---|---|---|
| Use case | "empty state", "hero", "blog" in their phrasing | genuinely unclear AND it changes composition |
| Dialect | uploaded reference images, or the brand they mention | no reference and the idea suits several |
| Palette | hexes given, brand named, or reference image | none of the above (then propose one, don't ask) |
| Model | "Gemini"/"Nano Banana"/"GPT"/"ChatGPT" in their words | not stated → **write both**, don't ask |
| Aspect | use case implies it (hero=16:9, empty state=1:1, app=4:5) | rarely |

If a reference image is attached, read it and name its dialect explicitly before writing anything. If the user gives hexes without roles, assign the roles yourself and say so.

## 2 — Anchor: the one idea

Before any visual choice, answer: **what single concrete thing carries this idea?**

Software concepts are abstract, which is why this genre drowns in interchangeable metaphor. The move that separates good from generic is picking a *specific, physical, slightly unexpected* object or action and letting everything else serve it.

**Refuse these on sight** — they are the category's dead vocabulary:

> **Objects:** lightbulb = idea · shield = security · rocket = launch/growth · puzzle pieces = integration · handshake = partnership · gears = process · magnifying glass = search · trophy = success · piggy bank = savings
>
> **Compositions** (these fail more often than the objects, because they look like art direction): a crowd of featureless silhouettes facing a screen · a person dwarfed by a giant phone/laptop/monitor · figures arranged in a symmetrical row facing the viewer · a blank browser window or empty UI card as the hero element · a single figure centred with arms raised

**The empty-container rule.** No focal element may be blank. If a screen, card, window, chart or document appears in the composition, name what is *on* it, specifically. A blank rectangle is the model telling you it had nothing to draw — and it will happily make that blank rectangle the largest object in the frame.

When one shows up in your first instinct, discard it and ask: *what does this actually look like when it happens to a real person?* "Automating invoice reminders" isn't a robot at a desk — it's a stack of envelopes walking themselves out the door while the person does something else entirely.

Then apply the **expectations-plus-one** rule (Paula Scher's core decision): read what this audience already expects from this category, reflect enough of it to stay legible, then exceed it by exactly one controlled step. One surprise, not five. If you can't name (a) the baseline expectation and (b) your single deviation, you have a style guess, not a direction.

State the anchor in one line in your output. It justifies every later choice.

## 3 — Dialect

Read `references/style-dialects.md` and pick ONE. Never blend two — mixing dialects inside one product is the single most common reason a set looks amateur.

Quick map:

| Dialect | Reads as | Use when |
|---|---|---|
| **SaaS Blue** | navy line + white fill + one blue, floating UI fragments | B2B product, docs, empty states — the safe default |
| **Pastel Memphis** | rubber limbs, no faces, candy palette | consumer, community, social, playful brands |
| **Monoline Duotone** | uniform black line, one colour, big white | editorial, blog headers, dev-facing content |
| **Ink Mass** | near-black silhouette figures, pale UI plane behind | dashboards, data, enterprise, "serious but modern" |
| **Geometric Flat** | shapes-first, figure optional, hard-edged | abstract concepts, icons, infra, security |
| **Isometric Flat** | 2.5D scene on a 30° grid | "how it works", architecture, infra explainers |

The dialect's spec sheet (stroke weight, face treatment, proportion rules, shadow law, background) goes into the prompt verbatim. That spec sheet is what makes a *set* look like a set.

## 4 — Palette lock

A list of hexes is not a colour scheme. Assign **roles** and **coverage**, because coverage is what actually determines whether the result looks designed.

| Role | What it does | Target coverage |
|---|---|---|
| **PAPER** | the background field | 45–65% |
| **INK** | outlines, hair, shoes, the darkest mass — the structure | 10–20% |
| **PRIMARY** | the brand hero colour, on the largest garment/object | 15–25% |
| **TINT** | a pale wash of PRIMARY, for secondary fills | 8–15% |
| **ACCENT** | one high-energy pop, the thing the eye lands on | ≤5% |
| *(SKIN)* | only if figures are present | — |

### The value law — the one that actually breaks images

Coverage is not contrast. Five colours can each hit their coverage target and still be the same lightness, which produces a flat murky field where nothing separates from anything. **This is the single most common way an otherwise correct prompt fails**, and it fails silently — the palette looks fine as swatches and dies as an image.

Non-negotiable:

- The palette must occupy **at least three clearly separated lightness bands**: light (85–100% L), mid (35–65% L), dark (5–25% L). If every colour lands in one band, the palette is broken — rebuild it before writing a prompt.
- **The subject must differ from its immediate background by at least 40 points of lightness.** A dark figure needs a light plane behind it; a light figure needs a dark one. Adjacency is what matters, not global palette range.
- **INK and PAPER must sit at opposite ends.** They are the structural pair. If both are dark or both are light, the illustration has no skeleton.
- Run the **greyscale test** in your head before you write the prompt: convert the palette to grey. If two roles collapse into the same tone, they will collapse in the image.

Put the requirement into the prompt itself, not just into your palette choice:

> "The figures read as a clearly darker mass against a distinctly lighter background — a viewer squinting at a thumbnail must be able to separate the subject from the background instantly."

Rules that matter:

- **Manage the dominant note.** Too much of one colour and the eye stops seeing it. If PRIMARY exceeds ~30% the image goes muddy — pull it back and let PAPER carry the area.
- **ACCENT appears exactly once**, on the element that *is* the idea. If the accent is on three things, it's not an accent.
- **Give every hex a plain-language name too** — "deep navy `#0F2B46`", not `#0F2B46` alone. Models parse language more reliably than hex strings.
- **Hex is approximate, always.** No current model hits an exact hex; measured deviation is real and visible. Treat the generated colours as a first pass and plan to correct them (see `references/palettes.md` for the swatch-card technique and the recolour route).
- If the user gave no palette, propose one built from their product or brand and show it as a table. Don't ask them to supply one.

Skin tone is a real decision, not a default: **naturalistic** (a stated range of tones) or **non-representational** (single flat tone from the palette, the Alegria convention). Pick one, say which, and never leave it unstated — unstated means the model defaults to a homogenous cast.

## 5 — Build the prompt

### The rendering law — include this every time

This block is what forces actual flatness. Adapt the specifics to the dialect, but never omit it:

> Every colour area is a single flat fill of one solid colour. No gradients, no blends, no soft shadows, no drop shadows, no ambient occlusion, no rim light, no specular highlights, no glow, no bloom, no soft or feathered edges, no texture, grain, paper or brush marks, no lens blur or depth of field, no decorative sparkles, stars or floating dots. Every edge is hard and crisp. Where a shadow is needed it is a discrete darker shape of the same hue with a hard edge. Line weight is uniform throughout. Pure flat 2D — no perspective foreshortening, no volumetric rendering. This is a vector artwork exported flat, not a photograph or a 3D render.

Two supporting moves:

- **Declare the artefact, not the scene.** "A vector illustration file" beats "an image of". It sets the mode.
- **Never use photographic vocabulary** — no lens, no lighting setup, no golden hour, no camera angle, no depth of field. Standard prompting guides recommend all of these; here they actively summon the 3D sheen you're trying to kill.

### Model-shaped output

The two model families reward opposite prompt shapes. Write for the one the user named; write **both** if they didn't.

**Gemini (Nano Banana Pro / Nano Banana 2)** — narrative prose, positive framing:
- Open with a strong verb ("Create…", "Illustrate…").
- Follow the documented order: **Subject → Action → Location/context → Composition → Style**.
- Google's guidance is to describe what you *want*, not what you don't. So convert exclusions into positive statements: not "no gradients" but "every fill is one solid uncut colour". Keep a short hard-constraint tail only for the things that resist positive phrasing.
- Wrap any literal in-image text in quotes and name the type style.

**GPT Image 2** — labelled segments, explicit constraints:
- Order: **scene/background → subject → key details → constraints**.
- State the intended use ("this is an empty-state illustration for a web app") — it sets the polish mode.
- Use short labelled blocks, not one long paragraph.
- End with an explicit exclusion list. GPT Image responds well to stated negatives; this is where "no gradients, no shadows, no watermark, no text" belongs.

Full parameter reference, sizes, transparency behaviour and failure-mode fixes: `references/model-playbook.md`. Read it before writing run settings — the details change and some are counterintuitive (notably: transparent background support differs by model version).

### Framing and subject scale

Models default to placing a small subject in a large empty field, which reads as an unfinished slide. State both:

- **How much of the frame the subject occupies** — "the group fills roughly 60% of the frame height" — or you get a floating vignette.
- **Where the composition breaks symmetry.** Centred and balanced is inert. Push off-axis unless the use case demands centring (icons, empty states).
- **Match aspect to use.** Ultra-wide crops (21:9) make subject scale collapse; only use them when the asset is genuinely a banner.

### Pre-flight — run this before writing any prompt

Six checks. Any failure means fix the direction, not the wording. This gate exists because the guidance above is skippable under pressure and these six failures are the ones that produce unusable output.

1. **Value** — do the palette roles land in ≥3 separated lightness bands, and does the subject differ from its adjacent background by ≥40 points of lightness?
2. **Squint** — imagine the image at thumbnail size. Can you still name the subject? If it becomes a grey smear, go back to the palette.
3. **Empty container** — is any focal element a blank screen, card, window or document? Name its contents or remove it.
4. **Cliché** — is the anchor or the composition on the blacklist in step 2?
5. **Rendering law** — is the full block present, verbatim, including the no-glow and no-gradient clauses?
6. **Accent** — does it appear on exactly one element?

### Output format — always use this shape

```
## Direction
[Anchor in one line. Dialect + why. The one controlled deviation.]

## Palette lock
| Role | Colour | Hex | Goes on | Coverage |

## Prompt — [model]
[the prompt, copy-paste clean, in a code block]

## Run settings
[model id · size · aspect · quality · n · any params]

## Iteration ladder
1. [single-change follow-up]
2. [single-change follow-up]
3. [single-change follow-up]

## To a usable asset
[route to SVG / transparent PNG / recoloured file — 2 lines]
```

Put each prompt in its own code block so it copies cleanly. Don't pad prompts with adjectives that carry no decision — every clause should remove ambiguity for the model. Long is fine (GPT image models accept very long prompts); *vague* is not.

## 6 — Ship

**Iteration beats overloading.** Give three follow-ups that each change exactly ONE variable, in this priority order: (1) composition, (2) palette allocation, (3) detail density. Both model families handle conversational single-change edits far better than a rewritten mega-prompt, and single changes tell you what actually caused the difference.

**Sets need an anchor image.** For a consistent series (icon set, onboarding sequence, empty-state family), generate ONE hero asset first, approve it, then use it as a reference image for every sibling with an explicit role instruction: *"Image 1 is the style reference — match its palette, line weight, proportion system and shape language exactly; change only the subject to X."* Never generate a set from text alone; it will drift.

**Raster in, vector out.** These models emit PNG, not SVG. If the user needs a real design asset, say so and route them: generate flat with a limited palette and a plain background → trace to SVG (Illustrator Image Trace, Figma plugin, or a vectoriser) → merge near-identical colour shades down to the actual palette → recolour to exact hex. Flat, limited-palette art traces cleanly; anything with gradients posterises into garbage. If they need true native vector, name Recraft as the alternative.

## Worked example

**User:** "Empty state for when a team has no automations set up yet. Our brand blue is #2C6FD1. Nano Banana."

**Output:**

> ## Direction
> **Anchor:** the work doing itself while nobody watches — a stack of envelopes filing themselves into a slot, the desk chair empty and still spinning.
> **Dialect:** SaaS Blue — it's an in-product empty state, so legibility beats personality.
> **The one step past baseline:** no person in frame. Every automation illustration in this category shows a smiling human supervising a robot; the absence *is* the product promise, and an empty chair reads faster than a happy operator.
>
> ## Palette lock
> | Role | Colour | Hex | Goes on | Coverage |
> |---|---|---|---|---|
> | Paper | soft white | `#FFFFFF` | background field | ~58% |
> | Ink | deep navy | `#0F2B46` | all outlines, chair frame | ~15% |
> | Primary | confident mid-blue | `#2C6FD1` | envelope stack, slot panel | ~20% |
> | Tint | pale sky | `#CFE2F7` | desk surface, back panel | ~5% |
> | Accent | warm amber | `#F2A93B` | the single envelope mid-air, nothing else | ~2% |
>
> ## Prompt — Nano Banana Pro
> ```
> Create a flat vector illustration for an in-product empty state in a web app.
>
> Subject and action: a neat stack of envelopes on a desk, with one envelope
> lifted mid-air on its own path toward a wall-mounted slot panel. Beside the
> desk, an empty office chair turned slightly away, still. No people anywhere
> in the image.
>
> Composition: landscape, the desk and chair grouped left of centre, the slot
> panel upper right, generous empty space between them. Off-centre and
> asymmetric. Elements overlap but never recede.
>
> Style: flat vector illustration in a clean B2B SaaS style — uniform deep-navy
> outlines with rounded caps, predominantly white fills, solid colour on the
> largest masses only. No scene, no horizon, no ground line. A single flat
> background field.
>
> Colour — every fill comes from exactly these five:
> - background field: soft white #FFFFFF (about 58% of the canvas)
> - outlines and chair frame: deep navy #0F2B46 (about 15%)
> - envelope stack and slot panel: confident mid-blue #2C6FD1 (about 20%)
> - desk surface and back panel: pale sky #CFE2F7 (about 5%)
> - the single airborne envelope: warm amber #F2A93B, on that one element only
>
> Rendering: every colour area is one solid uncut fill. Line weight is uniform
> across every element. Where separation is needed it comes from overlap and
> from a discrete darker shape with a hard edge. Pure flat 2D vector artwork
> exported flat.
> ```
>
> ## Run settings
> `gemini-3-pro-image` · 2K · 16:9 · no reference images on the first pass
>
> ## Iteration ladder
> 1. "Move the slot panel further right and open up more empty space in the centre. Keep everything else identical."
> 2. "Reduce the mid-blue coverage — make the slot panel white with navy outline, keep the envelope stack blue."
> 3. "Remove two envelopes from the stack. Fewer objects, same composition."
>
> ## To a usable asset
> Trace to SVG, merge shades to the five palette colours, set exact hex in Figma. Then it's themeable and ships at any size.
>
> ## The Read
> **Anchor:** work happening in an empty room.
> **The deviation:** removing the human — one step, and it's safe because the desk and chair still carry the workplace context.
> **Patterns applied:** Scher's expectations-plus-one on the absent figure; Harper's minimal realism on the prop budget (three object groups, not eight).
> **Watch for:** the model adding a soft contact shadow under the envelope stack. If it appears, follow up with "the envelope stack sits directly on the desk with no shadow of any kind."

Note what's doing the work: the anchor is specific and slightly unexpected, the palette is allocated rather than listed, the rendering law is present, and every iteration step changes exactly one thing.

## Calibration

| Ask | Give |
|---|---|
| "quick prompt for X" | Direction (2 lines) + one prompt + settings. No table, no ladder. |
| A single considered asset | Full output format, one model unless they didn't name one. |
| A set or a system | Full output + the spec sheet as a reusable style block + the anchor-image workflow. |

## The Read — close every substantial output with this

Four short lines, no padding:
- **Anchor** — the one idea, restated.
- **The deviation** — what you pushed one step past the category baseline, and why it's safe.
- **Patterns applied** — attributed (e.g. "Scher's expectations-plus-one"; "Harper's minimal realism on the prop reduction").
- **Watch for** — the single most likely failure in this specific generation, and the fix.

## Reference files

- `references/style-dialects.md` — spec sheets for all six dialects (stroke, palette count, face and proportion rules, shadow law, background, props), each with the master lineage behind it and a ready-to-paste style block. Read before step 3, always.
- `references/model-playbook.md` — current model IDs, sizes, aspect ratios, quality settings, transparency behaviour, reference-image limits, a failure-mode → fix table, and the vectorisation pipeline. Read before writing run settings.
- `references/palettes.md` — the swatch-card technique for colour fidelity, ready-made scheme templates by product category, dark-mode variants, and accessibility checks. Read when the user supplies no palette or when colour fidelity is critical.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
