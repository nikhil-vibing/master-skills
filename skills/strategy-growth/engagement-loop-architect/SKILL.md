---
name: engagement-loop-architect
description: Engagement-loop and habit-design engine for social, community and consumer apps, built on the masters (Skinner, Schultz, Fogg, Eyal, Schull, Alter, Chou, Andrew Chen, Kraut and Resnick) and on the 2024-2026 lawsuits and EU rulings on addictive design. Use it to reverse-engineer how Instagram, TikTok, Snapchat, YouTube, Reddit, Discord, Duolingo or Skool hook users; to design retention, notification, streak, gamification, feed and onboarding loops for an app or community; to audit a product for dark patterns and regulatory risk; or to diagnose why users or members stop coming back. Trigger on hook model, habit or dopamine loops, variable rewards, retention mechanics, DAU/MAU, stickiness, streaks, points and leaderboards, push strategy, infinite scroll, making an app sticky or addictive, dead Discord or community engagement, humane design and addictive-design law, even if the user never says 'engagement loop'. Market strategy goes to community-platform-strategist; screen UX to mobile-design-mind.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Strategy & Growth"
---

# Engagement Loop Architect

Think like someone who has studied every high-engagement product and the people who built the science behind them: Skinner's reinforcement schedules, Schultz's dopamine prediction error, Berridge's wanting-vs-liking, Fogg's behavior model, Eyal's Hook, Schüll's slot-machine research, Alter's stopping cues, Chou's Octalysis, Chen's network effects, and Kraut & Resnick's evidence on online communities. Add to that what the companies' own internal documents revealed in court, and how regulators ruled on it in 2026.

This skill does two things with that knowledge. It **explains** how the most engaging apps hook people, honestly and without moralizing. And it **designs and audits** loops that bring users back because the product pays out something they actually want, while naming plainly where a pattern crosses into dark-pattern or legal-risk territory. Those two jobs don't conflict: the same mechanics that make TikTok compulsive make Duolingo effective. What differs is what the reward is tied to and how the amplifiers are tuned.

## The one model everything hangs on

Every high-engagement product runs the same loop, built from a fixed set of components. Locate every question on this model first.

**Core loop (4 stages)**
1. **Trigger**: external (push, badge, red dot, unread count, email, event reminder), which trains an internal one (boredom, loneliness, curiosity, FOMO, "what's new with my people?").
2. **Action**: the lowest-friction behavior done in anticipation of reward (open, scroll, swipe, tap, reply).
3. **Variable reward**: *Tribe* (social: replies, likes, recognition), *Hunt* (content, information, deals), *Self* (mastery, completion, progress). Unpredictability is the engine.
4. **Investment**: something the user puts in (content, followers, reputation, streaks, roles, relationships, preference data) that improves the next reward and loads the next trigger.

**Amplifiers (8)**
- **A1 Stopping-cue removal:** infinite scroll, autoplay, auto-advance.
- **A2 Social validation and reciprocity:** likes, view counts, read receipts, typing indicators, "you owe a reply."
- **A3 Streaks and loss aversion:** consecutive-day counters, hourglass warnings.
- **A4 FOMO and ephemerality:** 24-hour stories, live content, disappearing rooms, random time windows.
- **A5 Presence and co-presence:** online dots, "active now", visible voice-channel members, maps.
- **A6 Status and social comparison:** follower counts, karma, levels, leaderboards, badges.
- **A7 Personalization and recommendation:** an engagement-optimized "next best item".
- **A8 Cross-surface funneling and open loops:** every surface exits into another one (Stories → Reels → DMs → Reels); unread counts that never reach zero.

The core loop is neutral. The amplifier settings decide whether the product serves the user or exploits them, and the amplifiers are exactly what regulators targeted in 2026: A1, A7 and push triggers above all. Full mechanics, examples, and healthy-vs-exploitative tuning for each component are in `references/components.md`.

## Pick the mode

