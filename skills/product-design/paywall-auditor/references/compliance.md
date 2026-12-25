# Compliance and honesty gate

Checked December 2026. Store rules and subscription law move quickly: the free-trial toggle went from a celebrated tactic to an App Review rejection within weeks in January 2026, with no announcement. When web access is available and the audit feeds a launch decision, re-read the live pages listed at the end and put the date on the compliance statement.

This file supports a design review. It is not legal advice; for anything with legal consequences, the team needs its own counsel.

## How to use this file

Go through the lists for the platform(s) the paywall ships on, then the cross-platform honesty list. Classify each hit:

- **Blocker**: likely rejection by store review, or a practice that deceives users. Must be fixed before shipping.
- **Warning**: tolerated today but risky, or a known driver of refunds and complaints.

Gate status: **BLOCKED** if there is any blocker, **AT RISK** if only warnings, **CLEAR** otherwise. If the platform is unknown, check both stores and say so.

Why this is a gate and not a score: a deceptive paywall can post a higher conversion number and still lose. BoldVoice removed the close button, conversion rose, and refunds rose until the win was a loss. Blinkist's honest redesign cut complaints 55% while raising trial starts.

## Contents

1. Apple App Store
2. Google Play
3. Cross-platform honesty checks (dark patterns)
4. Legal landscape by region
5. Pages to re-check

---

## 1. Apple App Store

Sources: App Review Guidelines 3.1.1, 3.1.2(a) to (c), 2.3.1; Apple's "Auto-renewable subscriptions" developer page; reported rejections.

### Blockers

| What to look for | Rule |
|---|---|
| A **toggle that adds or removes the free trial** on the purchase screen. | Rejected under 3.1.2 since mid-January 2026 as confusing and misleading. Applies to remotely configured paywalls too. |
| A per-week or per-month **equivalent shown more prominently than the amount billed** (larger, bolder, higher, or the only price on the plan card). | Apple: the billing amount must be the most prominent pricing element; breakdowns must be subordinate in position and size. |
| **Trial length or post-trial price missing** or hard to find. | Apple: clearly indicate how long the trial lasts and the price billed when it ends. |
| The **trial or intro offer promoted more clearly than the price** the user will pay afterwards. | Developers report 3.1.2(c) rejections worded this way. |
| **No description of what the subscriber gets** for the price. | 3.1.2(c): describe clearly what the user gets before asking them to subscribe. |
| **Subscription name and duration** absent. | Required on the sign-up screen. |
| **No way to restore purchases** or sign in as an existing subscriber. | 3.1.1 restore mechanism; sign-up screen requirement. |
| **Terms of Use and Privacy Policy links** missing from the app. | Required in the app and in App Store metadata. |
| Copy that implies the product is **free when a recurring charge follows**, or any false price. | 3.1.2(a) bars tricking users into subscribing under false pretenses; 2.3.1 bars false prices. |
| Requiring a **non-purchase task** (post, review, rate) to get paid functionality, or forcing a rating to proceed. | 3.1.2(a), 3.2.2. |
| A subscription period shorter than 7 days. | 3.1.2(a). |

### Warnings

- **Close button hidden, tiny, very low contrast, or delayed.** Apple's subscription page does not spell out a dismiss requirement, but it sits close to the "trick users" language in 3.1.2(a) and reliably raises refunds.
- **Exit or abandonment offers** triggered when the user closes the paywall. Widely used, and practitioners report Apple growing stricter about them. Keep the offer real and the terms as clear as on the main paywall.
- **"Continue" as the button text** with terms far away. Accepted in many apps, but the rejection risk rises when the price is not adjacent.
- **External purchase links.** Permitted only in specific storefronts and under entitlements; the US storefront allows more. If the screen links out to web checkout, confirm the storefront and that in-app purchase options still appear where required.
- An introductory offer **combined with** a trial on the same product: iOS allows one active introductory offer at a time.

### What a compliant plan card looks like

"Annual · $59.99/year" as the largest price, "($5.00/month)" smaller beneath it, "7 days free, then $59.99/year" in the terms line, and the button beneath.

---

## 2. Google Play

Source: Google Play Developer Policy, Subscriptions.

Before a user is enrolled, the app must clearly disclose: offer terms, cost, billing frequency, auto-renewal, whether a subscription is required to use the app, and any other material information, without the user having to take an extra action to see it.

### Blockers

| What to look for | Policy example it matches |
|---|---|
| **Dismiss button missing or not clearly visible** when the app can be used without subscribing. | Listed as violation: users may not understand they can access functionality without accepting the offer. |
| **Annual plan priced most prominently as a monthly cost.** | Listed as violation. |
| **Only the introductory price shown**, with no price after the intro period. | Listed as violation. |
| **Free trial emphasized while the automatic charge at the end is unclear.** | Listed as violation. |
| **Trial period not stated.** | Listed as violation. |
| **No clear explanation of how to cancel** before the trial converts. | Listed as violation. |
| **Post-trial charge hard to read** (size or contrast), so the plan looks free. | Listed as violation. |
| **Language or currency not localized** to the user's country. | Listed as violation. |
| A flow where **repeated taps in the same spot land on the final subscribe button.** | Listed as violation. |
| No statement that the subscription **auto-renews**. | Listed as violation. |
| Product or SKU named "Free Trial" or similar for an auto-renewing subscription. | Listed as violation. |
| Benefits that are untrue, or a subscription used for a **one-time benefit**. | Subscriptions must give sustained, recurring value. |
| No link to **manage or cancel** the subscription in account settings. | Required; an easy in-app online cancellation method must exist. |

### Warnings

- From **27 January 2027**: eligibility-based discounts (student plans and the like) must disclose the criteria, the verification process, and what price and benefits apply once eligibility ends.
- Promotions that do not make clear which content stays available without subscribing.

