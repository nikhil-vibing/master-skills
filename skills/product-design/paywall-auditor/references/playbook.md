# Fix playbook

How to turn a low score into a specific change, and the change into a test. Every pattern here has a documented success and, where one exists, a documented failure. Recommend patterns as hypotheses.

## Contents

1. The baseline layout
2. Fix patterns (what, when it works, when it backfires)
3. Diagnosis to experiment
4. Running the test
5. Metrics, in order of importance
6. Things not to recommend

---

## 1. The baseline layout

When a paywall is badly overloaded or built from nothing, start here. Superwall's lead paywall designer puts it this way after roughly 4,000 paywalls: one simple layout gets about 80% of the way.

```
[close / not now]                                  visible, top corner
Outcome headline                                   about five words, the user's goal
3 to 5 benefits                                    each says how the outcome is reached
One real proof                                     rating + review count, or one named quote
Plan A (pre-selected)   billed price / period      smaller equivalent, honest saving
Plan B                  billed price / period
[ Button: what happens next ]
Trial and renewal terms · Cancel anytime           directly under the button
Restore · Terms · Privacy
```

Everything else is an addition that should be tested, not assumed.

---

## 2. Fix patterns

### Outcome headline (fixes Value clarity)

Replace access or offer headlines with the outcome the user came for, in their words. If onboarding asked for a goal, reflect it.

- *Evidence*: ASL Bloom (Applica): goal-based framing, +15% trial conversion, +12% ARPU. Adapty: personalized onboarding lifted ARPU 13 to 35% in winning tests; a Superwall team using onboarding answers on the paywall saw 10 to 15%.
- *Backfires when*: the personalization is fake or the question behind it is unanswerable. Flo's perimenopause branch lost about 10% until the team found 75% of users could not be placed by the question; rewritten, it won about 23%.
- *Test*: paid conversion and revenue per install; trial starts as a diagnostic.

### Show the product (fixes Value clarity)

Add a real screenshot, a short demo video, or the user's own generated plan or result.

- *Evidence*: FitnessAI (Jake Mor) moved the paywall earlier and added a product video; install-to-trial doubled. Superwall reports demo videos beating comparison tables in most cases.
- *Backfires when*: the media pushes plans below the fold or slows the screen.

### Honest trial timeline (fixes Risk reversal)

Show three points: today (access starts), reminder day, first charge day with the amount. Ask for notification permission right after, framed as the reminder. Make sure the reminder is sent.

- *Evidence*: Blinkist +23% trial starts, −55% complaints, push opt-in 6% to 74%. Mimo: trial opt-in more than doubled, trial-to-purchase about +50%, first-24-hour cancellations −25%. Adapty: trial explainer screens +12 to 36% ARPU in winning tests. RevenueCat lists it first among the compliant replacements for the banned toggle.
- *Backfires when*: the product's value is not felt on the reminder day. Slopes: trial starts +4% but trial-to-paid −7.8%; the reminder arrived when skiers were at home. Flo and Loóna: no win. Clearful: a standalone timeline page gave +54% trial starts and worse retention because it lost the proof and offer detail; placing the timeline on top of the long page worked better.
- *Make it better*: word the reminder as a prompt to use the app, not "are you sure?". Tie it to a feature the user has used.
- *Test*: trial-to-paid and refunds, not just trial starts.

### Reassurance line under the button (fixes Risk reversal, CTA)

"No commitment. Cancel anytime." immediately under the button, with the charge terms.

- *Evidence*: Superwall adds it to almost every paywall and reports consistent small lifts; 61% of top trial paywalls carry a cancellation note.
- *Only if true*: cancellation must really be easy.

### Billed price first, equivalent second (fixes Price clarity, gate)

Make the billed amount the largest price on each plan; put the per-month or per-week equivalent beneath it, smaller, in brackets.

- *Evidence*: required by Apple and Google. Mojo's "(equivalent to XX/month)" beside the yearly price helped in Brazil and Mexico.
- *Trade-off to state plainly*: leading with "$0.76/week" often converts better in the short run. It is also the single most common reason for a 3.1.2 rejection and for "I didn't know it was $40" refunds.

### Honest anchor (fixes Price clarity, Plan architecture)

Show a real, purchasable shorter plan next to the plan you want chosen, with an exact saving.

- *Evidence*: anchoring (Tversky and Kahneman). Adapty's best-converting setup was a monthly plan shown beside a weekly anchor; annual pre-selected with trial attached gave +25 to 40% ARPU in winning tests. Avast's high-priced 3-year licence made the 2-year sell more.
- *Backfires when*: the anchor is a fake price, or the saving is overstated. Check with the script.

