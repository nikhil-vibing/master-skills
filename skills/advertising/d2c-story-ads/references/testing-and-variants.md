# Variants, Testing, Localisation and AI Production

## Why every script ships with variants

- **Motion Creative Benchmarks 2026** (578,750 creatives, 6,015 accounts, $1.29B spend, Sep 2025–Jan 2026). About 55% of spend goes to winners. The winner rate runs from 3.8% for micro accounts to about 8.2% for enterprise accounts. Mid-tier accounts ship 6–7 creatives a week; top accounts ship 12–19+.
- In plain terms: expect roughly 1 winner per 10–13 ads. A great script is a strong bet, not a guarantee.

## Concepts first, iterations second (Meta Andromeda, 2026)

Meta's Andromeda ad-retrieval system reportedly groups near-identical ads under one internal identity. As a result, 10 hook swaps of the same idea may count as a single ad, and **creative diversity now does much of the targeting**.

- **Concept:** a genuinely different idea (a different pain moment, persona, setting, story engine or social engine).
- **Iteration:** the same idea with a new hook, actor, edit, music or CTA.

**Recommended structure:**
1. Launch **8–15 distinct concepts**, or for a small brand **5 concepts × 2 hooks**.
2. When a concept wins, test 3–5 hooks, 2 actors and 2 CTAs on *that concept only*.
3. For small brands, one operator rule of thumb (Taylor Sicard, a practitioner) is about one new ad per $3,000 of monthly spend.

*Evidence note:* concept counts and grouping behaviour come from agencies interpreting Andromeda, not from official Meta specifications. Treat "20–35% higher ROAS" claims as unverified.

The older "5 hooks × 3 bodies × 2 payoffs = 30 combinations" matrix is outdated under Andromeda, because most of those combinations are near-duplicates.

## The variants to deliver with every script

1. **3 alternative hooks, each a different hook type** (not three wordings of one hook). Types: callout, inner thought, surprise behaviour, proof-first/flash-forward, question, social-stakes open.
2. **1 alternative concept** with a different pain moment *or* a different social engine, written as a logline.
3. **Cut-downs:**
   - 45–60s → 15s: cold open (trimmed), friction (trimmed), demo, payoff, brand/CTA.
   - 15s → 6s bumper: hook frame, product behaviour, witness reaction, end card.
   - Keep the product behaviour and the brand cue in every cut.
4. **One master film + short cuts** for launches. Harmon Brothers: "as long as it needs to be." Platforms favour short, front-loaded ads, so make both.

## Metrics mapped to story beats

| Beat | Metric | Rough benchmark (third-party; definitions vary) | If it fails, fix… |
|---|---|---|---|
| INTERRUPT (0–3s) | Hook / thumbstop rate = 3s views ÷ impressions | about 25% baseline, 30–40% good | The first frame: face, motion, product visible, sound |
| RECOGNIZE → DEMONSTRATE (3–15s) | Hold rate = 15s views ÷ 3s views | Motion: 40–50% average, 60%+ strong. Others quote 20–25% using different denominators, so benchmark against your own account | The hook overpromised, or the product came too late or too slow |
| PAYOFF → DIRECT | Outbound CTR | account-specific | Weak payoff, unclear CTA, no offer |
| After the click | CVR / CPA | account-specific | The landing page doesn't match the ad's promise; price; trust |
| Long-term | Brand search lift, brand lift studies, asset recognition surveys | trend over time | Missing or inconsistent brand cues |

**Caution:** an analysis of $1.47M in Meta spend (Funnel Insiders, reported secondhand) found no significant correlation between thumbstop *alone* and revenue. Attention metrics tell you *where* an ad breaks, not whether it makes money.

**Diagnosis in 4 questions.** Fix the first "no" before anything else:
1. Did they stop? (hook rate)
2. Did they stay? (hold rate)
3. Did they act? (CTR)
4. Did they buy? (CVR)

