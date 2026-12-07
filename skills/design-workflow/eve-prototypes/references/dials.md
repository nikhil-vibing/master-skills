# Dials & Knobs — designing dimensions of variation

Use this file when: proposing dials in Step 4, planning the cell manifest in Step 5, translating user feedback into moves in Step 7, or building the live control panel in Step 8.

## What a dial is

A dial is one **orthogonal, human-legible axis of variation** — a direction in design space the user can push. Dials are the axes of a MAP-Elites map: the batch fills distinct cells of the grid the dials define. Two dials are orthogonal if moving one doesn't force the other (density and color energy are orthogonal; "minimal" and "whitespace" are not — that's one dial twice).

Rules:
- **3–5 dials per project.** Fewer → not enough spread; more → cells outnumber the batch and the map goes sparse and unreadable.
- Each dial gets 2–4 named notches, not continuous mush: `density: airy | balanced | packed`.
- Dials operate ONLY on soul.md free variables. Invariants are never dials.
- Name dials in the user's language, and let them rename/add/drop before generating.

## Dial menus by project type (starting points, not scripture)

**Websites / landing pages:** density (airy↔packed) · tone (corporate↔playful) · color energy (muted↔vivid) · structure (classic hero-grid↔editorial/experimental) · motion (static↔animated) · type personality (neutral↔expressive)

**Mobile screens / app UI:** information density · navigation feel (standard patterns↔novel) · warmth (utilitarian↔friendly) · visual weight (flat↔dimensional/tactile) · chrome (minimal↔rich)

**Dashboards / data UI:** density · number prominence (ambient↔hero metrics) · color role (semantic-only↔expressive) · texture (flat↔layered) · formality

**Posters / social visuals:** composition (grid↔chaos) · type scale drama (quiet↔shouting) · color energy · texture (clean↔grain/print artifacts) · era reference (contemporary↔retro)

**Animations / motion:** tempo (slow↔snappy) · easing character (mechanical↔organic) · amplitude (subtle↔theatrical) · continuity (cuts↔morphs)

**Shaders / generative looks:** grain amount · edge character (soft↔hard/dithered) · rotation/flow speed · scale/frequency · palette temperature · turbulence. (These map 1:1 to real uniforms — expose them as actual sliders in Step 8, exactly Eve's grain/edge/rotation/scale modal.)

## Cell assignment (the manifest)

Before generating anything, write the manifest: every variant gets a distinct cell + a direction name.

Good manifest properties:
- **Coverage over clustering**: spread across the map's corners and edges, not bunched in the middle. Guarantee the extremes are represented (at least one max-density, one min-density, etc.).
- **Portfolio spread**: ~20% safe (cells near the soul's obvious center), ~60% distinct, ~15–20% wildcards (deliberately weird cells or one broken-rule variant — novelty-search stepping stones).
- Direction names are 2–4 evocative words ("Swiss broadsheet", "Sticker sheet", "Terminal noir") — names carry the selection conversation.

Example (N=8, dials: density/tone/color):
```
#1 Quiet Authority      airy·serious·muted        (safe)
#2 Newsprint Rush       packed·serious·muted      (distinct)
#3 Sticker Sheet        balanced·playful·vivid    (distinct)
#4 Neon Ledger          packed·serious·vivid      (distinct)
#5 Kindergarten Grid    airy·playful·vivid        (distinct)
#6 Beige Manifesto      balanced·serious·muted    (safe)
#7 Static Broadcast     packed·playful·muted      (wildcard)
#8 One Giant Word       airy·playful·muted        (wildcard)
```

## Translating feedback into moves (Step 7 grammar)

User language → operation:
- "I like #3 and #4" → **crossover**: identify which genes each pick carries (skeleton, palette treatment, type, texture) and combine explicitly. Say the combination out loud.
- "#3 but calmer" → **dial move**: color energy −1 or motion −1; ask which if ambiguous by offering both as next-gen cells.
- "none of these" → **map escape**: current dials don't span the problem. Ask what's missing, add/replace a dial, regenerate wide.
- "love the vibe, hate the layout" → **gene lock**: freeze palette/tone genes as temp-invariants, vary only structure next round.
- Vague positivity ("nice!") → force a choice: pairwise "this or that" tournament (also the fatigue fallback).

Next-generation composition after picks: ~60% of the batch in the neighborhood of the picks (crossovers + one-notch dial moves), ~20% two-notch pushes past the favorite ("you liked vivid; here's *louder*"), ~20% wildcards retained. Shrink wildcard share only when the user says "lock it in."

## Step 8 control panels

Once a winner exists, expose its tunable parameters as live controls rather than guessing values:
- **Code media**: real panel — range sliders wired to CSS custom properties / animation params / shader uniforms, with a "copy current values" readout. Keep it under ~8 controls.
- **Non-code media**: a numbered parameter menu ("1 grain: 0–100 [now 40] …") the user adjusts by replying; regenerate on each change.
- When the user settles, write the chosen values into soul.md as new invariants so future batches inherit them.
