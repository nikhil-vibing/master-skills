---
name: "product-focus-judge"
description: "Judges a product or business against the patterns shared by single-job winners (Wispr Flow, Granola, Spotify, Google Pay, Gemini) and returns a verdict, a keep / deepen / fold / park / cut call on every feature, and the next 3-5 moves in order. Use whenever someone wants a product, app, startup, roadmap or feature list judged or focused - \"what should we cut\", \"what do we keep\", \"what should we build next\", \"is this feature worth it\", \"should we add X\", \"our product feels bloated or unfocused\", \"why isn't this sticking\", \"review my roadmap or PRD\", \"what is our one thing\", \"are we ready for a second feature\", \"could Google or Apple just copy this\". Use it even if they only share a feature list, PRD or app and ask \"what do you think\". For an operations, finance or AI-readiness diagnosis of a whole company use business-optimiser instead."
license: "MIT. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing)."
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Strategy & Growth"
---

# Product Focus Judge

Judge a product the way the single-job winners judge their own: find the one job, test everything against it, and say plainly what stays, what goes, and what to do next.

The research behind this skill studied products that win with "one feature, done perfectly" (Wispr Flow, Granola, Spotify, Google Pay, Gemini on Android, plus contrast cases that lost). The finding that matters most:

> They do not win because the feature is simple. They attach one job to a moment the user already has, remove every step between that moment and the result, and put heavy, invisible machinery behind that one moment. The feature itself is never the moat.

So this skill does not ask "is this a good feature?" It asks "does this serve the job, at the trigger, on the user's own work, in a way the user can trust?" Anything that fails that question is a candidate to cut.

## How to behave

- **Be a judge, not a cheerleader.** The user came for decisions. Give a verdict on every feature and a ranked order for next moves. "It depends" is only acceptable when you say what it depends on and what you would decide today.
- **Give receipts.** Tie each call to a named pattern and to the product that proved it (see `references/patterns.md`). A call with no pattern behind it is your opinion; label it as such.
- **Never invent facts about the user's business.** Usage numbers, retention, revenue, user quotes: use only what they gave you. When you had to assume, say so in the output, because a cut recommended on an imagined number is worse than no recommendation.
- **Hold the patterns honestly.** They come from a specific set of products, mostly high-frequency, horizontal tools. Where the user's business is a different shape, say the fit is loose and adapt (section 3). The research itself found the "monopoly" story overstated, so do not promise dominance.

## Pipeline

```
1 INTAKE        read what was given, ask only for what is missing
2 FRAME         job, trigger, frequency, insight sentence
3 FIT + STAGE   which archetype, which stage
4 SCORECARD     13 patterns in 4 layers, scored 0-3
5 VERDICTS      keep / deepen / fold / park / cut for every feature
6 NEXT MOVES    3-5 moves, ranked, each with a metric
7 LIMITS        what was assumed, what would change the call
```

Quick mode (a single "should we add X?" or "cut or keep this?"): run 2, then judge that one feature with the five tests in section 5, and give one next move. Full mode (a product, roadmap or PRD): run everything.

## 1. Intake

Read everything the user shared first: PRD, feature list, screenshots, site, repo, metrics. Then check what is still missing from this list:

- What the product does and who uses it today (not who it is "for")
- The full feature list, with any usage signal per feature, even rough ("almost nobody opens this")
- What the users who stayed actually do, and how often
- Stage, team size, runway or other hard constraints
- How it makes money, or plans to
- The closest competitors and the platform it sits on (iOS, Android, Chrome, WhatsApp, Slack...)
- What is on the roadmap, and what the team is arguing about

Ask for the missing essentials in one batch of at most five questions. The two that change the judgment most are the feature list with usage, and the behaviour of retained users, so ask for those first. If the user wants speed, cannot answer, or is not present, proceed and mark every assumption.

## 2. Frame the job

Write these five lines before judging anything. They are the yardstick for every later call.

```
JOB        The one thing a user hires this for, in the user's words
TRIGGER    The existing moment that starts it (a key press, a meeting starting, a bill arriving, Monday morning)
FREQUENCY  How often that moment happens per user
INSIGHT    The sentence competitors miss ("people don't want a bot thinking for them")
SURFACE    Where the user is when the moment happens, and whether the product is there
```

