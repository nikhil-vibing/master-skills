---
name: ad-director-new
description: Directs short-form AI video ads (Seedance and similar) with a reaction-led story method - the character's reaction is the story and the product is its cause. Takes a product link, app-store page, screenshots or brief plus a target audience, finds the behavior insight, writes a Reaction, Discovery, Escalation, Attachment, Payoff script with each shot choice justified, then writes photo-driven character turnaround prompts, product and location sheets, timecoded Seedance prompts with HARD RULE sections split into generations, and an edit map. Use whenever the user says "make an ad for", "new product", "write a script for this app", "Seedance prompt", "AI ad", "ad like the reference", pastes a product or app link and wants an ad, or asks for character sheets or generation prompts for an ad, even without naming this skill. Prefer it over ad-director and d2c-story-ads for AI ad work.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Advertising & Creative"
---

# Ad Director (new)

Short-form ads where **the human reaction is the story and the product is the cause**. The audience discovers the product through what a person does because of it, never through a feature list.

```
PRODUCT → creates an event → CHARACTER reacts → reaction grows
        → relationship changes → EMOTIONAL PAYOFF → BRAND
```
not
```
PRODUCT → FEATURE → FEATURE → FEATURE → CTA
```

Read `references/storytelling-framework.md` before writing any script. It is the full method this skill is built on.

## Workflow

Six stages. By default, deliver Stages 1–3 in the first reply (product read, insight, script) and offer the rest, so the direction can change before the long prompts are written. If the user asks for everything at once, or says yes to the prompts, run Stages 4–6.

### Stage 1 — Read the product

