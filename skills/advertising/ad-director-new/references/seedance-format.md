# Seedance prompt format

The user's preferred format: bold section headers, timecoded beats in fixed order, and named HARD RULE blocks for anything the model tends to get wrong. It works because it shows exactly **where and when** each thing matters.

## Contents
1. Template
2. Writing conventions
3. HARD RULE library
4. Standard STYLE, CONTINUITY and NEGATIVE blocks
5. Calibration prompt (Napkin Math, Gen 1)

---

## 1. Template

```
9:16 VERTICAL — TOTAL [X]s — [N] SHOTS[ across TWO ACTS split by ONE HARD CUT at Ys], ALL HARD CUTS. [Genre and tone, e.g. Deadpan American comedy, grounded naturalism]. Shot-on-film character grade, fine organic 35mm grain. [One location / N locations]. Dialogue in natural, casual [market] English.[ Kabir's voice matches @video1.]

**SCENE CONTEXT**
[One paragraph: who, where, what happens, the emotional arc from first beat to last, and where the comedy or emotion lives — usually "entirely in the reactions".]

**INPUT ROLES**
- **@[character] — IDENTITY ONLY.** Take the person 100% and lock him: [only features visible in his sheet], [identity marker] (ON at all times), [wardrobe for this generation]. NEVER the lighting or grey backdrop of his reference. EXACTLY ONE OF HIM.
- **@[product] — PRODUCT ONLY.** Take its shape, [cap/details], label layout, colours, material and proportions EXACTLY from the reference. The label is never redesigned, re-lettered or given invented text. NEVER the lighting or backdrop of its reference.
- **@[location] — LOCATION ONLY.** Geography and materials only: [key elements]. No people, framing or lighting from the reference. Any signs, posters or papers remain SOFT ABSTRACT shapes — no readable text.
- **@video1 — VOICE REFERENCE ONLY** for [names]' voices. Do not copy its location or shots. (Gen 2 onward.)

**FORMAT MODE**
Controlled [N]-shot sequence, ALL HARD CUTS, no dissolves. [Pacing: where it's fast, where it slows, and why]. [Staging rule, e.g. Kabir left, Jake right — never swap sides]. Same characters and wardrobe in every shot.

**THE ACTION — timecoded beats (fixed order, must NOT be reordered)**

`0:00–1.5` · SHOT 1 — [Framing, angle, camera]. [Action, physical and specific].
  [Name] ([performance note]): "[Line.]"

`1.5–3.0` · SHOT 2 — HARD CUT. [...]

`— INSERT SLOT A (cut in real screen recording of [what] in the edit) —`

[...]

[Beats sum exactly to X.0s.]

**[NAME] — HARD RULE**
[Only the rules this generation needs — pick from the library below.]

**CAMERA**
[Per section. Tie each choice to the emotion: close-ups where we must read his face, two-shots where the joke lives between people, locked-off where stillness is the point.]

**LIGHTING**
Motivated only. [Per scene: key, fill, practicals, screen glow]. No lighting inherited from reference images.

**STYLE AND GRADE**
[Standard block, section 4, plus a palette line for this setting.]

**CONTINUITY + POSITIVE CONSTRAINTS**
[Standard block, adapted.]

**NEGATIVE**
[Standard block plus this generation's specific failure modes.]

**AUDIO**
[Diegetic sounds per scene. Which voices speak, in what accent. Music: usually NONE — the score goes in during the edit.]
```

## 2. Writing conventions

- **Header line** carries aspect ratio, total length, shot count, the cut rule, tone, grade and language — the model reads it first.
- **Timecodes** are `` `start–end` `` in backticks with a shot number. Every beat inside a generation sums exactly to its duration; say so at the end of THE ACTION.
- **Dialogue** sits on an indented line: `Name (performance note): "Line."` Performance notes are specific and playable: "dead calm, each word separate", "grudging, reluctant", "barely audible".
- **Delayed reactions are written as beats**: "A beat of him staring. His face softens." "Another beat." "HOLD a full silent second on his face after the line. Do not cut early."
- **Cut markers** between acts or scenes: `` `— HARD CUT · INSTANT SNAP · 15.0s —` `` and scene labels like `— SCENE B · GAS STATION, 11 PM —`.
- **Insert slots** for real screen recordings: `` `— INSERT SLOT B (real screen recording: hot dog card reveal) —` ``. Place them where the edit will cut, and write the shot after the slot as the reaction to it.
- **Caps for the rules the model must not break**: EXACTLY ONE, NEVER, HARD CUT, LOCKED, NO.
- **Generation length**: ~8–15s. Split by location or scene. Long scenes with one location can be one generation.

