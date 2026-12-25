# Scoring rubric

Score each dimension 0 to 4. The anchors describe 0, 2 and 4; use 1 and 3 for screens that sit between them. Score what is on the screen (and in the flow, when it was provided), not what the team probably intended.

- **0**: absent or actively harmful
- **1**: present but weak
- **2**: adequate, with clear gaps
- **3**: strong, minor gaps
- **4**: exemplary; nothing obvious to fix

Use `na` only when the material makes a dimension impossible to judge (for example craft, from a text description). Every score needs one line of evidence quoted or described from the screen.

## Contents

1. Value clarity (20)
2. Price clarity (15)
3. Plan architecture (10)
4. Risk reversal (15)
5. Focus and hierarchy (15)
6. Proof and trust (10)
7. CTA and terms (5)
8. Craft and accessibility (10)
9. Adjusting for context

---

## 1. Value clarity (weight 20) · moves V

**What it measures.** Whether the screen states one concrete outcome the user wants and connects the subscription to it.

**Why it matters.** Users buy a change in their life, not a feature catalogue. Applica rebuilt ASL Bloom's onboarding and paywall around learners' goals ("this is what you achieve") and reported a 15% rise in trial conversion and 12% in ARPU. Superwall's messaging lever makes the same point: outcome-framed copy that mirrors what the user just did or said beats feature lists. Adapty found that among 100 top-app paywalls only 2% used what the app knows about the user in the headline, so relevance is an open advantage.

**Checks**