Fetch every link and look at every screenshot. Pull out:
- the positioning in the brand's own words, including what it says it is *not* (Napkin Math: a food diary, "not a calorie tracker")
- the signature moment: the ritual, animation, sound or object someone would show a friend (Napkin Math's pixel-reveal meal card)
- what people actually do with it day to day
- the audience and market

Adapt everything to the stated audience: settings, dialogue idiom, casting, cultural touchstones. A US ad gets the diner booth, the office donut box, the gas station at 11 p.m., trading cards. If a link targets a different buyer (a page pitching professionals), note it in one line and build from the consumer positioning unless told otherwise.

If a key fact is ambiguous (device or app?), state the assumption in one sentence and proceed.

### Stage 2 — Find the behavior insight

Ask: **what does someone do differently because this product exists?** Find the most surprising, funny or emotionally honest version of that behavior and state it as one line:

> A [person] who [old behavior] starts [new behavior because of the product].

- "A guy starts treating an AI like a person without realizing it." (Pocket)
- "A guy who has quit every food tracker starts treating his meals like collectibles." (Napkin Math)

**Drift check.** If the concept is problem → product → spectacular effect (a before/after), it has failed. The effect does the work and the character stops changing once the product arrives. Rework it until the escalation lives in his behavior. The first focus-shot draft failed exactly this way; see `references/worked-examples.md`.

### Stage 3 — Script

Structure: **Reaction → Discovery → Escalation → Attachment → Payoff.**

1. **Reaction** — the hook. A person behaving strangely; the audience doesn't know why yet.
2. **Discovery** — why. The product's signature moment lands on his face first.
3. **Escalation** — 2–3 beats, each more extreme or more sincere. Each delivers one product truth *as a reaction*, not as a feature.
4. **Attachment** — the relationship changes and he realizes it. Usually quiet, usually still.
5. **Payoff** — the emotional conclusion, which is the brand message. The brand card comes after it. A callback or reversal works well as the button (the friend who mocked him is now doing it).

Write every beat as:
- **Timing** and location
- **Action and dialogue**, with performance notes in parentheses
- **What the audience knows** — what they learned that they didn't know 3 seconds ago
- **Shot** — the framing *and why*, in terms of the emotional change

Rules that make it work:
- **Escalate the relationship, not the plot.** The situation can stay nearly the same; how he feels about the product intensifies.
- **The product is a scene partner.** Product acts → he processes → he reacts. His reaction is the proof.
- **Write the delayed reactions in.** Product acts → he looks → pause → "wait…" → reaction. The pause belongs in the script. Hold punchlines instead of cutting away.
- **Push the performance slightly.** An internal change has to show on the face or body within a second.
- **Write the product's lines** if it talks. They're often the funniest part; never leave "[product responds]".
- **Choose shots last**, using the director's three questions: What does the audience know now that it didn't 3 seconds ago? How has the character changed? What must we see to feel that change? Rough ladder: neutral → medium or wide; discovery → closer; impressed → close-up; invested → tighter, longer hold, less in frame; punchline → hold, don't cut. A camera change (handheld → locked off) can itself be the emotional shift.
- **Runtime.** Default 30s at 9:16 unless told otherwise. Estimate at about 2.5 spoken words per second plus written pauses. If it runs long, say what to cut first.

Guardrails:
- Supplements and health products: no efficacy claims on screen. Show the feeling, not "improves focus". End cards stay brand name plus a line.
- Food, health and body products: no weight, calorie, good/bad food or before/after language. Meta's US ad policies restrict it, and it usually contradicts the brand.
- Watch for readings the brand would hate: an AI companion ad that reads as "AI replaces relationships", a flirty product voice next to a dating line.
- No real brands, logos or copyrighted music in frame or on the track.

### Stage 4 — Assets

Read `references/asset-prompts.md` for the templates. The rules that matter most:
- **The user's photo drives the likeness.** Describe only what is visible in it. Never invent identity features (scars, bracelets, tattoos, "messy hair"); the user rejected this explicitly. Correct selfie wide-angle distortion. Anything the photo doesn't show (the lower half, say) is filled in and flagged as your choice.
- Use the turnaround format: front, left profile, right profile, back view; plain light-grey seamless background; neutral A-pose; "Show ONLY this character".
- Wardrobe variants come from the anchor sheet with "Change ONLY his clothing". A change of clothes quietly tells the viewer time has passed.
- Keep the strongest identity marker (e.g. glasses) on in every scene, including in bed. Removing it is where AI video loses the face.
- Supporting characters get a generated turnaround, cast and dressed for the market.
- Product: photos of the real product beat any generated sheet. Write a product-sheet prompt only if the product doesn't physically exist.
- Locations: generate one, then the rest with it attached as the reference so they share one world.
- If the user already has elements from an earlier ad (e.g. `@kabir`, `@kabir_home`), reuse them and write only what's new.
- End with the list of Seedance elements to create.

### Stage 5 — Seedance prompts

Read `references/seedance-format.md` for the template, the HARD RULE library and the calibration prompt. Match that format closely: the user prefers it because it shows exactly **where and when** each thing matters.

- **Split into generations** by location or scene, roughly 8–15s each, instead of one long pass. When one moment fails, you reroll one section. Beats inside each generation sum exactly to its duration.
- **Voice continuity:** attach Gen 1's output as `@video1 — VOICE REFERENCE ONLY` in every later generation.
- **A talking product never gets a generated voice.** Give it a visual speaking cue (a light that pulses) with room tone during its lines, and record its voice later with one TTS voice.
- **Phone and app screens are never visible** in the AI footage, only their glow on faces. Mark an `INSERT SLOT` wherever a real screen recording cuts in. Seedance garbles UI, and the real interface is the product proof.
- **Pauses:** Seedance shortens them. Write holds explicitly ("the camera does not move and does not cut"), put "no early cut" in NEGATIVE, and tell the user to reroll a short hold. A long pause can be trimmed; a short one can't be lengthened.
- No readable text anywhere except the product's own label. End cards and supers go in during the edit.
- The STYLE grade family and the NEGATIVE block stay consistent across generations so they cut together.

### Stage 6 — Edit map

Finish with:
- a table of order / source (Gen N shots, Insert X) / content
- estimated runtime, what to trim first to hit the target, screen inserts at about 1–1.5s each
- music map: where it's absent, where it enters, where it drops out (usually silence under the attachment beat), where it lands a hit
- audio: keep his dialogue and natural SFX, mute any generated product voice, record all product lines in one session with the same settings, run a voice-changer pass if his voice drifts between generations
- takes: 3–4 per generation, picked on performance and timing, not on how pretty they look

## Delivery format

First reply (default):
1. **Product read** — 2–3 sentences: the positioning and the signature moment.
2. **The insight** — the one line.
3. **The script** — titled, beat by beat as above, ending on the end card.
4. **Production notes** — 3–4 short items that change how it gets made (screens, compliance, casting, how it splits into generations).
5. A one-line offer to write the assets and Seedance prompts.

Second reply: asset prompts → elements list → one code block per generation → edit map.

Keep the prose around the deliverables conversational and short. Put every prompt in a code block so it copies clean.

## Reference files

- `references/storytelling-framework.md` — the full reaction-led method. Read before every script.
- `references/asset-prompts.md` — character, wardrobe, supporting cast, product and location templates. Read before Stage 4.
- `references/seedance-format.md` — prompt template, HARD RULE library, standard STYLE and NEGATIVE blocks, and a full calibration prompt. Read before Stage 5.
- `references/worked-examples.md` — Pocket, the focus shot (and why draft 1 failed), Napkin Math "The Collector". Read when shaping an insight or calibrating escalation. Add each finished ad here.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
