# AI and Hybrid Ad Production (snapshot: September 2026)

For Mode 2 and for critiquing AI output. Directing skill is the scarce input: rendering is cheap, but the idea, casting choices, emotional performance, selection and edit are still human work.

## Contents
1. Toolchain snapshot
2. Case studies with documented workflows
3. Director skill → AI workflow translation
4. Real vs AI split rules
5. The shot prompt template
6. Lock sheet and continuity
7. Take budget and curation
8. AI-tells checklist
9. Edit and sound
10. Evidence: where AI works and fails

---

## 1. Toolchain snapshot (verify before recommending)

Rankings conflict across leaderboards and change monthly. One September 2026 snapshot put Kling v3 on top, while another named Wan 3.0 #1. If web search is available, check current versions, access and pricing. If not, say this is a September 2026 snapshot.

| Need | Options (Sept 2026) | Notes |
|---|---|---|
| Dialogue with native audio, strong prompt adherence | Google Veo 3.1 | The Kalshi spot was made on Veo 3 |
| High motion, multilingual lip sync, multi-shot storyboard mode | Kling 3.0 | Good for localisation-heavy work |
| Camera control; generative edits of existing footage | Runway Gen-4.5 | Useful for hybrid (real footage + AI changes) |
| Top arena scores, limited access | ByteDance Seedance 2.x | Credited on Moonshot's Tata film |
| Open-weight / self-hosted | Wan | |
| Others | Luma Ray, MiniMax Hailuo, PixVerse, Grok Imagine | |
| AI UGC avatars | **Arcads**: 300+ AI actors built from consenting performers, fast batch variants, weaker on product handling and emotional range. **HeyGen**: voice cloning and multilingual localisation. **Creatify**: product URL → video. **MakeUGC** | Avatars presented as real customers = fake testimonial risk |
| **Discontinued** | OpenAI Sora | App shut 26 April 2026, API shut 24 September 2026. Don't build on it |

---

## 2. Case studies

### PJ Accetturo — Kalshi, NBA Finals (June 2025)
- **Who:** a commercial director with 15+ years' experience.
- **Concept:** absurd characters doing wild things while featuring the brand. It suited Veo 3's strengths.
- **Workflow:**
  1. Rough script, co-written with an LLM.
  2. An LLM turns the script into a shot list and prompts, about five at a time, because quality slipped with bigger batches.
  3. Every prompt fully re-describes setting, character and tone, as if the model knew nothing about the shots before or after.
  4. Generate in Veo 3 — about 300–400 generations for 15 usable clips.
  5. Edit in Premiere or CapCut.
- **Result:**
  - About $2,000 in production cost and 2–3 days of work.
  - Kalshi said it was on track for about 20 million impressions.
  - Traditional production quotes had been in the six-to-seven-figure range.
- **Problems he flagged:** unwanted subtitles and inconsistent character voices.
- **Lesson:** concept, casting choices and edit were human. AI replaced the shoot, not the director.

### Coca-Cola "Holidays Are Coming" AI (2024, 2025)
- **Studios:** Secret Level (Jason Zada) and Silverside AI (PJ Pereira, Rob Wrubel).
- **Control:** Coca-Cola's head of generative AI, Pratik Thakar, described controlling camera angles and physics through visual annotations mimicking a director's workflow.
- **Scale:** the brand's BTS voiceover claimed five specialists refined over 70,000 clips in 30 days (brand claim, not independently verified).
- **Aesthetic:** a slightly illustrated hyper-reality, chosen so it wouldn't compete with real footage.
- **Reception:** mixed to hostile. Many viewers missed emotional warmth.
- **Lesson:** technical control doesn't substitute for emotional performance. The masters' "being, not showing" gap is where AI still struggles.

### Moonshot — Tata Consumer Products (June 2026)
- **Credits:** directed by Anirudh More with Sun City Studios, with technical support credited to Seedance.
- **Script:** human-written by a comedy writers' team.
- **Goal:** footage that doesn't read as AI — stable character continuity, realistic lighting, mimicry of physical lenses.
- **Discipline:** weeks of renders were scrapped and restarted repeatedly.
- **Caveat:** its link to a specific Tata Simply Better oil spot is inferred from dates. Verify before citing.

### Other India examples
- **Tata Gluco+ "Piyo Goodness, Karo Greatness"** (May 2025). Idea by VML, fully AI-produced by RAIDS using different platforms for scene composition, characters, transitions and motion. RAIDS pitched it as fast, scalable and low-carbon.
- **Hyundai Motor India 30-years brand film** (June 2026). Heritage models recreated through a child's imagination. Hyundai calls it fully AI-led and afaqs says largely; no agency or tools were disclosed.
- **Dinshaw's rap-battle films** (February 2026). Entirely AI-generated and deliberately stylised rather than hyper-real.

### Industry pushback (India, afaqs, June 2026, paraphrased)
- Prathap Suthan: some agencies are packaging cost-cutting as innovation.
- KV Sridhar: without an idea, AI output is nothing.
- Vibhor Yadav: when everyone has the same tools, the real risk is sameness.

---

## 3. Director skill → AI workflow translation

