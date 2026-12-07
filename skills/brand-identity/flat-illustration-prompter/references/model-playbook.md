# Model Playbook

Current as of **August 2026**. Model line-ups move fast — if something here contradicts what the user reports seeing, trust the user and web-search the current docs before insisting.

**Contents**
1. [Which model for what](#which-model-for-what)
2. [Gemini — Nano Banana](#gemini--nano-banana)
3. [OpenAI — GPT Image](#openai--gpt-image)
4. [Prompt shape by family](#prompt-shape-by-family)
5. [Failure modes → fixes](#failure-modes--fixes)
6. [Consistency across a set](#consistency-across-a-set)
7. [Raster to usable asset](#raster-to-usable-asset)

---

## Which model for what

| Job | Reach for |
|---|---|
| Flat illustration, general | Either. Gemini for speed and conversational iteration; GPT Image for instruction-following on complex layouts |
| Illustration containing legible text | GPT Image — text rendering is its consistently reported strength |
| Reference-driven set consistency | Nano Banana Pro — accepts many reference images and handles explicit role assignment well |
| Diagram or infographic grounded in real facts | Nano Banana (web-search grounded) or GPT Image at high quality |
| True editable SVG out of the box | Neither — name **Recraft** as the alternative; it's the mainstream model with native vector output |
| Big batches, cheap exploration | GPT Image at `quality="low"`, or the mini tier |

Neither family is deterministic on precise spatial layout. If exact placement matters, generate the pieces and compose in Figma.

## Gemini — Nano Banana

**Models.** *Nano Banana Pro* = Gemini 3 Pro Image (`gemini-3-pro-image`), the reasoning-heavy option for complex scenes and asset production. *Nano Banana 2* = Gemini 3.1 Flash Image, faster, tuned for editing and style transfer. A Flash-Lite tier exists for volume.

**Specs.**
- Resolutions: 1K, 2K, 4K (Flash adds 512px)
- Aspect ratios: 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9 — Flash preview adds extreme 1:4, 4:1, 1:8, 8:1
- Reference images: up to 14 in a single prompt (png, jpeg, webp, heic, heif)
- Outputs carry a SynthID watermark and C2PA Content Credentials — relevant if the user is shipping brand assets and cares about provenance metadata
- Web-search grounding available, so it can generate from live real-world information

**Documented prompting rules.**
1. Be specific — concrete detail on subject and composition.
2. **Use positive framing** — describe what you want, not what you don't ("empty street", not "no cars"). This is the big divergence from GPT Image.
3. Start the prompt with a strong verb naming the operation ("Create…", "Illustrate…", "Redraw…").
4. Iterate conversationally with small follow-ups.
5. Text: wrap literals in quotes, name the font/type style. A useful trick — settle the wording in conversation first, *then* ask for the image containing it.

**Generation formula:** `[Subject] + [Action] + [Location/context] + [Composition] + [Style]`
**With references:** `[Reference images] + [Relationship instruction] + [New scenario]`

⚠️ The official guide's "prompt like a creative director" section teaches lighting design, camera bodies, lenses and film stock. **All of that is counterproductive for flat illustration** — it pulls the model toward photographic rendering. Skip it entirely here.

## OpenAI — GPT Image

**Models.** `gpt-image-2` is the current recommended default (strongest quality and editing). `gpt-image-1.5` and `gpt-image-1` remain for backward compatibility. `gpt-image-1-mini` is the cost/throughput tier. Consumer-facing name for the current model is ChatGPT Images 2.0.

**Specs.**
- `quality`: `low` | `medium` | `high`. Low is genuinely usable for flat work and much faster; go `high` for small text and dense diagrams.
- `input_fidelity`: disabled on `gpt-image-2` (output is high fidelity by default); available on the older models.
- `size` on `gpt-image-2`: any resolution meeting all of — max edge under 3840px, both edges a multiple of 16, long:short ratio no greater than 3:1, total pixels between 655,360 and 8,294,400. Above 2560×1440 is experimental.
- Common sizes: `1024x1024` (square default), `1024x1536` (portrait), `1536x1024` (landscape), `1536x864` (deck), `2560x1440` (2K, reliability ceiling).
- Prompt length: up to 32,000 characters. Long prompts are fine.
- `n`: generate multiple variants in one call — useful for exploring composition.

**⚠️ Transparency.** `gpt-image-2` does **not** support `background: "transparent"` — the request errors. Use `opaque` or `auto` and remove the background downstream, or use `gpt-image-1`/`1.5` if API-level transparency matters. For flat illustration this is a minor problem: generate on a plain flat background and cut it out cleanly, since flat art isolates far more easily than photoreal art.

**Documented prompting rules.**
1. Consistent order: **background/scene → subject → key details → constraints.**
2. **Include the intended use** ("this is an empty-state illustration for a web app") — it sets the mode and polish level.
3. Use short labelled segments or line breaks for complex requests, not one long paragraph.
4. State exclusions and invariants explicitly — "no watermark", "no extra text", "no logos". Negatives work here.
5. For edits: "change only X" + "keep everything else the same", and **repeat the preserve-list on every iteration** to stop drift.
6. Text: literals in quotes or ALL CAPS, specify typography as a constraint, spell tricky words letter by letter.
7. Multi-image: reference each input by index and role ("Image 1: style reference… Image 2: subject…").
8. Iterate with small single-change follow-ups rather than rewriting.

## Prompt shape by family

Same brief, two shapes:

**Gemini —**
```
Create a flat vector illustration of [subject] [action], for use as [use case].

Composition: [framing, placement, negative space]
Style: [dialect style block]
Colour: [role-mapped palette in plain language + hex]
Rendering: every colour area is one solid uncut fill; shadows, where present,
are discrete darker shapes with hard edges; line weight uniform throughout;
pure flat 2D artwork exported as vector.
Background: a single flat field of [colour].
```

**GPT Image —**
```
Intended use: [empty state / hero / blog header] illustration for [product type].

BACKGROUND: [single flat field, colour]
SUBJECT: [figure/object, pose, action]
DETAILS: [props, arrangement, negative space]
STYLE: [dialect style block]
COLOUR: [role-mapped palette, plain-language names + hex]
CONSTRAINTS: flat vector artwork only. No gradients, no blends, no drop shadows,
no ambient occlusion, no rim light, no specular highlights, no glow, no texture
or grain, no lens blur, no 3D rendering, no perspective foreshortening.
No text, no watermark, no logos. Uniform line weight throughout.
```

## Failure modes → fixes

| Symptom | Cause | Fix |
|---|---|---|
| **Everything one murky tone; subject and background merge** | Palette has no value structure — all roles in one lightness band | The value law: rebuild across 3 separated bands, 40+ point gap between subject and its adjacent background. Add the squint clause to the prompt |
| **Dark shapes on a dark field** | Dark scheme applied by dimming everything | Retire INK, promote LIGHT; render the subject in the light band. Never use Ink Mass on a dark background |
| **Soft glowing edges on flat shapes** | Any gradient permission anywhere leaks across the whole image | Add "no glow, no bloom, no soft or feathered edges, every edge hard and crisp" to the law. Permit zero gradients |
| **The hero element is a blank rectangle** | A screen/card/window was named without contents | Name specifically what is on it, or remove it |
| **Small subject floating in a big empty field** | Subject scale unstated | State frame occupancy ("fills ~60% of frame height") and break symmetry |
| Soft shadows / faint 3D sheen | Model's photoreal default | Add the full rendering law; remove every photographic word; say "vector artwork exported flat, not a render" |
| Gradients appear anyway | "Flat" alone is too weak a signal | Name it per-area: "each shape is filled with ONE uncut colour"; for GPT, list gradients in the exclusion block |
| Colours drift from the palette | Models approximate hex; they don't sample it | Give plain-language names alongside hex; attach a swatch card as a reference image with an explicit role instruction; correct after (see `palettes.md`) |
| Faces look uncanny | Model renders detail where the dialect wants none | Specify "featureless" / "turned away" / "profile with no facial features" explicitly |
| Hands are wrong | Classic failure, worse at small scale | Mitten-simplify by instruction, or crop/occlude hands, or pose them holding an object |
| Set members don't match | Generated from text alone | Anchor-image workflow (below) |
| Composition ignores placement | Neither family is deterministic on layout | Generate elements separately, compose in Figma; or use `n` and pick |
| Decorative sparkles, dots, bokeh | Model's "make it feel designed" reflex | Explicitly exclude; for Gemini phrase positively: "the surrounding space is empty flat colour" |
| Text garbled | Small type, complex layout | Prefer GPT Image; quotes + ALL CAPS; `quality="high"`; or leave text out and set it in Figma — usually the right call for design assets |
| Isometric drifts to perspective | Perspective is the default | Restate "true 30° axonometric, no vanishing point, no convergence" in the constraints |

## Consistency across a set

1. Generate ONE hero asset. Iterate until it's genuinely right — everything downstream inherits it.
2. Extract its spec into a reusable style block (dialect + palette roles + line weight + proportion rules + prop budget).
3. For each sibling, pass the hero as a reference image with explicit role assignment: *"Image 1 is the style reference. Match its palette, line weight, proportion system, face treatment and shape language exactly. Change only the subject to [X]."*
4. Repeat the preserve-list every time — drift compounds silently across a series.
5. Nano Banana Pro handles distinct reference roles (style vs subject vs palette) well; when passing several, label each one's job or the model blends them.

## Raster to usable asset

Both families output raster. For a real design asset:

1. **Generate for traceability:** limited palette, plain flat background, no gradients, no texture. Flat art traces cleanly; anything with soft rendering posterises into hundreds of near-identical shades.
2. **Trace to SVG:** Illustrator Image Trace, a Figma vectorise plugin, Inkscape, or a dedicated vectoriser.
3. **Merge shades:** collapse near-identical colours down to the actual palette count. This is the single biggest quality win and makes the file editable.
4. **Recolour to exact hex** in Figma/Illustrator — this is where colour fidelity is finally *solved* rather than approximated.
5. **Optimise** (SVGO) before shipping; set fills to tokens if it's going into a themed product.
6. Alternative: **Recraft** for native SVG output if the user would rather skip tracing.

Tell the user this route rather than implying the model returns a vector — it's the difference between a nice picture and a shippable asset.
