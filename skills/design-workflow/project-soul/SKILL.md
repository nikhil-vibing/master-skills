---
name: project-soul
description: Turn a large, messy pile of project context — meeting transcripts, prompts, PRDs, manifestos, brand notes, tool ideas, links, images, PDFs — into a soul.md, the single source of truth an AI agent reads to design and build the project on-brand instead of generic. Use this skill whenever the user wants to create, structure, audit, or update a soul.md, CLAUDE.md, AGENTS.md, design-system.md, brand-voice.md, or any project-context / agent-memory / agent-rules file. Also trigger when the user dumps a lot of project material and says anything like "turn this into context for my agent", "build my project's soul", "give my agent taste", "my AI output looks generic/templated", "set up context so Claude designs on-brand", or "here's everything about my project — make the context file". Built for design, branding, visual identity, and prototyping projects, but works for any project.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Design Workflow & Handoff"
---

# Project Soul

Build a `soul.md` — the file an AI agent reads first so it makes decisions *this project* would make, not the average decision of the internet.

## The core tension you must resolve

Two true things pull in opposite directions:

1. **More context enables better creative synthesis.** The originator of soul.md (Eve Bouffard, Head of Design at Y Combinator) dumps *everything* — raw meeting transcripts, a written manifesto, mood-board links, even the launch party's date and time — into one file, then one-shots 16 design variations. The agent surfaced ideas nobody asked for because it had the whole world of the project. Her principle: the bottleneck is no longer execution, it's **articulation**.

2. **More context degrades instruction-following.** Measured: LLM-generated context files *lowered* agent success rates and raised cost >20%; only lean, human-written ones helped. Models follow ~150–200 instructions reliably, and adding low-value lines degrades adherence to the high-value ones *uniformly*. Anthropic's own guidance: find "the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."

**The resolution, and the thesis of this skill: separate the two layers.**

- A **lean, always-loaded core** (`soul.md`, ≤200 lines) — curated, imperative, high-signal. This is what the agent obeys.
- **Progressively-disclosed modules** (`.soul/*.md`) — read only when relevant.
- **Raw material** (`.soul/raw/`) — transcripts and dumps preserved verbatim, retrieved on demand, *never* auto-loaded and never treated as instructions.

Richness stays available. Instruction budget stays protected. Your job is to do the curation the user cannot be bothered to do — that's the entire value you add.

## Workflow

Run these five phases in order. Do not skip to writing.

### Phase 1 — Ingest everything

Inventory every input before interpreting any of it. Check `/mnt/user-data/uploads/` for files even if the user pasted text. Consult the `file-reading` skill if you're unsure how to read a format.

- **Transcripts / notes / Slack dumps** → read fully. The gold is in offhand asides and things said twice.
- **PDFs, decks, brand books** → read; for visual PDFs, rasterize pages and *look* at them, don't just extract text.
- **Images, screenshots, mood boards** → look at them and describe what you see in concrete design vocabulary (typeface class, palette temperature, layout system, density, motion implied). Vague praise ("clean, modern") is worthless — that's exactly the vocabulary gap this skill exists to close. See `references/taste-encoding.md`.
- **Links** → fetch them if you have web access.
- **Existing code / Figma / design tokens** → these outrank anyone's opinion. Extracted reality beats stated intention.

Then write a working scratch file (`/home/claude/soul-extraction.md`) — this is *not* a deliverable, it's your notebook. Sort everything into:

| Bucket | What lands here |
|---|---|
| **Facts** | What the thing is, who it's for, what it does. Non-negotiable. |
| **Decisions** | Choices already made. Note *who* decided and *why* — rationale survives, preferences don't. |
| **Constraints** | Deadlines, platforms, budgets, accessibility, legal, existing systems. |
| **Aesthetic signals** | Anything about how it should look/feel. Include the throwaway lines. |
| **Voice signals** | How it should sound. Actual sentences people wrote are worth 10× adjectives. |
| **Anti-signals** | What they hated, rejected, or reacted badly to. **Most valuable and most under-collected.** |
| **Logistics** | Dates, venues, names, numbers. Cheap to include, disproportionately impressive when the agent uses them unprompted. |
| **Contradictions** | Two sources disagree. Do not silently resolve these — surface them. |
| **Gaps** | What's missing that you'd need. |

### Phase 2 — Interview for the gaps

Ask **only** what you cannot infer, and **only** what changes the output. Batch into one message, max 5–7 questions. Never interrogate a user who has just handed you 40 pages.

Priority questions, in order of leverage:

1. **Register** — is this a *brand surface* (design IS the product; take risks) or a *product surface* (design serves a task; get out of the way)? This single answer reorients everything downstream.
2. **Anti-references** — "name 2–3 things in this space you'd hate to be mistaken for, and why." Almost nobody volunteers this and it's the highest-signal answer you will get.
3. **The one risk** — "if the design is safe and forgettable, we failed. Where are we allowed to be weird?"
4. **Non-negotiables** — existing logo/typeface/palette/component library that must not be touched.
5. **Definition of done** — what has to be true before this ships?
6. **Contradictions found in Phase 1** — present them and ask which wins.

If the user says "just go, use your judgment," that's fine — proceed, but mark every inference `[ASSUMED]` in the output so they can audit it later.

### Phase 3 — Synthesize

Write the files. Read `references/architecture.md` for what goes in each, and `references/taste-encoding.md` before writing anything aesthetic — that reference is where the anti-generic work actually happens.

