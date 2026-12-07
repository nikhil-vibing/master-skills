# Context principles: the evidence, and the ecosystem

Read this when the user asks *why* the soul is structured this way, when you need to defend a cut, or when they're integrating with a specific tool.

## Contents
1. Origin of soul.md
2. The evidence on context files
3. Principles that follow
4. The ecosystem (CLAUDE.md, AGENTS.md, Cursor, Skills, Spec Kit)
5. Design-specific plumbing (Figma MCP, tokens, DESIGN.md)
6. The other soul.md (disambiguation)

---

## 1. Origin

**Eve Bouffard**, Head of Design at Y Combinator, in the YC *Design Review* episode "YC's Head of Design Shows You How To Design With AI" (July 2026). Chapter markers from YC's own description: **14:34 "The Soul.md File as Source of Truth"**, **16:57 "One-Shot = 16 Website Variations"**, **20:06 "When the Agent Surprises You."**

Her method, across three projects (Paxel, SOTA Zine, Startup School 2026 identity): record every stakeholder meeting; dump the transcripts into one markdown file; add a written manifesto, Pinterest mood-board links, and practical details down to the launch party's date and time. Then ask the agent for ~16 web design variations in a single shot, and curate.

The agent produced things nobody asked for — an animated barcode, an interactive SF map — which she called "an AGI moment." Her stated principle: *as much context as you can give the agent, the better.* On structure: one monolithic file worked fine; sub-files for design guidelines and written content are also viable.

Her deeper claim, and the reason this skill exists: **the design bottleneck has moved from execution to articulation.** The scarce skill is no longer making the thing; it's saying precisely enough what the thing is.

Two honest caveats:
- A verbatim transcript is not publicly retrievable; several widely-circulated quotes trace to an AI-generated aggregator (which also mis-transcribes her name as "E Bufar" and the zine as "Sodazine"). Treat quotes as paraphrase.
- **She never published her soul.md.** No template, no repo. The structure this skill proposes is a synthesis of her method with the measured evidence below, not a transcription of her file.

---

## 2. The evidence

**Context rot (Anthropic, "Effective context engineering for AI agents," Sep 2025).** Transformer attention is n² in tokens; as the window fills, recall and reasoning degrade. Context is a finite resource with diminishing returns. The stated goal, verbatim: *"finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."* Prompts should sit at the **"right altitude"** — neither brittle if-else logic nor vague platitudes.

**The AGENTS.md study (Gloaguen et al., ETH Zurich, 2026, arXiv:2602.11988).** 300 SWE-bench Lite tasks + 138 real GitHub issues, 4 agents:
- **LLM-generated context files made things worse** — −0.5% resolution on SWE-bench Lite, −2% on the harder benchmark.
- **Human-written files helped** — about +4%.
- **Everything cost more.** All context files added ~3.9 steps per trajectory, ballooning inference cost >20% per instance.
- **Agents obey faithfully.** Mentioning `uv` made agents use it ~1.6× more. Which means a *bad* instruction reliably produces bad behavior.

The headline for our purposes: **`/init`-style auto-generation is worse than nothing. Curation is the active ingredient.**

**Instruction budget.** Frontier models follow roughly 150–200 instructions with reasonable consistency, and as the count climbs, adherence degrades *uniformly* — not just for the new instructions, but for the ones that were already working. Claude Code's own system prompt already spends ~50. HumanLayer's production root CLAUDE.md is under 60 lines. Community consensus: ≤250 lines, shard above 500.

**Reconciling this with Bouffard's "dump everything."** The tension is real, and resolvable, because the two are measuring different tasks:
- **Divergent / generative** (design ideation, one-shot variations): richer context genuinely helps. More raw material = more to synthesize from. This is Bouffard's mode.
- **Convergent / executional** (fix this bug, build this component): extra tokens are pure noise. This is what ETH measured.

Hence the layered architecture. Raw richness stays *available* for the generative pass; the lean core protects the executional one. Note that Bouffard's own workflow is implicitly layered too — she hand-made the core brand identity in Illustrator and let the agent generate the application layer within shared tokens.

---

## 3. Principles that follow

1. **Curate, don't dump** — into the core. The dump lives in `.soul/raw/`.
2. **Specific and imperative over abstract.** "Write clean code" is ignored; "max function length 25 lines" is followed.
3. **Examples beat instructions.** A canonical example carries more than a paragraph describing it.
4. **Negative examples beat positive ones** for fighting training-data defaults.
5. **No conflicting instructions.** Given two contradictory rules, the model picks arbitrarily — and you won't know which.
6. **Don't use the file as a linter.** Instructions land ~70% of the time; hooks land 100%. Deterministic → tooling.
7. **Write the rule on the second occurrence.** Once is noise; twice is a pattern.
8. **Just-in-time over upfront** for bulk data. Keep pointers; let the agent retrieve.
9. **Prune as a discipline.** Deleting a stale line is as valuable as adding a good one, because growth degrades adherence to everything else.

