# Pattern Library

Each pattern shows: the component it implements · who uses it · mechanism · evidence · **humane settings** · the metric to watch · risk.

Risk key:
- 🟢 **Low:** safe to use with ordinary care.
- 🟡 **Medium:** effective, but needs the humane settings, and extra care with minors.
- 🔴 **High:** a dark-pattern or regulatory red line. Use only with a strong reason and the listed safeguards, and never as a default for minors.

## Summary table

| # | Pattern | Component | Risk |
|---|---|---|---|
| 1 | Reply/mention notifications | Trigger + A2 | 🟢 (if batched) |
| 2 | Welcome ritual + first-reply target | Newcomer loop | 🟢 |
| 3 | Events and appointment triggers | Trigger | 🟢 |
| 4 | Digest emails / batched notifications | Trigger | 🟢 |
| 5 | Roles, badges, flair | A6 identity | 🟢 |
| 6 | "You're all caught up" endpoint | Anti-A1 | 🟢 |
| 7 | Save-for-later / collections | Investment | 🟢 |
| 8 | Helpfulness-based reputation | A6 + A2 | 🟡 |
| 9 | Leaderboards | A6 | 🟡 |
| 10 | Level-gated content | Investment + A6 | 🟡 |
| 11 | Ambient presence (voice rooms, "who's here") | A5 | 🟢–🟡 |
| 12 | Personal, forgiving streaks | A3 | 🟡 |
| 13 | Ephemeral / live moments | A4 | 🟡 |
| 14 | Unread counts and badges | Trigger + A8 | 🟡–🔴 |
| 15 | Personalized recommendations | A7 | 🟡 (opt-in, bounded) – 🔴 (default infinite) |
| 16 | Interpersonal streaks | A3 + A2 | 🔴 |
| 17 | Infinite algorithmic feed | A1 + A7 | 🔴 |
| 18 | Autoplay / auto-advance | A1 | 🔴 |
| 19 | Curiosity-gap notifications | Trigger | 🔴 |
| 20 | Confirmshaming / guilt alerts | Trigger + A3 | 🔴 |
| 21 | Fake urgency / scarcity | A4 | 🔴 |
| 22 | Night-time pings (esp. minors) | Trigger | 🔴 |
| 23 | Maximum-exposure defaults for minors | A5 + A2 | 🔴 |
| 24 | Dismissible, ineffective time tools | Anti-A1 (fake) | 🔴 |

---

## 🟢 Low risk

**1. Reply/mention notifications.** Notify when someone responds to *you*, not on generic activity.
- *Used by:* Reddit, Discord, Skool, Slack.
- *Mechanism:* reciprocity plus the Tribe reward; loads the next trigger.
- *Evidence:* Kraut & Resnick on bond commitment.
- *Settings:* real-time for direct replies and mentions only; everything else batched; per-thread mute.
- *Metric:* reply-notification open rate; reply-back rate.

**2. Welcome ritual + first-reply target.** Every newcomer gets a human reply, by name, quickly.
- *Mechanism:* early interactions predict retention (Kraut & Resnick).
- *Settings:* a welcomer role, an intro template, and a target (e.g., within a few hours during active times).
- *Metric:* newcomer time-to-first-reply; D7 of replied vs. unreplied newcomers.

**3. Events and appointment triggers.** Scheduled calls, AMAs, challenges, coworking.
- *Used by:* Discord Events, Skool calendar, Twitch schedules.
- *Mechanism:* ritual and anticipation; a bounded session with a natural end.
- *Settings:* reminders at sensible times; a recap post afterwards.
- *Metric:* attendance and return rate.

**4. Digest emails / batched notifications.** Daily or weekly summaries instead of real-time pings.
- *Used by:* Circle, Slack, Reddit digests.
- *Mechanism:* keeps a trigger alive without training members to mute.
- *Settings:* the default for non-direct activity; members choose the frequency.
- *Metric:* digest open and click rate; notification opt-out rate falling.

**5. Roles, badges, flair.** Identity artifacts.
- *Used by:* Discord, Twitch, Reddit.
- *Mechanism:* identity-based commitment; in-group signaling.
- *Settings:* many kinds of roles (helper, host, veteran, specialty); opt-in display.
- *Metric:* role adoption; retention of members holding roles.

**6. "You're all caught up" endpoint.** A clear end to the new content.
- *Used by:* Instagram (2018).
- *Mechanism:* restores the stopping cue (Alter); builds trust.
- *Settings:* show it at the end of "since your last visit"; offer an optional, clearly labeled "explore more" rather than silently continuing.
- *Metric:* session satisfaction; return rate (often holds or improves).

**7. Save-for-later / collections.** A benign investment.
- *Used by:* Pinterest boards, bookmarks.
- *Mechanism:* stored value that brings users back with intent.
- *Metric:* saves per member; returns to saved items.

---

## 🟡 Medium risk: effective with the right settings

**8. Helpfulness-based reputation.** Points come from others' recognition, not raw activity.
- *Used by:* Skool (1 like = 1 point), Reddit karma, Stack Overflow.
- *Mechanism:* A2 → A6; rewards the behavior the community needs.
- *Settings:* per-day caps and cooldowns (as in MEE6); no points for self-reactions; watch for like-trading rings.
- *Metric:* helpful replies per active member; share of points from unique givers.

