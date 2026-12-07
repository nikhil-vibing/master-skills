---
name: gemini-reddit
description: 'Get real human opinion and lived-experience evidence into research by routing Reddit through Gemini Deep Research. Claude''s crawler is blocked from reddit.com, so this skill writes world-built, netnographic prompt files into the current folder — one per domain — which the user runs in Gemini (licensed Reddit access) and pastes back for grading and integration. Use whenever research needs what real people who actually did/used/bought something say rather than marketing copy, vendor claims, or SEO listicles: evaluating courses, tools, products, services, bootcamps, careers, or any "is X actually worth it" question. Also trigger on "check Reddit", "what do people actually say", "real user reviews", "is this worth it", "community consensus", or when a research answer feels like it came from press releases. Do NOT use for questions answerable from documentation, or where no community discusses the topic.'
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Research & Learning"
---

# Gemini-Reddit: Human Evidence Into Research

## Why this skill exists

Reddit holds the internet's densest archive of lived experience — people who paid, finished, quit, and regretted. It is the single best corrective to marketing-driven research.

**Claude cannot read it.** `reddit.com` is blocked to Claude's crawler (a `WebSearch` with `allowed_domains: ["reddit.com"]` returns a hard API error, and `WebFetch` on a thread fails). Search snippets leak fragments, but you cannot open a thread, read replies, or see scores — which is exactly where the evidence lives.

So the user becomes the retrieval layer. You write the prompt; a Reddit-licensed agent executes it; the answer comes back into context. **You are the researcher and the analyst. The other agent is a tool.**

Load `references/agent-routing.md` before the handoff, and `references/ingestion.md` when answers return.

## When to use

Trigger when the answer depends on **what real people experienced**, not what a vendor claims:
- "Is X worth it / worth the money?" — courses, tools, SaaS, bootcamps, certifications, services
- Comparing options where every vendor claims to be best
- Anything where the public web is dominated by affiliate content and SEO listicles
- Career, learning-path, or purchase decisions with real switching costs
- When earlier research came back suspiciously positive — that usually means you read marketing

**Don't use it when:** the question is factual and documented; the topic has no community discussing it; or the user needs an answer inside this turn (this workflow requires a human round-trip).

## The protocol

### Step 1 — Decide the domains, and split hard

**One domain per file. One file per Gemini session. This is not negotiable.**

Gemini Deep Research hits a retrieval budget ceiling and silently drops later sections — in the run that produced this skill, an 8-domain prompt returned 3 domains and quietly abandoned 5. The failure is invisible unless you count.

Split by *community boundary*, not by topic elegance. Two subjects belong in one file only if the same subreddits discuss both.

### Step 2 — Build the native vocabulary (highest-leverage step)

This is world-building, not persona-casting. Naming a persona ("you are a research agent") changes register, not accuracy. What changes accuracy is **the field's actual words**, because they route the model into the corpus where practitioners wrote.

For each domain, surface the terms an insider uses that an outsider wouldn't — the frameworks, metrics, named methods, and canonical authors. Physics: `mathematical maturity`, `problem sets`, `hand-wavy`, `Griffiths-level`. Marketing: `ICP`, `GTM motion`, `JTBD`, `demand gen vs. demand capture`. If you don't know the field's words, search first — guessing routes to the wrong corpus.

**Then name the distinction that domain's community argues about.** Every field has one, and it is where the real evidence lives:

| Domain | The argued distinction |
|---|---|
| Physics | *Watching* physics vs. *doing* it (problem sets) |
| AI | *Building* models vs. *using* them professionally |
| Data viz | Chart craft vs. narrative |
| Marketing | Strategy vs. tactics |
| Research | Running a study vs. reading a dashboard |

Asking the agent to classify each resource on that axis produces sharper findings than any ranking question. It is also how mis-sold products get caught — a $5,000 engineering course marketed to non-engineers.

### Step 3 — Seed candidates to verify or refute

Give the agent 8–15 named candidates with what you already believe, phrased as **falsifiable claims**: "I suspect substantive criticism exists — find it." Verification is a sharper task than open-ended discovery, and it surfaces disagreement with your priors.

Always also ask what you missed. Seeded lists inherit your blind spots.

### Step 4 — Write the files

Filename: `reddit-run<N>-<slug>.md`, numbered in intended run order, in the current working folder.

Each file = **the full standing-instructions block** (`references/prompt-template.md`) + **one domain block**. Nothing else. No meta-commentary, no "how to run" notes inside the file — the user copies the whole file blind, so anything not addressed to the agent is a defect.

Order runs richest-first. Domains with curated subreddit wikis return densest and let the user sanity-check format early.

### Step 5 — Hand off

Tell the user, in chat and not in the file: which agent, run order, one file per session. See `references/agent-routing.md`.

### Step 6 — Ingest and grade

**Do not accept the return at face value.** Grade it before integrating — check upvotes are present, that quote dates actually support the trend claims made, and that permalink dates match the stated dates. Report what's weak. See `references/ingestion.md`.

### Step 7 — Carry findings forward

Feed results from run N into run N+1. When something surfaces in one domain, add it to a later domain's candidate list. **Cross-run corroboration from independent searches is the strongest evidence this method produces** — in the founding run, one book surfaced independently in economics and again in market research, which is worth more than a high score in either.

## The three hard rules

Learned from actual failures. They go in every prompt.

1. **Upvote counts mandatory on every quote.** Score is the community's own consensus signal. Without it a quote is one anonymous opinion. The first run returned "upvotes not captured" on every quote, which made its tier scores unverifiable.

2. **A quote cannot evidence a trend that predates it.** The first run supported a claim about a 2024–26 reputation collapse with a 2021 comment. Instruct: if the strongest quote is old, narrow the claim or label it "historical evidence only."

3. **Structural sources first.** Subreddit wikis, sidebars, AutoModerator stickies, pinned megathreads. What a community *codified* outranks any single comment — and these consistently produce the strongest findings.

## The two failure modes

**Casting the actor instead of building the world.** "You are an expert Reddit researcher" is decoration. The world is: native vocabulary, platform mechanics (search operators, wiki paths, sort orders), evidence grading, negative constraints, and a worked example.

**Cosmetic jargon.** Sprinkling field terms without the conceptual scaffolding they carry. The words must import real structure — the argued distinction, the named frameworks — not just sound native.

## What good output looks like

The falsification test, which belongs in every prompt: **if the synthesis could have been written without opening Reddit, it failed.** Every tier placement must trace to a specific graded comment with a working permalink.

The highest-value outputs, in order:
1. **Reputation change** — what was beloved 2 years ago and is now warned against
2. **Disconfirming evidence** — the strongest criticism of the top pick
3. **"No evidence retrieved"** — silence about a heavily-marketed product is a finding, not a gap
4. Tier rankings — the least interesting part, though it's what people ask for

## Deeper material

- `references/prompt-template.md` — the complete standing-instructions block. Copy verbatim into every file; only the domain block changes.
- `references/agent-routing.md` — which agent, why, current Reddit licensing state, and the handoff script.
- `references/ingestion.md` — grading returned answers, the caveats to always state, and how to integrate.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
