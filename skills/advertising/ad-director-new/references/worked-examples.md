# Worked examples

Three ads made with this method, including one that went wrong. Add each finished ad at the bottom in the same shape: product read, insight, script, what worked, lessons.

## Contents
1. Pocket — AI companion device (dialogue comedy)
2. Focus shot — 60ml drink (the draft that failed, and the fix)
3. Napkin Math — food diary app, US audience ("The Collector")
4. Lessons carried forward

---

## 1. Pocket — AI companion device

**Product read.** A small AI device on a charging dock that remembers you. Assumed a physical palm-sized pebble with one frosted light window (if it were an app, the prop becomes a phone).

**Insight.** A guy starts treating an AI like a person without realizing it.

**Emotional path.** Casual → suspicious → impressed → takes its advice → catches himself thanking it → attached.

**Script (30s, three generations)**

GEN 1 — Bedroom, night (0–15s)
- KABIR: "Okay. One question." / POCKET: "Is this about Riya again?"
- KABIR: "...Did you just—" / "What did I tell you yesterday?" / POCKET: "That you'd be asleep by eleven."
- KABIR (guilty glance at the dark window): "...That's actually insane."
- KABIR: "Should I text her?" / POCKET: "Not at 2 a.m."
- KABIR: "Yeah. You're right. Thanks, man." (beat) "Why did I just thank you?"
- POCKET (VO bridging the cut into Gen 2): "You always do."

GEN 2 — Montage (15–24.5s)
- Morning, face in pillow: "I don't wanna go to work." / "So don't." / "Don't encourage me."
- Kitchen: "Enough salt?" / "Taste it again." / "You're literally becoming my mother."
- Late night, dark, whisper: "You awake?" / "Always." / "Good."

GEN 3 — Doorway, morning (~8s)
- KABIR: "See you later." / exits — EMPTY FRAME HOLD / leans back in: "...Okay, that was weird."
- End card: Pocket — The AI you weren't expecting to get attached to.

**Directing choices that worked**
- Close-ups tighten progressively (Shots 3–6) as Pocket gets more personal; the final Gen 1 shot is locked off.
- The montage drops from energetic handheld to a completely locked final shot ("You awake?") — the camera change is the emotional change.
- The empty doorway hold is the joke. It's the one directing decision the model can't make; it happens on the edit timeline.
- A wardrobe change for Gen 3 signals days have passed.

**Production lessons**
- Pocket's voice is never generated (every generation invents a new voice). It speaks through an amber light pulse; the VO is recorded in one TTS session and laid in the edit.
- Pocket's voice: warm, dry, deadpan friend, fairly gender-neutral. Not a robot assistant, not flirty — a romantic-sounding voice next to "should I text her" makes it read as "AI replaces relationships".
- The original draft ran ~45s and Pocket's replies weren't written. Cut first, write the product's lines before generating anything.

Gen 3 as a prompt beat (the hold pattern):
```
`2.0–3.5` — At the threshold he stops and turns back toward Pocket, automatic and warm, like saying bye to a roommate.
  Kabir: "See you later."
  Pocket gives one small pulse.
`3.5–5.5` — He steps out of frame. The door stays half open. EMPTY FRAME — nothing moves, daylight spill, room tone. The camera does not move and does not cut. This hold is the joke.
`5.5–6.8` — He leans back into frame through the doorway, frowning at himself.
  Kabir: "...Okay, that was weird."
  He pulls the door shut. Latch click.
```

---

## 2. Focus shot — 60ml drink (the draft that failed)

**Draft 1 concept.** Act 1: he can't focus — phone buzzing, horns, fan, notifications, quick handheld cuts. He downs the 60ml shot, sets it down with a CLACK. HARD CUT at 15.0s: the room vanishes into a silent black void, every distraction frozen mid-air (phone mid-buzz, sticky notes mid-fall, a pen mid-roll), and he types calmly in a pool of lamp light. Product macro to end.

**Why it failed the method.** It's a before-and-after: problem → product → spectacular effect. The frozen-world effect does the work, and his reaction barely changes after the snap. There's no escalation in his behavior, no discovery, no attachment, no emotional conclusion — just a visual.

**What it got right (format).** Clear two-act structure with an instant act-break cut; strong HARD RULE blocks (product scale and handling, POV cap-crack, stopped-time physics, act-break cut, generic screens). These are now in the HARD RULE library in `seedance-format.md`. The format is reusable; the concept is not.

**The reworked concept (method-correct).** He becomes comically, absurdly locked in. His phone rings, his mom calls him for dinner, a friend waves food in his face — each distraction bigger than the last, and each time he ignores it more completely. Then he surfaces, sees the work is finished, looks at the empty 60ml bottle, and after a long pause: "...what's in this?" The escalation lives in what he ignores; the payoff is his own astonishment.

**Production lessons**
- Build the product element from real photos; small label text warps in motion. If the hero packshot warps, replace it with a real phone-shot packshot graded to match.
- Supplement ads: show focus as a feeling, never as a claim. End card = brand name + a line like "Lock in."

---

## 3. Napkin Math — "The Collector" (US audience)

**Product read.** A food diary built to be kept — explicitly not a calorie tracker. Logging that doesn't feel like a chore, patterns noticed over weeks, no punishment or perfection. Signature moment: every logged meal comes back as a pixel-reveal trading card (a star, a "PC:" photo credit, a date), and the cards fill a monthly calendar like a sticker album. The nutritionist page pitches dietitians; the ad was built from the consumer positioning. US audience → trading-card and pack-opening culture.

