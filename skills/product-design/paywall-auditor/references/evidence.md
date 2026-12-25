# Evidence base

Research compiled December 2026 using the master method: find the people and datasets with proven, documented results on paywall conversion, study their methods, and extract what they share and where they differ. Starting point: the article "The Hidden Psychology of High-Converting Paywalls" (conversion model U = V − (P + R + F), with the ASL Bloom, Zumba, Blinkist and Mimo cases).

Numbers go stale. RevenueCat and Adapty republish annually (both 2026 editions came out in March). When a claim matters and web access exists, check the current report.

## Contents

1. The masters
2. Consensus: what nearly all of them agree on
3. Divergence: strategic choices
4. Counter-cases: when the famous tactic lost
5. Benchmarks
6. Sources
7. Margin note

---

## 1. The masters

| Who | Proof | What they contribute |
|---|---|---|
| **RevenueCat**, State of Subscription Apps 2026 | 115,000+ apps, $16B+ revenue | Benchmarks: hard paywall vs freemium, trial length, cancellation timing, multi-step paywalls |
| **Adapty**, State of In-App Subscriptions 2026 and State of Paywalls 2026 | 16,000+ apps, $3B revenue; 78,000+ paywalls; 100 top paywalls dissected | Which kinds of test win; where purchases happen; anatomy of top paywalls |
| **Superwall** (Jake Mor, Nick Godwin, Jonathan Parra) | 4,500+ paywall A/B tests, 100M+ paywall views analysed, about 4,000 paywalls designed | The five-lever experiment framework; evidence for simplicity |
| **Jaycee Day, Blinkist** | +23% trial starts, −55% complaints, push opt-in 6% → 74% | The honest trial paywall (timeline + reminder) |
| **Ekaterina Gamsriegler, Mimo** | cLTV +65%, paid CAC −20%, proceeds +35% over about three quarters | Funnel interdependency; why single-metric wins mislead |
| **Jason Gossett and Vahe Baghdasaryan, Applica** | ASL Bloom +15% trial conversion, +12% ARPU; four documented redesigns | Goal-based value framing; short-form redesigns |
| **Nathan Hudson, Perceptycs (Zumba)** | $0 → $4.5M ARR in 14 months, 30,000+ subscribers | Paywall exposure and timing |
| **Phil Carter, Elemental Growth** | Subscription Value Loop, adviser to large consumer subscription apps | Value creation before capture; hard paywall as default; value-to-noise |
| **Rosie Hoggmascall** | Teardowns of 20+ top apps | Paywall as part of the journey; quality metrics; aftercare |
| **Mike Charniatsou, Flo** | Product leader at one of the largest subscription apps | The sceptic: paywall conversion is not a monetization strategy |
| **Apple and Google** | They decide what ships | The rules: billed price most prominent, trial terms, dismiss, restore |
| **Tversky and Kahneman (1974); Chernev, Böckenholt and Goodman (2015)** | Peer-reviewed | Anchoring; when choice overload does and does not occur |

Different archetypes on purpose: two data aggregators, an experimentation platform, three practitioners with before-and-after results, two strategists, one sceptic, the rule-makers, and the academic base.

---

## 2. Consensus

**The paywall is the end of a funnel, not a screen.** Frequency: nearly all. Adapty: what happens in the screens before the paywall decides whether it converts. Applica rebuilt onboarding, not just the paywall, for ASL Bloom. Carter: without value creation nothing else matters. Hoggmascall: design the pre- and post-paywall screens together; SmartTales raised conversion 86% without touching the paywall, by fixing ads and store listing. Confidence: high.

**Structure beats styling.** Adapty's test win rates for raising LTV: localization 62.3%, trial structure 59.6%, plan duration 58.7%, number of plans 57.1%, price 45.5%, visual or copy only 34.6%. Gamsriegler: most leverage is in pricing and packaging. Superwall: reframing choice architecture has doubled revenue for some apps. Confidence: high.

