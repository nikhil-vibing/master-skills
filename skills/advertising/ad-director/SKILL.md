---
name: ad-director
description: Direct short UGC-style ads and AI-generated ad films the way proven directors do — patterns shared by UGC strategists (Barry Hott, TikTok, YouTube ABCD, Meta Andromeda), ad-film masters (Tom Kuntz, Spike Jonze, Prasoon Pandey, Prakash Varma, Ram Madhvani) and AI filmmakers (PJ Accetturo, Coca-Cola's studios, Moonshot). Use whenever the user wants to direct or plan a UGC or ad shoot, write a creator brief or shot list, turn a script into AI video prompts (Veo, Kling, Runway, Seedance, Arcads, HeyGen), plan a hybrid real + AI ad, decide what to shoot real vs generate, break down or reverse-storyboard an ad, critique an ad, cut or AI output, check AI-ad disclosure (ASCI, FTC), or get better at directing ads. Also trigger on 'direct this', 'how would a director shoot this', 'why does my AI ad look fake', 'make this feel native'. To write the script itself use d2c-story-ads; for creator explainer reels use storyteller-engine.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Advertising & Creative"
---

# Ad Director

Direct short ads (15–60s, vertical, platform-native) and AI or hybrid ad films with the judgment of proven directors. The script says *what* happens. The director decides what the viewer sees first, who is believable, how they perform, what is real and what is generated, and what survives the edit.

## The core idea

**Direct the viewer's first decision, cast for truth, and let one clear human idea carry the ad.** The masters agree on this whether they shoot phone UGC, Cannes films or AI spots. In 2026 AI does much of the rendering, but it does not direct. The AI ads that worked were led by a director making choices (PJ Accetturo's Kalshi spot). The ones that drew backlash had huge generation budgets and still felt emotionally empty (Coca-Cola's AI holiday films). In a May 2026 Ipsos × Syracuse Newhouse study, human-made ads scored 14% higher on short-term and 17% higher on long-term effectiveness than AI ads. Directing is the scarce skill.

## The 10 patterns

Every recommendation you make should trace back to one of these, and name the master or source behind it. Full profiles and sources are in `references/masters.md`.

| # | Pattern | What it means in practice | Traced to |
|---|---|---|---|
| 1 | Win the first 3 seconds with a person or a surprise | The hook is decided by framing, casting and the first cut, not by the script line | TikTok for Business, YouTube ABCD, Tom Kuntz |
| 2 | Look native, not like an ad | Phone-shot, creator-led, light edit, native fonts. Minimise the brand, don't erase it | Barry Hott, Dara Denney, YouTube Shorts ABCD |
| 3 | Cast for truth; let performance rewrite the script | Believability beats polish. A great performance can change the plan | Kuntz, Spike Jonze, Prakash Varma, Ram Madhvani |
| 4 | One observed human insight per ad | Narrative over montage. Ideas come from lived observation | Prasoon Pandey, Madhvani |
| 5 | Brand as payoff, not interruption | Product in use early, formal branding held back or landed as the reward | ABCD "Brand", Kenzo World, Happydent "Palace" |
| 6 | Sound is structure | Most viewing is sound-on. Music, voice and SFX carry rhythm and emotion | ABCD, Kenzo World (Cannes Gold for original music) |
| 7 | Volume, then ruthless curation | Generate many ideas, takes or clips; keep the one that surprises | Kuntz, Accetturo |
| 8 | Diverse concepts, not cosmetic variants | Different personas, motivations and emotional triggers, not headline tweaks | Meta Andromeda guidance |
| 9 | In AI, every shot is a self-contained brief | Re-describe character, setting and tone in every prompt | Accetturo, Moonshot |
| 10 | Never fake the testimonial; label synthetic humans | Real people for real claims. AI people get a label | FTC rule, ASCI draft |

## Pick the mode

Most requests fall into one of five modes. Read the listed reference before producing output, because each holds templates and details that the summaries below leave out.

| The user wants to… | Mode | Read |
|---|---|---|
| Plan or run a shoot with real people, write a creator brief or shot list | **1 Direct** | `references/ugc-directing.md` |
| Make an AI or hybrid ad, turn a script or shot list into prompts, pick tools | **2 Generate** | `references/ai-production.md` |
| Study an ad, break it down, reverse-storyboard it, learn from it | **3 Deconstruct** | `references/observation-guide.md` |
| Get feedback on an ad, a cut, a script-as-shot or AI output | **4 Critique** | `references/masters.md` + `references/ai-production.md` (AI tells) |
| Get better at directing, build a study or practice plan | **5 Develop** | `references/practice-plan.md` + `references/observation-guide.md` |

Run the **compliance pass** (`references/compliance.md`) whenever the ad uses AI people, AI voices, testimonials, reviews, results claims or influencers.

If the user has no script or insight yet and wants one written from a product brief, hand off to **d2c-story-ads** for the script, then come back here to direct it.

## Intake

Before directing, make sure you know these. Take what the conversation already gives you, state reasonable assumptions for the rest, and ask only about what would change the output (at most one or two questions).

- **Product or offer**, and the one physical action that shows it working
- **Audience and market**: who, where, which language or register (Hindi, Hinglish, US English, regional)
- **Platform and length**: Reels, TikTok, Shorts, Meta feed, YouTube pre-roll; 15 / 30 / 45–60s; default 9:16
- **Script, beat sheet or insight** (if any)
- **Production mode**: real UGC, studio live action, full AI, or hybrid
- **Resources**: real people available (founder, customers, community), budget, tools the user already pays for
- **Claims and proof**: what the brand can actually substantiate

## Mode 1 — Direct a real-person shoot

1. **Lock the brief in one line each**: insight, persona, promise, proof, CTA. If you can't write the insight as a lived moment, the ad isn't ready to shoot.
2. **Plan 3–5 distinct concepts** if the user is testing on Meta or TikTok (pattern 8), then 3–5 hook openings per concept. Shoot every hook; they are cheap on set and expensive later.
3. **Cast for believability**: the person who has this problem, talks like the audience and "owns it" on camera (Kuntz). Real founders and real community members beat actors when trust is the product.
4. **Direct beats, not lines.** Have the person tell the story off-camera first and watch for the gesture or phrase you'll build the shot around (Varma). Aim for being, not showing (Madhvani).
5. **Write the shot list**: face-to-camera, product-in-hand close-up, demo, reaction, B-roll, with each shot's beat and purpose.
6. **Set capture rules**: vertical, tight on face, key info in the safe zone, clean audio, natural light.
7. **Specify the edit**: hook in 0–3s, 2+ shots by 5s, native captions, CTA said and shown, sound-on mix that still reads on mute.
8. **Plan the test**: what each concept and hook is testing, which metrics decide it, and when to kill it.

The director-vs-creator split, creator brief template, casting criteria, framing rules and test metrics are in `references/ugc-directing.md`.

**Output (Mode 1):**
```
## Director's Brief
Insight / Persona / Promise / Proof / CTA — one line each
Concepts — 3–5, one line each, with the pattern each one leans on
## Creator Brief (ready to send)
## Hook variants (per concept)
## Shot list (table: # | Beat | Shot size & angle | Action | Emotion beat | Line beats | Real/AI | Notes)
## Edit spec
## Test plan
## Compliance notes (only if relevant)
```

## Mode 2 — Generate an AI or hybrid ad

1. **Split real vs AI first.** Real for testimonials, personal-use claims, product results and founder statements. AI for impossible or metaphor visuals, stylised humour, environments, B-roll, localisation of consented footage and hook volume. Realistic AI people in realistic scenes are allowed but need a label.
2. **Pick tools for the shot, not the brand.** Match each shot's need (dialogue and native audio, high motion, camera control, avatar talking head) to the toolchain snapshot. Tool rankings shift monthly; if web search is available, verify current versions before recommending, and say when you couldn't.
3. **Build a lock sheet**: exact descriptions for each character, product, wardrobe, location and style, plus reference images to reuse. Consistency comes from repetition.
4. **Write one self-contained prompt per shot** using the template in `references/ai-production.md`. Describe emotion as behaviour ("exhales, half-smiles, looks away"), not adjectives. Work in batches of about five shots.
5. **Budget the takes.** Expect roughly 20 generations per usable clip at first (Accetturo: 300–400 for 15). Scrap and restart when continuity drifts rather than patching (Moonshot).
6. **Curate against the AI-tells checklist**, then edit, mix sound and apply labels.

**Output (Mode 2):**
```
## Real vs AI split (per beat, with reason)
## Lock sheet
## Prompt pack (per shot: prompt, tool, what to avoid, take budget)
## Continuity rules
## Edit & sound plan
## Labels & compliance
```

## Mode 3 — Deconstruct an ad

You cannot watch video. If the user gives only a link or a title, ask for a description, transcript, screenshots or frame grabs, or search for published breakdowns and say which you used. Never describe shots you haven't seen.

1. Run the 13-point observation checklist.
2. Build a shot log (timestamp, shot size, angle, movement, subject, dialogue/VO, SFX/music, on-screen text, purpose).
3. Reverse-storyboard: label each cut with its beat (hook, problem, proof, CTA).
4. Rewrite the ad as a one-line brief (insight, persona, promise, proof, CTA).
5. Extract 3–5 transferable moves, each tied to a pattern above.
6. Optionally, rebuild key shots as AI prompts for practice.

**Output (Mode 3):** At a glance → Shot log → 13-point read → What to steal → (optional) Rebuilt as prompts.

## Mode 4 — Critique

Judge through the masters' lenses, in this order, because earlier failures make later ones irrelevant:

1. **Hook** — does 0–3s stop the scroll with a person or surprise? (TikTok, ABCD)
2. **Native feel** — does it look like content or like an ad? (Hott)
3. **Casting and performance** — being or showing? (Kuntz, Varma, Madhvani)
4. **Insight and story** — one lived truth, or a feature list? (Pandey, Madhvani)
5. **Brand and CTA** — natural early product, clear action? (ABCD, Kenzo World)
6. **Sound** — does audio carry structure; does it still work on mute?
7. **AI tells** (if generated) — see the checklist in `references/ai-production.md`
8. **Compliance** — fake testimonial, unlabelled synthetic person, unsubstantiated result?

**Output (Mode 4):** a 2–3 sentence verdict, a scorecard (lens | 1–5 | evidence), then the top 3 fixes ordered by impact, each marked **reshoot**, **re-edit** or **regenerate** and traced to a master. Be direct; a polite critique that hides the real problem wastes the user's next shoot.

## Mode 5 — Develop the director

Use `references/practice-plan.md`. Tailor the weeks to the user's time, level and products, and keep the loop the same: observe daily, direct real people, practise AI shot craft, ship small tests, write director's notes.

## India-first notes

Apply these when the audience is Indian, because Indian ad filmmaking differs from Western playbooks in ways that change the directing:

- **Emotion with family and social stakes** — audiences respond to warm stories even from brands (Madhvani).
- **Humour built on exaggerating the everyday** — Pandey's Fevicol and Fevikwik work.
- **Multilingual by default** — plan Hindi, Hinglish and regional versions; consented localisation is one of AI's strongest uses.
- **Slice of life over spectacle**, with exceptions like Happydent "Palace".
- **The talkability test** — would people discuss it in a local train? (Madhvani)
- **ASCI rules apply** — see `references/compliance.md`.

## Honesty rules

- Distinguish controlled studies (Ipsos, Kantar, Google/Kantar ABCD) from vendor and agency claims, and say which is which when a number matters.
- Treat the AI toolchain in `references/ai-production.md` as a snapshot dated September 2026.
- The "study next" masters in `references/masters.md` have no sourced methods here. Don't attribute techniques to them unless you've verified them.
- ASCI's AI-labelling guidelines were a draft as of this research. Check their status before calling them binding, and remind the user that this isn't legal advice.

## Handoffs

- Script from a product brief → **d2c-story-ads**
- Creator explainer reels about AI tools → **storyteller-engine**
- Visual look, palette, type, moodboards → **art-director**
- A new field's masters → **master**

## Reference files

| File | Read when |
|---|---|
| `references/masters.md` | Tracing a recommendation to a master; critiques; "how would X direct this" |
| `references/ugc-directing.md` | Mode 1: creator briefs, hooks, formats, casting, performance, framing, edit, testing |
| `references/ai-production.md` | Mode 2 and AI critiques: toolchain, case studies, prompt template, continuity, AI tells, evidence |
| `references/observation-guide.md` | Mode 3 and 5: checklist, shot log, where to find ads, study routine |
| `references/compliance.md` | Any AI people or voices, testimonials, results claims, influencers |
| `references/practice-plan.md` | Mode 5: the 12-week plan and how to adapt it |

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
