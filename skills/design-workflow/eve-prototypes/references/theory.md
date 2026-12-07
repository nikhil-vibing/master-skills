# Theory & Lineage — why every rule in this skill exists

Use this file when: the user asks "why does this work", wants the research behind the method, questions a rule (batch cap, wildcards, spread-picking), or you face a judgment call the SKILL.md doesn't settle.

## The one-sentence theory

Creativity and design both run on **variation + selection**: generate a diverse population cheaply, let human taste act as the fitness function, breed the survivors, repeat. Five independent research traditions converged on this.

## 1. Interactive Evolutionary Computation (IEC) — the direct ancestor

Hideyuki Takagi, "Interactive Evolutionary Computation: Fusion of the Capabilities of EC Optimization and Human Evaluation" (Proc. IEEE, 89(9), 2001; surveys ~250 papers). An evolutionary algorithm proposes a population; a **human supplies the fitness function by selecting favorites**; the system breeds the next generation. Applied to graphic arts, industrial design, music, facial composites, hearing-aid fitting.

**IEC's #1 documented failure: user fatigue.** Humans can only evaluate a small population per generation, and only a limited number of generations per sitting. This is why the skill caps batches at 16, recommends 8–10 when the user tires, and switches to pairwise tournaments when ranking degrades.

## 2. The evolutionary art canon — where "16" and "select to breed" come from

- **Richard Dawkins, Biomorphs** (*The Blind Watchmaker*, 1986): parent form surrounded by ~14 mutated offspring; click one to breed the next generation. ~9–16 "genes" per form. Lesson: **cumulative selection** — tiny selected steps compound into designs nobody could specify upfront.
- **Karl Sims, *Genetic Images*** (1993, Centre Pompidou): "A supercomputer generates and displays **16 images** on an arc of screens. Visitors stand on sensors in front of the most aesthetically pleasing images to select which ones will survive and reproduce." The literal 16-grid pick-your-favorites UI, three decades early. Lesson: complexity the human would never hand-author emerges from selection alone.
- **William Latham & Stephen Todd, *Mutator*** (IBM; *Evolutionary Art and Computers*, 1992): breeding 3D organic forms; the "**artist as gardener**" — you don't craft each output, you steer evolution. This is the correct self-image for the user of this skill.
- **John Frazer** (*An Evolutionary Architecture*) and **Celestino Soddu** scaled the same loop to architecture: encode rules (≈ soul.md invariants), then evolve within them.

## 3. Parallel prototyping — the empirical evidence (HCI)

Dow, Glassco, Kass, Schwarz, Schwartz & Klemmer, "Parallel Prototyping Leads to Better Design Results, More Divergence, and Increased Self-Efficacy" (ACM TOCHI 17(4), 2010). Controlled study of web-ad design: participants who made multiple prototypes **in parallel before feedback** significantly outperformed serial iterators on real click-through data and expert ratings; their work was independently rated **more diverse**; and they reported higher design self-confidence.

Mechanism: serial refinement causes **fixation** — endless polishing of the first idea. Parallel batches force comparison and delay commitment. This is why the skill never does "one design, then tweak" as round 1, and why it demands a 3-pick *spread*.

Bill Buxton (*Sketching User Experiences*, 2007): sketches must be plural, cheap, disposable, and question-asking. Separate "getting the RIGHT design" (divergence) from "getting the design RIGHT" (convergence). Prototypes with fake-looking content hide the answers they were built to reveal — hence the realistic sample-data rule.

The Double Diamond (UK Design Council, 2005): alternate divergent and convergent phases, twice (or more). Maps directly to: wide early batches → tightening later generations.

## 4. Design Galleries — the presentation principle

Marks et al., "Design Galleries" (SIGGRAPH 1997): automatically generate and arrange the broadest set of **perceptually different** outputs achievable by varying an input-parameter vector. Origin of the "grid of meaningfully different variants" interface. Rule derived: if two variants read as siblings at a glance, one is wasted — re-roll it.

## 5. Quality-Diversity — why 16 *directions*, not 16 samples

- **Kenneth Stanley & Joel Lehman**: novelty search and *Why Greatness Cannot Be Planned* (2015). Optimizing directly for one objective fails on ambitious problems; searching for **novelty/interestingness** accumulates "stepping stones" that objective-chasing never finds. Their Picbreeder let users collaboratively evolve images by selection. Rule derived: always keep 1–2 **wildcards** per generation, even late — they are stepping stones, not waste.
- **Mouret & Clune, MAP-Elites** ("Illuminating Search Spaces by Mapping Elites", arXiv:1504.04909, 2015): instead of one best solution, fill a **map** — user-chosen "dimensions of variation" define cells; each cell holds the best-performing candidate for that combination. This is the mathematical form of the dials: the dials ARE the map's axes, and the batch manifest assigns each variant to a distinct cell. MAP-Elites is the formal antidote to mode collapse.

## 6. Darwinian creativity — the cognitive-science license

Donald Campbell's **Blind Variation and Selective Retention (BVSR)** and Dean Keith Simonton's work: human creativity itself operates by generating many partly-blind variants and selectively retaining winners. Generate-many-curate isn't a machine crutch; it's how creative cognition already works, industrialized.

## 7. The modern practitioner layer (2024–2026)

- **Eve Bouffard** (YC Head of Design, *Design Review*, July 2026): soul.md (meeting transcripts + manifesto + mood boards + logistics in one file) → 16 one-shot website variations via parallel Claude Code agents (Conductor) → curate (she recommends building a tiny bookmark/rating triage tool) → voice-driven refinement (Aqua) → custom-built parameter modals as dials (shader grain/edge/rotation/scale). Key quotes: "As much context that you can give the agent, the better"; building your own fine-tuning controls is "a muscle you need to build." Note: her brand's core artwork was still hand-drawn — agents generated the *applications* of it.
- **Latent-space steering lineage** (GANSpace, StyleGAN direction sliders, control vectors, design tokens): every "dial" is a direction in a parameter/latent space — which is why dials must be *orthogonal* to be usable.
- Tooling has productized the pattern (Claude Design's multiple directions + auto-generated sliders; v0's multi-variant generation; parallel agent harnesses like Conductor recommending 3–5 concurrent workspaces) — but the loop is tool-agnostic; this skill runs it anywhere.

## Shared patterns across all masters (the invariants of the method itself)

1. Variation before selection, always.
2. Human as fitness function; machine as variety engine.
3. Diversity is a first-class goal, separate from quality.
4. Small, human-scale batches (~14–16 max) to respect evaluation limits.
5. Explicit, named dimensions of variation ("genes"/dials) the human steers.
6. Constrain the space (soul/invariants), then explore freely inside it.
7. Candidates are cheap and disposable by design.
