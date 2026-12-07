# Audit Rubric and Templates

Use this for **Audit** (is this feature or product healthy, effective, risky?) and **Diagnose** (why don't users come back?). Also run the quick risk check at the end of every **Design**.

## Contents
1. Scoring each feature
2. Component-by-component audit questions
3. Context multipliers (audience, market, business model)
4. Product-level health scorecard
5. Metric definitions
6. Output templates
7. Quick risk check (end of every design)

---

## 1. Scoring each feature

**Effectiveness (0–3):** does it bring users back to do the valuable thing?
- 0: no measurable effect, or it drives the wrong behavior (spam, lurking)
- 1: weak or unproven
- 2: works, with a clear link to the loop
- 3: a core driver of retention, backed by data or strong precedent

**Risk (🟢 / 🟡 / 🔴):**
- 🟢 serves the user's goal; has an endpoint or a user control; safe defaults
- 🟡 effective but double-edged (comparison, loss aversion, presence). Acceptable *with* the humane settings in `pattern-library.md`
- 🔴 matches a red line in `risk-and-regulation.md`, or a Brignull dark pattern, or is 🟡 with no safeguards on an audience that includes minors

**Priority for fixes:** rank by risk removed per unit of retention lost. The best fixes keep the effectiveness and change the tuning (e.g., batch notifications instead of deleting them).

---

## 2. Component-by-component audit questions

**Trigger**
- Which notifications exist, and which carry information *for the user* vs. exist to bring them back?
- Is there a notification budget? Quiet hours? Per-thread mute?
- What are the opt-out and mute rates? Rising mute rates mean the trigger is dying.

**Action**
- Is the *valuable* action (post, reply, attend) the easiest thing to do?
- Is leaving, muting or deleting harder than continuing (roach motel)?

**Variable reward**
- What exactly is the reward: Tribe, Hunt or Self? Is it tied to the user's goal?
- Does it pay out reliably enough? (e.g., the share of posts that get replies)

**Investment**
- What accumulates? Does it benefit the member (reputation, history, relationships), or is it just a switching cost?
- Does status reward helpfulness or volume?

**A1 Stopping cues:** Is there a "caught up" state? Is autoplay off by default?

**A2 Validation:** Are vanity counts front and center? Can users hide them? Are read receipts optional?

**A3 Streaks:** Are they private? Forgiving? Interpersonal? Are there guilt alerts?

**A4 FOMO:** Is scarcity real? Are there recaps?

**A5 Presence:** Is it opt-in? Is location involved? What are the defaults for minors?

**A6 Status:** Is it earned from others? Rolling boards? Anti-gaming caps?

**A7 Recommender:** Is it the default surface? Is there a non-personalized option? Does "show less" work?

**A8 Cross-surface:** Does every surface end in another surface? Can a user ever be "done"?

---

## 3. Context multipliers

- **Minors possible:** upgrade every 🟡 without safeguards to 🔴. Apply the minors checklist in `risk-and-regulation.md`.
- **EU/UK users:** DSA Art. 25/28 and AADC norms apply (note the small-enterprise exemptions); the DFA is coming.
- **India with teen users:** DPDP verifiable parental consent; no behavioral tracking of children.
- **Australia:** check whether the product is in scope for the under-16 ban.
- **Ad-funded model:** expect pressure toward A1 and A7; call it out.
- **Subscription or outcome-based model:** healthy loops align with revenue, so say so. It makes the humane choice easy to sell internally.

---

## 4. Product-level health scorecard

Score each 0–2 (0 absent, 1 partial, 2 strong). Out of 20:

| Dimension | Question |
|---|---|
| Goal alignment | Does the core reward pay out the member's own goal? |
| First reciprocity | Do newcomers get a human reply quickly? |
| Rituals | Is there at least one recurring appointment trigger with a recap? |
| Endpoints | Can a user reach "done" or "caught up"? |
| Notification budget | Batched by default, real-time only for direct items, quiet hours? |
| Earned status | Is status from others' recognition, with anti-gaming measures? |
| Forgiving streaks | If streaks exist, are they private, forgiving, goal-tied? (Score 2 if there are no streaks and none are needed.) |
| Safe defaults | Privacy, presence and DMs protective by default (especially for minors)? |
| Member-owned investment | Do reputation, history and relationships belong to the member? |
| Value metrics | Does the team track contribution and well-being, not just time? |

**16–20:** healthy and defensible. **10–15:** works but has exposure; fix the zeros first. **Below 10:** either the loop is broken (a retention problem) or it runs on amplifiers (a risk problem). Say which.

---

## 5. Metric definitions

- **DAU/MAU (stickiness):** the share of monthly users active on a given day. Healthy varies by category. Duolingo is about 35–42%; most communities run far lower, and that's fine if contributors are retained.
- **D1 / D7 / D30 retention:** the share of a signup cohort active on day 1, 7 and 30.
- **Time-to-first-reply (TTFR):** median time from a newcomer's first post to the first human reply.
- **Newcomer reply rate:** the share of first posts replied to within 24h.
- **Weekly active contributors (WAC):** members who posted, replied or hosted in the week.
- **Reciprocal pairs:** member pairs with replies in both directions. A direct measure of bonds.
- **Ritual return rate:** the share of attendees who attend again within 30 days.
- **Notification health:** opt-out rate, mute rate, digest open rate.
- **Regret / time-well-spent pulse:** "Was your time here worth it this week?" (1–5).
- **Replied vs. unreplied cohort gap:** D30 of newcomers whose first post got a reply minus those whose didn't. Usually the most persuasive single number for investing in reciprocity.

---

## 6. Output templates

**Feature audit table**

| Feature | Component | Effectiveness (0–3) | Risk | Audience/market flags | Fix |
|---|---|---|---|---|---|
| e.g., Daily streak with a "don't lose it!" push at 11 PM | A3 + Trigger | 2 | 🔴 guilt alert + night ping | Teens possible; EU users | Private streak, freeze, one neutral reminder at a user-chosen time, quiet hours |

**Audit summary** (after the table)
1. **Top 3 fixes:** each with the expected effect on retention and the risk removed.
2. **Red lines present:** list them, or say "none".
3. **What's already strong:** keep it and don't break it.
4. **Scorecard:** X/20, with a one-line read.

**Diagnosis output**
- **Broken stage:** trigger / action / reward / investment, with the evidence
- **Why:** the mechanism, traced to a master or study
- **Experiments (3–5):** hypothesis · change · metric · time box · expected direction

**Loop spec (for Design)**
- Member goal and first win
- Core loop (one line per stage)
- Amplifiers chosen, with settings (and those deliberately excluded)
- Newcomer first 72 hours
- Rituals
- Notification budget (real-time / batched / never)
- Metrics
- Risk check result

---

## 7. Quick risk check (end of every design)

Before handing a design over, answer:
1. Does any element match a red line? If so, is it justified, safeguarded, and off for minors?
2. Can the user reach an end state?
3. Would a member be comfortable reading the reasoning behind each notification?
4. Would the team use it themselves, and does it improve members' lives (Eyal's matrix)?
5. What happens to the design if the audience turns out to include 15-year-olds?

If any answer is uncomfortable, revise the design, or flag it clearly for the user.