- Is there a headline, and does it name an outcome ("Hold your first conversation in ASL") instead of access ("Unlock Premium") or the offer ("Start your free trial")?
- Are there three to five benefits, each explaining how the outcome is reached, not restating the headline?
- Does anything reflect this user: their stated goal, level, or the action they just took?
- Is the product shown (screenshot, short demo, the user's own plan or result) or only described?
- Does the promise match the ad and onboarding that led here?

**Anchors**

- **0**: No value statement. The screen is prices and a button, or a generic "Go Premium" with a feature dump.
- **2**: Benefits are listed and understandable, but generic: features ("Unlimited access", "No ads", "All courses") with no outcome and no link to the user.
- **4**: One specific outcome leads; benefits explain how it is achieved; the screen reflects the user's own goal or progress; the product or result is visible.

**Failure signatures.** "Unlock all features". Seven or more bullets of equal weight. Headline about the trial instead of the benefit. A personalised-looking result that is the same for everyone (an invented prediction presented as fact is also an honesty problem; see the gate).

---

## 2. Price clarity (weight 15) · moves P

**What it measures.** Whether a user can tell what they will be charged and judge it against honest reference points without doing arithmetic.

**Why it matters.** People judge a price against whatever reference is in front of them (anchoring: Tversky and Kahneman, 1974). Both stores require the billed amount to lead: Apple says it must be the most prominent pricing element with any per-period breakdown subordinate in position and size; Google lists annual plans shown mainly as a monthly cost as a violation. Clarity also converts: Mojo added "(equivalent to XX/month)" beside the full yearly price and saw gains in Brazil and Mexico while staying reviewable.

**Checks**

- Is the amount billed at purchase (or at trial end) the largest, clearest price on each plan?
- Are per-week or per-month equivalents smaller and labelled as equivalents?
- Does a "Save X%" badge match the maths? Run `paywall_math.py savings`.
- Is the comparison fair: same access on both plans, and a reference price people are really charged?
- Is the billing period stated on every price ("/year", "billed annually")?
- Is currency (and language) local to the market?
- Is any strikethrough or "was" price real?

**Anchors**

- **0**: The billed amount is missing, hidden in grey fine print, or smaller than a per-week figure. Savings claims are wrong or compare unlike plans.
- **2**: Billed amounts are present and readable, but the user must compute the comparison themselves, the period is ambiguous on one plan, or the equivalent price competes visually with the real one.
- **4**: Billed amount leads on every plan with its period; an equivalent is shown, smaller, to aid comparison; the savings claim is exact; currency is local.

**Failure signatures.** "$1.53/week" in large type with "billed at $79.99 per year" in small grey text. "Save 83%" computed against a weekly plan almost nobody buys. A per-week figure derived from a 4-week month. Dollar pricing shown to users in another currency zone.

---

## 3. Plan architecture (weight 10) · moves P and F

**What it measures.** Whether the set of plans is small, clearly differentiated, sensibly ordered, and has one obvious default.

**Why it matters.** This is among the highest-leverage areas. In Adapty's 2026 test data, plan-duration tests raised LTV 58.7% of the time and number-of-plans tests 57.1%, against 34.6% for visual or copy-only tests. Choice overload depends on context (Chernev, Böckenholt and Goodman, 2015): fewer options help when options are complex and preferences uncertain, but removing a plan people need hurts. Defaults stick: buyers keep a pre-selected weekly plan 90% of the time and a pre-selected annual plan 46% of the time (Adapty). Superwall got about a 10% lift just from renaming plans from product-style names to "Annual Plan, Monthly Plan, Weekly Plan".

**Checks**

- How many plans are visible? One to three is the working range; among top apps 62% show two.
- Is one plan pre-selected or marked, and is it the one the business wants and the user can defend choosing?
- Are plan names plain durations, in a logical order?
- Is it clear which plan carries the trial? (A trial on one plan only makes some users treat the other plan as a trial.)
- If extra plans exist, are they behind "View all plans" instead of crowding the screen, while still reachable?
- Does the default suit the category? Annual-first is common in Health & Fitness and Education; weekly-first in Utilities. A seasonal-use app (exam prep, ski tracking) needs a short plan.
- Is the pre-selected plan the most expensive one with no signal that it is? That drifts toward deception.

**Anchors**

- **0**: Four or more undifferentiated options, or one confusing bundle; nothing pre-selected; names like "Pro Plus Weekly Access".
- **2**: Two or three plans, readable, but no clear recommendation, an odd order, or ambiguity about where the trial applies.
- **4**: Two (occasionally three) plainly named plans in logical order, one pre-selected with an honest reason ("Most popular", real saving), trial attachment unmistakable, further plans reachable but out of the way.

**Failure signatures.** Three plan cards repeating the same monthly-equivalent price. A weekly plan pre-selected in a category where users churn in week two and feel tricked. A lifetime plan next to subscriptions with no explanation. Plans that differ in features but look identical.

---

## 4. Risk reversal (weight 15) · moves R

**What it measures.** Whether the user knows exactly what happens after the tap: what they get today, when and how much they are charged, how they will be reminded, and how to cancel.

**Why it matters.** A trial removes the payment today but not the worry. Blinkist's redesign around a trial timeline with a promised reminder produced 23% more trial starts, 55% fewer complaints, and push opt-in rising from 6% to 74%. Mimo's version more than doubled trial opt-in, improved trial-to-purchase by about half, and cut first-24-hour cancellations by 25%. Among top trial paywalls 74% put reassurance near the button and 61% carry a cancellation note. Superwall adds "no commitment, cancel anytime" under the button on almost every paywall because it reliably helps. Both stores require trial length, post-trial price and how to cancel to be stated.

**Checks**

- Trial length stated in days?
- Date or day of first charge stated, and the amount?
- What renews, and how often?
- "Cancel anytime" or equivalent near the button, and is it true?
- If a reminder is promised, is it for a specific day, and will it really be sent (notification permission, email)?
- For no-trial paywalls: is there another form of reassurance (guarantee, refund policy, cancel anytime, clear statement of what is unlocked now)?
- Is "free" used in a way that could make someone believe there is no charge at all?

**Anchors**

- **0**: Trial or subscription terms are absent or only in tiny legal text; "free" dominates with no charge information.
- **2**: Terms are present and legible in one line ("3 days free, then $39.99/year") but there is no timeline, no reminder, and cancellation is only in the legal footer.
- **4**: A short timeline (today / reminder / first charge) or equally explicit copy; charge date and amount unmistakable; cancel-anytime beside the button; a real reminder promised.

**Failure signatures.** "Try for $0.00" with the renewal price in a faint footnote. "No payment required now" with no date for when payment is required. A promised reminder with no mechanism behind it. A 30-day timeline where the reminder lands the day of billing.

**Caution.** The timeline is a strong hypothesis, not a law. It failed at Flo and Loóna, and at Slopes it raised trial starts about 4% but cut trial-to-paid 7.8%. Score clarity of terms highly whatever form it takes; do not require a timeline graphic for a 4.

---

## 5. Focus and hierarchy (weight 15) · moves F

**What it measures.** Whether the eye knows where to go: one focal point and a reading order that ends at the button.

**Why it matters.** Users skim. Superwall's designer, after roughly 4,000 paywalls, reports that a simple layout (headline, three to five benefits, social proof, strong CTA) gets about 80% of the way, and that a stripped-down paywall beat a detailed comparison chart by 111%. Applica's redesigns moved long-form paywalls to short ones and saw install-to-trial rise 31% and 72% in two cases. Apple's own guidance warns that a long sign-up process lowers conversion. When there is more to say than fits, a multi-step paywall separates the jobs (value, reassurance, choice) instead of stacking them.

**Checks**

- Squint test: what is the single most prominent thing? Is it the outcome or the offer, or is it decoration?
- Does the order follow the decision: outcome → evidence and benefits → comparable plans → explicit terms → button?
- Are the plans and the button visible without scrolling on a small phone? If the page scrolls, does the button stay pinned?
- How many competing accent colours, badges, and animated elements are there?
- Is anything said twice?
- Does the amount of content suit one screen, or should it be two steps?

**Anchors**

- **0**: Clutter: several focal points, long scroll before any price, badges and banners competing, button lost.
- **2**: Readable order but too much content or mild competition (two badges, a carousel and a feature table); button visible but not dominant.
- **4**: One focal point, clear order, everything needed and nothing extra, button dominant and reachable by thumb without scrolling.

**Failure signatures.** Feature comparison table with ten rows. Testimonial carousel, FAQ and a founder's note on one page. Auto-advancing carousel that moves while the user reads. Hero image taking half the screen and pushing plans below the fold.

**Caution.** Short is not always better. Clearful's short timeline page raised trial starts 54% but hurt retention because it dropped proof and offer clarity; Headspace found both shorter and longer onboarding lost to the middle. Score down for missing key information as well as for excess.

---

## 6. Proof and trust (weight 10) · moves R and V

**What it measures.** Whether there is specific, believable evidence that the app works and others rely on it, placed where the decision is made.

**Why it matters.** Evidence reduces uncertainty about quality. Adapty reports social proof lifting conversion 10 to 30% in winning tests, yet only 27% of top-app paywalls use any. Applica's redesigns moved reviews from the bottom to the top of the screen. Specificity carries the weight: "4.8 from 140k reviews" does more than "loved by users".

**Checks**

- Is there any proof: rating with review count, user count, a named testimonial, an award, a concrete outcome statistic?
- Is it specific and attributable? Could a sceptical user verify it?
- Is it relevant to this user's goal?
- Is it near the plans and button, not buried at the bottom?
- Is it true and representative? (Invented or cherry-picked claims are a gate issue.)
- Does the visual style itself build trust (consistent with the app, not a jarring template)?

**Anchors**

- **0**: No proof, or proof that looks fabricated (a five-star quote from "John Smith, Premium member", a round "97%" with no source).
- **2**: Generic but plausible proof ("Join millions of users", unlabelled stars) or good proof placed far below the button.
- **4**: One or two specific, verifiable proofs relevant to the user's goal, placed above or beside the decision.

**Failure signatures.** Laurel-wreath badges with no named awarder. "86% of users improved" with no basis stated. Testimonials about a feature that isn't in the plan. Five kinds of proof stacked together (which then hurts focus).

---

## 7. CTA and terms (weight 5) · moves F and R

**What it measures.** Whether the button tells the user what happens when they tap it, and whether the material terms and required links sit beside it.

**Why it matters.** The button is where commitment is expressed. "Start 7-day free trial" and "Subscribe for $59.99/year" describe different commitments; a vague "Continue" hides which one applies. Apple has rejected paywalls for making the trial more conspicuous than the price. Both stores expect restore, terms and privacy links.

**Checks**

- Does the button text match the selected plan and change when the selection changes?
- Is the consequence stated on or directly under the button ("then $59.99/year. Cancel anytime.")?
- Restore purchases, Terms of Use and Privacy Policy visible?
- One primary button only?
- Is there a clear way to decline (close, "Not now", "Continue with free version") where free access exists?

**Anchors**

- **0**: "Continue" with no terms nearby; no restore or legal links; decline option missing where one should exist.
- **2**: Accurate button with terms in a footer some distance away; links present.
- **4**: Button states the action, the line beneath states the charge and cancellation, links present, decline path clear.

**Note on "Continue".** Applica and Superwall both report "Continue" winning tests over "Start Free Trial". It can be acceptable when the terms sit immediately beneath it and the system purchase sheet follows. Score the clarity of the whole button area, not the word alone, and flag "Continue" with distant terms as a risk.

---

## 8. Craft and accessibility (weight 10) · moves F

**What it measures.** Whether the screen is legible, comfortable to operate, native to the platform and correctly localized.

**Why it matters.** Illegible terms are both a conversion problem and a compliance one (Google cites a post-trial charge that is hard to read). Superwall reports native-looking, system-style paywalls beating custom designs clearly, because they match the app and feel safe. Localization tests have the highest win rate of any type in Adapty's data (62.3% raised LTV). Visual-only changes win least often, which is why this dimension is weighted below the structural ones, but a broken basic undermines everything above it.

**Checks**

- Contrast: body text at least 4.5:1 against its background, large text and essential icons 3:1 (WCAG AA). Pay special attention to grey legal text and text over photos.
- Size: terms and prices at 11pt or larger on iOS; nothing material in hairline type.
- Tap targets: at least 44×44pt (iOS) or 48×48dp (Android) for the button, plan cards, close control and links, with spacing between them.
- Close control: visible, with enough contrast, not delayed to trick, not in a spot where repeated taps hit "subscribe".
- Safe areas, small-screen fit, text not truncated, long translated strings not clipped.
- Supports larger text settings without breaking, and dark mode if the app has it.
- Consistent with the rest of the app's design language.
- Language, currency, number and date formats local to the user.
- Motion: purposeful, not distracting; nothing auto-advances while reading.

**Anchors**

- **0**: Material text unreadable, tiny targets, clipped content, or a template that clashes with the app.
- **2**: Readable and usable, with weak spots (low-contrast footer, small close target, minor inconsistencies).
- **4**: Legible throughout, generous targets, native feel, correct localization, holds up at large text sizes.

---

## 9. Adjusting for context

The same screen deserves different judgments in different situations. Adjust the reading, and say so.

**Hard paywall vs freemium.** Hard paywalls convert about five times better by day 35 (median 10.7% vs 2.1% of downloads, RevenueCat 2026) with near-identical one-year retention, so a hard paywall is a legitimate default. But a hard paywall carries the whole burden of establishing value, so weight Value clarity and Risk reversal findings more heavily. On freemium, a clear decline path matters (Google requires the dismiss control to be clearly visible when the app works without subscribing), and contextual paywalls at the moment of need matter more than the onboarding one.

**Trial vs no trial.** Trials raise LTV in Utilities, Health & Fitness, Education and Photo & Video, and lower it in Productivity, Lifestyle, Graphics & Design and Entertainment (Adapty 2026). Do not mark a no-trial paywall down for lacking a trial; mark it on whether risk is addressed some other way.

**Placement.** An onboarding paywall can lean on what onboarding established; judge value clarity across the flow when the flow is provided. A contextual paywall (user tapped a locked feature) should name that feature first; a generic promotion there scores low on value however polished.

**Category.** Seasonal or event-driven use (exams, trips) needs short plans. High-consideration, high-price products can justify more content and a comparison; impulse utilities cannot.

**Market.** Price sensitivity and conventions vary: Adapty's price index puts India near 0.6x of the US level; median view-to-paid is 2.75% in the US and 1.38% in Europe. Social proof weighs more in Japan and parts of Asia; monthly anchoring and discounts in Latin America (Mojo). An unlocalized price or language is a real defect, not a nicety.

**Web checkout.** Store design rules do not apply in the same way to web purchases, but consumer-protection law does, and the conversion logic is unchanged. Score the same dimensions; apply the legal part of the gate.