---

## 4. The ecosystem

**CLAUDE.md (Claude Code).** Hierarchical: enterprise policy → project `./CLAUDE.md` → `.claude/rules/*.md` → user `~/.claude/CLAUDE.md` → `CLAUDE.local.md` (gitignored). More specific scope wins. `@path` imports are recursive (~depth 5) but **load in full at launch** — organizational, not token-saving. Keep files under ~200 lines. `/init` generates a starter (see the evidence above before trusting it); `/memory` shows what's loaded.

**AGENTS.md.** The cross-tool standard: plain markdown, no required fields — "a README for agents." Released by OpenAI with Google, Cursor, and Factory (Aug 2025); donated to the Linux Foundation's **Agentic AI Foundation** (Dec 2025, alongside MCP). 60,000+ repos; supported by Codex, Cursor, Copilot, Gemini CLI, Devin, Jules, Amp, VS Code. Monorepos nest it — the nearest file to the edited file wins (OpenAI's own Codex repo ships 88 of them). Codex enforces a 32 KiB cap. Guidance that recurs: command-first, task-organized, define "done." Prose paragraphs and "be careful" get ignored.

**Cursor rules (`.cursor/rules/*.mdc`).** Four activation modes via frontmatter: **Always** (every request — use sparingly), **Auto-Attached** (globs — the workhorse), **Agent-Requested** (model decides from the `description`, so description quality *is* the feature), **Manual** (`@ruleName`). ~500 words always-on ≈ 650 tokens on every request. Sweet spot ≈ 5–8 rules; keep always-apply under ~200 words. **The path-scoped model is the best available mechanism for surface-specific design rules** — marketing pages get expressive rules, app pages get restrained ones, automatically.

**Skills (SKILL.md).** Different mechanism, different job. Progressive disclosure: only name + description load at session start; the body loads when a task matches. Skills = **procedures** ("how to run a design review"). Soul = **identity and facts** ("what this project is"). Rule of thumb: **verbs → skills; nouns → soul.**

**Spec-driven development (GitHub Spec Kit).** `constitution.md` (non-negotiable principles) → `/specify` → `/plan` → `/tasks` → `/implement`. The constitution is essentially a soul for engineering standards. If the user is doing large multi-step builds, the soul governs *standards* and specs govern *features* — complementary, not competing.

---

## 5. Design-specific plumbing

**Figma Dev Mode MCP.** Feeds the agent live design data — variables, tokens, components, variants, auto-layout, Code Connect mappings — so generated code reuses *real* components instead of guessing at shadcn/Tailwind. If the user has a real Figma design system, **connect this instead of transcribing tokens by hand**; a hand-copied token file starts drifting the day you write it. The handoff is shifting from designer→developer to designer→agent.

**Design tokens.** Semantic naming (`color.action.primary`, not `blue-500`), three tiers (global → alias → component), in version control, ideally W3C DTCG JSON. The industry framing is exactly ours: *generic in, generic out.* Most brands have guidelines and still produce off-brand work, because the guidelines were never machine-readable. That's the gap the soul closes.

**DESIGN.md.** An emerging de-facto standard (Google Labs shipped an open spec in 2026: YAML frontmatter, Tailwind/DTCG export, a lint CLI for WCAG contrast). If the user is already in that ecosystem, `.soul/design-system.md` can simply *be* their `DESIGN.md` — don't create a competing file.

**Anti-slop skills.** Anthropic's `frontend-design` skill is a good floor ("the design lead at a small studio known for giving every client a visual identity that could not be mistaken for anyone else's… take one real aesthetic risk you can justify"). Third-party options (Impeccable, Taste Skill) go further with vocabulary layers and numeric dials. **Use at most one** — competing taste skills issue contradictory instructions and cancel out, which is principle #5 in action.

---

## 6. The other soul.md

Disambiguation, because the user may hit this while searching.

There is an unrelated ecosystem — `github.com/aaronjmars/soul.md`, OpenClaw's `SOUL.md`, souls.directory — where **SOUL.md means an agent's personality file**: who the *agent* is, its voice, its worldview.

Bouffard's soul.md is a **project context** file: what the *project* is.

Same filename, same underlying philosophy (specificity beats generality), different object. This skill builds the project kind. Worth noting: persona files don't improve factual accuracy — their value is tone consistency. Same is true here. A soul.md makes an agent *on-brand*, not *correct*. Correctness still comes from tests, types, and review.
