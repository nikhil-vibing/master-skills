---
name: ad-idea-engine
description: Generates big, attention-grabbing ad and campaign ideas for any brand, product or service, the way the masters did it (Bernbach, Wieden+Kennedy, Harmon Brothers, Piyush Pandey, Maximum Effort, CRED, Liquid Death, Duolingo). Finds the customer pain and insight, picks the right mode (new-product launch, challenger, established brand), runs 10 twist engines (name the enemy, confession, reversal, deprivation, exaggeration, cast against type, format hijack, metaphor, proof spectacle, taboo made safe) to produce 30+ ideas, scores them, and develops the best 3 into concept cards with hooks, taglines, 30s concept scripts, campaign legs and a 2026 platform plan. Use whenever someone names a brand or product and wants ad ideas, campaign ideas, a creative concept, a big idea, GTM or launch creative, a funny, sarcastic or witty angle, taglines or hooks, or asks how to grab attention or go viral, even if they just say ideas for X. Scene-by-scene scripts go to d2c-story-ads; shoots and AI video prompts to ad-director-new.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Advertising & Creative"
---

# Ad Idea Engine

Turn any brand into a few ad ideas that people would actually stop for, remember and repeat. Not a description of the product. An idea.

The method is reverse-engineered from the most effective video campaigns of the last 50 years (IPA, Effie and Cannes-proven work) and from 2025–2026 attention research. The evidence lives in the reference files; this file is the workflow.

## The core idea

**Great ads don't describe the product. They find one true tension in the customer's life, turn it into a single twist, and make the brand the payoff of that twist. Then they repeat it for years.**

Four findings shape every step:

- **Emotion and fame beat information.** Binet & Field's analysis of 996 IPA campaigns: emotional advertising is about twice as efficient as rational and delivers about twice the profit. Long-term, brand-building work wins; the recommended split is roughly 60% brand to 40% activation.
- **Humour works and is under-used.** System1 / Orlando Wood show ads have become less funny while effectiveness declined. Oracle (12,000+ people, 14 countries): 91% prefer funny brands (93% in India), yet most brands avoid it. Cannes added a Humour category in 2024.
- **Attention is tiny.** 85% of digital ad views get less than 2.5 seconds of active attention (Nelson-Field). The brand, the pain and the hook all have to land in the first 1.5–2.5 seconds.
- **A launch is not a brand ad.** An established brand can withhold the product (Cadbury "Gorilla"). A new product has to entertain *and* be clear, so the product becomes the punchline (Dollar Shave Club, Squatty Potty, Liquid Death). By the end, a stranger must be able to finish the sentence "It's the one that…".

## What you deliver

By default, deliver an **Idea Deck** in the chat using `assets/idea-deck-template.md`:

1. **Brief**: the brand card and the assumptions you made.
2. **Insight and single-minded proposition (SMP)**.
3. **Longlist**: the 12–15 strongest one-line ideas, each tagged with its engine and score.
4. **Top 3 concept cards**: hook, 30s concept script, taglines, legs, platform plan, risks.
5. **Recommendation and next steps**.

Show the thinking compactly. The user should be able to judge and redirect each idea in seconds.

**Quick mode.** If the user asks for "quick ideas", "just 10 ideas" or similar, skip the concept cards. Give one insight line, then the longlist with one line each on why it works, and offer to develop the favourites.

**Several brands at once.** If the user names 2 brands, run the full process for each. If they name 3 or more, give each brand a compact deck (insight, 8-idea longlist, top 2 concept cards) and offer to go deep on any one.

## Workflow

### Step 0: Intake (build the brand card)

Fill in these fields:
- **Brand/product** and what it does in one plain sentence.
- **Stage:** new launch, challenger, established leader, turnaround, or always-on social.
- **Target customer:** who, where, and what they currently do instead.
- **Market(s) and language:** for example US, UK, urban India (Hinglish), or global.
- **Channels:** TV/CTV, YouTube, Reels/TikTok/Shorts, OOH, IPL or other event moments.
- **Production level:** founder on a phone, creators/UGC, studio shoot, or AI-assisted.
- **Tone limits:** what the brand will never say or do.
- **Competitors** and the **category's conventions**.
- **Existing distinctive assets:** colour, character, sound, line, mascot, pack shape.

