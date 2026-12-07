# Community Loops: Discord, Skool, Reddit and Creator Communities

Communities retain through different mechanics than content feeds. Read this for any community product: a Discord server, a Skool/Circle group, a creator app, a Telegram or WhatsApp group, or a custom community platform.

## Contents
1. The evidence base: Kraut & Resnick, and Chen
2. Discord's engagement architecture
3. Skool, Circle, Reddit and other platforms
4. Six community loop templates
5. The first 72 hours: newcomer blueprint
6. Sticky vs dead: diagnostic checklist
7. Rituals and appointment triggers
8. Community metrics that matter

---

## 1. The evidence base

**Kraut & Resnick, *Building Successful Online Communities* (MIT Press, 2012)** is the best academic foundation. Its key distinction:
- **Identity-based commitment:** members are committed to the community's *purpose or topic*. Built with a clear group name and purpose, shared goals, an "us vs outsiders" boundary, and in-group language.
- **Bond-based commitment:** members are attached to *particular people*. Built by recruiting newcomers who already have ties, showing member photos and profiles, and supporting conversation and repeated interaction.

Newcomers' early interactions strongly influence whether they stay. Welcoming rituals and safe spaces to explore help.

A community that relies on only one kind of commitment is fragile. Topic-only communities churn once the member's question is answered; friend-only communities drift when the friends leave. Aim for both.

**Andrew Chen, *The Cold Start Problem* (2021):**
- **Atomic network:** the smallest group that can sustain itself. A community "dies" when the first posts get no replies. Win one dense cluster before scaling.
- **The hard side:** the minority who create, host, answer and moderate. Recruit and reward them first; everyone else follows.

**The 90-9-1 rule** (a rule of thumb, not a law): roughly 90% lurk, 9% contribute occasionally, 1% create most of the content. Every retention mechanic is fighting this distribution. Design first-contribution paths that are tiny and safe.

---

## 2. Discord's engagement architecture

- **Scale:** Discord's newsroom claims 90M+ DAU (internal data, Q4 2025) and 200M+ monthly users. It filed confidential IPO paperwork in early 2026, and no public S-1 exists, so treat third-party "S-1 figures" as unreliable.
- **Unread and mention system (Core 1 + A8):** a white dot on channels, bold channel names, red mention badges on servers, red app-icon badges. Discord's help center: muting prevents unread indicators and notifications *unless you're mentioned*, which includes @everyone and @here. Per-channel settings are All / Mentions / Nothing / Mute. Users report that the unread dot baits them even under Mentions Only, a textbook open loop.
- **Ambient presence (A5):** Discord frames voice channels as what makes it special. Friends see you listed in a voice channel and can join and leave freely, with no ringtone. This is a low-pressure, powerful trigger: joining is free and delivers belonging.
- **Status and identity (A6):** roles and colors, server boost badges, Nitro profile flair, and bot-based leveling.
  - **MEE6 level curve (official docs):** XP to reach the next level = 5 × lvl² + 50 × lvl + 100. That is 100 XP for level 1, 4,675 total for level 10, and 23,850 total for level 20.
  - **Per-message XP (community-reported):** a random 15–25 XP per message with a 1-minute cooldown. That is a variable reward plus an anti-spam throttle. Role rewards unlock at set levels.
- **Appointment triggers:** Events, Stage channels, and threads/forum channels.
- **Cross-surface (A8):** DMs ↔ servers ↔ voice ↔ threads. One @mention pulls a user into a server full of unreads.
- **No algorithmic feed:** retention is belonging-driven. This is a strength, both for member experience and regulatory exposure.
- **Legal exposure:** NJ (Apr 2025), NV, IN, AR and TX (May 2026) have sued. The Texas case centers on the least-protective **defaults** (anyone can friend-request, open DMs), reliance on volunteer moderators, and safety claims. Texas won a temporary injunction, and its investigation also looked at whether features were designed to foster unhealthy use among minors.

