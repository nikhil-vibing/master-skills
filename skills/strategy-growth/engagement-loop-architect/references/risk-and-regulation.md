# Risk and Regulation: Addictive Design (status as of late September 2026)

**Use this as design-risk guidance, not legal advice.** Laws, appeals and settlements move. If web search is available, verify anything the user will rely on and give dates. Items marked **verify** are from general knowledge rather than the research this skill was built on.

## Contents
1. Features under fire (ranked)
2. United States
3. European Union
4. United Kingdom
5. Australia
6. China
7. India
8. Internal-document evidence (tiered)
9. Red lines
10. Minors checklist
11. Framing risk for the user

---

## 1. Features under fire (ranked by regulatory heat)

1. Infinite scroll
2. Autoplay / auto-advance
3. Push notifications, especially at night and during school hours
4. Engagement-optimized recommender systems (and no non-personalized option)
5. Streaks (especially interpersonal)
6. Visible like counts for minors
7. Beauty and cosmetic-surgery filters
8. Weak defaults: open DMs, public profiles, presence and location on
9. Time-management tools that are easy to dismiss and don't work

The common thread: regulators increasingly treat **the design itself** as the harm, not just the content.

---

## 2. United States

- **K.G.M. v. Meta & YouTube** (JCCP 5255, LA Superior Court): jury verdict 25 Mar 2026. Both were found negligent; $6M ($3M compensatory + $3M punitive); Meta 70%, YouTube 30%. Post-trial motions denied Jun 2026; both are appealing. TikTok and Snap settled before trial.
- **Multistate AGs v. Meta** (MDL 3047, N.D. Cal.): settled 26 Aug 2026, approved by Judge Yvonne Gonzalez Rogers mid-trial. Terms:
  - a default 2-hour daily cap for teens across Meta apps, changeable only by parents;
  - no access from midnight to 6 AM;
  - push notifications off 10 PM–7 AM and during school hours;
  - visible like counts removed on young users' posts;
  - no cosmetic-surgery filters for under-18s;
  - an optional non-personalized feed;
  - age assurance and an independent auditor.

  **Reported amounts and state counts conflict:** about $18B (CNN), "up to $17B" from 29 states (The Hill), and other outlets cite 48–51 AGs. Check the consent judgment before quoting a figure.
- **Meta also settled the first school-district bellwether** (May 2026, per its 10-Q). The next school-district trial is set for Feb 2027.
- **TikTok:** 14 AGs sued in Oct 2024. In Sept 2026 TikTok settled with Alabama for $100M (up to $300M if other states join), agreeing to a teen 2-hour limit, overnight restrictions, school-hour notification pauses and a non-personalized feed.
- **Snap:** sued by New Mexico, Utah, Florida, Texas and Arkansas. Claims target Snapstreaks, Snap Map, disappearing messages, notifications and filters.
- **Discord:** sued by NJ (Apr 2025), NV, IN, AR and TX (May 2026). Mainly child-safety defaults; Texas won a temporary injunction.
- **KOSA / KIDS Act:** the Senate passed KOSA 91–3 in Jul 2024, but it did not become law. The House passed the KIDS Act (H.R. 7757) 267–117 on 29 Jun 2026, bundling a revised KOSA *without* a duty of care. Senate Commerce advanced S. 1748 *with* a duty of care on 5 Aug 2026. **Not law** as of late Sept 2026; the chambers disagree on the duty of care.
- **State "addictive feed" laws** (verify): e.g., California SB 976 and New York's SAFE for Kids Act restrict algorithmic feeds and night-time notifications for minors without parental consent. Both face or faced constitutional challenges; check current status.

## 3. European Union

- **DSA enforcement against design:**
  - **TikTok:** preliminary findings, 6 Feb 2026. The Commission says TikTok must change the basic design of its service: disable infinite scroll, add effective screen-time breaks including at night, and adapt the recommender. Regulators described the features as putting users' brains on "autopilot."
  - **Meta (Instagram/Facebook):** preliminary findings, 10 Jul 2026. Failure to assess and mitigate risks from infinite scroll, autoplay, push notifications and recommenders; ignoring evidence of minors' night-time use; not accounting for how Reels and Stories could encourage excessive use; time-management tools easily dismissed and ineffective.
  - The Commission wants autoplay and infinite scroll **off by default**. Fines can reach up to **6% of global turnover**. The findings are preliminary and can change.