## International scalability: one master, swappable layers

**What travels well:** faces and emotions; physical and situational humour; universal settings (desk, kitchen, commute, gym); product demonstrations (a behaviour needs no translation); music and SFX; distinctive visual assets; relationships (boss, friend, sibling, partner).

**What localises poorly:** wordplay and puns; culture-specific sarcasm; celebrity references; food and meal norms; gestures; health claims (regulated differently in each market); a provocative tone.

**Build it in three layers:**
1. **Locked layer:** story beats, product behaviour, brand assets, sonic logo, music.
2. **Swap layer:** dialogue/VO tracks (record wild lines in each language), supers and captions, end-card offer and currency, claims wording per market.
3. **Casting and set-dressing layer:** shoot the key face beats (hook, reaction, payoff) with 2–3 casts (for example India, US/Europe, SEA) in **identical framing** so they can be swapped in the edit. Localise props, signage and food.

## AI-generated production

**The evidence:**
- **Adoption is fast.** WYPD Studios delivers production-level AI ads in 3–7 days using Higgsfield and Weavy for image/video, ElevenLabs for voice, and Premiere/Resolve for post.
- **Reception is still negative on average.**
  - NielsenIQ (Dec 2024): more than 2,000 participants, about 150 with EEG. AI ads were rated more "annoying," "boring" and "confusing," and even ads perceived as high quality produced weaker memory activation in the brain.
  - A Tracksuit survey of more than 6,000 US consumers: sentiment toward AI ads was 39% negative, 36% neutral, 18% positive.
  - NIM research: labelling an ad as AI-made made viewers judge it more critically.
  - Coca-Cola's AI holiday ads were called "soulless". McDonald's Netherlands pulled its AI Christmas ad within days (December 2025).

**The recommended split:**
- **Use AI for:** concepting, animatics and storyboards, backgrounds and environments, B-roll, cut-downs, localisation (voice, supers), and testing many concepts cheaply.
- **Use real people for:** hero faces, reactions, product-in-hand shots, and the payoff. These carry memory and trust.
- **Never let AI invent product behaviour** or show capabilities the product doesn't have. That is a legal and trust risk.

**When the production mode is AI-generated, add to the script:**
1. **Character bible:** for each character, give age, look, hair, wardrobe (exact colours), and one distinguishing detail, and reuse this text verbatim in every prompt.
2. **Location bible:** room layout, window side, time of day, props, colour palette.
3. **Product reference:** always use real product images or renders as a reference input. Never let the model draw the product from text alone.
4. **Per-scene prompt,** in this format:
   ```
   Scene [N] ([duration]s) — vertical 9:16, [shot size] [angle], [camera movement].
   [Character bible text] [action].
   Setting: [location bible text]. Lighting: [key source, quality, colour temp, mood].
   Product: [reference image] placed [where], [state]. Style: natural documentary realism, real skin texture, no text, no logos except the product reference.
   ```
5. **Continuity rules:**
   - Generate short clips (2–4s).
   - Keep the same lens and lighting language across scenes.
   - Avoid rapid disconnected scene changes (a known AI tell).
   - Check hands, text and product shape in every clip.
   - Add real SFX and a human voice in post.

**Example prompt (Scene 1 of "Slide 40"):**
```
Scene 1 (1s) — vertical 9:16, extreme close-up at eye level, locked off with a very slow push-in.
Priya, 28, South Asian woman, shoulder-length black hair, thin round gold-rim glasses, muted grey blazer, small silver stud earring; tired eyes, slow heavy blink, a presentation slide reflected in her lenses.
Setting: glass-walled office meeting room, afternoon. Lighting: flat cool overhead fluorescent, soft, low contrast, drained mood.
Product: [HALO tin reference image] in the bottom-left foreground, slightly out of focus, bright orange clearly readable. Style: natural documentary realism, real skin texture, no text.
```