## 3. HARD RULE library

Use only the blocks the generation needs, adapted to the product and scene.

**PHONE SCREEN — HARD RULE** (any app product)
```
The phone screen is NEVER visible to the camera. It always faces away from the lens or lies flat facing up toward [him], shot from the side. Its only presence is a soft cool glow on the faces looking at it. NO UI, NO text, NO app, NO images on the screen in any frame — the real app screen is added later in the edit.
```

**[PRODUCT] SPEAKING — HARD RULE** (a product that talks)
```
[Product] has no mouth and no screen. When [Product] speaks, its [light window] pulses soft warm amber in a gentle speech-like rhythm, then settles to a dim idle glow. [Product]'s voice is NOT generated — during [Product] beats the audio is room tone only. In those beats [he] LISTENS: still, eyes on the device.
```

**PRODUCT SCALE & HANDLING — HARD RULE** (a physical product he holds or uses)
```
@[product] is a SMALL [size] [type] — roughly [size relative to his hand], [how it sits in his grip]. It NEVER grows, never becomes [larger variant], never shrinks to [smaller variant]. Label, cap and colours are identical in every shot; the label never re-letters, never scrambles, never gains invented text. [State changes with shot numbers: cap cracks in SHOT 8; empty after SHOT 9; from Xs on it is EMPTY and CAP-OFF, cap resting beside it — continuity locked.]
```

**POV — HARD RULE**
```
A genuine first-person POV: the camera IS his eyes, looking down at his OWN two hands — [what each hand does]. NOT a third-person shot, NOT a mirror, NOT another person's hands. Only his two hands, [the product] and [prop] in frame.
```

**THE HOLD — HARD RULE** (a pause that is the joke)
```
[Timecode] — [He exits frame / he stares]. [What stays in frame]. Nothing moves. The camera does not move and does not cut. This hold is the joke — it lasts the full [N] seconds.
```
Tell the user: Seedance shortens pauses; reroll if the hold comes back short. A long pause can be trimmed in the edit; a short one can't be lengthened.

**THE ACT-BREAK CUT — HARD RULE** (two-act structure)
```
[Xs] is an INSTANT HARD CUT. NO fade, NO dissolve, NO cross-blend, NO whip-pan, NO light-streak, NO morph, NO slow-motion ramp into the cut. Frame to frame: [last frame of act 1] → the very next frame is [first frame of act 2].
```

**STAGING — HARD RULE** (two people facing each other)
```
[A] sits on the left of the [booth/table] and [B] on the right in every shot — never swap sides (180° rule).
```

**FOOD & PROPS PHYSICS**
```
[Exactly which props, how many, their state]. Identical in every shot. [Nobody eats on camera / nobody touches X]. Props behave physically — [rests with weight, never moves on its own, never duplicates]. No brand logos on anything — [cups, napkins, boxes, signage] all plain or unlabelled.
```

**SURREAL PHYSICS — HARD RULE** (when a scene breaks reality; use sparingly — the effect must never replace his reaction)
```
This is [exactly what it is, e.g. STOPPED TIME], NOT [the thing the model will default to, e.g. zero gravity]. [What stays still and how completely]. ONLY [he] moves: [how, with natural gravity on body, clothes and hair]. [What else stays solid and real].
```