**9. Leaderboards.** Ranked by points.
- *Used by:* Skool, Duolingo leagues.
- *Mechanism:* social comparison; competition.
- *Settings:* rolling 7- or 30-day boards so newcomers can win; several categories; hide lower ranks or show only "your neighborhood."
- *Risk:* comparison stress; veterans locking the board.
- *Metric:* the share of monthly board entrants who are new.

**10. Level-gated content.** Unlock resources by contributing.
- *Used by:* Skool.
- *Mechanism:* goal-gradient; investment.
- *Settings:* gate *bonus* content, not what members paid for; keep the first gate low.
- *Risk:* feels coercive; encourages gaming.
- *Metric:* time to first unlock; complaints.

**11. Ambient presence.** Show co-present members.
- *Used by:* Discord voice, Twitch, "who's online."
- *Mechanism:* belonging; free joining.
- *Settings:* opt-in; an easy invisible mode; never location by default; minors hidden by default.
- *Metric:* drop-ins per room; repeat co-presence pairs.

**12. Personal, forgiving streaks.** A consecutive-day counter tied to the member's goal.
- *Used by:* Duolingo (streak freeze, Weekend Amulet).
- *Evidence:* Duolingo: a 7-day streak makes continuing the next day 2.4× more likely.
- *Settings:* private by default; freezes and weekend passes; a celebratory tone; no guilt pings; tied to a meaningful action (logging progress), not just opening the app.
- *Metric:* 7+ day streak share; streak-related opt-outs and complaints.

**13. Ephemeral / live moments.** Live events, time-bound threads.
- *Used by:* Twitch, IG Live, BeReal.
- *Settings:* genuinely live; always with a replay or recap; no fake countdowns.
- *Metric:* live attendance vs. recap views.

**14. Unread counts and badges.**
- *Used by:* Discord, Slack, every messenger.
- *Mechanism:* the Zeigarnik effect; open loops.
- *Settings:* counts only for things addressed to the user; "mark all read"; no inflated app-icon badges for generic activity.
- *Risk:* 🔴 when counts are engineered never to reach zero.
- *Metric:* mute rate; mark-all-read frequency.

**15. Personalized recommendations.**
- *Settings (🟡):* opt-in "discover" surface, paginated, no autoplay, a non-personalized option, a working "show less."
- *Risk:* 🔴 as the default endless feed (EU DSA findings; settlement terms).
- *Metric:* saves and follows from recommendations, not just watch time.

---

## 🔴 High risk: red lines

**16. Interpersonal streaks.** Your miss breaks a friend's streak too.
- *Evidence:* Snap's 2019 deck (*alleged*): "impossible to unplug"; 6% of users report significant stress. Named in the Utah and New Mexico suits.
- *Alternative:* shared goals with forgiving group progress (the group streak survives if most members show up).

**17. Infinite algorithmic feed as the default surface.**
- *Evidence:* EU DSA preliminary findings against TikTok (Feb 2026) and Meta (Jul 2026); the DFA's scope.
- *Alternative:* chronological or "since last visit" + "caught up", plus an opt-in, bounded discover page.

**18. Autoplay / auto-advance.**
- *Evidence:* EU DSA findings (the Commission wants it off by default); the K.G.M. verdict.
- *Alternative:* tap-to-play; "next lesson" continuation only inside a sequence the user chose.

**19. Curiosity-gap notifications.** "Someone viewed your profile", "You won't believe what X said."
- *Evidence:* Brignull's taxonomy; DFA dark-pattern scope.
- *Alternative:* notifications that carry the information itself.

**20. Confirmshaming / guilt alerts.** "Your friends will miss you", "Don't let your streak die!" nagging.
- *Evidence:* Brignull; the DFA targets.
- *Alternative:* one neutral reminder at a member-chosen time.

**21. Fake urgency / scarcity.** Countdown timers that reset; "only 3 spots left" that isn't true.
- *Evidence:* a classic dark pattern; consumer-protection enforcement.
- *Alternative:* real deadlines (cohort start dates), stated honestly.

**22. Night-time pings, especially to minors.**
- *Evidence:* the Meta AG settlement bans teen pushes from 10 PM to 7 AM and during school hours; TikTok's Alabama settlement adds overnight restrictions.
- *Alternative:* quiet hours on by default for everyone; hold notifications for the morning digest.

**23. Maximum-exposure defaults for minors.** Open DMs from strangers, public profiles, presence and location on.
- *Evidence:* Texas v. Discord (temporary injunction); DSA Art. 28 minors guidelines; UK Age Appropriate Design Code.
- *Alternative:* private by default, DMs only from approved contacts, presence off.

**24. Dismissible, ineffective time-management tools.**
- *Evidence:* EU findings on Meta; TikTok's internal "good talking point" remark (*alleged*).
- *Alternative:* limits that actually hold (for minors: parent-controlled caps, per the 2026 settlement norm), and honest usage summaries.

---

## Choosing patterns: a quick rule

1. Start with 🟢 patterns 1–4 (reciprocity, welcome, rituals, digests). Most communities never need more than these plus one 🟡.
2. Add one or two 🟡 patterns that match the member's goal (streaks for progress communities, reputation for help communities, presence for social ones), with their settings.
3. Only consider a 🔴 pattern if the user insists. Then give the evidence, the alternative, and the safeguards, and never make it the default for minors.