### Plan cleanup (fixes Plan architecture, Focus)

Two visible plans, plain duration names, logical order, one pre-selected, others behind "View all plans".

- *Evidence*: Superwall: renaming and tidying plans about +10%. Mojo: hiding monthly behind "View all plans" raised yearly share with little effect on overall conversion. Applica's party-game redesign went from three plans to two as part of a change that gave +31% install-to-trial and +64% revenue. Jake Mor reports a single annual product often performing best.
- *Backfires when*: the hidden plan is the one a real segment needs (seasonal users, lower-income markets), or hiding it looks like concealment. Keep it reachable.

### Separate trial plan instead of a toggle (fixes gate)

Where a toggle offered "enable free trial", show the trial as its own selectable plan card with a badge.

- *Evidence*: Flo replaced its toggle with a 14-day free trial plan option in a multi-plan paywall after Apple's January 2026 rejections. This solves compliance; whether it converts as well as the toggle did has to be tested.

### Proof near the decision (fixes Proof and trust)

Move one specific, verifiable proof above the plans: rating with count, user number, or a named testimonial relevant to the user's goal.

- *Evidence*: Adapty: social proof +10 to 30% conversion in winning tests. Applica's redesigns led with real App Store reviews.
- *Backfires when*: proof is generic, unverifiable, or stacked five deep. Never invent it; if the app is new and has none, use a guarantee or a concrete product demonstration instead.

### Cut to one focus (fixes Focus and hierarchy)

Remove the comparison table, FAQ, founder's note and extra carousels. Keep what the baseline lists.

- *Evidence*: Superwall: stripped-down beat detailed comparison chart by 111%. Applica: short-form redesigns +31% and +72% install-to-trial. RevenueCat's "ugly paywall" examples (Strava, Fishbrain, Headspace).
- *Backfires when*: the cut removes information people needed. If a simpler version loses, the usual cause is missing key information.

### Split into steps (fixes Focus when there is too much to say)

Two or three screens, each doing one job: value → trial reassurance → plan choice.

- *Evidence*: RevenueCat: median 5.2% of multi-page paywall views convert vs 2.7% for single-page, and 77% of apps using both do better with multi-page. These compare different apps, so treat it as a signal. Mimo: moving from one scrolling page to separate screens, +60% trial opt-ins. ASL Bloom used value screen then trial timeline.
- *Backfires when*: onboarding already said it all, or steps repeat each other.
- *Jobs to cover across the steps*: show value, build reassurance, offer a clear choice, give a truthful reason to act now.

### Paywall at the right moment (fixes reach and Value clarity)

Make sure most new users see a paywall on day 0, placed after they understand the value. For existing users, trigger it when they reach for a premium feature and name that feature.

- *Evidence*: Zumba: only 40% of onboarded users saw a paywall; fixing exposure was part of going from zero to $4.5M ARR in 14 months. Superwall: raising exposure from 40% to 80% lifted revenue roughly in proportion. Adapty: onboarding paywalls convert 0.85% of views vs 0.23% later and start 53% of subscription revenue, yet later paywalls still bring 38%.
- *Backfires when*: the paywall comes before any value is understood in a product that needs experiencing, or free access is so generous that nobody needs to upgrade.

### Post-purchase screen (fixes day-0 cancellations)

After the purchase: confirm it, restate what they now have, give one first step, and ask for the reminder notification.

- *Evidence*: RevenueCat 2026: 55.4% of 3-day-trial cancellations happen on day 0 and 84% by day 1; 64% by day 1 for 7-day trials. Duolingo, AllTrails, Headway and others use aftercare screens.
- *Test*: day-0 and day-1 cancellation, trial-to-paid.

### Second-chance offer (fixes lost intent after "no")

A later, different offer for users who declined: a longer trial, a shorter plan, or a moderate real discount, shown once.

- *Evidence*: Adapty: 96% of apps show nothing after the first paywall closes; where a second offer exists it converts at 0.88x the main paywall and beats it in 45% of apps. Superwall reports 25%+ conversion for some abandonment offers. Mojo found discounts for users unconverted after 30 or 90 days worked, while exit discounts and win-backs did not.
- *Limits*: Adapty's data shows six-month revenue per $100 of list price falling to $90 at up to 30% off, $70 at 31 to 60%, and $46 above 60%. Keep discounts moderate. RevenueCat warns that Apple is getting stricter about abandonment offers shown as the paywall is dismissed, so keep the terms as clear as on the main paywall.

