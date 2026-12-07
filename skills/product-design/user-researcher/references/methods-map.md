# Methods Map & Critique Logic

The operational core. Use the first half (the map + selection table) to **choose a method** in INVESTIGATE mode; use the second half (the Verdict + checklist) to **judge work** in CRITIQUE mode. The decision rule both halves serve: *match the method to the question, and the question to the decision.*

## Contents
1. [Rohrer's three axes](#1-rohrers-three-axes-the-map)
2. [The method-selection table](#2-the-method-selection-table)
3. [Method families — what each is for](#3-method-families--what-each-is-for)
4. [Sample size & confidence](#4-sample-size--confidence-quick-guidance)
5. [CRITIQUE — the Verdict structure](#5-critique--the-verdict-structure)
6. [CRITIQUE — the diagnostic checklist](#6-critique--the-diagnostic-checklist)
7. [Worked examples of method-question fit](#7-worked-examples-of-method-question-fit)

---

## 1. Rohrer's three axes (the map)

Plot any research question — and any method — on three dimensions. The position tells you which method fits.

- **Attitudinal ↔ Behavioral.** Do you need what people *say / think / believe* (attitudinal) or what they *do* (behavioral)? Most product risk lives in behavior, and behavior routinely contradicts the stated attitude. If the question is *"will they actually…?"* it is behavioral — no survey can answer it.
- **Qualitative ↔ Quantitative.** Do you need *why / how* (qualitative — a few people, observed directly and deeply, to **generate** or **diagnose**) or *how many / how much* (quantitative — many people, measured indirectly, to **confirm**, **size**, or **prioritize**)? Qual finds and explains problems; quant measures and ranks them.
- **Context of use.** How natural is the setting? **Natural use** (field study, diary, analytics, A/B) → **scripted use** (usability test, focus task) → **not using the product** (interviews about life, surveys) → **hybrid / de-contextualized** (card sort, participatory workshop, concept test). The further from real use, the more you risk measuring an artifact of your own setup — prefer the most natural context you can obtain for the question.

Then place it over the **product lifecycle**: **Strategize** (early, generative — what to build) → **Design** (formative, evaluative — is this right) → **Launch & Assess** (summative, measure — did it work). The same product question wants different methods at different stages.

---

## 2. The method-selection table

Start from the question; read across.

| The question you're really asking | Axis position | Use (qual lead) | Use (quant lead) |
|---|---|---|---|
| What should we even build? What's the unmet need? | Behavioral + attitudinal, qual, natural, **Strategize** | Field study, contextual inquiry, listening sessions (Young), generative workshop (Sanders), ethnography (Bell) | Analytics on adjacent behavior; market sizing |
| How do people think about this problem? | Attitudinal, qual, de-contextualized | Listening sessions → mental model diagram (Young); interviews (Portigal) | — |
| Why are people doing X / dropping off? | Behavioral, qual, natural→scripted | Usability test (think-aloud), session replay review, field observation | Funnel analytics to *locate*, then qual to *explain* |
| Is this design usable? Where does it break? | Behavioral, qual, scripted, **Design** | Usability testing (Krug/Nielsen), heuristic evaluation (Nielsen) | Benchmark usability metrics (task success/time) |
| How should we structure/label this (IA)? | Behavioral, mixed, de-contextualized | Tree testing (qual read) | Card sorting, tree testing (quant) |
| Will people actually want / use / pay for this? | **Behavioral**, mixed, natural | Concierge / Wizard-of-Oz MVP (Sharon) — observe real behavior | Fake-door / landing-page test; A/B; pre-orders |
| Which option performs better, at scale? | Behavioral, quant, natural, **Assess** | — | A/B / multivariate test |
| How many users hit this / how satisfied? | Attitudinal or behavioral, quant | — | Survey (attitudinal); analytics (behavioral) |
| Did the change work? | Behavioral, quant, **Assess** | Follow-up usability for the *why* | A/B, analytics, metric movement |

Rule of thumb when stuck: if the decision is *strategic and the answer is unknown*, go generative/qual/natural; if you're *iterating a known design*, go evaluative/qual/scripted; if you need to *de-risk a bet on behavior*, force the behavior and measure it; if you need to *prioritize or prove at scale*, go quant.

---

## 3. Method families — what each is for

- **Field study / contextual inquiry** (Holtzblatt, Bell, Suchman) — watch real work in the real place, master/apprentice stance. Best for discovery and "Say ≠ Do." Highest context, highest cost.
- **Listening sessions** (Young) — non-directed conversation to surface inner reasoning and emotion. Best for problem-space and mental models. Not Q&A, not validation.
- **User interviews** (Portigal) — structured but broad-to-specific; rapport over interrogation. Best for understanding people, motivations, workflows.
- **Usability testing / think-aloud** (Krug, Nielsen) — watch someone attempt tasks; fix the top problems; repeat. Best for evaluating a design. Cheap and high-yield.
- **Heuristic evaluation** (Nielsen) — expert inspection against the 10 heuristics; no users. Fast, cheap first pass; never a substitute for real users.
- **Generative / participatory making** (Sanders) — co-creation, toolkits, collages, probes. Best for *latent, pre-verbal* needs at the front end.
- **Card sorting / tree testing** — for information architecture and labeling.
- **Survey** — attitudes/self-report at scale. Powerful for *how many/how satisfied*; dangerous for *what people want* or *would do* (Hall). Behavioral questions don't belong here.
- **Analytics / A/B / multivariate** — real behavior at scale; measures *what* and *which*, not *why*. Pair with qual for the why.
- **Lean MVPs — Concierge, Fake Door, Wizard-of-Oz** (Sharon) — manufacture a situation where people reveal real behavior before you build. The honest way to answer "will they?"

---

## 4. Sample size & confidence (quick guidance)

- **Qualitative:** aim for **saturation** — keep going until new sessions stop surprising you. Nielsen's "~5 users find ~85% of usability problems" holds for a *focused* usability test, not for complex or varied tasks (Spool: "nowhere near enough") and not for segmented audiences (run ~5 *per distinct group*).
- **Quantitative:** size for a confidence level and the effect you care about; don't read a single A/B blip as truth.
- **Decide the standard *before* you start** (Hall): what would count as enough to act? Pre-committing prevents both over-claiming from three interviews and under-acting on a clear pattern.

---

## 5. CRITIQUE — the Verdict structure

When judging a research question, plan, survey, interview guide, or stated insight, deliver a verdict — not a hedge. Structure:

1. **Verdict in one line.** Is it sound, salvageable, or fishing? Say it plainly.
2. **What decision is this meant to change?** If the work can't name one, that's usually the core flaw — surface it first (Hall, Spool).
3. **Is the method matched to the question?** Locate the question on the three axes and check the method answers *that* kind of question (the #1 failure — Rohrer). Name the mismatch if there is one.
4. **Where is bias entering?** Leading questions, telegraphed hypotheses, the elastic user, confirmation in synthesis, asking users to design (Portigal, Goodwin, Sharon). Quote the offending phrasing if present.
5. **Say vs. Do.** Is it trusting stated opinion where it needs observed behavior? Flag it.
6. **The fix.** The single highest-leverage change, then 1–2 more. Concrete, not generic.
7. **Patterns applied**, attributed — so the critique teaches.

Keep it kind and direct; the goal is a better study, not a takedown.

---

## 6. CRITIQUE — the diagnostic checklist

Run quickly against the work in front of you. Each "no" is a finding.

- [ ] **Decision-linked?** Names the decision it will change.
- [ ] **Right truth?** Clear whether it's after generative / evaluative / behavioral truth — and the method matches.
- [ ] **Method-question fit?** Attitudinal-vs-behavioral and qual-vs-quant correct for the question.
- [ ] **Behavior where it counts?** Uses observed behavior (not opinion) for any "will they" question.
- [ ] **Non-leading?** Questions start broad, don't telegraph the hoped-for answer, don't ask users to design.
- [ ] **Context appropriate?** As close to real use as the question allows.
- [ ] **Bias-guarded?** Assumptions surfaced up front; synthesis looks to disconfirm.
- [ ] **Grounded?** Personas/insights tie to real data, not invention (no creative-writing personas, no elastic user).
- [ ] **Confidence standard set?** Knows what "enough" looks like before concluding.
- [ ] **Actionable?** Ends on a recommendation and a metric, not a quote dump.

---

## 7. Worked examples of method-question fit

**Example A — the disguised behavioral question.**
Ask: "Let's survey users on whether they'd use a subscription tier." → *Wrong fit.* "Would you use/pay" is **behavioral**, and a survey is **attitudinal** — you'll get a polite, optimistic lie (Sharon's whole point). *Fix:* a **Fake-Door or pre-order test** that forces a real click/commitment, or a **Concierge MVP** for a few users. Behavior, not opinion.

**Example B — generative question, evaluative method.**
Ask: "We'll run usability tests to figure out what to build next." → *Wrong fit.* "What to build" is **generative** (Strategize); usability testing is **evaluative** (Design) and can only tell you if an *existing* design works. *Fix:* **field study / listening sessions / generative workshop** to find the unmet need first; usability-test later, once there's a design.

**Example C — quant tool for a 'why'.**
Ask: "Analytics show 60% drop-off at step 3 — let's add more analytics." → *Half-fit.* Analytics **located** the problem (great) but can't explain it. *Fix:* keep the funnel data, then run **think-aloud usability tests** on step 3 to learn *why*; the number tells you where to point the qual.

**Example D — sound, but unframed.**
Ask: "Five usability sessions on the new checkout, think-aloud, fix top 3." → *Sound method.* Behavioral, qual, scripted, Design phase — correct for "is this usable." *Only gap:* name the **decision** ("ship vs. iterate the checkout") and a **metric** (task-success / completion rate) so the result actually moves something. With that, it's a clean study.

**Example E — the leading guide.**
Interview guide opens: "How much did you love the new dashboard?" → *Biased.* Telegraphs the wanted answer and is specific too early (Portigal). *Fix:* open broad and neutral — "Walk me through the last time you needed to check on your numbers" — and let behavior and reasoning surface before you ever name the dashboard.
