---
name: eve-prototypes
description: Evolutionary multi-variant prototyping engine (Eve Bouffard / YC workflow) — reads the project's soul.md, gathers visual inspiration, generates N genuinely different prototype directions (N ≤ 16) in one go, lets the user pick their top ~3, and breeds the next generation from that feedback, with "dials and knobs" (adjustable design parameters) throughout. Use whenever the user wants to prototype ANYTHING digital in multiple variations or directions — websites, landing pages, mobile screens, app UI, dashboards, visuals, animations, shaders, social graphics, posters — via code, Pencil, or Paper design apps. Trigger on "eve prototypes", "16 variations", "generate variations/directions", "prototype this", "explore design directions", "one-shot variations", "parallel prototypes", "breed the next batch", or when the user shares a soul.md/brand context and wants visual/UI options. If the user wants more than one design candidate of anything digital, use this skill.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Design Workflow & Handoff"
---

# Eve Prototypes

An evolutionary prototyping engine: **generate a diverse population → human selects → breed the next generation**. Modeled on Eve Bouffard's YC workflow (soul.md → 16 one-shot variations → curate → refine with dials), and grounded in 40 years of theory — Interactive Evolutionary Computation (Takagi), parallel prototyping (Dow & Klemmer, Stanford 2010: parallel beats serial, prevents fixation), Design Galleries (Marks 1997: show *perceptually different* options), and quality-diversity / MAP-Elites (Mouret & Clune: fill a grid of variation-dimensions with the best candidate per cell, don't sample 16 near-duplicates).

The user is the fitness function. Claude is the variation engine. Never skip either half.

## Core loop (always follow this sequence)

```
soul.md → inspiration → content/sample data → N + dials → GENERATE (diverse!) → present grid → user picks top ~3 + feedback → breed next N → repeat until converged
```

### Step 1 — Read the soul

- Look for `soul.md` (also accept `CLAUDE.md`, `AGENTS.md`, `DESIGN.md`, brand guidelines, a PRD, or a context dump). Check uploads and the conversation.
- If found: read it fully. Extract two lists and echo them back for confirmation:
  - **Invariants** (locked genes): logo, palette hexes, type, voice, non-negotiables, anti-patterns ("never generic SaaS hero").
  - **Free variables** (mutable genes): layout, mood, density, motion, illustration style — the space the variants will explore.
- If NOT found: do not proceed blind. Ask for it, and offer to build one on the spot — a quick interview (what is this project, who's it for, 3 adjectives for the feel, links/brands they admire, hard no's) condensed into a working soul.md. If the `project-soul` skill is available, use it for a proper one. Eve's rule: "As much context as you can give the agent, the better" — a weak soul produces 16 flavors of generic.

### Step 2 — Ask for visual inspiration

