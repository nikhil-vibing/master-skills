# The Fixed Components of an Engagement Loop

Every high-engagement product is built from **4 core stages** and **8 amplifiers**. For each component this file gives: what it is, the mechanism, where it shows up, healthy tuning, exploitative tuning, and how much regulatory heat it attracts. Use the healthy/exploitative columns when designing or auditing.

## Contents
- Core 1 Trigger
- Core 2 Action
- Core 3 Variable reward
- Core 4 Investment
- A1 Stopping-cue removal
- A2 Social validation and reciprocity
- A3 Streaks and loss aversion
- A4 FOMO and ephemerality
- A5 Presence and co-presence
- A6 Status and social comparison
- A7 Personalization and recommendation
- A8 Cross-surface funneling and open loops
- Stacking: how components combine

---

## Core 1: Trigger

**What:** The cue that starts a session. **External** triggers carry the next step in them: push notifications, badges, red dots, unread counts, emails, SMS, calendar reminders, a friend's message. **Internal** triggers are feelings and routines: boredom, loneliness, uncertainty, FOMO, waiting in a queue, the moment after waking.

**Mechanism:** Fogg's Prompt. Eyal: external triggers are the scaffolding until an internal state becomes attached to the product. Schultz: through prediction-error learning, cues that predict reward acquire dopamine responses themselves, which is why the notification sound alone produces a pull.

**Where:** IG heart and comment notifications; the Discord red mention badge; Duolingo's owl reminders; BeReal's random daily alert; LinkedIn's "You appeared in 12 searches."

| Healthy tuning | Exploitative tuning |
|---|---|
| Pings carry information *for the user* (someone replied to you, your event starts in 30 min) | Pings engineered for re-entry (curiosity gaps, "X posted for the first time in a while", fake urgency) |
| Batched digests by default; real-time only for direct replies and mentions | Every activity pings; unread counts engineered never to reach zero |
| Quiet hours, especially at night; easy per-thread mute | Night-time pings, including to minors; muting buried or partial |

**Regulatory heat:** High. Push notifications are named in the EU DSA preliminary findings (TikTok Feb 2026; Meta Jul 2026). The Meta AG settlement (Aug 2026) bans pushes to teens from 10 PM to 7 AM and during school hours.

---

## Core 2: Action

**What:** The simplest behavior done in anticipation of a reward: open, scroll, swipe, tap, double-tap, reply, react.

**Mechanism:** Fogg's Ability. Every bit of friction removed raises the chance the behavior happens when motivation is low. Eyal: the action must be easier than thinking.

**Where:** infinite scroll, pull-to-refresh (Harris compares it to a slot-machine lever), swipe-to-next, one-tap reactions, voice-channel "click to join."

| Healthy tuning | Exploitative tuning |
|---|---|
| Friction removed from *valuable* actions (posting, replying, joining an event) | Friction removed from *consumption* while added to leaving, muting, deleting (roach motel) |
| Small, clear first action for newcomers (introduce yourself, react to a welcome) | Zero-decision continuation (the next item plays or loads before a choice is made) |

**Regulatory heat:** Medium. It becomes high when combined with A1 (friction-free continuation).

---

## Core 3: Variable reward

**What:** The payoff, made unpredictable. Eyal's three types:
- **Tribe** (social): likes, replies, mentions, recognition, being seen.
- **Hunt** (resources and information): the next great video, a deal, news, a useful answer.
- **Self** (mastery, completion, competence): level-ups, finished lessons, cleared inbox.

**Mechanism:** Skinner's variable-ratio reinforcement; Schultz's positive prediction error (the better-than-expected surprise teaches most); Berridge's wanting. Schüll: near-misses and "losses disguised as wins" keep the machine running even when the payout is small.

**Where:** the For You feed (Hunt); likes arriving over hours (Tribe); Duolingo lesson completion and XP (Self); Twitch channel points; MEE6's random 15–25 XP per message (community-reported).

| Healthy tuning | Exploitative tuning |
|---|---|
| The reward *is* the user's goal (a real answer, real progress, a real connection) | The reward is disconnected from any goal; novelty for its own sake |
| Variability comes from real people and real content | Variability is manufactured (e.g., timing notifications for maximum pull; the *allegation* that likes were withheld, which Instagram denied) |
| Rewards arrive in a bounded session | Rewards are spread endlessly with no natural end |

**Regulatory heat:** Indirect. Regulators target the delivery mechanisms (A1, A7, triggers) rather than rewards themselves.

---

## Core 4: Investment

**What:** Something the user puts in that raises the value of future use and loads the next trigger: content posted, followers, playlists, preferences, reputation, streak length, roles, relationships, and behavioral data that sharpens the recommender.

**Mechanism:** Eyal: investment loads the next trigger (you post, so later someone replies). Stored value, the endowment effect, sunk cost, IKEA effect. Chen: a network's value grows with each connection, and so does the cost of leaving.

