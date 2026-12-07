# Mediums — how to generate & present per target medium

Use this file when: about to generate a batch (Step 5) or present it (Step 6). Pick the section for the target medium. If the user hasn't named a medium, infer from the artifact type (landing page → code/web; Instagram visual → social; "animated background" → shader) and confirm in one line.

## Universal rules (all media)

- **Lo-fi early, hi-fi late.** Round 1 optimizes for spread-per-token: one screen, one poster frame, one shader look each — not full multi-page builds. Full fidelity comes after convergence (round 2–3). This is the token-blowout defense and Buxton's "sketches are cheap" in practice.
- **One gallery, side by side.** Selection requires simultaneous comparison (Design Galleries). Never present variants one-per-message.
- **Every variant labeled**: name + dial coordinates + one-line rationale.
- **Respect environment skills**: if a frontend-design, brand/art-direction, or platform skill is available and relevant, read it before generating — this skill supplies the loop; those supply the craft.

## Sample-data standards (when real content is missing)

Generate data a stakeholder would believe is real:
- Copy in the soul.md voice, correct lengths (headlines 4–8 words, subheads ~12–18, CTAs 2–4).
- Realistic proper nouns (people, companies, product names) fitting the locale; realistic numbers with correct units/currency and plausible magnitudes/distributions (a SaaS MRR chart doesn't go up in a straight line).
- Domain-true details: fintech gets ISO dates and masked account numbers; a zine gets actual-sounding article titles and bylines; fitness app gets believable workout stats.
- Never lorem ipsum, never `[Placeholder]`, never obviously fake ("John Doe", "Acme Corp" — unless the brand is literally playful about it).
- Keep sample data **identical across all variants** in a batch — content constant, design varying — so selection judges design, not copy.

## Code / Web (websites, landing pages, dashboards, UI components)

- Generate each variant as a self-contained HTML file (inline CSS/JS) or React component. Shared invariant layer first (CSS custom properties for the soul palette/type — the "genes"), then per-variant divergence on top.
- **Presentation: build ONE gallery page** — a grid of the N variants as scaled-down live iframes (or screenshots) with name/dials/rationale under each, click to open full-size. This is the 16-screen arc of Sims' *Genetic Images* in a single file. Add trivial triage: a ★ toggle per card and a "copy my picks" button (Eve explicitly recommends building a tiny bookmarking/rating tool for sorting variants).
- Round 1 scope: hero + one representative section per variant. Winner gets the full page/flow build.
- Step 8 panel: real `<input type="range">` sliders wired to CSS variables / uniforms with a live values readout.

## Mobile screens / app UI

- Render each variant inside a device-frame div (390×844 default) on the same gallery grid; 2–3 key screens max per variant in round 1, single hero screen if N is large.
- Diverge on navigation feel, density, warmth, visual weight (see dials.md menu); keep platform conventions (tap targets, safe areas, thumb reach) as implicit invariants unless the soul says break them.
- If a mobile-design skill is available in the environment, read it for craft judgment.

## Pencil (design app)

- Target: produce variants as artifacts Pencil can consume — clean component-structured HTML/CSS or SVG frames per variant, organized one frame per direction, named with the direction name, plus a written per-variant spec (layout logic, palette tokens, type ramp) so the user can rebuild or import them in Pencil.
- If a Pencil integration/MCP is connected, create the frames/variants directly through it (one page or section per direction, batch-named). Otherwise deliver the frames as files + specs and say they're Pencil-ready.
- Keep every variant on identical artboard sizes so the app-side gallery reads as a grid.

## Paper (design app) & shaders

- Paper's territory is animated/graphic looks — Eve used Paper Shaders for animated backgrounds and built grain/edge/rotation/scale controls.
- Generate shader/motion variants as self-contained HTML+canvas/WebGL (or CSS-animation) files; each variant is one *look* — a distinct cell over shader dials (grain, edge character, scale/frequency, flow speed, palette temperature, turbulence).
- Gallery: one page with N live animated tiles side by side (pause-on-hover if heavy). Live motion is mandatory — stills lie about shaders.
- Step 8 here is the purest Eve move: attach real sliders for every uniform, plus "copy values" so the chosen parameters can be pasted into Paper or production code, and recorded into soul.md.

## Social media visuals, posters, static graphics

- Generate as SVG or HTML fixed to the target aspect (1:1 1080², 4:5, 9:16 story, A-series poster). One frame per variant.
- Diverge on composition, type drama, color energy, texture, era (dials.md menu). Invariants: logo, brand colors, mandatory copy.
- Content safety: no copyrighted characters/branded third-party IP, no real identifiable people, no reproductions of existing artworks; inspiration images contribute *attributes*, never traced compositions.
- Gallery: contact-sheet grid at consistent scale. For a series/carousel, round 1 shows one representative frame per direction; the winning direction then gets the full set.

## Animations / motion pieces

- Round 1: one 3–8s loop per variant (CSS/JS/canvas), all animating simultaneously in the gallery grid.
- Diverge on tempo, easing character, amplitude, continuity. Keep duration and content constant across variants so motion character is the only thing being judged.
- Winner gets the full-length piece; Step 8 sliders: duration, easing curve params, amplitude, stagger.

## Anything else digital

The loop is medium-agnostic: define invariants → pick 3–5 dials → manifest of distinct cells → generate lo-fi population → side-by-side gallery → spread-pick → breed. If the medium can't be rendered here (e.g., a video edit, a physical print process), generate rigorous per-variant *specs* (written directions + reference values + sample frames where possible) and run the same selection loop on those.