**Common Discord failure modes:** too many channels at launch (members can't find the conversation); @everyone overuse (members mute the server and the trigger dies); leveling bots that reward spam; no events, so there's no reason to come back today; newcomers landing in #general with no prompt.

---

## 3. Skool, Circle, Reddit and other platforms

| Platform | Core retention loop | Distinctive component | Watch out for |
|---|---|---|---|
| **Skool** | Post → likes = points (1 like = 1 point) → 9 levels shown next to names → 7-day/30-day/all-time leaderboards → courses unlocked by level | Social validation becomes status becomes *access* | Like-trading, comparison stress, gates that feel coercive |
| **Circle / Geneva / Slack communities** | Spaces/channels, events, DMs, digest emails, member directories | Light gamification; retention rests on events, host activity and bonds | Dies without a host cadence |
| **Facebook Groups** | Group notifications, admin posts, the News Feed pulling group content | Borrowed reach from Facebook's feed | Algorithmic reach decides who is seen |
| **Telegram communities** | Channels (broadcast) + discussion groups + unread counts | Low friction, high notification volume | Broadcast-only fatigue |
| **WhatsApp groups/communities** | Group chat + broadcasts; very high open rates in India | The phone's native inbox is the trigger | Mute-on-join once volume rises |
| **Reddit communities** | Topic identity + karma + reply notifications | Identity-based commitment at scale | Karma farming |
| **Creator-led apps** | Creator presence (lives, AMAs), exclusive drops, tiered access | Parasocial bond + scarcity | The whole loop depends on the creator showing up; members must also bond with *each other* |

---

## 4. Six community loop templates

Use these as building blocks. Most healthy communities run 3–4 of them at once.

**1. Reciprocity loop** (the foundation)
Member posts → a host or peer replies quickly → a reply notification → the member replies back → a relationship forms (bond commitment) → the member later replies to someone else.
*Metric:* % of posts with a human reply within 24h; reciprocal pairs.

**2. Contribution → status loop**
A member helps someone → the helped member reacts or thanks them → points and level, or a "helper" role → visible recognition → more helping.
*Settings:* status from *others'* recognition, per-day caps, rolling boards. *Metric:* helpful replies per active member.

**3. Ritual loop** (appointment trigger)
A scheduled event (weekly call, challenge, "wins Friday") → reminder → attendance → a recap post → discussion in the recap → next event.
*Metric:* attendance rate, recap engagement, % of attendees who return.

**4. Newcomer loop**
Join → a single small prompt (introduce yourself with a template) → welcomed *by name* by a host or welcomer → pointed to one relevant thread or person → first win → invited to the next ritual.
*Metric:* time-to-first-reply for newcomers; D7 retention of newcomers who got a reply vs. those who didn't.

**5. Presence loop**
See people hanging out (a voice room, "5 members in #coworking") → one-tap join → low-pressure time together → bonds → come back when you see them there again.
*Settings:* opt-in presence; room names that invite ("drop-in study hall").

**6. Progress loop** (for learning, fitness, skill and cohort communities)
Set a goal → log progress publicly or in a small group → peers react → a forgiving streak or milestone → celebrate → next goal.
*Settings:* personal, private-by-default streaks with freezes. Tie progress to the member's *own* goal (the Duolingo model).

**Growth extension:** each loop's output can become a trigger for someone else (Balfour/Winters). For example, a member shares a win outside the community → a friend joins → the newcomer loop.

---

## 5. The first 72 hours: newcomer blueprint

This is the highest-ROI area for retention.

| When | What happens | Why |
|---|---|---|
| Join (minute 0) | One clear action, not a tour of 20 channels. An intro template with 3 prompts (who you are, what you want from here, one fun fact). | Fogg: ability first; one decision |
| First hour | A human (host or welcomer role) replies *by name*, references something they said, and connects them to one person or thread | Reciprocity is the first reward; bond commitment starts here |
| Day 1 | A pointer to the next ritual (event, challenge) with a reminder | An appointment trigger gives a reason to return |
| Day 2–3 | The first contribution opportunity sized to succeed: answer an easy question, share a small win, react in a thread | The first win; the investment begins |
| Day 3 | Recognition of that contribution (a reply, a mention in a recap, a newcomer badge) | Closes the loop: action → reward → investment |

Assign the welcome job to a role (welcomers or hosts), not just a bot. Bots can prompt; people make it feel like belonging.

---

## 6. Sticky vs dead: diagnostic checklist

**Sticky communities have:**
- [ ] An atomic network: a small, dense core that reliably shows up
- [ ] Fast first reciprocity: newcomers get a human reply within hours
- [ ] At least one weekly ritual with a recap
- [ ] Visible, *earned* status tied to helpfulness
- [ ] Identity artifacts: a name, in-group language, roles, flair
- [ ] Stored value the member owns: history, reputation, relationships, saved resources
- [ ] Ambient presence (voice rooms, "who's here") that is opt-in
- [ ] A notification setup members haven't muted

**Dead communities show:**
- Broadcast-only creators (members talk *to* the creator, never to each other)
- Unanswered newcomer posts
- Notification spam that trained members to mute everything
- Gamification that rewards noise (spam for XP)
- Too many channels or spaces for the number of active members
- No reason to come back *today*

**Diagnosis order:** trigger → action → reward → investment. Find the first broken stage. The most common break is **reward**: people post and nobody answers.

---

## 7. Rituals and appointment triggers

Rituals are the humane substitute for infinite feeds: they give a reason to return today, with a natural end.
- **Weekly:** office hours or AMA, "wins Friday", a themed challenge, coworking or study sessions, a demo day.
- **Daily (light):** a question of the day, a check-in thread, a streak-friendly progress log.
- **Monthly:** a cohort kickoff, a leaderboard reset with recognition, a member spotlight.
- **Always pair with a recap** so members who missed it aren't punished (this removes FOMO's sting) and the event produces content for the next loop.

---

## 8. Community metrics that matter

Watch these alongside, or instead of, DAU/MAU:
- **Time-to-first-reply**, overall and for newcomers
- **% of newcomer posts replied to within 24h**
- **Weekly active contributors** (posted, replied or hosted), not just visitors
- **Reciprocal pairs:** members who have replied to each other in both directions
- **Ritual attendance and return rate**
- **Notification health:** opt-out rate, mute rate, digest open rate
- **Retention cohorts:** D7/D30 for newcomers who got a reply vs. those who didn't. This single comparison usually proves where to invest.
- **"Time well spent" pulse:** a periodic one-question survey ("Was your time here worth it this week?")