**Where:** follower graphs, karma, Snap Score, Skool levels, Discord roles, Duolingo streak length, Pinterest boards.

| Healthy tuning | Exploitative tuning |
|---|---|
| The investment belongs to the member: visible, meaningful, exportable where possible | The investment exists mainly as a switching cost (lock-in with no user value) |
| Reputation reflects helpfulness | The counter measures activity volume, so it rewards noise |

**Regulatory heat:** Low, except around data use for minors (DPDP in India, GDPR/DSA in the EU).

---

## A1: Stopping-cue removal

**What:** Deleting the natural endpoints that prompt a decision: the bottom of a page, the end of an episode, the last item in a feed.

**Mechanism:** Alter: without stopping cues, people keep going. Schüll: continuity creates the "machine zone," where time dissolves. Unit bias is defeated because there are no units.

**Where:** infinite scroll (IG, TikTok, FB, X, Reddit, Pinterest); autoplay (YouTube Up Next, Netflix); auto-advance (Reels, Shorts, Stories).

| Healthy tuning | Exploitative tuning |
|---|---|
| Chronological or "since your last visit" feeds with a clear **"You're all caught up"** | Endless ranked feed as the default surface |
| Autoplay off by default; opt-in | Autoplay on by default, especially for minors |
| Session summaries, gentle break prompts that actually work | "Take a break" tools designed to be dismissed (TikTok internal docs, per the Kentucky complaint) |

**Regulatory heat:** **Highest.** Infinite scroll and autoplay are named in both EU DSA preliminary findings. The Commission wants them off by default, and they are explicitly in scope for the Digital Fairness Act.

---

## A2: Social validation and reciprocity

**What:** Visible feedback from other people (likes, view counts, comments) and social obligations (read receipts, typing indicators, "seen", tagging, unanswered DMs).

**Mechanism:** Social reward circuits. In Sherman et al. (2016, n=32), teens' nucleus accumbens activated when viewing their own photos with many likes. The reciprocity norm: a "seen" message creates a debt. Parker's "social-validation feedback loop."

**Where:** like counts everywhere; WhatsApp blue ticks; Snapchat "opened"; Discord reactions; Skool likes-as-points.

| Healthy tuning | Exploitative tuning |
|---|---|
| Replies and conversation emphasized over counts | Public vanity metrics front and center, especially for minors |
| Option to hide like counts; read receipts optional | Read receipts and typing indicators mandatory, weaponizing obligation |
| Recognition for *helpful* contributions | Counts that reward provocation and outrage |

**Regulatory heat:** Medium to high for minors. The Meta settlement removes visible like counts on young users' posts.

---

## A3: Streaks and loss aversion

**What:** Counters of consecutive days (or actions) that reset on a miss, plus warnings when a streak is about to break.

**Mechanism:** Kahneman & Tversky's loss aversion; the goal-gradient effect (effort rises near a goal); commitment devices.

**Where:** Duolingo streaks and Friend Streaks; Snapstreaks (🔥 and the ⏳ hourglass); GitHub contribution graphs; Skool/Discord activity charts.

**Evidence:** Duolingo (company data): learners who reach a 7-day streak are 2.4× more likely to continue the next day. Separating streak maintenance from daily-goal completion raised learners on a 7+ day streak by over 40%. A Streak Wager test lifted D7 retention 14%. Snap (internal 2019 deck, per the New Mexico AG): "Streaks make it impossible to unplug for a day"; streaks had "become pressure-filled." Snap told a Senate office that 6% of users found streaks a significant source of stress.

| Healthy tuning | Exploitative tuning |
|---|---|
| Personal, private by default, tied to the member's goal | Interpersonal streaks, so your miss breaks a friend's too (social debt) |
| Freezes, weekend passes, repair options | Harsh resets and escalating guilt notifications |
| Celebrate the streak; don't shame the break | Paid-only restoration used as a monetization lever |

**Regulatory heat:** Medium, and high for minors. Named in the Utah and New Mexico suits against Snap.

---

## A4: FOMO and ephemerality

**What:** Content or opportunities that disappear: 24-hour stories, live streams, disappearing messages, limited rooms, random-time posting windows, drops.