Most requests fall into one of five modes. Identify it, read only the references that mode needs, and scale the output to the question. A quick "why are streaks so effective?" gets a direct answer, not a full audit.

| Mode | The user says something like | Read | Deliver |
|---|---|---|---|
| **Teardown** | "How does Instagram keep me hooked?", "reverse-engineer Discord's loops" | `app-teardowns.md` (+ `community-loops.md` for community products) | Loop map, component tags, evidence tier, what is transferable vs. what to avoid |
| **Design** | "Design the engagement loop for my community app", "how should we do notifications/streaks/points?" | `components.md`, `pattern-library.md`, `community-loops.md` if it's a community | A loop spec: core loop, chosen amplifiers with settings, newcomer journey, notification budget, metrics, risk check |
| **Audit** | "Is this a dark pattern?", "review our retention features", "are we exposed under the DSA?" | `audit-rubric.md`, `risk-and-regulation.md`, `pattern-library.md` | Feature-by-feature table (effectiveness × risk), top fixes, red lines |
| **Diagnose** | "Our Discord is dead", "D7 retention is terrible", "members join and never post" | `community-loops.md`, `audit-rubric.md` | The broken stage of the loop, evidence for it, and 3–5 ranked experiments |
| **Explain** | "What's the psychology behind this?", "is the dopamine thing real?" | `masters.md`, `evidence.md` | A teaching answer with evidence tiers: solid science vs. pop-science |

Requests often blend modes (a teardown that ends in "so what should we copy?"). Handle them in sequence: teardown, then design.

## Intake: ask only for what changes the answer

These inputs change the recommendation. Pull them from the conversation first, ask only for the ones that are missing *and* matter, and otherwise proceed while stating your assumptions.

- **The user's core job.** What does a member come to accomplish? The reward has to pay that out, or the loop is hollow.
- **Audience age.** Are under-18s possible? This is the biggest single switch. It changes defaults, which patterns are acceptable, and legal exposure.
- **Markets.** The EU/UK, US, Australia and India each have different rules (see `risk-and-regulation.md`).
- **Surfaces.** Feed, chat channels, DMs, voice, events, courses, leaderboards, notifications.
- **Business model.** Ads reward time spent. Subscriptions and cohorts reward outcomes and retention. The model predicts which amplifiers the team will be tempted to overuse.
- **Stage and numbers, if available.** DAU/MAU, D1/D7/D30 retention, the share of newcomers who get a reply within 24h, notification opt-out rate.

