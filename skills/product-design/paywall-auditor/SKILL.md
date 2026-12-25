---
name: "paywall-auditor"
description: "Audits mobile app subscription paywall screens (screenshots, Figma frames, flows or written descriptions) against a research-backed rubric covering value clarity, price and plan architecture, trial risk, decision friction, proof, CTA and craft, plus an App Store, Google Play and dark-pattern compliance gate. Returns a score, blockers, ranked fixes with rewritten copy, and the experiments worth running. Use whenever someone shares a paywall, upgrade screen, pricing screen, trial screen or subscription offer and wants it audited, reviewed, critiqued, scored, improved or fixed; asks why it isn't converting, whether it will pass App Review, how to raise trial starts or paid conversion, or which of two paywalls is better; or is designing a new paywall and wants it checked. Trigger even if they only say \"thoughts on this paywall?\" or \"make this convert better\". Not for news-site article paywalls."
license: "MIT. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing)."
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Paywall Auditor

Audit a subscription paywall the way the people with the most paywall data would: find the specific reason a willing user hesitates, check the screen against the rules that get apps rejected or refunded, and hand back fixes that can be tested.

The method comes from studying RevenueCat's and Adapty's 2026 benchmark datasets, Superwall's experiment framework, and the published Blinkist, Mimo, ASL Bloom and Zumba cases, plus the cases where the famous tactics failed. `references/evidence.md` holds the receipts.

## The model behind every finding

A user subscribes when what they expect to get outweighs what it costs them to say yes:

```
U = V − (P + R + F)
```

- **V, perceived value**: do they believe this app gets them the outcome they came for?
- **P, price**: what will they pay, and compared with what?
- **R, perceived risk**: what could go wrong (forgotten trial, surprise charge, app turns out useless)?
- **F, decision friction**: how much work is it to understand and choose?

Tie each finding to the term it moves. That keeps the audit about the user's decision instead of about taste, and it tells the team which lever a fix pulls.

Two things sit outside the equation and are checked separately: **reach** (a paywall most new users never see cannot convert them) and **honesty** (a paywall that tricks people gets rejected by review, refunded, or regulated).

## What an audit can and cannot claim

A screen review finds reasons people hesitate and rules that are broken. It cannot measure conversion or forecast lift. So:

- State findings as observations with evidence from the screen, and fixes as hypotheses with a metric to test them.
- Quote published lifts only with their source, as someone else's result. Blinkist's honest-trial paywall raised trial starts 23%; the same idea lost at Flo and cut trial-to-paid 7.8% at Slopes. A result from another product is a reason to test, not a prediction.
- Label what was **seen**, what is **inferred**, and what **can't be told** from the material given. Never invent a number, a rating, a user count or a competitor price.

## Workflow

### 1. Get the screen and its context

Accept whatever is available: screenshots, a Figma frame (pull a render and the text layers if design-tool access exists, since real font sizes and colours beat pixel estimates), a screen recording described step by step, or a written description.

The context that changes the audit:

- Platform and store (iOS, Android, web checkout). Compliance differs.
- App category and what the user is trying to achieve.
- Access model: hard paywall, freemium, or metered; trial or no trial.
- Where the paywall appears (end of onboarding, feature gate, campaign) and what came just before it.
- Markets and currency.

If this is missing, infer it from the screen, say which assumptions were made, and carry on. Ask only when an answer would flip a major finding (most often: platform, and whether free access exists behind the close button). Don't stall an audit on questions.

### 2. Inventory before judging

Transcribe the screen top to bottom before forming an opinion: headline, sub-copy, each benefit line, every plan with its exact prices and labels, badges, the CTA text, the fine print, close/skip control, restore/terms/privacy links, and anything that moves (toggle, timer, carousel). Note what is pre-selected.

This step exists because paywall problems hide in details that are easy to skim past: a "per week" figure that is larger than the billed amount, a savings badge that doesn't match the prices, a trial with no stated charge date. An audit that misreads the screen is worse than none.

### 3. Run the maths

Never do price arithmetic by eye. Use the bundled script:

```bash
python scripts/paywall_math.py savings --plans weekly=14.99 monthly=39.99 annual=99.99 --claimed 40 --claim-pair monthly:weekly
```

It prints each plan's true weekly, monthly and yearly equivalent, the real saving between every pair, and whether a claimed "Save X%" holds. Flag a badge that overstates the saving, a per-week price computed on a 4-week month, and a "discount" against a price nobody is charged.

### 4. Compliance and honesty gate

Read `references/compliance.md` and check the screen against it for the platform in question. Sort what is found into:

- **Blockers**: likely store rejection or a deceptive practice (for example a free-trial toggle on iOS, a per-week price more prominent than the billed annual amount, a trial with no post-trial price, a fake countdown, invented reviews).
- **Warnings**: risky or likely to cause refunds and complaints (for example a faint delayed close button, urgency that may not be real, terms far from the button).

The gate status is **BLOCKED** (any blocker), **AT RISK** (warnings only) or **CLEAR**. Report it before the score, because a strong score on a screen that will be rejected is misleading. Store rules and subscription law change often: when web access is available and the audit matters for a launch, check the live policy pages listed in that file and date the statement. This is a design review, not legal advice; say so once when legal points come up.

### 5. Score the eight dimensions

Score each dimension 0 to 4 using the anchors in `references/rubric.md` (read it before scoring; the anchors keep scores consistent between audits). Mark a dimension `na` only when it truly cannot be judged from the material.

| # | Dimension | Moves | Weight | The question |
|---|---|---|---|---|
| 1 | Value clarity | V | 20 | Does the screen name one concrete outcome this user wants, and show how the app delivers it? |
| 2 | Price clarity | P | 15 | Is the amount actually billed the most prominent price, with honest comparisons? |
| 3 | Plan architecture | P, F | 10 | Are there few, clearly different plans with one sensible default? |
| 4 | Risk reversal | R | 15 | Does the user know what happens today, when they are charged, how much, and how to leave? |
| 5 | Focus and hierarchy | F | 15 | Is there one focal point and a reading order that ends at the button? |
| 6 | Proof and trust | R, V | 10 | Is there specific, believable evidence near the decision? |
| 7 | CTA and terms | F, R | 5 | Does the button say what happens next, with the material terms beside it? |
| 8 | Craft and accessibility | F | 10 | Is it legible, tappable, native-feeling and correctly localized? |

The weights lean toward value, price and plans because that is where tests win: in Adapty's 2026 data, trial, plan-duration and localization tests raised LTV about 59 to 62% of the time, visual or copy-only tests about 35%. They are a judgment informed by that evidence, not measured coefficients.

Compute the total with the script so the arithmetic is never wrong:

```bash
python scripts/paywall_math.py score --scores value=3 price=1 plans=2 risk=1 focus=3 proof=2 cta=2 craft=3 --blockers 2 --warnings 1
```

### 6. Find and rank the fixes

For each weak dimension, name the fix. Read `references/playbook.md` for proven fix patterns, when each one backfires, and the experiment that tests it.

Rank by expected impact against effort, and prefer in this order, because it matches where the evidence is strongest:

1. Remove blockers.
2. Fix structure: what is offered, to whom, at what price, with what trial, with which plan pre-selected, in which language and currency.
3. Fix comprehension: value headline, trial explanation, price display, plan names.
4. Fix polish last: colours, illustration, animation.

Rules for recommendations:

- **One lever per fix**, so that a test of it can be read. Bundled changes produce results nobody can attribute.
- **Write the actual fix.** Give the new headline, the plan labels, the line under the button, the order of blocks. Use the product's own facts. Where a fact is needed that only the team has (a rating, a user count, a real outcome statistic), write a bracketed placeholder like `[real App Store rating]` instead of inventing one.
- **Cut before adding.** Most weak paywalls are overloaded. In Superwall's testing a stripped-down paywall beat a detailed comparison chart by 111%. Each added element should earn its place.
- **Offer the honest version.** If a dark pattern would lift a short-term number (hidden close button, fake timer, dominant per-week price), say what it costs (rejection, refunds, complaints, legal exposure) and give the transparent alternative that addresses the same hesitation.
- **Attribute.** Name the source of a pattern when recommending it ("the Blinkist-style timeline", "Mimo's finding that..."), so the team can read further and knows it is not opinion.