**Mechanism:** Scarcity (Chou's Scarcity drive; Cialdini); fear of social exclusion; time pressure short-circuits deliberation.

**Where:** IG and Snap Stories; BeReal's two-minute window; Twitch live; Clubhouse rooms; limited drops.

| Healthy tuning | Exploitative tuning |
|---|---|
| Real-time moments that are genuinely live (an event, an AMA), with a replay or recap | Artificial countdowns and fake scarcity |
| Recaps so members who miss out aren't punished | Designed so that missing a day means missing out socially |

**Regulatory heat:** Medium. Fake urgency is a classic dark pattern (Brignull; DFA scope). Stories were cited in the EU Meta findings.

**Cautionary tale:** Clubhouse's loop (live audio, vanishing rooms, invite scarcity) collapsed once pandemic-era novelty faded. FOMO without stored value or durable bonds does not retain.

---

## A5: Presence and co-presence

**What:** Signals that others are here now: green dots, "active now", visible voice-channel member lists, Snap Map, typing indicators, "12 members online."

**Mechanism:** Social facilitation, ambient belonging, and the low cost of joining something already happening. Discord itself says members can see you listed in a voice channel and "freely join and leave whenever they want", with no ringtone and no pressure.

**Where:** Discord voice, Twitch viewer lists, Snap Map, Slack green dots, WhatsApp "online".

| Healthy tuning | Exploitative tuning |
|---|---|
| Opt-in presence; invisible mode easy to find | Presence on by default, including location (Snap Map) for minors |
| Presence used to invite ("3 friends are in #study-room") | Presence used to pressure ("they saw you online and you didn't reply") |

**Regulatory heat:** High for minors and for location. Snap Map is named in the Utah suit; weak defaults drive the Texas v. Discord case.

---

## A6: Status and social comparison

**What:** Visible rank: follower counts, karma, Snap Score, levels, leaderboards, badges, roles, verified marks, sub badges.

**Mechanism:** Festinger's social comparison; status seeking; Chou's Accomplishment (white hat) and Social Influence drives.

**Where:** Reddit karma; Skool's 9 levels and leaderboards; Discord roles and MEE6 levels; Duolingo leagues; Twitch badges; LinkedIn "top voice."

| Healthy tuning | Exploitative tuning |
|---|---|
| Status earned from others' recognition of helpfulness | Status earned by raw volume, so it rewards spam and gaming |
| Rolling 7- or 30-day leaderboards so newcomers can win | All-time boards permanently locked by veterans |
| Many kinds of status (helper, event host, creator) | One number that ranks everyone |

**Regulatory heat:** Low to medium. Appearance-based comparison (beauty filters) is regulated for minors in the Meta settlement.

---

## A7: Personalization and recommendation engine

**What:** A model that predicts and serves the item most likely to keep you engaged, trained on watch time, re-watches, skips and dwell.

**Mechanism:** It continuously optimizes the variable reward, raising the hit rate while keeping unpredictability. Investment (behavioral data) feeds it directly. EU regulators flagged "rabbit hole" effects.

**Where:** TikTok For You (the purest case: it opens straight into the feed with no social graph needed); YouTube Up Next; IG Explore and Reels.

**Evidence:** Per the Kentucky AG complaint (alleged; TikTok disputes it), TikTok's internal research put the habit threshold at **260 videos**, which is possible in under 35 minutes given 8-second videos.

| Healthy tuning | Exploitative tuning |
|---|---|
| Recommendations serve stated interests; a non-personalized feed option | Pure engagement optimization, including toward content that harms |
| Diversity and serendipity; user controls ("show less") that work | The engine as the default, only surface |

**Regulatory heat:** **Highest** (EU DSA findings; the TikTok and Meta settlements require non-personalized feed options).

---

## A8: Cross-surface funneling and open loops

**What:** Every surface ends in an entry to another surface rather than an exit; unfinished items nag.

**Mechanism:** The Zeigarnik effect (unfinished tasks stay active); the absence of any "done" state; momentum.

**Where:** Instagram: Stories → story reply opens DMs → friend sends a Reel → Reels tab auto-advances → share back to DMs → Explore. Discord: a single @mention pulls you into a server where 20 other unreads wait.

| Healthy tuning | Exploitative tuning |
|---|---|
| Handoffs that follow intent (from an event reminder to the event) | Handoffs into the infinite surface after every task |
| A clear "done" state per surface | Unread counts across many surfaces so the app is never "clear" |

**Regulatory heat:** Medium. The EU found Meta "failed to account for how products such as Reels and Stories could encourage excessive use."

---

## Stacking: how components combine

The strongest products stack components so each stage feeds the next:

- **TikTok** = A7 + A1 + Core 3 (Hunt). A recommender feeding an endless autoplay feed of unpredictable rewards, needing almost no investment to start.
- **Snapchat** = A3 + A2 + A5 + A4. Social obligation (streaks, "opened"), presence (Map) and ephemerality (Stories).
- **Duolingo** = A3 + A6 + Core 3 (Self). Loss aversion and leagues tied to the user's own learning goal. This is why it is the model "white-hat-ish" case, though streak anxiety still exists.
- **Discord** = Core 1 (unread and mentions) + A5 (voice presence) + A6 (roles) + A8 (cross-server unreads). Belonging-driven, with no algorithmic feed.
- **Skool** = A2 converted into A6 (1 like = 1 point → levels) converted into access (level-gated courses). Contribution becomes the currency.

When designing, pick the smallest stack that makes the loop run, and prefer components whose healthy tuning is well understood.