### Localize the offer (fixes Craft, Price clarity)

Local language, currency, price level and plan emphasis by market.

- *Evidence*: highest win rate of any test type in Adapty's data (62.3% raised LTV). Mimo: expanding from two to six languages raised purchase rate 25 to 100% and D7 retention about 40% in core markets.

---

## 3. Diagnosis to experiment

Start from the observed problem, not from a tactic someone else used.

| What the data or interviews show | Likely term | First experiment | Primary metric |
|---|---|---|---|
| Few users reach the paywall | reach | Move the paywall earlier or add a contextual trigger | install-to-paid per assigned install |
| Many views, few trial starts, users say "not sure what I get" | V | Outcome headline vs feature list; add product demo | paid conversion, revenue per install |
| Trial starts healthy, heavy day-0 cancellation | R | Post-purchase screen; trial timeline with reminder | trial-to-paid, day-0/1 cancels |
| Users say "too expensive" | P | Transparent annual vs monthly comparison; local pricing | net revenue per install, plan mix |
| Users pick the cheapest plan or stall at the plans | F, P | Two plans with one pre-selected; plain plan names | plan mix, ARPU |
| High refunds or billing complaints | R, honesty | Audit trial and renewal comprehension; move terms beside the button | refund rate, tickets |
| Trial-to-paid low despite engaged trials | P, V | Trial length; price; what is gated after the trial | trial-to-paid, 90-day retention |
| Conversion fine in the US, poor elsewhere | craft, P | Localize language, currency, price | conversion and revenue by country |
| Decliners never return to the paywall | reach | Second-chance offer after a delay | incremental revenue vs holdout |

If there is no data yet: interview five recently churned trial users and sort their reasons into value, price, risk and effort before changing anything.

---

## 4. Running the test

1. Record the current funnel: paywall exposure, trial starts, paid conversion, refunds.
2. Pick one bottleneck and write a falsifiable hypothesis that touches one lever (pricing and packaging, design, messaging, placement and frequency, or personalization).
3. Randomize eligible users before the first exposure and keep assignment stable. For placement tests, randomize at install and report per assigned install.
4. Fix the primary outcome, the guardrails, the sample-size target and the stopping rule before launch. Rules of thumb from the platforms: at least one to two weeks and several hundred conversions per variant (RevenueCat's guide says 500; Adapty about 200 subscriptions).
5. Wait for the full trial and first payment window before deciding. For price or plan tests, wait for a renewal.
6. Read the result against the guardrails, then ask what got worse.

Order of testing where nothing has been tested: placement and reach first (it multiplies everything else), then packaging (plans, default, trial), then comprehension (headline, trial explanation, price display), then price level, then visual design. Sources disagree on where price belongs: RevenueCat's guide puts pricing first if untested for a year; Superwall's designer prefers design and packaging before price because they are easier to manage. Say that this is a choice.

Low-traffic apps cannot reach significance on small changes. Recommend bold structural variants and qualitative interviews instead of colour tests.

---

## 5. Metrics, in order of importance

1. **Net revenue per install** (after refunds) over a fixed window, and blended LTV/CAC where acquisition spend is known.
2. **Install-to-paid conversion**, counting trial and direct routes together.
3. **Trial-to-paid** and **trial start rate**, read together: C_paid = C_trial × C_trial→paid.
4. **Plan mix** and ARPU.
5. **Guardrails**: day-0 and day-1 trial cancellations, refund rate, complaints and billing tickets, retention at first renewal, store rating.
6. **Diagnostics**: paywall view rate, paywall conversion, drop-off per step.

Typical reference points, to place a result and not to judge it: day-35 download-to-paid of 10.7% median for hard paywalls and 2.1% for freemium (RevenueCat 2026); view-to-paid of 2.75% in the US and 1.38% in Europe (Adapty 2026). Benchmarks describe other apps in other categories; the app's own trend matters more.

---

## 6. Things not to recommend

Each of these has lifted a short-term number somewhere. Each has a cost that tends to arrive later.

- Hiding, delaying or shrinking the close button.
- A free-trial toggle on iOS.
- Leading with a per-week price for an annual charge.
- Countdown timers or "today only" on an offer that is always available.
- Invented testimonials, ratings, user counts or outcome statistics.
- A fake personalized plan or prediction.
- Confirm-shaming decline copy.
- Deep, frequent discounts (they train users to wait and lower six-month revenue).
- Copying a famous paywall without checking it addresses this app's bottleneck.

If the user asks for one of these, explain the cost in a sentence and offer the pattern above that addresses the same hesitation honestly.