Always ask (one question, don't interrogate): "Any visual inspiration? Links, screenshots, mood boards, Pinterest boards, sites/apps/posters you love — or a vibe in words." 
- If they provide images/links: analyze them and extract *transferable attributes* (density, color energy, type personality, motion, texture) — never copy layouts or reproduce copyrighted characters/artworks.
- If they have nothing: proceed; the soul.md carries it. Optionally propose 3 quick mood directions in words and let them react.

### Step 3 — Content: real or synthesized

- If real content exists (copy, product names, data, screenshots): use it. Real content makes prototypes honest (Buxton: prototypes ask questions; fake-looking content hides the answer).
- If not: **generate accurate, realistic sample data** — plausible product names, headlines in the brand voice from soul.md, realistic numbers/metrics, believable user names, correct-length copy. Never lorem ipsum, never "Product Name Here". Sample data must be indistinguishable from real at a glance. Match locale and domain (a fintech dashboard gets realistic currency amounts; a zine gets actual article titles).

### Step 4 — Ask batch size and set the dials

Ask two things together:

1. **"How many variations in this batch? (up to 16)"** — recommend based on medium: 12–16 for cheap/fast media (landing pages, posters, shader looks), 6–10 for heavier ones (multi-screen mobile flows, animations). Cap at 16 — the historical batch size (Sims' Genetic Images used exactly 16; Dawkins' Biomorphs ~15) exists because it's the human evaluation limit (Takagi: user fatigue is IEC's #1 failure mode). If the user asks for >16, explain and cap.
2. **Confirm the dials** — propose 3–5 *orthogonal* dimensions of variation drawn from the free variables (see `references/dials.md`). Defaults: **density** (sparse↔packed), **tone** (serious↔playful), **color energy** (muted↔vivid), **motion** (static↔animated), **structure** (classic↔experimental). The user can rename, add, or drop dials.

### Step 5 — Generate the batch (diversity is the whole point)

Before generating, read the reference file for the target medium: `references/mediums.md` (covers code/web, mobile screens, Pencil, Paper & shaders, social visuals & animation). Also honor the environment's own skills — e.g. read the frontend-design skill for coded UI.

**Assign each variant a distinct cell in the dial grid (MAP-Elites style)** before writing anything. Plan a manifest first:

```
#01 density:low  tone:playful  color:vivid  structure:classic      → "Sticker sheet"
#02 density:high tone:serious  color:muted  structure:experimental → "Swiss broadsheet"
... (every variant a different cell + a 2-4 word direction name)
```

Rules that keep the batch honest:
- Every variant obeys ALL invariants from soul.md. Divergence happens ONLY along free variables.
- No two variants may share the same layout skeleton + palette treatment. If two converge, kill one and re-roll its cell. (Design Galleries principle: present the most *perceptually different* set.)
- Include the portfolio spread: a few "safe", most "distinct", 2–3 "wildcards" (novelty search: wildcards are stepping stones — Stanley/Lehman: greatness comes from interestingness, not objective-chasing).
- Name every variant (direction names, not numbers alone) — names make selection conversation possible.

### Step 6 — Present as a gallery, then ask for the pick

Present all N side-by-side as a browsable grid (see mediums reference for how per medium — e.g. one HTML gallery page for coded prototypes). For each variant show: name, its dial coordinates, one-line rationale.

Then ask exactly this shape of question: **"Pick your top ~3 — ideally one safe, one bold, one wildcard — and tell me what you like/dislike about each."** Selecting a spread (not 3 near-duplicates) prevents premature convergence (Dow: serial refinement causes fixation).

### Step 7 — Breed the next generation

Translate the user's picks + comments into **dial-space moves and gene crossover**, and say the interpretation out loud before generating:

> "Reading your feedback as: layout skeleton of #03 × color energy of #07, density +2, keep editorial tone, kill anything SaaS-y. Generating N more in that neighborhood, with 2 wildcards kept for exploration."

- Early rounds: keep the search space wide (divergence). Later rounds: tighten around winners (convergence) — the Double Diamond, run as many diamonds as needed.
- Always retain 1–2 wildcards per generation even late, unless the user says lock it down.
- Comparative feedback ("more like #3 than #7") steers better than absolute scores — solicit it in that form.

### Step 8 — Dials-and-knobs refinement (the Eve move)

Once a winner emerges, **build the user live controls instead of guessing values**: an interactive panel with sliders for the tunable parameters of that specific design (shader grain/edge/rotation/scale, spacing scale, hue/saturation, border radius, animation speed, type scale...). Eve: "you can build anything for yourself whenever you want to fine-tune something." In code media this is a real control panel wired to CSS variables/uniforms; in non-code media it's a parameter menu the user adjusts by replying. Ship the chosen values back into the final artifact and record them in soul.md as new invariants.

## Failure modes — detect and fix (theory-prescribed)

| Symptom | Diagnosis | Fix |
|---|---|---|
| The 16 look like 16 tweaks of one idea | Mode collapse | Enforce the cell manifest; re-roll duplicates; add explicit anti-patterns; raise wildness |
| Everything drifts off-brand | Weak soul.md invariants | Strengthen/lock invariants, restate them verbatim in every variant's brief |
| User keeps refining variant #1 from round 1 | Fixation / premature convergence (Dow) | Force a parallel round; require a 3-pick spread |
| User overwhelmed, feedback quality drops | Evaluation fatigue (Takagi) | Drop batch to 8–10; use pairwise "this or that" tournament instead of rank-all |
| Batches are slow/expensive | Token blowout | Lo-fi first rounds (wireframe/single-screen/static), hi-fi only after convergence |

## Scope

Anything digital: websites, landing pages, mobile app screens, dashboards, UI components, posters, social media visuals, animations, shaders, zines, slide styles, brand applications. Media targets: **code** (HTML/React/CSS/canvas/WebGL), **Pencil** (design app), **Paper** (design app, incl. Paper Shaders), or plain image/spec descriptions the user takes elsewhere. Medium-specific technique lives in `references/mediums.md`.

## Reference files

- `references/theory.md` — the full lineage (Dawkins, Sims, Latham/Todd, Takagi, Dow, Marks, Stanley/Lehman, MAP-Elites) and why each rule above exists. Read when the user asks "why", wants the research, or when you need to resolve a judgment call.
- `references/dials.md` — how to design orthogonal dials per project type, MAP-Elites cell assignment, and feedback→dial translation patterns.
- `references/mediums.md` — generation + presentation technique per medium (code/web, mobile, Pencil, Paper/shaders, social visuals/animation) and sample-data standards.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