### 7. Check the flow around the screen

The screen is the last step of a funnel, and the steps before it decide much of the result. From what is known, comment on (or list as open questions):

- **Reach**: what share of new installs ever sees this paywall? Zumba found only 40% of users who finished onboarding saw one. In Adapty's data 93% of first purchases happen on install day and 60% on the first paywall view.
- **Lead-in**: does onboarding establish the user's goal and show value before price appears?
- **Continuity**: does the paywall repeat the promise made in the ad and onboarding, in the same words?
- **After the tap**: is there a post-purchase screen that confirms the purchase and gives one first step? Over half of 3-day-trial cancellations happen on day 0.
- **After "no"**: what does a user who declines see, now and later?

### 8. Write the report

Use this structure. Scale it to the request: a quick look at one screenshot needs the verdict, gate, scorecard and top three fixes; a full audit uses every section.

```
## Verdict
[Gate status] · [score]/100 ([band]) · one sentence on the single biggest problem and its fix.

## What's on the screen
Short inventory, with assumptions made about platform and context.

## Compliance and honesty gate
Blockers, then warnings. Each: what was seen → the rule or risk → the fix.

## Scorecard
Table: dimension · score /4 · the evidence in one line.

## Fixes, in order
For each: Problem (evidence from the screen) → Why it matters (term in the model + source)
→ Fix (specific copy or layout) → Test (primary metric, guardrail).

## Suggested screen
The revised block order and copy, top to bottom. Only when a rewrite was asked for or the fixes are extensive.

## Experiments to run first
At most three, one lever each, with hypothesis, primary metric, guardrails.

## Can't tell from this
Open questions that would change the audit.
```

Lead with the verdict. Keep evidence concrete ("the $1.53/week figure is set larger than the $79.99 billed" beats "pricing could be clearer"). Don't pad sections that have nothing in them.

## Measuring a paywall properly

When the user asks how to judge a change, or reports a "win":

- The outcome that matters is **paid conversion and net revenue per install over a defined window**, not trial starts. A variant that lifts trials 50% and drops trial-to-paid from 50% to 30% produces fewer subscribers.
- Count per assigned install, not per paywall view, or late paywalls that only motivated users reach will look better than they are.
- Watch guardrails: day-0 and day-1 trial cancellations, refunds, complaints and billing-support tickets, plan mix, retention. BoldVoice's conversion win from removing the close button turned into a loss once refunds arrived.
- Before each test, ask Mimo's three questions: what is the first-order effect, what happens downstream, and what might get worse because this got better?

`references/playbook.md` has the full procedure, sample-size guidance and the diagnosis-to-experiment map.

## Comparing two paywalls

Score both on the same rubric, show the scorecards side by side, and say which wins on which dimension and why. Do not declare one will "convert better" as fact; say which hypothesis each one represents and what test would settle it. If one is a competitor's, treat it as a reference for patterns, not proof they work.

## Designing a paywall from scratch

Use the rubric as the brief. Start from the simplest strong layout (outcome headline, three to five benefits tied to it, one piece of real proof, two plans with one pre-selected, honest trial terms, a button that says what happens, "cancel anytime" beneath it, restore and legal links), then adjust for category and access model using `references/playbook.md`. That baseline gets most of the way there; the rest comes from testing structure.

## Reference files

- `references/rubric.md`: scoring anchors, checks and failure signatures for the eight dimensions. Read before scoring.
- `references/compliance.md`: App Store and Google Play requirements, dark patterns, and the legal landscape by region, with the pages to re-check. Read before the gate.
- `references/playbook.md`: fix patterns with when they work and when they backfire, the diagnosis-to-experiment map, and the testing procedure. Read when writing fixes and experiments.
- `references/evidence.md`: the masters studied, benchmarks, consensus and disagreements, counter-cases and source links. Read when a claim needs a number or a source, or when the user asks why.
- `scripts/paywall_math.py`: price-equivalence and savings checks, and the weighted score.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · MIT License*