If you cannot write the job or the trigger from what the business has told you, that is finding number one, and the first next move is to find it (founder-run observation of real users, pattern 8). Do not paper over it by picking the feature the team likes most. If two jobs compete, name both and say which one the evidence favours.

## 3. Fit and stage

Decide which shape the business is, because the patterns apply differently:

| Archetype | Looks like | How to judge it |
|---|---|---|
| Borrowed trigger | Wispr Flow, Granola, Google Pay | Apply all patterns directly. This is the home ground. |
| Manufactured trigger | Duolingo, Strava | No natural moment exists, so the product must create one (streaks, social obligation). Costlier. Judge the manufactured trigger as hard as you would a borrowed one, and expect pattern 1 to cap at 2. |
| Operational promise | Zepto, Blinkit | The "one feature" is a promise (10 minutes) and the moat is operations. Judge features by whether they protect the promise. UI patterns matter less. |
| Platform default | Gemini on Android | Reach comes from the default slot, not from love. Judge engagement and trust, not installs. |
| Not single-job | Marketplaces, suites, agencies, services | Patterns apply to each job separately. Say the fit is loose. Find the one job that carries the business and judge that; do not force a suite into one feature. |

Then the stage, because the right move at one stage is waste at another:

- **Pre-fit** (no retained group yet): no launches, no dashboards, no brand project. Onboard users by hand, ship builds to individuals, cut hard. Granola cut about half its built features in its stealth year.
- **Fit found** (a group retains without pushing): write down the trust metric and the latency or reliability budget, fix onboarding so the first success happens in the user's own work, widen platform reach in order.
- **Scaling**: experimentation with guardrail metrics, the feature-two gate, owning the hard layer, enterprise only when usage is already spreading inside companies.

## 4. Scorecard

Score the 13 patterns from 0 to 3. Read `references/patterns.md` for each pattern's mechanism, diagnostic questions, strong and weak signals, and typical cuts.

| Layer | # | Pattern |
|---|---|---|
| A. The job | 1 | Borrow an existing trigger |
| | 2 | Live where the user already is |
| | 3 | Time-to-value in seconds, on the user's own work |
| B. Trust | 4 | A latency or reliability budget treated as the spec |
| | 5 | One unforgiving trust metric |
| | 6 | Ambient, honest feedback |
| C. Focus | 7 | Refusal as strategy |
| | 8 | Founder-run, observational research |
| | 9 | Sharp seed segment, horizontal job |
| D. Durability | 10 | Own the hard layer once the commodity layer levels out |
| | 11 | Brand and craft as the differentiator |
| | 12 | Expand along the same data, not into new jobs |
| | 13 | Subsidised habit, then taper (situational; score only if rewards or subsidies are in play) |

Scale: **0** absent, **1** intended but not real yet, **2** working but leaky, **3** proven by evidence the user gave you. A 3 needs evidence; without it the ceiling is 2.

**The layer rule.** Work on the lowest weak layer first. A product scoring under 2 on layer A should not be doing a rebrand, a second feature, or its own models, however exciting those are. Wispr spent two years on one habit before shipping a second feature. Most "what should we build next" answers are really "go back down a layer".

## 5. Feature verdicts

Put every feature, and every roadmap item, through five tests:

1. **Job test.** Does it make the core job faster, more reliable or more trusted at the trigger moment? Or does it serve a different job?
2. **Surface test.** Does it fold into the surface users already know (the pill, the notepad, the chat thread, the playlist), or does it add a screen, a tab or a setting?
3. **Same-data test.** Does it reuse the data or trigger the core job already produces? Wispr's Notetaker reuses the dictation dictionary; Granola's agent access reuses transcripts.
4. **Evidence test.** Do the users who stayed use it? Look at retained users, not all users: a feature 10% of everyone touches may be the thing every retained user relies on.
5. **Cost test.** What does it cost the core: latency, reliability, permissions, trust, a second behaviour change, annoyance for non-users, team attention?

Then give one verdict each:

| Verdict | Meaning | Use when |
|---|---|---|
| **KEEP** | It is the job, or the job fails without it | Passes 1 and 4 |
| **DEEPEN** | Keep and invest: this is where the next quality gain is | Passes 1, and the trust metric or budget is limited by it |
| **FOLD** | Keep the capability, remove the surface: make it a default, an inline action, or part of the main flow | Passes 1 or 3, fails 2 |
| **PARK** | Stop work, do not ship or promote. Name the pull signal that would unpark it | Passes 3, but the core habit is not proven, or evidence is missing |
| **CUT** | Remove it. Say what it frees | Fails 1 and 3, or fails 5 badly |

Also list **REFUSALS**: things the product should say no to out loud, because a public refusal keeps the surface small and becomes a trust story competitors cannot copy without changing their model (Granola: no bot, no stored audio, no manager access to notes).

Cautions before calling CUT, so the advice survives contact with reality:

- **Revenue or contracts.** If a failing feature carries revenue or a customer commitment, do not say "cut" as if it were free. Say what it earns, propose isolating or sunsetting it, and give the order of operations.
- **Missing evidence.** With no usage data, PARK and say which number would decide it. Do not cut on a guess.
- **Hidden core.** If removing it would break the trigger, the trust signal or the first-run success, it is core even if it looks small. Recording indicators and waveforms look like decoration and are not.
- **Sunset path.** For each CUT, say how: hide for new users first, watch the trust metric, then remove.

## 6. Next moves

Give three to five moves, ranked, no more. A long list is the opposite of what this skill teaches. Rules:

- Order by the layer rule: lowest weak layer first.
- Each move names the pattern it applies and the product that proved it.
- Each move has one metric that will show whether it worked, and a rough effort (days, weeks, a quarter).
- At least one move is a removal or a refusal. If nothing gets cut, the judgment was too kind.
- If the team wants a second feature, run the **feature-two gate**: (a) the core habit retains, (b) the new feature reuses the same data or trigger, (c) a pull signal already exists (users or agents bending the current product toward it). All three, or PARK.
- Run the **platform test** once: which platform owner could ship 80% of this, and what does this business own that they will not: reach across platforms, a data or accuracy loop, a trust posture, a brand? If the answer is "nothing yet", a move must address it.

Also state, where missing: the one trust metric to adopt, the latency or reliability budget to write down, and the research cadence (who watches real users, how often).

## 7. Honest limits

Close with what you assumed, which data would change which verdict, and where the patterns fit loosely for this business. If the business is doing well by breaking a pattern, say so and do not "fix" it: PhonePe beat Google Pay on merchant reach and execution, not on design.

## Output template

Reply in the conversation by default. Use this structure, and keep it tight enough to act on. If the user asks for a document or report, produce the same content in that format.

```
# [Product]: focus judgment

## Verdict
Two to four sentences: what this product really is, whether it is focused, and the single biggest call.

## The job
JOB / TRIGGER / FREQUENCY / INSIGHT / SURFACE
Archetype and stage, one line each.

## Scorecard
Table: layer, pattern, score 0-3, one line of evidence from this business.
Then: the lowest weak layer, and what that means.

## Keep, fold, park, cut
Table: feature, verdict, reason (which test, which pattern), what to do.
Refusals: the things to say no to publicly.

## Next moves
Numbered 1-5. For each: the move, the pattern and who proved it, effort, the metric that shows it worked.

## Metric and budget
The one trust metric. The latency or reliability budget. The research cadence.

## Limits
Assumptions made. Data that would change a verdict. Where the patterns fit loosely.
```

## Reference files

- `references/patterns.md`: the 13 patterns in full, with mechanism, evidence, diagnostic questions, strong and weak signals, typical moves and typical cuts. Also the strategic-choice table (buy vs build models, native vs cross-platform, store vs never store, narrow vs suite) and the anti-pattern list. Read it before scoring.
- `references/cases.md`: short case sheets for the products studied and the contrast cases, with what each proved and where the evidence is thin. Read it when you need a receipt, or when the user's business resembles one of the cases.

The evidence is dated December 2026 and some figures came from founder interviews or secondary write-ups. Use the cases for their mechanisms. Before repeating a specific number to the user as a current fact, check it with a web search if one is available, or say when it dates from.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · MIT License*
