---
name: world-builder
description: Rewrite any question into a "world-built" prompt that routes an LLM into a specific field's real, expert-native knowledge instead of a generic or cross-domain-average answer. Use this whenever someone wants a better answer to a question outside their own expertise, complains that AI output feels generic/shallow/obvious, asks how to "prompt better" or "get more accurate answers," wants to write a prompt for a domain whose vocabulary they don't know (e.g. a developer asking a marketing/legal/medical/finance question), or hands over a weak prompt and asks to improve it. Also trigger when the user references "world-building," "controlled framing," "context engineering," native/field vocabulary, persona/role prompting, or getting research-backed vs. hallucinated answers. Do NOT just add "you are an expert X" — this skill builds the world, it does not cast an actor.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Research & Learning"
---

# World-Builder: Prompt as Controlled Framing

## The one idea

An LLM predicts each token from the context you give it. Your **vocabulary, framing, supplied facts, and constraints** are that context, so they decide which slice of the model's training distribution answers you. Ask a marketing question in engineer's words and you get the corpus where engineers discuss marketing — shallow, mismatched, generic. Ask it in the field's *native* language, grounded in real material and bounded by explicit rules, and you route into where the actual experts wrote.

The job of a good prompt is therefore **world-building**: construct a bounded context so precise the model cannot fall back on its statistical-average default. Execution is cheap; the frame is the leverage.

**The critical correction to common practice:** naming a persona ("you are a world-class cardiologist") reliably changes *tone and register* but does **not** reliably change *factual accuracy* — this is a robust finding in the empirical literature (see `references/evidence.md`). What actually moves accuracy is native terminology + real source material + constraints + examples + reasoning structure. **Build the world, don't just cast the actor.**

## When to use this skill

Trigger on any of: "give me a better prompt for…", "this answer is too generic," "how do I get AI to give me real/expert answers," a user asking a question clearly outside their home domain, an explicit request to improve a draft prompt, or any mention of world-building / controlled framing / context engineering / native vocabulary / persona prompting.

If the user just wants a normal answer to a normal question in their own domain, you don't need this. This skill is for **crossing into a field** or **upgrading a weak prompt**.

## The protocol: Build the World from Intent

Work through these six steps. Steps 0–2 do most of the accuracy work; don't skip them in favor of a persona label.

### Step 0 — Discover the field's native vocabulary
This is the highest-leverage and most-skipped step. If the user is outside the target field, they won't know its words — and the wrong words route to the wrong corpus.

- Identify the target field and the specific sub-domain.
- Surface the native terms, frameworks, metrics, named methods, canonical authors, and job titles an insider uses that an outsider wouldn't. Draw on your own knowledge; if the field is fast-moving or you're unsure, say so and offer to search.
- Translate the user's plain-language intent into that register.

*Example:* a developer asking "how do I get more users for my app?" is handed the growth-practitioner frame: activation, retention curves, CAC:LTV, PQLs, north-star metric, PLG vs. sales-led, Reforge/OpenView-style frameworks.

### Step 1 — Set the world's rules and altitude
State the task, the intended audience, the depth expected, and explicit **constraints** — including *negative* constraints, which suppress default-filling:
- "Do not give generic listicle advice."
- "Do not answer beyond the supplied sources."
- "If a claim isn't well-established, say so."
Set the altitude: specific enough to bind, not so rigid it becomes brittle.

### Step 2 — Import real material, don't invoke a costume
Grounding is what actually cuts hallucination. Where possible:
- Have the user paste or link source documents, and require answers drawn from them ("answer only from the text below; quote the supporting line; say 'not found' otherwise").
- If no sources are supplied, request citations and flag that unverified claims should be marked as such — and offer to search for grounding material.

### Step 3 — Show, don't just tell
Provide 1–3 canonical examples of the exact input→output pattern wanted (few-shot / in-context learning). One concrete example specifies a task better than a paragraph of description.

### Step 4 — Structure reasoning where it pays
For genuinely multi-step problems, request step-by-step reasoning or self-verification. For simple retrieval or lookup, don't — it wastes tokens and latency and can even hurt on modern reasoning models. Match the tool to the task.

### Step 5 — Demand verifiable output and set up iteration
Require citations or sources, ask the model to flag uncertainty and state assumptions, and give the user a quick test: if the answer still reads generic or cross-domain, the world isn't built yet — tighten vocabulary and constraints and rerun.

## What to actually hand back

Default output is a **rewritten, ready-to-paste prompt**, plus a short "why this works" note. Use this structure:

```
## Your world-built prompt
[the full rewritten prompt, ready to copy]

## What changed and why
- Vocabulary: [native terms swapped in, and which corpus they route to]
- World rules: [constraints / negative constraints added]
- Grounding: [sources required / citations demanded]
- [Examples / reasoning structure, if added]

## Before → after (optional, if illuminating)
[one line showing the shift]

## To go further
[what the user should supply — e.g. paste their doc — to sharpen it]
```

Keep the "why" tight. The prompt is the product; the explanation is the receipt.

## The two failure modes to avoid

1. **Casting the actor instead of building the world.** Adding "you are an expert" and stopping. It changes voice, not correctness. Always pair (or replace) it with native vocabulary, grounding, and constraints.
2. **Cosmetic register-matching.** Sprinkling jargon without importing the actual conceptual scaffolding (the frameworks, metrics, and named methods the field reasons with). The words should carry real structure, not just sound native.

## Deeper material (load when relevant)

- `references/evidence.md` — the mechanism (why vocabulary/framing changes output) and the empirical findings, including the persona-accuracy and chain-of-thought caveats. Read this when the user asks *why* this works, challenges the persona claim, or wants research backing.
- `references/masters.md` — the practitioners this method is distilled from (prompt engineers + persuasion/world-building minds) and how their principles map onto prompting. Read this when the user wants the lineage, wants to go deeper on a specific master, or wants the human-persuasion parallels.
- `references/examples.md` — worked before/after prompt transformations across several domains. Read this for concrete patterns to imitate, or when the user wants more examples than fit above.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