**GENERIC SCREENS — HANDLE SURGICALLY** (a screen that must be seen but isn't the product)
```
The [phone/laptop] shows soft generic [notification bars / document lines] — rounded rectangles with blurred unreadable shapes. NO real app icons, NO logos, NO names, NO readable text, ever.
```

## 4. Standard STYLE, CONTINUITY and NEGATIVE blocks

Keep these identical (apart from the palette line) across every generation of one ad so they cut together.

**STYLE AND GRADE**
```
SHOT-ON-FILM, ONE grade family across all shots: [palette for this world, e.g. warm, slightly nostalgic American-diner palette — cherry reds, creams, chrome highlights], soft true blacks, restrained saturation, very fine organic 35mm grain, gentle halation on [lamps, chrome, screens, the product's light], shallow depth of field. Real skin texture — pores, stubble, under-eye darkness. NO clean commercial polish, NO HDR, NO teal-orange, NO beauty smoothing.
```

**CONTINUITY + POSITIVE CONSTRAINTS**
```
Same [characters'] faces and wardrobe in every shot; [glasses] always on and straight. [Staging rule]. EXACTLY ONE of each person, EXACTLY ONE [product], ONE phone per person, ONE [plate/prop]. [Product state before/after]. Correct anatomy — five fingers per hand, especially on [the specific hand actions in this generation].
```

**NEGATIVE**
```
No visible phone UI, text or images. No second [him], no clone, no reflection-twin[ in windows or windshield]. No readable text, logos, menus, signage, captions, subtitles, timecodes or watermarks anywhere[ except the product's own label]. No dissolves or fades. [No early cut after "LINE".] [No camera movement in SHOT N.] [No swapped sides.] No glowing eyes, energy auras, sparkles or superhero VFX. No plastic or waxy skin, no beauty filter, no cartoon or 3D-render look, no warped glasses, no extra or fused fingers.
```

**AUDIO** default: diegetic only, per scene; only named characters speak, in natural [market] English; a talking product is room tone only; **NO music** — the score goes in during the edit. Never name or request a copyrighted track; if music must be generated, write "ORIGINAL minimal cue — no named track, no recognizable melody, no lyrics".

## 5. Calibration prompt — Napkin Math, Gen 1 (diner, 9.0s)

A complete, approved example. Match its density and tone.

```
9:16 VERTICAL — TOTAL 9.0s — 6 SHOTS, ALL HARD CUTS. Deadpan American comedy, grounded naturalism, shot-on-film character grade, fine organic 35mm grain. One location. Dialogue in natural, casual American English.

**SCENE CONTEXT**
Two friends in a diner booth. The food arrives, and one of them reaches for a fry — Kabir stops him with dead-serious urgency and photographs the plate like it's evidence. His friend Jake is baffled. Kabir explains he doesn't "track" food, he "collects" it. Then Kabir looks at his phone and his face lights up with pure delight, like he just pulled a rare trading card. Jake, against his will, leans in to see — and gives in. The comedy lives entirely in the reactions: Kabir's absolute seriousness, Jake's confusion, and his reluctant surrender.

**INPUT ROLES**
- **@kabir — IDENTITY ONLY.** Take the person 100% and lock him: the exact face, jawline, nose and lips, warm light-to-medium brown skin, thick dark eyebrows, sparse moustache and patchy stubble, thick dark hair swept up and back to one side, the black rectangular thick-rimmed glasses (ON at all times), the cream pale-yellow pinstripe overshirt worn open over a white crew-neck tee. NEVER the lighting or grey backdrop of his reference. EXACTLY ONE OF HIM.
- **@jake — IDENTITY ONLY.** Take the person 100% and lock him: face, short messy light-brown hair, light stubble, faded navy crewneck sweatshirt. NEVER the lighting or grey backdrop of his reference. EXACTLY ONE OF HIM.
- **@diner — LOCATION ONLY.** Geography and materials only: red vinyl booth, chrome-edged Formica table, window with afternoon light, counter and stools behind. No people from the reference. Any signs or menus remain SOFT ABSTRACT shapes — no readable text.

**FORMAT MODE**
Controlled 6-shot sequence, ALL HARD CUTS, no dissolves. Comic timing is king: the pauses before lines are as important as the lines. Kabir sits on the left side of the booth and Jake on the right in every shot — never swap sides (180° rule). Same @kabir, same @jake, same wardrobe in every shot.

**THE ACTION — timecoded beats (fixed order, must NOT be reordered)**

`0:00–1.5` · SHOT 1 — Wide two-shot across the booth, eye level. A plate lands on the table between them: a burger with a pile of golden fries, a pickle spear, a small ramekin of ketchup. Jake immediately reaches across for a fry, hand extending over the plate.

`1.5–3.0` · SHOT 2 — HARD CUT. Close-up on @kabir. His hand snaps up, palm out, eyes locked on Jake's hand. Completely serious.
  Kabir (dead calm, each word separate): "Don't. Touch. Anything."

`3.0–4.3` · SHOT 3 — HARD CUT. Two-shot. Jake FROZEN mid-reach, fingers an inch from the fries, eyes sliding up to Kabir. Kabir slowly raises his phone flat over the plate, screen facing up toward himself — the camera sees only the phone's back and edge. He frames the shot with surgical focus, adjusting the angle once.
  Jake (slowly retracting his hand, baffled): "...Since when do you track food?"

`4.3–5.5` · SHOT 4 — HARD CUT. Tight on @kabir, eyes still on his phone, not looking up. Totally matter-of-fact.
  Kabir: "I don't. I collect it."
  His thumb taps the phone once.

`— INSERT SLOT A (cut in real screen recording of the card reveal in the edit) —`

`5.5–7.0` · SHOT 5 — HARD CUT. Close-up on @kabir, face lit from below by the soft cool glow of his phone screen (screen itself NOT visible). His expression transforms: eyebrows rise, a slow delighted grin spreads — the face of someone who just pulled a rare card. He tilts the phone slightly to admire it. Hold on the reaction.

`7.0–9.0` · SHOT 6 — HARD CUT. Wider two-shot. Jake tries not to care — then slowly, against his will, leans across the table to peek at Kabir's phone (screen faces away from camera). A beat of him staring. His face softens.
  Jake (grudging, reluctant): "...Okay, that's kinda cute."
  Kabir doesn't look up, just nods, satisfied. Hold.

**PHONE SCREEN — HARD RULE**
The phone screen is NEVER visible to the camera. It always faces away from the lens or lies flat facing up toward Kabir, shot from the side. Its only presence is a soft cool glow on the faces looking at it. NO UI, NO text, NO app, NO images on the screen in any frame — the real app screen is added later in the edit.

**FOOD & PROPS PHYSICS**
One plate only: burger, fries, pickle, ketchup ramekin — identical in every shot, untouched (nobody eats; Jake never takes a fry). The plate never moves on its own, never duplicates. No brand logos on anything — cups, napkins, bottles, ketchup — all plain or unlabelled.

**CAMERA**
Grounded and observational, eye level, lightly handheld — like a sitcom shot on film. Shots 2, 4 and 5 are close-ups because we need to read Kabir's face; Shots 1, 3 and 6 are two-shots because the joke lives in the relationship between them. No fast moves, no whips — the comedy is in timing, not camera.

**LIGHTING**
Motivated only: warm afternoon daylight through the diner window as key, warm overhead pendant fill, soft cool phone-screen glow on faces in Shots 5 and 6. No lighting inherited from reference images.

**STYLE AND GRADE**
SHOT-ON-FILM, ONE grade family: warm, slightly nostalgic American-diner palette — cherry reds, creams, chrome highlights — soft true blacks, restrained saturation, very fine organic 35mm grain, gentle halation on chrome and window light, shallow depth of field. Real skin texture. NO clean commercial polish, NO HDR, NO teal-orange.

**CONTINUITY + POSITIVE CONSTRAINTS**
Same @kabir and @jake faces and wardrobe in every shot; Kabir's glasses always on and straight. Kabir left, Jake right, always. EXACTLY ONE plate, ONE phone. Correct anatomy — five fingers per hand, especially on the raised palm, the reach and the phone grip.

**NEGATIVE**
No visible phone UI, text or images on screen. No third person at the table, no clone, no reflection-twin, no waitress face (at most her forearm setting the plate in Shot 1). Nobody eats. No readable text, logos, menus, captions or subtitles anywhere. No dissolves or fades. No swapped seating sides. No plastic skin, no beauty filter, no cartoon look, no warped glasses, no extra or fused fingers.

**AUDIO**
Diegetic diner ambience: low murmur of other diners, cutlery clinks, a coffee pour in the distance, the plate landing on Formica. Dialogue only from Kabir and Jake, natural American English, casual and unpolished — Kabir flat and serious, Jake confused then reluctant. A soft phone-tap in Shot 4. NO music. NO other voices.
```