---

## 3. Cross-platform honesty checks

These apply wherever the paywall runs, including web checkout. They map to named dark patterns in regulation (the Indian guidelines name thirteen; the FTC and EU use similar categories).

### Blockers

- **False urgency or scarcity.** A countdown that resets, "offer ends today" every day, "only 3 spots left" for a digital subscription. If a deadline is real (a genuine sale, the actual end of a trial), it is information, not a dark pattern; ask the team if unsure and mark it a warning until confirmed.
- **Invented or unrepresentative proof.** Made-up testimonials, stock-photo "users", ratings or user counts that are not the app's real numbers, success rates with no basis, awards that do not exist, fake "App of the Day" badges.
- **Fabricated personalization.** A "your personal plan" or predicted result presented as computed for this user when it is the same for everyone or has no basis.
- **False reference prices.** A struck-through "was" price that was never charged; a discount measured against a plan that exists only to be a decoy at an unreal price.
- **Savings claims that do not add up** by more than a few points (use the script).
- **Confirm-shaming.** A decline option worded to embarrass ("No thanks, I don't care about my health").
- **Drip pricing.** Taxes or fees that appear only after the user commits, where the displayed price was presented as complete.
- **Trick wording or pre-ticked add-ons** that enrol the user in something extra.
- **Disguised paywall.** A screen dressed as a system dialog, a reward, or a required step when it is an offer.

### Warnings

- **Nagging.** The same paywall on every app open. Frequency is legitimate to test, and Mojo's app-open campaign produced 15% of new iOS revenue with few complaints, but watch complaints and retention, and note that India's guidelines name nagging as a dark pattern.
- **Weekly plans with high annualized cost** pre-selected without the annual equivalent visible. Common and often the top-earning setup, but the gap between "$6.99/week" and roughly $364 a year is where complaint and chargeback risk concentrates.
- **Per-week reframing of an annual price** ("$0.76/week"). Fine as a subordinate equivalent; a blocker if it leads (see the store tables).
- **Guarantee language** ("pass guarantee", "money-back") without stated conditions.
- **Health, financial or exam-outcome claims** that the product cannot substantiate.
- **Cancellation friction after purchase.** Not visible on the paywall, so list it as a question: can users cancel as easily as they subscribed, and is the path shown in the app?

---

## 4. Legal landscape by region

A paywall that passes store review can still breach consumer law. Summary of the position as researched in December 2026. The store sections above were checked against the live policy pages; this section draws on law-firm summaries and general knowledge and is less certain, so verify before relying on any item.

**United States.** The FTC's 2024 "Click-to-Cancel" amendments to the Negative Option Rule were vacated by the Eighth Circuit in July 2025 on procedural grounds. In early 2026 the FTC restarted rulemaking with an advance notice of proposed rulemaking. Enforcement has continued under ROSCA, which requires clear and conspicuous disclosure of all material terms before billing information is obtained, the consumer's express informed consent, and a simple way to stop recurring charges. State auto-renewal laws add their own requirements and vary by state. Practical reading for a paywall: terms next to the button, nothing material hidden, consent that is unmistakably about a recurring charge.

**European Union.** Existing consumer law (the Unfair Commercial Practices Directive, the Consumer Rights Directive as amended by the Omnibus Directive) already covers misleading pricing and manipulative design. The Commission planned to propose a Digital Fairness Act in late 2026 targeting dark patterns, subscription traps and unfair personalization; check its status. Prices shown to consumers must include VAT.

**United Kingdom.** The Digital Markets, Competition and Consumers Act 2024 creates a subscription-contracts regime: required pre-contract information, reminder notices before renewals, easy exit, and a 14-day cooling-off period after a free trial converts or a contract of a year or more renews. Commencement was first signalled for January 2027 and later guidance points to spring 2027; confirm the date. The CMA has direct consumer-enforcement powers under the same Act.

**India.** The Central Consumer Protection Authority's Guidelines for Prevention and Regulation of Dark Patterns, notified 30 November 2023, apply to all platforms offering goods or services in India, and to advertisers and sellers. They name thirteen patterns, including false urgency, basket sneaking, confirm shaming, forced action, subscription trap, interface interference, bait and switch, drip pricing, disguised advertisement, nagging, trick question, SaaS billing and rogue malware. "Subscription trap" covers making cancellation impossible or long and complex, hiding the cancellation option, forcing payment details or auto-debit authorisation to get a free subscription, and ambiguous cancellation instructions. Recurring card and UPI payments also fall under the RBI's e-mandate framework (pre-debit notifications and limits), which shapes how renewals are notified and charged; confirm the current rules with the payments provider.

**Everywhere.** The common thread across regimes is the same three requirements: disclose the material terms clearly before purchase, obtain consent that is knowingly about a recurring charge, and make leaving as easy as joining. A paywall that scores well on Price clarity, Risk reversal and CTA and terms will usually be on the right side of all of them.

---

## 5. Pages to re-check

- Apple, App Review Guidelines (3.1.1, 3.1.2): https://developer.apple.com/app-store/review/guidelines/
- Apple, Auto-renewable subscriptions (sign-up screen requirements): https://developer.apple.com/app-store/subscriptions/
- Google Play, Subscriptions policy: https://support.google.com/googleplay/android-developer/answer/9900533
- RevenueCat on the toggle rejections and compliant alternatives: https://www.revenuecat.com/blog/growth/rip-toggle-paywall
- FTC negative option rulemaking status: search "FTC negative option rule" for the current notice
- India CCPA dark patterns guidelines: https://consumeraffairs.nic.in (Guidelines for Prevention and Regulation of Dark Patterns, 2023)
- UK DMCCA subscription regime: search "DMCCA subscription contracts commencement" on gov.uk