| Director skill | AI-workflow equivalent | Source |
|---|---|---|
| Shot list / storyboard | One self-contained prompt per shot; re-describe setting, character, wardrobe, tone every time | Accetturo |
| Camera and lens language | Shot size, angle, movement, lens feel and light in every prompt | Moonshot, Coca-Cola |
| Casting | Lock a character reference (image-to-video, reference images, avatar choice) | Kuntz's casting rigour as the bar |
| Performance direction | Describe the emotional beat as physical behaviour, then pick from many takes | Varma/Madhvani principle; Coca-Cola backlash shows the risk |
| Continuity | Repeated descriptors, reference frames, scrap-and-restart | Accetturo, Moonshot |
| Coverage and takes | Generate volume, curate hard (about 20:1 early) | Accetturo |
| Editing rhythm | Human edit to platform pacing | Accetturo, ABCD |
| Sound | Native audio (Veo 3.1, Kling 3.0) or separate VO/music; check voice consistency | Accetturo |
| The idea | Still human | Sridhar |

---

## 4. Real vs AI split rules

**Must be real:**
- testimonials and reviews
- "I use this" personal-use claims
- product performance and results
- founder statements
- community members presented as real people

**Strong AI uses:**
- impossible or metaphor visuals
- stylised humour with obviously fictional characters
- environments and B-roll
- hook and angle volume
- product explainer visuals
- localisation of real, consented footage (film the presenter once, produce regional versions)

**Allowed with a label** (ASCI medium risk):
- realistic AI people or realistic AI scenes
- synthetic product-performance visuals
- replicated likeness or voice, even with consent

**Not allowed even with a label** (ASCI high risk):
- fabricated endorsements or testimonials
- exaggerated results
- deepfakes or likeness without consent

Details are in `compliance.md`.

For trust-led products (communities, services, health, finance), lead with real people and use AI around them, never instead of them.

---

## 5. The shot prompt template

Write every prompt so it could be generated alone, with no memory of other shots.

```
[SHOT] Shot size, angle, lens feel, camera movement (e.g., "medium close-up, eye level, 35mm feel, slow handheld push-in")
[CHARACTER] Full lock description every time: age, build, face, hair, wardrobe, colours
[SETTING] Place, time of day, key props, colour palette
[ACTION] One physical action with timing ("picks up the phone, glances at the screen, sets it face down")
[EMOTION AS BEHAVIOUR] "exhales, half-smiles, looks away", not "happy"
[LIGHT] Source, quality, colour ("soft window light from left, warm evening")
[STYLE] "handheld iPhone UGC, natural grain, slightly imperfect framing" OR "cinematic, anamorphic feel"
[AUDIO] Dialogue in quotes with delivery note + ambient sound
[DURATION] e.g., 6s
[AVOID] on-screen text or subtitles, logo warping, extra fingers, sudden wardrobe changes
```

**Rules:**
- Batch about five shots at a time.
- Keep a prompt log of what changed between takes and what improved the result.
- For UGC realism, ask for imperfection explicitly (handheld drift, natural grain, casual framing). Polished AI reads as an ad twice over.

---

## 6. Lock sheet and continuity

Build this before generating and paste the exact wording into every relevant prompt:

- **Characters:** name, fixed physical description, wardrobe per scene, voice description, reference image(s)
- **Product:** exact appearance, colours, label text, how it's held
- **Locations:** fixed description and palette
- **Style:** camera language, grade, grain, aspect ratio

**Continuity checks between shots:** wardrobe, hair, props, light direction, product label and voice. When drift appears, regenerate from the lock sheet rather than patching (Moonshot restarted repeatedly).

---

## 7. Take budget and curation

- **Budget:** expect about 20 generations per usable clip at first (Kalshi: 300–400 for 15). It improves with practice and tighter prompts.
- **Curation order:** performance truth → continuity → product accuracy → composition. A beautiful clip with a dead face loses to a rougher clip with a believable one.

---

## 8. AI-tells checklist (curation and critique)

- **Faces:** eyes lifeless or unfocused, emotion that doesn't reach the face, over-smooth plastic skin
- **Hands:** extra or fused fingers, impossible grips, product clipping through hands
- **Product:** label or logo warping, text garbled, product shape changing between shots
- **Continuity:** wardrobe, hair or props drifting; light direction jumping
- **Physics:** liquids, cloth and weight behaving wrongly
- **Audio:** lip-sync drift, voice changing between clips (Accetturo), unwanted auto-subtitles (Accetturo)
- **Ad-ness:** too-perfect composition and lighting that screams "ad" — Hott's point, in AI form

---

## 9. Edit and sound

- **Edit:** human edit in Premiere, CapCut or similar. Same pacing rules as UGC — hook 0–3s, 2+ shots by 5s.
- **Sound:** use native audio where it's convincing. Otherwise record real VO (with consent for any cloning) and license music. Check voice consistency across clips.
- **Labels:** add labels per `compliance.md` before export.

---

## 10. Evidence: where AI works and fails

**Against a full swap:**
- **Ipsos × Syracuse University Newhouse School** ("AI Ads Are Good Enough — And That's the Problem", May 2026): 20 real brand ads tested with 3,000 US consumers. Human-made ads were 14% stronger on short-term and 17% stronger on long-term effectiveness.
- **Klaviyo 2026 AI Consumer Trends** (about 8,000 consumers, 8 countries): nearly 1 in 5 see low-quality or generic AI brand content weekly. 32% say it lowers their trust (eMarketer reports 31%).
- **Ipsos Consumer Tracker** (August 2025): about two in three want humans making marketing and art.
- **Kantar** (September 2025): over 60% of US consumers worry generative AI leads to misleading ads.

**AI works well for:**
- hook and angle testing at volume
- explainers
- localisation
- impossible visuals
- stylised humour (Kalshi, Dinshaw's)

**AI fails at:**
- testimonials
- real product handling
- subtle emotion
- anything implying "real people"

**Caveat:** claims that AI UGC is the top-performing format mostly come from AI UGC vendors and agencies. No independent head-to-head conversion study was found.