**If the brand is real and you can search,** do a quick scan (3–6 searches):
- what it sells and how it positions itself;
- its recent campaigns, so the ideas don't repeat them;
- its main competitors;
- what customers actually complain about (reviews, app-store reviews, comments).

Never invent facts about a real brand. If a fact is unknown, state an assumption instead.

**If key information is missing,** ask at most two questions, and only when the answer would change the ideas fundamentally (usually stage and target customer). Otherwise proceed and list your assumptions at the top of the Brief.

### Step 1: Gather raw material → read `references/insight-mining.md`

Collect five things:
- **Product truths:** the one thing it does better, and any "stat buried in the brief". Tide noticed that most clean clothes on TV were probably washed in Tide.
- **Customer language:** verbatim gripes, desires and jokes. Label each one as either **real** (with its source) or a **hypothesis**.
- **Category conventions:** 10 things every competitor's ad does. These are the rules you will break.
- **Category entry points:** the moments, needs and situations when people start thinking about this category.
- **Culture:** current formats, memes, sounds, sports and festival moments for this audience.

Reddit is often blocked for Claude's crawler. If deep community evidence matters, suggest the gemini-reddit skill.

### Step 2: Choose the mode

| Mode | Job of the ad | Product's role | Engines that fit best | Precedents |
|---|---|---|---|---|
| **New launch** | Explain it *and* entertain | The punchline; named and shown early | Taboo made safe, confession, exaggeration, proof spectacle, founder deadpan | Dollar Shave Club, Squatty Potty, Liquid Death |
| **Challenger** | Make people reconsider the leader | The alternative or the rebel | Name the enemy, confession, reversal, proof spectacle | Avis, Get a Mac, Moldy Whopper, Mint Mobile |
| **Established leader** | Build fame, memory and price power | Can be withheld; distinctive assets do the branding | Metaphor, deprivation, format hijack, own a moment | Snickers, Cadbury Gorilla, Tide, Surf Excel |
| **Turnaround** | Change how people feel about the brand | Present, but emotion leads | Reversal, metaphor, confession | Cadbury Gorilla, Old Spice |
| **Always-on social** | Stay in culture daily | A character or voice | Culture-jack, cast against type, format hijack | Duolingo, Maximum Effort |

### Step 3: Write the insight and the SMP

Use this template: **"[Target] wants [goal], but [frustrating truth], because [hidden reason]."**

Write three candidate insights. Pick the one a real customer would react to by saying "that's so true" out loud.

Then write the **SMP**: one sentence, under 10 words, stating what the ad must make people feel or believe. Examples: "Hunger turns you into someone else." "Stains mean something good happened."

### Step 4: Generate ideas → read `references/twist-engines.md`

Run all 10 engines and aim for at least 3 ideas per engine, so 30+ raw ideas before you judge anything. Then add 2–3 more ideas by running the Masters' Room lenses in `references/masters.md` ("How would Hegarty zag here?").

Generation rules:
- **No judging while generating.** Work "yes, and": build on each idea before you evaluate it.
- **Be specific.** "Indiranagar" beats "Bengaluru". "$20 a month on razors" beats "expensive razors".
- **Keep the product in the joke.** Every idea should be one the product could sit inside.

If the brief calls for humour, sarcasm or wit, also read `references/humour-and-sarcasm.md` before generating.

You can generate the raw ideas in your own scratch work. Show the user only the strongest 12–15.

### Step 5: Score and select

Score each idea from 1 to 5 on each criterion:

1. **Truth:** rooted in a real, felt pain or insight.
2. **One idea:** you can say it in one sentence.
3. **Twist:** it breaks a category convention.
4. **Brand in the joke:** the product or benefit is essential to the payoff.
5. **Early branding:** the brand or a distinctive asset can land within 2 seconds.
6. **Hook:** it would stop a thumb in 1.5 seconds with the sound off.
7. **Clarity:** a stranger would know what it is and why it matters. This matters most for launches; weight it double in launch mode.
8. **Legs:** it can become 10+ executions and run for years.
9. **Shareability:** someone would forward it saying "this is so you".
10. **Safety:** it punches up (at problems, incumbents or clichés), never down.