**Insight.** A guy who has quit every food tracker starts treating his meals like collectibles. The escalation is how seriously he takes it; the payoff is realizing he's finally stuck with something.

**Script (~30s)**

1. REACTION — hook (0–4s). Diner booth. Burger arrives; friend Jake reaches for a fry.
   KABIR (dead serious, hand up): "Don't. Touch. Anything." Jake freezes. Kabir raises his phone over the plate like a surgeon.
   JAKE: "...Since when do you track food?" / KABIR (not looking up): "I don't. I collect it."
   *Audience knows:* this guy is acting strange about a burger; they don't know why — that's the hook.
   *Shot:* medium two-shot for the reach and the block, then tight on Kabir for the deadpan line.

2. DISCOVERY (4–9s). Insert: the card reveal. Kabir lights up like he pulled a rare card. Jake leans in, trying not to care.
   JAKE (grudging, beat): "...Okay, that's kinda cute."
   *Audience learns:* the app turns a meal into a card, and it's delightful.
   *Shot:* close-up so the reveal lands on his face first, then wider for Jake's surrender; hold the lean-in (delayed reaction).

3. ESCALATION (9–21s), three beats, each more extreme and more sincere:
   - Office: coworker offers a donut. "Wait." He photographs it on a napkin with the same reverence. She stares.
   - Gas station, 11 p.m., in his car with a hot dog. Card reveals. Quietly moved: "...It didn't even judge me."
   - Bed, night. Types "Why am I starving by 10 a.m. every day?" The answer comes from his own logs. Sits up. "...Huh." (beat) "Okay, that's actually useful."
   *Audience learns:* it's in his whole life; it doesn't shame you; it understands you — three product truths as three reactions.
   *Shot:* office and gas station quick and handheld; the bed beat static, screen-lit — the relationship turns from fun to trust.

4. ATTACHMENT (21–27s). Sunday couch, scrolling the calendar full of food stickers. Thumb stops. Counting.
   KABIR (quiet): "Wait." (beat) "That's thirty days." (longer beat, lowers the phone) "I've never done anything for thirty days."
   *Audience learns:* the emotional conclusion and the brand message in one line.
   *Shot:* locked medium, very slow push to close-up; minimal sound; a full silent second after the line.

5. PAYOFF — button (27–30s). Back at the diner. Kabir reaches for a fry — Jake's hand shoots up. "Don't." Phone over the plate. JAKE (defensive, not looking up): "...What? I'm on day four."
   End card: Napkin Math — The food diary you'll actually keep.
   *Why:* the joke reverses, and it quietly sells the social side of the app without explaining it.

**Generations.** Gen 1 diner hook + discovery (9.0s, full prompt in `seedance-format.md`). Gen 2 escalation montage (12.0s: office in the overshirt, car and bed in the home outfit; the handheld → static shift is the emotional shift). Gen 3 couch attachment + diner payoff (10.0s, hard cut at 6.5s; diner framing matches Gen 1 exactly so the callback reads).

**Edit map**

| Order | Source | Content |
|---|---|---|
| 1 | Gen 1, Shots 1–4 | "Don't. Touch. Anything." / "I collect it." |
| 2 | Insert A | Burger card reveal (real recording) |
| 3 | Gen 1, Shots 5–6 | Delight, then "kinda cute" |
| 4 | Gen 2, Shots 1–3 | Donut, then hot dog |
| 5 | Insert B | Hot dog card reveal |
| 6 | Gen 2, Shots 4–5 | "It didn't even judge me," then typing in bed |
| 7 | Insert C | The 10 a.m. question and the app's answer |
| 8 | Gen 2, Shot 6 | "Huh. That's actually useful." |
| 9 | Insert D | Calendar scroll |
| 10 | Gen 3, Shots 2–5 | "Thirty days," then Jake: "I'm on day four" |
| 11 | End card | Napkin Math — The food diary you'll actually keep. |

Runs ~36s. To hit 30, drop the office donut beat first — the hot dog carries the escalation alone. Screen inserts 1–1.5s each; show just enough of Insert C's answer to register. A light, playful original cue from the montage onward; cut it completely for the couch realization.

**Production lessons**
- Record the phone screens for real. AI footage shows only his screen-lit face; the real interface is cut in at INSERT SLOTs.
- Stay out of diet culture: no weight, calories or good/bad food. It matches the brand's no-judgment stance, and Meta's US ad policies restrict negative body image and before/after weight claims. The hot dog line carries "no judgment" without saying it.
- US casting and setting: Kabir as an Indian-American guy, a new turnaround for Jake, American dialogue and places.

---

## 4. Lessons carried forward

- Start from behavior, not features. If the concept is a before/after with a visual effect, rework it.
- Write the product's lines and the pauses before generating anything.
- Split by location into ~8–15s generations; use `@video1` for voice continuity.
- Never generate the product's voice or an app's screen; record them for real.
- Seedance shortens pauses. Write holds explicitly and reroll short ones.
- Character sheets come from the user's real photo with no invented features.
- Keep the identity marker (glasses) on in every scene.
- The last directing decisions — the length of a hold, where music drops — happen on the edit timeline.
