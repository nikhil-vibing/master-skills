# Reference: Frameworks — The Eight Lenses in Depth

> Durable mental models. The platform-specific examples are a 2025–2026 snapshot; re-verify specifics before quoting. This file expands the lenses introduced in SKILL.md and gives the reference implementations to reason from.

## Table of contents
1. UX/UI patterns that drive participation (and the ghost-town failure)
2. Retention mechanics in depth
3. The gamification reference implementation (Skool model)
4. The three-way goal-conflict catalogue
5. Why members join — the motivation map
6. Creator operational burden — the two-burden model
7. Automation patterns operators actually use

---

## 1. UX/UI patterns that drive participation (and the ghost-town failure)

The central failure mode of every community is the **ghost town**. Most brand communities become one. The decisive insight: **features do not prevent ghost towns; designed onboarding and rituals do.** The strongest independent gamification voice (The Octalysis Group) argues that points/levels do *not* automatically produce engagement — retention requires designed onboarding, first wins, identity prompts, social loops, and rituals layered *over* the platform.

Patterns that reliably drive participation, to look for or design:

- **Feed design — chronological, no-algorithm feeds** (Honeycommb, Disciple, Skool) so every member's post can be seen. This is the explicit antidote to the "pay-to-be-seen" dynamic that kills Facebook Groups.
- **Notifications — push on a branded app is the single most-cited retention lever.** Mighty reports ~60% more activity on mobile than web; a branded home-screen icon plus push drives weekly return. This is *the* reason branded mobile apps are the premium differentiator.
- **Gamification** — points, levels, leaderboards, streaks, badges (reference implementation below). Effective only when paired with onboarding first-wins.
- **Member discovery / matching** — surfacing relevant members and generating ice-breakers (Mighty's People Magic). Entry "gates" qualify members.
- **Onboarding "first win"** — welcome checklists (Mighty), template community structures (Heartbeat), AI co-builders that suggest channel structure and onboarding sequences (Heartbeat Pulse, Mighty Co-Host).
- **Cadence rituals** — monthly themes, weekly events, daily questions. These are programming, not product, and they are what keep a community alive.

The loop that produces an *alive* community: **join → first contribution → recognition → return.** Optimize that loop, not the feature count.

## 2. Retention mechanics in depth

Retention — not features — is the real moat. The mechanics that work:

- **Habit loops + gamification** (points/levels/leaderboards; streaks; recognitions).
- **Member matching** (AI introductions; shared-identity surfacing).
- **Cadence rituals** (weekly events, daily questions, monthly themes) — the highest-leverage and most under-used.
- **Paid challenges / cohorts** — these convert and retain best. Mighty states ~91% of its top earners started with a paid challenge; a competitor claims 70–80% completion on paid challenges vs. ~5% for self-paced courses (vendor figures — directional only).
- **Branded app + push notifications** — the compounding retention engine.

**Paid vs. free dynamics** (hold both in mind):
- **Paid** communities are smaller but far more engaged and easier to retain per-member. Common advice: skip the freemium community; challenges and mini-courses convert best.
- **Free** communities are larger but leak; they require more moderation and harder re-engagement.

**The 90-9-1 rule** — ~90% of members lurk, ~9% comment, ~1% create. Every retention mechanic is fighting this distribution. Designing for the 9% (lowering the cost of a first comment) usually moves the needle more than chasing the 1%.

**Benchmarks (provenance matters):**
- Healthy subscription churn: under ~6% monthly is a common benchmark.
- The retention-ROI thesis behind enterprise communities traces to Reichheld/Bain (via HBR): increasing retention ~5% can lift profits ~25–95%.
- Treat vendor retention statistics (e.g., "81–100% first-year retention") as marketing until independently verified. No rigorous third-party Skool retention study is known.

## 3. The gamification reference implementation (Skool model)

Skool's points/levels system is the reference to reason from when designing gamification:

- **1 like = 1 point** (the unit of contribution).
- **Nine levels with fixed thresholds:** L1 = 0, L2 = 5, L3 = 20, L4 = 65, L5 = 155, L6 = 515, L7 = 2,015, L8 = 8,015, L9 = 33,015.
- **Default level names** run from "Procrastinator" → "God" (renameable per community).
- **Levels are per-community**, and admins can **gate courses/content by level** to convert participation into progression (a powerful retention loop: contribute to unlock).

Design lesson: the curve is steep and the early levels are cheap (5, then 20 points) so new members get an early win, then the gaps widen to reward sustained contribution. Pair with a clear "first win" in onboarding or the system feels like grind.

## 4. The three-way goal-conflict catalogue

Every community product is a negotiated truce among creator, platform, and member. The alignments and the conflicts:

**Aligned:** all three want an active, retained community.

**Conflicts to name in any analysis:**
- **Take-rate vs. creator margin.** Every point of platform fee compounds at scale; it is the reason mature creators leave commission models for 0%-fee flat-fee tools.
- **Lock-in vs. data portability.** Platforms that hold payments (proprietary payment systems, fund holds) raise switching cost; Stripe-direct platforms preserve the creator's customer relationship.
- **The Apple/Google tax vs. member convenience.** One-tap in-app purchase converts better but costs 15–30%; web checkout preserves margin (~3–7%) but converts worse. The sharpest conflict in mobile-first community products (see india-mobile.md).
- **Engagement-for-the-platform vs. value-for-the-member.** Notification spam and dark patterns can lift short-term activity while eroding member trust and long-term retention.

The strategic rule: name which party each design decision favors, and avoid optimizing one party's goal at another's silent expense.

## 5. Why members join — the motivation map

Members join for, roughly in order of durability:
- **Outcome / transformation** — they want a result (skill, income, fitness, status). Paid challenges/cohorts sell directly to this.
- **Belonging** — membership in a shared-identity group.
- **Access** — proximity to the creator and to peers.
- **Status** — recognition, levels, leaderboards.

The durable behavioral truth: **members come for the content but stay for each other.** This is why member-to-member connection (matching, small groups, events) out-retains creator-to-member broadcast. Always document motivation from evidence (reviews, usage, stated goals) rather than assuming.

## 6. Creator operational burden — the two-burden model

Separate the two burdens that get conflated when someone asks "how much headache is a community":

- **Tech burden** — setup, payments, building the app, integrations. Platforms genuinely reduce this. Lowest: Skool (one plan), Nas.io (deliberately simple), Honeycommb (apps in ~1 week). Highest: self-hosted/WordPress (BuddyBoss — you manage hosting/plugins/updates) and all-in-one suites with large feature surface (Kajabi).
- **Human burden** — moderation, content cadence, member onboarding, showing up daily. **No platform removes this.** Skool is explicit that it is not set-and-forget; the creator's consistent presence is required.

The honest framing for any creator decision: a good tool makes the community easy to *run*, not easy to *keep alive*. Automations (lens 7) shrink the human burden but never eliminate it.

## 7. Automation patterns operators actually use

How communities are run at scale:

- **Onboarding automation** — welcome sequences, checklists, gated first-week flows.
- **Workflows** — triggered DMs/emails/popups on member actions (Heartbeat Workflows, Circle Workflows on Business).
- **Member matchmaking** — automated introductions (Mighty People Magic).
- **Reminders & re-engagement** — event reminders, inactivity nudges, automated recognition.
- **AI co-builders / agents** — suggest channel structure, draft onboarding sequences, answer member questions from the creator's own content (Heartbeat Pulse, Circle AI Agents, Mighty Co-Host, Graphy/Nas.io AI). This is moving from gimmick to core.
- **Zapier / webhooks** — the universal glue across Circle, Heartbeat, Honeycommb, Pensil, BuddyBoss.
- **WhatsApp automation & broadcasts (India)** — a first-class channel, not an afterthought (TagMango, Nas.io). In India, build *with* WhatsApp rather than against it.
- **Tag-on-signup → email automation** — e.g., tagging every branded-app signup to trigger downstream sequences (Kajabi).

Design lesson for a new product: ship onboarding automation + workflows + an AI co-builder as core, because they directly attack the human burden that determines whether the community survives.