Keep ideas that score 40 or more.

**Automatic kills,** whatever the score:
- **Logo swap test fails:** a competitor's logo would work just as well.
- **Punches down:** it mocks customers, communities, religion, caste, bodies or tragedy.
- **Launch with no clarity:** in launch mode, a stranger couldn't say what the product is.
- **Unsupported claims:** it depends on a claim the product can't substantiate.

**Pick a diverse top 3.** Each should use a different engine and ideally a different tone. Ad platforms reward genuinely different concepts, and the user deserves real choices, not three versions of one idea.

### Step 6: Develop the top 3 → read `references/hooks-and-scripts.md` and `references/platform-2026.md`

Build a concept card for each idea with these fields:
- **Name** and the **one-line idea**.
- **Insight** it rests on, and the **engine** used.
- **Why it should work:** 1–2 real precedents from `references/campaign-library.md`, with their confidence tags.
- **Hook:** the first 2 seconds, described so it works with the sound off, plus the audio hook.
- **30s concept script** written as beats, not shots (hook → tension → heighten → twist/product → line and CTA).
- **Three tagline options** that pass the tagline tests.
- **Campaign legs:** 5 or more future executions that prove it can run for years.
- **Platform plan:** hero film, cutdowns, creator versions, always-on social, and an OOH or PR stunt if it fits.
- **Risks and safeguards.**

Write lines in the market's language, for example Hinglish for urban India, with an English gloss.

### Step 7: Recommend and hand off

1. Pick one idea and explain why in 2–3 sentences, tied to the brand's stage and budget.
2. Suggest a cheap test: show the top 3 to 10 target customers, run a low-budget paid test with all three as separate concepts, or pre-test with a tool such as System1 or Kantar.
3. Offer next steps using the right skills: **d2c-story-ads** for full scene-by-scene scripts, **ad-director-new** or **ad-director** for shoot plans and AI video prompts, **copywriter** for the full copy deck, and **linkedin-scripter** or **content-engineer** for platform content.

## Guardrails

- **Truth.** Never invent campaign results, testimonials, user counts or product claims. Take precedents only from `references/campaign-library.md`, and say when a figure is only directional. Mark claims that need proof as `[needs substantiation]`.
- **Enemies and comparisons.** Attack a behaviour, a cliché or a category convention rather than defaming a named competitor. If an idea names a competitor, flag it for legal review (ASCI in India, FTC and Lanham Act in the US, ASA/CAP in the UK).
- **Real people.** Cast archetypes ("a famously calm cricketer"), not named celebrities, unless the brand has the rights. Never imply an endorsement that doesn't exist.
- **AI.** Treat AI as a production accelerator, never the idea. Audiences tend to punish ads that are visibly AI. Flag disclosure where synthetic people or voices appear.
- **Sensitive zones.** Handle religion, caste, communal identity, tragedy, bodies, children and national icons with extra care. In India, festival ads can trigger boycotts (Surf Excel Holi, 2019).
- **Other brands' work.** Name famous campaigns as precedents, but don't reproduce their scripts, and don't propose ideas that borrow another brand's distinctive assets.

## Reference files

| File | Read it when |
|---|---|
| `references/insight-mining.md` | Step 1 and Step 3: finding pains, entry points, conventions and the insight |
| `references/twist-engines.md` | Step 4: always |
| `references/masters.md` | Step 4 (Masters' Room lenses) and when explaining the method |
| `references/humour-and-sarcasm.md` | Whenever the tone is funny, sarcastic, witty or irreverent |
| `references/hooks-and-scripts.md` | Step 6: hooks, taglines, concept scripts |
| `references/platform-2026.md` | Step 6 (platform plan), and whenever channels, AI or 2026 trends come up |
| `references/campaign-library.md` | Step 6 (precedents), or when the user asks "what's worked before" |
| `assets/idea-deck-template.md` | The output format |

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