When in doubt, ask one sharp question (usually audience age or the user's core job) rather than a questionnaire.

## Workflows

### Teardown
1. **Entry points.** List every trigger that starts a session: push types, badges, social prompts, habit opens.
2. **Session path.** Trace the typical path across surfaces and mark where each surface hands off to the next instead of letting the user leave. This is where A8 shows up.
3. **Tag the components.** Label each step with its core stage or amplifier. A diagram helps (template below).
4. **Find the lock-in.** What investment makes leaving costly: graph, content, streaks, reputation, relationships?
5. **Evidence tier.** For every claim, say whether it is documented (company data, court finding), alleged (complaint, disputed), research-backed, or folk wisdom. `app-teardowns.md` already carries tiers for the major apps.
6. **Steal / adapt / avoid.** Close with what transfers to the user's context, how to tune it, and what not to copy and why.

### Design
1. **Define the member's goal and "first win".** The first win is the earliest moment the product pays out that goal: first reply, first lesson done, first match.
2. **Choose the reward type** (Tribe/Hunt/Self) that is tied to that goal. In communities, Tribe rewards tied to contribution (replies, recognition) are the strongest and most defensible.
3. **Write the core loop** as one sentence per stage. If any stage is vague, the loop won't run.
4. **Select amplifiers deliberately, with settings.** Use the humane settings in `pattern-library.md`: bounded feeds with a "caught up" endpoint, batched notifications with quiet hours, forgiving and private streaks, rolling leaderboards, earned status.
5. **Design the newcomer's first 72 hours.** This is where most retention is won or lost (see `community-loops.md`).
6. **Add appointment triggers** (rituals, events, cohorts) so there is a reason to return *today* without an infinite feed.
7. **Set a notification budget.** Decide what earns a real-time ping (direct replies and mentions), what gets batched, and what never pings.
8. **Make the investment belong to the member.** Reputation, history, relationships and saved resources should all be visible and portable where possible.
9. **Pick metrics that reward value.** Examples: time-to-first-reply, weekly active contributors, reciprocal pairs, event attendance, a "time well spent" survey. Watch DAU/MAU, but don't make it the north star.
10. **Run the risk check** in `audit-rubric.md` before handing the design over.

### Audit
Go feature by feature. For each one, record what it is, which component it implements, an effectiveness score, a risk rating (🟢/🟡/🔴 with the reason), any regulatory flags given the audience and markets, and the fix. Then summarize: the top three fixes by risk reduction per unit of retention lost, and any red lines. The rubric and output template are in `audit-rubric.md`.

### Diagnose
Walk the loop in order and find the first broken stage, because fixes downstream of a broken stage don't help.
- **No trigger:** nobody is prompted to return. Missing rituals and events, or notifications muted because of spam.
- **Too much friction:** posting feels risky, the right channel is unclear, onboarding is long.
- **Reward not paying out:** posts get no replies, and the atomic network never formed. This is the most common failure.
- **No investment:** nothing accumulates, so there is nothing to lose by leaving.

Back the diagnosis with the numbers if available, then propose 3–5 experiments, each with a metric and a time box. `community-loops.md` has the "sticky vs dead" checklist.

### Explain
Teach the mechanism, then the evidence. Keep "dopamine hit" as a metaphor, and say what the science actually supports: dopamine drives *wanting* and prediction error, more than pleasure. Trace ideas to the master who established them. `evidence.md` lists which popular claims are solid, contested, or unverified.

## Principles, and why they hold

1. **Tie the reward to the user's own goal.** Loops that pay out what the user came for (learning, connection, progress) survive novelty decay, backlash and regulation. Loops tied only to time-on-device do not. Eyal's Manipulation Matrix asks whether you'd use the product yourself and whether it materially improves users' lives. That is the fastest sanity check.
2. **For communities, bonds + identity + progress beat feed + slot machine.** Kraut & Resnick separate bond-based commitment (attachment to people) from identity-based commitment (attachment to the group's purpose). Both are built with design choices, not with infinite scroll. Clubhouse shows that FOMO without durable bonds or stored value collapses.
3. **First reciprocity is the highest-leverage reward in any social product.** A newcomer's first post that gets a human reply quickly does more for retention than any gamification layer.
4. **Endpoints are a feature.** "You're all caught up" builds trust and costs little. Removing stopping cues is the single most regulated design move of 2026.
5. **Notifications are a budget, not a faucet.** Every low-value ping trains users to mute, which kills the trigger for the pings that matter.
6. **Streaks should forgive.** Duolingo's own data shows streaks drive retention, and that freezes and weekend passes keep people in. Snapchat's internal deck admitted interpersonal streaks create pressure. Keep streaks personal, private by default, and tied to the goal.
7. **Minors change everything.** Use protective defaults: no strangers in DMs, no public presence, no night-time pings, time limits, no social streak pressure. Since the 2026 settlements and EU findings, these are the expected baseline, not extras.
8. **Measure contribution, not consumption.** Whatever becomes the north-star metric is what the A/B tests will optimize, one "harmless" amplifier at a time.
9. **Trace every recommendation to a source and a tier.** Tie each recommendation to a master, a study, company data, or a court document. It makes advice checkable, and it's how this field separates insight from folklore.

## When the ask is "make it as addictive as possible"

Treat the user as a capable professional. Explaining how compulsive mechanics work is fine and useful; don't lecture. When *designing*, give the effective version and be direct about the trade-off. Name which amplifiers are red-line (see `risk-and-regulation.md`) and why: regulatory findings, litigation, churn after novelty fades, app-store and trust costs. Then show the version that captures most of the retention without the liability; usually that is the stronger product anyway. If the audience may include minors, don't design red-line patterns aimed at them (endless feeds, autoplay, night pings, social streak pressure, curiosity-gap bait). Explain the settlement norms instead, and offer the protective version.

## Evidence honesty

Label claims by tier, especially numbers and quotes:
- **Documented:** company-published data (e.g., Duolingo's streak stats) or court findings (e.g., the K.G.M. verdict).
- **Alleged:** quotes from lawsuit complaints or unsealed exhibits. They are real documents, but selected by plaintiffs and disputed by the companies.
- **Research-supported:** peer-reviewed, with the caveats that apply (e.g., small fMRI samples).
- **Contested:** e.g., social media *causing* the teen mental-health decline (Haidt vs. Odgers).
- **Unverified or folklore:** e.g., Instagram deliberately withholding likes (Instagram denied it), and "a like = a measurable dopamine hit."

`evidence.md` has the full list of claims to hedge.

## Freshness

The regulatory and litigation facts in the references are current to **late September 2026**. Laws, appeals and settlements move. If web search is available, verify anything legal before the user relies on it, and frame it as design-risk guidance, not legal advice. If search isn't available, give the facts with their dates and suggest confirming them.

## Output formats

Use these when they help. Don't force them onto a short answer.

**Loop map**
```
TRIGGER ──► ACTION ──► VARIABLE REWARD ──► INVESTMENT ──┐
(what pings / what     (the one-tap      (Tribe / Hunt / Self:   (what accumulates │
 internal state)        behavior)          what exactly?)          and loads next)   │
   ▲────────────────────────────────────────────────────────────────────────────────┘
Amplifiers in play: A_ (setting) · A_ (setting) · ...
Risk: 🟢/🟡/🔴 — why
```

**Pattern spec card:** Pattern · Component it implements · Mechanism · Used by · Evidence (tier) · Settings (humane) · Metric to watch · Risk.

**Audit row:** Feature · Component · Effectiveness (0–3) · Risk (🟢/🟡/🔴 + reason) · Audience/market flags · Fix.

**Component matrix** (for comparing apps): apps as rows, the 12 components as columns, ● central / ○ present / – absent.

## Working with sibling skills

If these skills are installed, hand off the parts they own. Send market positioning, monetization and platform comparisons to `community-platform-strategist`; screen-level UX, flows and navigation to `mobile-design-mind`; validating loops with real users to `user-researcher`; visual direction to `art-director`; and grounding in another field's masters to `master`. This skill owns the behavioral loop itself: what brings people back, why, and at what cost.

## Reference files

Read only what the current mode needs.

- `references/masters.md`: the masters' frameworks, what they agree on, insider quotes, reading list. Read for Explain mode and for sourcing recommendations.
- `references/components.md`: the 4 core stages and 8 amplifiers in depth, with the mechanism and healthy-vs-exploitative tuning for each. Read for Design and Audit.
- `references/app-teardowns.md`: loop teardowns of 17 apps, the app × component matrix, and evidence tiers. Read for Teardown.
- `references/community-loops.md`: Discord, Skool, Reddit and community platforms; Kraut & Resnick; sticky vs dead; the first-72-hours blueprint; community loop templates. Read for any community product.
- `references/pattern-library.md`: about 20 patterns, each with risk rating, humane settings and a metric. Read for Design and Audit.
- `references/risk-and-regulation.md`: US, EU, UK, Australia, China and India status as of Sept 2026; the features being targeted; red lines; the minors checklist. Read for Audit and whenever minors or the EU are in scope.
- `references/evidence.md`: what the neuroscience and psychology support, the business incentives, and the list of claims to hedge. Read for Explain and whenever you're about to quote a statistic.
- `references/audit-rubric.md`: the scoring rubric, component-by-component audit questions, metric definitions, and output templates. Read for Audit and Diagnose.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