- **Digital Fairness Act:** a Commission proposal is expected in **Q4 2026**. It targets dark patterns, "addictive design features" (the Parliament and the Commission President's guidelines explicitly name infinite scroll, default autoplay and constant push), influencer marketing and unfair personalization. Negotiations will run into 2027 or later.
- **DSA Art. 28 guidelines on minors** (Jul 2025) already address many of these features. **DSA Art. 25** prohibits dark patterns on online platforms.
- **Scope nuance for small products** (verify): the DSA's platform obligations in Section 3 (Arts. 20–28, including Arts. 25 and 28) generally exempt micro and small enterprises under Art. 19, and the systemic-risk duties apply to very large platforms (45M+ EU users). A startup may not be *legally* bound yet. But the DFA and national laws point the same way, and the findings define what "good design" means to regulators, app stores and journalists.

## 4. United Kingdom

- **Age Appropriate Design Code (Children's Code)**, in force since 2021: restricts "nudge techniques" that push children toward weaker privacy settings or extended use; requires high-privacy defaults.
- **Online Safety Act** children's safety codes, enforced by Ofcom: age assurance and protections for children. Discord deployed age assurance in the UK ahead of other markets (per the Texas AG).

## 5. Australia

- A world-first ban on social media accounts for **under-16s** took effect **10 Dec 2025** (Online Safety Amendment (Social Media Minimum Age) Act 2024). The eSafety Commissioner reported platforms removed access to about 4.7M accounts in the first half of December. Which services are covered is set by eSafety, so check whether a given product is in scope.

## 6. China

- Mandatory "minor modes" and time limits. The NPPA's Aug 2021 notice restricts under-18 online gaming to 3 hours a week (8–9 PM on Fridays, weekends and public holidays). This is the most aggressive state-imposed cap.

## 7. India (verify: from general knowledge, not the research base)

- **Digital Personal Data Protection Act, 2023 (Section 9):** for users under 18, processing personal data requires **verifiable parental consent**. Data fiduciaries must not process data in ways likely to harm a child's well-being, and must not track, behaviourally monitor, or target advertising at children.
- **DPDP Rules, 2025:** notified in Nov 2025 with phased commencement; most obligations take effect around 18 months after notification (roughly mid-2027). Confirm the current dates.
- **Design implication:** personalization engines (A7) and behavioral analytics on minors are legally sensitive in India even without an "addictive design" law. For an India-first product that may have teen users, plan age-gating and parental consent early.

---

## 8. Internal-document evidence (tiered)

| Company | Evidence | Source | Tier |
|---|---|---|---|
| TikTok | The habit threshold is 260 videos, reachable in under 35 minutes | Kentucky AG complaint (Oct 2024) | Alleged |
| TikTok | Compulsive usage "rampant"; screen-time tool "a good talking point" but not effective; younger users perform better on engagement metrics | Kentucky AG complaint; NPR/KPR reporting | Alleged |
| Snap | "Streaks make it impossible to unplug for a day"; streaks "pressure-filled" | New Mexico AG unredacted complaint | Alleged |
| Snap | 6% of users said streaks were a significant stress source; Snap had not studied the impact on children | Snap's statement to Sen. Blumenthal's office | Documented |
| Meta | "IG is a drug… We're basically pushers" (researcher chat, 2020; testified as sarcastic) | MDL 3047 exhibits | Alleged |
| Meta | Teens describe Instagram in an "addicts narrative" and can't switch off even when they want to (2019 study) | MDL 3047 exhibits | Alleged |
| Meta | "Project Mercury": a week off Facebook lowered depression, anxiety, loneliness and social comparison | MDL filings | Alleged |
| Meta | 2016: "the top priority for the company in 2017 is teens" | MDL exhibits (via Tech Oversight Project) | Alleged |
| Meta, YouTube | Liability for addictive design found by a jury | K.G.M. verdict, Mar 2026 | Documented (under appeal) |

---

## 9. Red lines

Treat these as red lines by default. Flag them in any audit, and never make them the default for minors:
- An infinite algorithmic feed as the default surface
- Autoplay / auto-advance on by default
- Interpersonal streaks and guilt-driven streak alerts
- Curiosity-gap, confirmshaming or fake-urgency notifications
- Night-time pings, and school-hour pings to minors
- Unread counts engineered never to reach zero
- Maximum-exposure defaults: open DMs from strangers, public profiles, presence and location on
- Time-management tools designed to be dismissed
- Beauty and cosmetic filters for minors
- Behavioral tracking and personalization on minors without parental consent (India, EU)

## 10. Minors checklist

If under-18s can plausibly use the product:
- [ ] Age assurance appropriate to the market (Australia under-16 ban; India's parental consent; UK OSA)
- [ ] Private profile by default; DMs only from approved contacts
- [ ] Presence and location off by default
- [ ] No push notifications at night or in school hours (mirror the 2026 settlement norm)
- [ ] Daily time limits that hold, with parent controls
- [ ] No autoplay, no infinite feed as default; a non-personalized option
- [ ] No visible like counts on their posts; no appearance-altering filters
- [ ] No interpersonal streaks; streaks private and forgiving
- [ ] No targeted ads or behavioral profiling without verifiable consent where required
- [ ] Moderation that doesn't rely only on volunteers (Texas v. Discord)

## 11. Framing risk for the user

When you flag a risk, give all four parts: **what** (the pattern), **why it's risky** (evidence and the specific action or finding), **who it applies to** (audience and markets; note small-company exemptions where relevant), and **the alternative** that keeps most of the retention. Don't state that a product is illegal. Say which rulings, settlements or proposals a pattern resembles, and suggest legal review for high-stakes decisions.