**Lead with one outcome.** ASL Bloom's goal framing; Superwall's messaging lever (outcome beats feature, copy that mirrors the user's last action); Superwall's top strategy of leading with benefits; Adapty's finding that only 2% of top paywalls personalize the headline. Confidence: high.

**Simple wins more often than detailed.** Superwall: stripped-down beat comparison chart by 111%; one simple layout gets about 80% of the way. Applica: short-form redesigns +31% and +72% install-to-trial. RevenueCat's ugly-paywall cases. Apple's own guidance that long sign-up lowers conversion. Chernev et al. give the condition: overload bites when options are complex and preferences uncertain. Confidence: high, with the caveat in section 4.

**Explain the trial and the charge.** Blinkist, Mimo, ASL Bloom, Superwall's "cancel anytime" line, Adapty's +12 to 36% ARPU for trial explainers, and both stores' requirements. Confidence: high that clarity is required; medium that a timeline graphic specifically wins (see counter-cases).

**Show the real price, compare honestly.** Apple and Google require the billed amount to lead. Mojo kept the full yearly price visible and added the monthly equivalent. Anchoring research explains why the comparison matters. Confidence: high.

**Most buying happens early, so reach matters.** Adapty: 93% of first purchases on install day, 60% on the first paywall view. RevenueCat: 82% of trial starts on install day. Zumba: only 40% of onboarded users saw a paywall. Superwall: exposure 40% → 80% lifted revenue roughly in proportion. Confidence: high.

**Judge by paid revenue and quality, not trial starts.** Mimo's false wins; Flo's year-end reconciliation of experiment uplifts against real growth; RevenueCat's recommendation of ARPU after refunds; Hoggmascall's refund, cancellation and complaint rates; the source article's numerical example (trials +50%, paid subscribers −10%). Confidence: high.

**Honesty is both a gate and an asset.** Apple's toggle rejections; Google's violation list; BoldVoice's refund spike after removing the close button; Blinkist's 55% fewer complaints. Confidence: high.

**Relevance by segment.** Adapty: 69% of top-decile mid-size apps personalize paywalls vs 42% of the rest. Superwall: personalized paywalls outperform generic by 15%+. Mimo: localization. Confidence: medium-high.

**Nothing transfers automatically.** Every practitioner says to test in your own product; the counter-cases show why. Confidence: high.

---

## 3. Divergence

Present these as choices with conditions, not contradictions.

**Hard paywall or freemium.** RevenueCat: hard paywalls convert about 5x better by day 35 (10.7% vs 2.1% median; top decile 38.7%), earn $3.09 vs $0.38 per install by day 60, and retain the same after a year (27% vs 28%). Carter: hard is right for most apps and the lowest-risk choice for a bootstrapped team; move to freemium ("checkers to chess") only when aiming very large and able to handle the sophistication. Flo: keeps the core use free and converts users months later as needs change; about 40% of its subscriptions start after six months. *Use hard when* value is clear quickly, traffic is high-intent, and cash payback matters. *Use freemium when* the product needs experiencing, network or organic growth matters, and the team can wait.

**Trial or no trial.** Adapty: trials raise LTV in Utilities, Health & Fitness, Education and Photo & Video, and lower it in Productivity, Lifestyle, Graphics & Design and Entertainment. RevenueCat: longer trials convert better (42.5% trial-to-paid at 17 to 32 days vs 25.5% under 4 days), yet 46.5% of apps now use trials of 4 days or less because short trials return cash and data faster. *Use a trial when* the value takes time to feel and the category supports it. *Skip it when* gratification is immediate and a trial mainly creates a cancellation window.

**Short or long paywall.** Superwall and Applica: shorter usually wins. RevenueCat: multi-step paywalls show a higher median conversion (5.2% vs 2.7% of views, cross-app). Clearful and Headspace: the middle beat both extremes. *Resolve by* cutting what repeats and splitting what remains into steps with one job each.

**Timeline and reminder paywall.** Won at Blinkist and Mimo; lost at Flo, Loóna and Slopes. *Use when* trial anxiety is the diagnosed barrier and value is felt during the trial.

**Weekly or annual emphasis.** Adapty: weekly plans bring over half of subscription revenue in its dataset and weekly-plus-trial has the highest 12-month LTV; top-app paywalls pre-select annual 67% of the time. Annual subscribers show heavy first-month cancellation (about 35% of annual cancellations). *Choose by* category and by what the business can defend to users: weekly pricing carries a high annualized cost that drives complaints if it surprises people.

**Price framing.** Per-week reframing of annual prices lifts conversion in practitioner reports; both stores require the billed amount to lead. *Resolve by* showing both, billed amount first.

**Exit offers and discounts.** Superwall: abandonment offers can convert 25%+. Mojo: exit discounts did not work; later offers to long-unconverted users did. Adapty: deeper discounts cost six-month revenue. *Use* moderate, real, occasional offers and measure against a holdout.

**What to test first.** RevenueCat's guide: pricing if untested in a year. Superwall's designer: design and packaging before price. Adapty's win rates favour localization, trial and plan structure over both price and visuals.

**Urgency.** Superwall lists it as a strategy to use sparingly; RevenueCat names urgency as one of a paywall's four jobs, without fake countdowns; regulators treat false urgency as a dark pattern. *Use* only real deadlines.

---

## 4. Counter-cases

Keep these in view whenever recommending a celebrated tactic.

- **Slopes (Curtis Herbert).** Added a Blinkist-style day-5 reminder. Trial starts +4%, about 75% opted into the reminder, day-0 cancellations fell, but trial-to-paid dropped 7.8% over two weeks and the test was stopped. His reading: a reminder that asks "are you sure?" invites reconsideration, and the app's value is felt at the ski resort, not at home on day 5.
- **Flo and Loóna (Mike Charniatsou).** The reminder paywall did not win at either. His conclusion: understand the underlying problem first; another product's result is not evidence for yours.
- **BoldVoice.** Removing the paywall's close button raised conversion; refunds rose until the win became a loss.
- **Clearful.** A standalone timeline page against a long-form page: +54% trial starts, worse retention. The timeline placed above the long-form content did better.
- **Headspace.** Shortened and lengthened onboarding both lost to the existing middle-length version.
- **Mimo.** A rebuilt referral programme tripled the k-factor, from near zero to near zero. A 30-day trial had high opt-in and high cancellation by day 30; 14 days worked better. Holiday-discount cohorts barely used the app.
- **Flo.** A personalization branch lost about 10% twice because 75% of users could not answer the question it depended on; rewritten, it won about 23%.
- **Mojo.** No offer sometimes beat a Black Friday offer in the US.
- **The article's numerical example.** Variant B raises trial starts from 10% to 15% and lowers trial-to-paid from 50% to 30%: 45 paid subscribers per 1,000 installs instead of 50.

---

## 5. Benchmarks

Use to orient, never as a pass mark. They describe medians across very different apps.

**RevenueCat, State of Subscription Apps 2026**

| Metric | Value |
|---|---|
| Day-35 download-to-paid, hard paywall (median) | 10.7% (12.1% in the 2025 report); top 10%: 38.7% |
| Day-35 download-to-paid, freemium (median) | 2.1% |
| One-year retention of yearly subscribers | hard 27%, freemium 28% |
| Revenue per install, day 14 / day 60 | hard $2.32 / $3.09; freemium $0.27 / $0.38 |
| Trial-to-paid by trial length | 17 to 32 days: 42.5%; under 4 days: 25.5% |
| Apps using trials of 4 days or less | 46.5% |
| 3-day trial cancellations on day 0 / by day 1 | 55.4% / 84% |
| 7-day trial cancellations by day 1 | 64% |
| Annual plan cancellations in month 1 | about 35% of annual cancellations |
| Trial starts on install day (2025 report) | 82% |
| Multi-page vs single-page paywall, median view-to-conversion | 5.2% vs 2.7% (different apps; about 2 to 3% of apps use multi-page) |

**Adapty, State of In-App Subscriptions 2026 and State of Paywalls 2026**

| Metric | Value |
|---|---|
| Share of tests that raised LTV | localization 62.3%, trial 59.6%, plan duration 58.7%, number of plans 57.1%, price 45.5%, visual/copy 34.6% |
| First purchases on install day | 93% |
| Buyers who purchase on first paywall view | 60% (84% of the rest within 24 hours) |
| Onboarding vs later paywall, conversion per view | 0.85% vs 0.23% |
| Revenue started on onboarding paywalls / after first session | 53% / 38% |
| Median view-to-paid in 30 days | US 2.75%, Europe 1.38% |
| Trial cancellations within 1 hour / 24 hours | 32% / 44% |
| Buyers keeping the pre-selected plan | weekly 90%, annual 46% |
| Apps showing any offer after the first paywall closes | 4% |
| Six-month revenue per $100 list price by discount depth | up to 30% off: $90; 31 to 60%: $70; above 60%: $46 |
| Top-decile mid-size apps that personalize paywalls | 69% (others 42%) |
| Price index, India | about 0.6x |

*Anatomy of 100 top iOS paywalls (descriptive, not causal)*: 62% show two plans; 67% pre-select annual; 66% offer a trial; 36% use the exact button text "Start free trial"; headlines average about five words; headline types are access 18%, free trial 18%, outcome 17%, personalized 2%; 27% show social proof; 54% have no image; 62% show the full annual price; 41% use a "Save X%" badge; among trial paywalls 61% carry a cancellation note, 74% put reassurance near the button, and 24% show a trial timeline.

*Lifts in winning tests (Adapty)*: annual pre-selected with trial, ARPU +25 to 40%; trial explainer screens, ARPU +12 to 36%; personalized onboarding, ARPU +13 to 35%; animation and stronger visuals, ARPU +16 to 34%; social proof, conversion +10 to 30%. These are ranges among tests that won, not expected values.

**Named cases**

| Case | Change | Reported result |
|---|---|---|
| Blinkist | Trial timeline + reminder | +23% trial starts, −55% complaints, push opt-in 6% → 74% |
| Mimo | Honest trial paywall; separate screens | Trial opt-in more than doubled; trial-to-purchase about +50%; +60% trial opt-ins from splitting screens; first-24h cancellations −25% |
| ASL Bloom | Goal-based onboarding, two-step paywall | +15% trial conversion, +12% ARPU |
| Five Minute Journal | Jobs-to-be-done onboarding | ARPU +20% (p = 0.04) |
| Zumba | Earlier paywall, pricing and trial tests | $4.5M ARR in 14 months; only 40% had seen a paywall before |
| Party game app | Short form, two plans, trial opt-in, clearer saving | +31% install-to-trial, +64% revenue |
| Food app | Short form, reviews first, side-by-side plans | +72% install-to-trial |
| Driver's-licence app | Short form, review first, weekly anchor | +17% ARPU |
| Crypto tracker | Discount shown visually, audience language | 2.7% → 3.24% view-to-subscription |
| Mojo | 50+ experiments | ARPU +60% in five months |
| FitnessAI | Paywall before onboarding + product video | Install-to-trial doubled |

Three of the Applica redesigns used a trial toggle, which Apple has rejected since January 2026. Their other elements (short form, proof first, clearer plans) remain usable.

---

## 6. Sources

- RevenueCat, State of Subscription Apps 2026: https://www.revenuecat.com/state-of-subscription-apps/ and summary https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026
- Adapty, State of Paywalls 2026 analysis: https://adapty.io/blog/paywall-optimization-tests/
- Adapty, What a high-performing paywall looks like in 2026: https://adapty.io/blog/high-performing-paywall-2026/
- Superwall, The Paywall Growth Lever Framework (Nick Godwin): https://superwall.com/blog/the-paywall-growth-lever-framework-how-to-build-smarter-experiments-faster
- Superwall, The paywall tactics behind $100K/month apps: https://superwall.com/blog/the-paywall-tactics-behind-usd100k-month-apps
- Superwall, Best practices (Ben Butz): https://superwall.com/blog/superwall-best-practices-winning-paywall-strategies-and-experiments-to
- Jaycee Day, How solving our biggest customer complaint at Blinkist led to a 23% increase in conversion (UX Planet, 2021): https://uxplanet.org/how-solving-our-biggest-customer-complaint-at-blinkist-led-to-a-23-increase-in-conversion-b60ad514134b
- Ekaterina Gamsriegler, This is not a playbook: how Mimo grew customer LTV by 65%: https://www.revenuecat.com/blog/growth/optimize-funnel-metrics-mimo
- Jason Gossett, The behavioral design behind a 12% ARPU increase at ASL Bloom: https://www.revenuecat.com/blog/growth/asl-bloom-applica-case-study
- Vahe Baghdasaryan, How four paywall redesigns boosted conversions and revenue: https://www.revenuecat.com/blog/growth/paywall-redesigns-case-studies
- Nathan Hudson, How Zumba turned its app into a $4.5M subscription success: https://www.revenuecat.com/blog/growth/zumba-perceptycs-growth-case-study
- RevenueCat, Multi-step paywalls: https://www.revenuecat.com/blog/growth/multi-step-paywall
- RevenueCat with Rosie Hoggmascall, What the best subscription apps get right about paywalls: https://www.revenuecat.com/blog/growth/how-top-apps-approach-paywalls
- RevenueCat, Sub Club with Mike Charniatsou (Flo), 2026: https://www.revenuecat.com/blog/growth/mike-charniatsou-flo-sub-club-podcast-2026
- RevenueCat, Sub Club with Phil Carter, 2026: https://www.revenuecat.com/blog/growth/phil-carter-elemental-growth-sub-club-podcast-2026
- RevenueCat, The essential guide to paywalls (Mojo, Avast): https://www.revenuecat.com/blog/growth/guide-to-mobile-paywalls-subscription-apps
- RevenueCat, The post-purchase screen: https://www.revenuecat.com/blog/growth/post-purchase-screen
- RevenueCat, R.I.P. toggle paywall: https://www.revenuecat.com/blog/growth/rip-toggle-paywall
- RevenueCat, Dare to test an ugly paywall: https://www.revenuecat.com/blog/growth/ugly-paywalls-conversion-testing
- Curtis Herbert, Slopes Diaries #39: https://blog.curtisherbert.com/slopes-diaries-39-risky-business/
- Apple, Auto-renewable subscriptions: https://developer.apple.com/app-store/subscriptions/
- Apple, App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Google Play, Subscriptions policy: https://support.google.com/googleplay/android-developer/answer/9900533
- Tversky, A. and Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. Science, 185(4157), 1124 to 1131.
- Chernev, A., Böckenholt, U. and Goodman, J. (2015). Choice overload: A conceptual review and meta-analysis. Journal of Consumer Psychology, 25(2), 333 to 358.

Most practitioner sources are published by companies that sell paywall tooling. Their datasets are large and their cases specific, but they have an interest in the conclusion that paywall testing pays. The counter-cases and the academic papers are the balance.

---

## 7. Margin note

**Masters studied.** RevenueCat and Adapty for the data; Superwall for the experiment method; Blinkist, Mimo, Applica and Zumba for worked cases; Carter and Hoggmascall for strategy; Flo and Slopes as the dissent; Apple and Google for the rules.

**Patterns applied in this skill.** The article's U = V − (P + R + F) model as the organising frame; Adapty's win rates to set the rubric weights and the order of fixes; Superwall's one-lever rule for recommendations; Mimo's three questions and RevenueCat's revenue-after-refunds metric for measurement; the stores' own violation lists for the gate.

**Where the skill deviates.** Practitioner advice often favours per-week price framing, trial toggles and abandonment drawers because they lift near-term numbers. The skill treats the first two as blockers and the third as a warning, because store policy and refund evidence moved against them in 2026.

**Go deeper.** Gamsriegler's "This is not a playbook" for how changes interact across the funnel; Godwin's "Paywall Growth Lever Framework" for structuring a test backlog.