```
project-root/
├── soul.md                  ← LEAN CORE. Always loaded. ≤200 lines.
├── AGENTS.md                ← 5-line stub pointing at soul.md (tool interop)
├── CLAUDE.md                ← same stub, if they use Claude Code
└── .soul/
    ├── manifesto.md         ← the WHY. Intent, audience, the feeling.
    ├── design-system.md     ← tokens: color, type, space, radius, motion
    ├── brand-voice.md       ← tone as RULES, plus real sentences
    ├── anti-patterns.md     ← the explicit NEVER list
    ├── references.md        ← references AND anti-references
    ├── examples/
    │   ├── good.md          ← annotated: why this is right
    │   └── bad.md           ← annotated: why this is wrong
    └── raw/                 ← transcripts, dumps. Never auto-loaded.
```

**Scale to the project.** A one-week landing page gets `soul.md` + `anti-patterns.md` and nothing else. Split a module out only when the core would exceed ~200 lines or a section grows past ~40 lines. An over-scaffolded soul is a dead soul — every file you create is a file someone has to keep true.

Templates are in `assets/templates/`. Copy and fill; do not invent a new structure.

**Four rules that make or break the output:**

- **Traceability.** Every line in `soul.md` traces to something in the user's context, or is marked `[ASSUMED]`. You are curating, not authoring. If you invent a brand value they never expressed, you have made the file *worse than nothing* — they'll trust it and it will be wrong.
- **Imperative and testable.** "Write clean code" and "modern, premium feel" are noise; a model can't act on them and will silently fill the gap with its training-data average — which is precisely the generic output they're trying to escape. "Max 2 typefaces; body 16px/1.6; one accent color, never two" is signal. If you cannot imagine checking whether a line was followed, rewrite it or cut it.
- **Bans do the heavy lifting.** Positive instructions compete with everything the model has ever seen. Prohibitions don't. `references/taste-encoding.md` has the default-slop inventory to draw from — but tailor it, don't paste it.
- **Preserve the specifics.** The launch party's date, the founder's weird obsession, the venue's concrete floors, the customer's actual complaint sentence. These are what let an agent produce something that could only exist for *this* project. Generic context produces generic output — mechanically, unavoidably.

### Phase 4 — Lint and self-critique

```bash
python3 scripts/lint_soul.py <path-to-soul.md>
```

It flags length, vague adjectives, missing sections, hedges, and unfollowable instructions. Fix what it finds.

Then read the core once more as if you were an agent with no memory of this conversation, and ask: *Could I produce something distinctive and on-brand from this alone, or would I fall back on my defaults?* If the answer is "fall back on defaults," the file is not done — the fix is almost always more specificity and more bans, not more words.

### Phase 5 — Deliver

Present the files with `present_files` (core first). Include a short note covering:

- **What I inferred vs. what you told me** — list every `[ASSUMED]` line for confirmation.
- **Contradictions I found** — and how I resolved them (or that I didn't).
- **What's still missing** — the gaps that would most improve the file.
- **How to use it** — point the agent at `soul.md`; keep `.soul/raw/` out of the auto-load path.
- **How to keep it alive** — see below.

## Maintenance (tell the user this; a stale soul is worse than none)

A stale context file doesn't fail loudly — it makes the agent *confidently wrong*, which is harder to catch than an agent that's obviously lost.

- **Update on the second occurrence, not the first.** One mistake is noise; twice is a pattern worth a rule. This is what protects signal-to-noise over time.
- **Prune monthly.** Growth is the enemy of adherence. Deleting a stale line is as valuable as adding a good one.
- **Add this meta-rule to the core:** *"If anything I ask contradicts or isn't covered by this file, flag it so I can update it."* This turns the agent into a maintainer of its own context.
- **Don't use soul.md as a linter.** Deterministic rules (formatting, lint) belong in tooling + hooks, which enforce at 100%; file instructions are followed maybe 70% of the time. Spend the instruction budget on judgment, not on things a machine can check.
- **Version it in git** so the whole team shares one behavior. Personal preferences go in a gitignored local file.
- **Feed code/design review comments back in.** Every review comment on an agent-assisted PR is a piece of context that was missing from the soul.

## Reference files

Read these when the phase calls for them:

- `references/architecture.md` — what belongs in each file, what to leave out, when to split
- `references/taste-encoding.md` — encoding aesthetics so output isn't generic: the default-slop inventory, references/anti-references, register, vocabulary
- `references/context-principles.md` — the evidence behind the lean-core design, and the ecosystem (CLAUDE.md, AGENTS.md, Cursor rules, Skills, Figma MCP)

## Anti-patterns in building a soul (do not do these)

- **Dumping the transcript into soul.md.** That's the raw layer. The core is the *distillation*. If you paste, you have skipped the job.
- **Auto-generating it and calling it done.** Measured: LLM-generated context files perform *worse than no file at all*. Human judgment — even yours, on their behalf — is the active ingredient.
- **Beautiful vagueness.** "Bold yet approachable, minimal yet warm." Feels like a brand deck; instructs nothing.
- **A directory map / tech-stack tour.** Goes stale in a week and the agent can just look.
- **Inventing values they never expressed** to fill out a template section. Leave it empty and say so.
- **Explaining React to the model.** It knows. Spend the budget on what only *they* know.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
