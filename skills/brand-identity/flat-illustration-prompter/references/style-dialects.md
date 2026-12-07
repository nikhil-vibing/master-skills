# Style Dialects — Spec Sheets

Six dialects of flat vector illustration used in software. Pick ONE per project and hold it. Each spec sheet is written to be pasted near-verbatim into a prompt.

**Contents**
1. [SaaS Blue](#1-saas-blue) — the B2B default
2. [Pastel Memphis](#2-pastel-memphis) — Alegria / Corporate Memphis
3. [Monoline Duotone](#3-monoline-duotone) — editorial
4. [Ink Mass](#4-ink-mass) — dark-figure enterprise
5. [Geometric Flat](#5-geometric-flat) — shapes-first
6. [Isometric Flat](#6-isometric-flat) — 2.5D explainer
7. [Master lineage](#master-lineage) — who to steal from and what for
8. [Cross-dialect anti-patterns](#cross-dialect-anti-patterns)

---

## 1 — SaaS Blue

The unDraw/Storyset dialect. The most-used illustration language in B2B software; safe, legible, endlessly recolourable. Reads as competent and calm.

| Attribute | Spec |
|---|---|
| Line | Dark navy outline, uniform ~2–3px at 1000px canvas, rounded caps and joins |
| Fill | Mostly white/paper inside outlines; colour used selectively on large masses |
| Palette count | 4–5: paper, navy ink, one mid-blue, one pale blue tint, optional accent |
| Faces | Minimal — a suggestion of features, or profile with no eyes; never detailed |
| Proportions | Slightly stylised but plausible; ~7 heads tall; hands simplified to mittens or 4 fingers |
| Hair | Solid ink mass, single silhouette shape, no strands |
| Shadow | None, or a single flat mid-tone shape on the ground with a hard edge |
| Background | Flat single colour or pure white; no scene, no horizon |
| Props | Floating UI fragments — code blocks, bar charts, checklists, cursors, warning triangles — arranged around the figure with generous negative space, connected by thin straight lines and small dots where useful |
| Depth | None. Objects overlap; they do not recede |

**Style block:**
> Flat vector illustration in the clean B2B SaaS style: uniform dark-navy outlines with rounded caps, predominantly white fills, selective solid colour on the largest masses. Figure with simplified features and mitten-simplified hands. Solid single-shape hair. Abstract UI fragments float in the surrounding negative space, connected by thin straight connector lines with small filled dots at the ends. No scene, no horizon, no ground — a single flat background field.

---

## 2 — Pastel Memphis

Corporate Memphis proper, descended from Alegria. Warm, informal, deliberately non-specific about who the people are. Now reads slightly of 2019–2021, so use it knowingly — it suits community and consumer products and looks dated on enterprise.

| Attribute | Spec |
|---|---|
| Line | Either none (shapes only) or a thin dark contour at ~1.5px — pick one and hold it |
| Fill | Every element a solid flat colour; colour blocks do the work outlines would |
| Palette count | 5–6, candy-adjacent: dusty pink, periwinkle, mint, cream, one deep tone for grounding |
| Faces | Featureless or near-featureless: a dot of an eye and a line of a smile at most |
| Proportions | Deliberately wrong — small head, long rubbery limbs, elongated hands, ~9–10 heads tall, joints implied not drawn |
| Skin | Non-representational: lavender, teal, terracotta — a palette colour, not a skin colour |
| Shadow | None |
| Background | Large cropped geometric shapes — arcs, quarter-circles, wide bands — bleeding off-canvas behind the figure |
| Props | Few and oversized; the figure interacts with one big object rather than many small ones |
| Energy | Figures are always mid-action, off-balance, floating, or leaning |

**Style block:**
> Flat vector illustration in the Corporate Memphis / Alegria style: solid colour shapes with no outlines, figures with deliberately exaggerated proportions — small head, long rubbery limbs, oversized simplified hands — and featureless or near-featureless faces. Non-representational skin in a flat palette colour. Large cropped geometric shapes (arcs and wide bands) bleed off the edges behind the figure. The figure is caught mid-action and slightly off-balance. Every area is one flat uncut colour.

---

## 3 — Monoline Duotone

Thin uniform black line, one colour, lots of white. The most editorially confident of the six and the hardest to make look cheap — because the line does all the work, weak drawing has nowhere to hide. Excellent for blog headers and dev-facing content.

| Attribute | Spec |
|---|---|
| Line | Uniform pure-black stroke, thin (~1.5–2px at 1000px), consistent on *everything* including background furniture |
| Fill | White by default; one saturated colour on 2–3 chosen masses; solid black on 1–2 (shoes, hair) |
| Palette count | 3: black, white, one colour. A fourth is a mistake |
| Faces | Line-drawn, minimal, often turned away or eyes closed |
| Proportions | Naturalistic-ish, relaxed posture; hands drawn properly, not mittened |
| Shadow | None — depth comes from overlap and line only |
| Background | White. Furniture and environment drawn in the same hairline stroke, unfilled |
| Props | Real objects (desk, chair, plant, laptop) rendered in outline; the colour picks out only what matters |
| Signature | Solid black masses used sparingly as visual anchors against all that white |

**Style block:**
> Flat monoline vector illustration: uniform thin pure-black stroke on every element including background furniture, predominantly white fills, one saturated accent colour used on only two or three masses, and solid black used sparingly on one or two elements as visual anchors. Naturalistic relaxed proportions with properly drawn hands. Depth comes only from overlap and line — no shading of any kind. White background, environment drawn in outline only.

---

## 4 — Ink Mass

Figures rendered as near-black silhouette masses against pale UI planes. Reads serious, modern, slightly cinematic. The dialect for data, dashboards and enterprise where Pastel Memphis would undercut the product.

> ⚠️ **Hard precondition — this dialect requires a pale background.** The entire effect is a dark mass against a light plane. On a dark or mid-tone background it collapses into an unreadable murk: dark figures on a dark field with nothing separating them. **If the brief calls for a dark background, do not use Ink Mass** — invert to light figures on dark (see the dark-scheme rules in `palettes.md`) or choose Monoline Duotone instead. This is the most-failed dialect of the six and this is why.

| Attribute | Spec |
|---|---|
| Line | Minimal or none — form is carried by filled silhouette, with thin white cut-lines to separate limbs |
| Fill | Figure: near-black or deep navy solid. Environment: pale blues, near-white |
| Palette count | 4: near-black, pale blue, mid blue, white |
| Value gap | **Mandatory** — figure and background must differ by 60+ points of lightness. State it in the prompt |
| Faces | Usually turned away, three-quarter-back, or reduced to a profile edge |
| Proportions | Solid, grounded, weighty — the opposite of Memphis rubber |
| Shadow | None on the figure; environment planes may use one flat tint step with a hard edge |
| Background | A large pale-blue rounded rectangle acting as a UI plane, with abstract dashboard elements inside at low but visible contrast — **never blank** |
| Props | Floating geometric primitives — cubes, spheres, cones — as spatial punctuation, in the mid band |
| Gradients | **None.** An earlier version of this spec permitted a subtle gradient on background primitives; in practice the model spreads it across every shape and produces soft glowing edges. Flat fills only |

**Style block:**
> Flat vector illustration with the figure rendered as a solid near-black silhouette mass, limbs separated by thin white cut-lines, no facial detail, seen from behind or three-quarter-back. The figure sits against a large pale, near-white UI plane — the value contrast between the dark figure and the light plane is extreme and immediate. Abstract dashboard elements inside the plane are visible, not blank. A few floating geometric primitives punctuate the surrounding space. Solid weighty proportions. Flat fills throughout with hard edges and no gradients.

---

## 5 — Geometric Flat

Shapes first, figure optional or reduced to one among many elements. The most abstract dialect and the best answer for concepts that resist literal depiction — encryption, sync, routing, permissions.

| Attribute | Spec |
|---|---|
| Line | None; hard shape edges only |
| Fill | Solid, high contrast between adjacent shapes |
| Palette count | 3–4, high contrast, one dominant |
| Construction | Built from circles, rectangles, triangles and arcs on an implied grid; every shape reads as a primitive |
| Faces | Usually absent — figures reduced to a circle head and a trapezoid body, or omitted |
| Shadow | None. Overlap and colour-step only |
| Background | Single flat field; occasionally a half-field colour split |
| Signature | Negative space is an active element — the gaps between shapes carry meaning |
| Danger | Slides into "abstract wallpaper" if the anchor is weak. Only use when the idea is genuinely structural |

**Style block:**
> Flat geometric vector illustration built entirely from primitive shapes — circles, rectangles, triangles, arcs — on an implied grid, with no outlines and hard shape edges. High contrast between adjacent solid fills. Negative space is used actively as part of the composition. Any figure is reduced to primitive geometry. Single flat background field.

---

## 6 — Isometric Flat

2.5D scenes on a fixed axonometric grid. The "how it works" dialect: infrastructure, integrations, architecture. Costlier to iterate because errors in projection are obvious.

| Attribute | Spec |
|---|---|
| Projection | True isometric — 30° from horizontal on both axes, **no vanishing point, no perspective convergence**. Say this explicitly; models default to perspective |
| Line | None, or a fine darker outline on major volumes |
| Fill | Each face of a volume gets its own flat tint: top lightest, left mid, right darkest — three steps of the same hue, hard edges, no gradient |
| Palette count | 4 base hues × 3 tint steps each |
| Shadow | Flat parallelogram shapes on the ground plane, offset consistently in one direction |
| Background | Flat field or a subtle grid; no environment |
| Props | Server racks, cards, screens, boxes, conveyors, pipes — modular objects that stack |
| Failure | Mixed projection angles within one scene. Restate the 30° rule in the constraints block |

**Style block:**
> Flat isometric vector illustration on a true 30° axonometric grid with no perspective convergence and no vanishing point. Each volume face is a distinct flat tint of the same hue — top lightest, left mid, right darkest — with hard edges and no gradients. Flat parallelogram ground shadows offset consistently in a single direction. Modular stackable objects. Flat background field.

---

## Master lineage

Attribution earns its place when it teaches. Pull one or two per output, never a roll-call.

| Master | What they solved | Steal this |
|---|---|---|
| **Charley Harper** | Reducing a complex living subject to flat geometry without losing its identity. Called it *minimal realism* — "I don't count the feathers in the wings, I just count the wings." | The reduction test: cut detail until one more cut would break recognition, then stop |
| **A. M. Cassandre** | Poster-scale legibility; image and type as one geometric system | Build the whole composition from a few large forms that read at a glance, at a distance |
| **Saul Bass** | One symbolic idea per frame, cut-paper flatness, torn/hard edges | Commit to a single mnemonic device; resist adding a second idea |
| **Mary Blair** | Colour as the carrier of emotion rather than description | Choose palette from feeling, not from what things "are" — a purple table is fine |
| **Malika Favre** | Bold flat colour and positive/negative space doing the drawing | Let the background colour cut *into* the figure; make the gaps do work |
| **Christoph Niemann** | Conceptual reduction — the idea is the drawing, not the rendering | If it needs a caption to land, the anchor is wrong |
| **Xoana Herrera / Buck (Alegria)** | A system replicable by many hands at global scale; characters defined by *action* | Define the figure by what it's doing, not what it looks like — that's what makes a set cohere |
| **Pablo Stanley (Humaaans)** | Modularity: figures as swappable parts | For sets, design a parts kit (poses, heads, props) rather than N illustrations |
| **Paula Scher** | Expectations-plus-one; scale matched to where the thing actually lives | Read the baseline, exceed it by exactly one step, and check the size it'll be seen at |

Three quality determinants, in order of how much they give away: **line weight, palette, shape language.** Amateur work is nearly always inconsistent in one of the three.

## Cross-dialect anti-patterns

- **Mixing two dialects in one product.** The most common and most visible mistake. Outlined figures next to outline-free ones; monoline props on a Memphis figure.
- **The metaphor pile.** Three concepts stacked in one frame — a rocket *and* a lightbulb *and* a chart. One idea.
- **Detail creep across a set.** Illustration #1 has four props, #6 has fifteen. Set a prop budget in the spec block and hold it.
- **Unmanaged dominant colour.** Everything the brand blue, so nothing reads. Cap PRIMARY at ~30% coverage.
- **Faces that try.** A rendered face in a flat system pulls all attention and instantly looks wrong. Minimal, turned away, or none.
- **Decorative sparkles.** Small four-point stars and floating dots added "for energy" — the fastest way to look like a 2020 template. Only if they carry meaning.
- **Symmetry by default.** Centred, balanced, inert. Push the composition off-axis unless the use case demands centring (icons, empty states).
