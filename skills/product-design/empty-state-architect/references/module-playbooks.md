# Module playbooks

Ready-made state matrices for common module archetypes. Start from the closest archetype, then adapt the copy, thresholds and actions to the product. Thresholds are starting points to test.

## Contents
1. Live session / event card
2. Presence / who's active / calls
3. Feed / posts / discussion
4. Social-proof counters
5. Course, library or catalog list
6. Notifications / inbox / activity
7. Search and filters
8. Chat / DMs / channels
9. Leaderboards and streaks
10. Dashboards and charts
11. Profile pages
12. Listings, reviews and ratings
13. AI chat or assistant surface
14. Home-screen composition

---

## 1. Live session / event card

| State | Trigger | Show | Primary action |
|---|---|---|---|
| Live now | Session in progress | LIVE badge, host, title, attendee faces only above threshold | Join now |
| Starting soon | ≤ 15–30 min to start | Countdown, "Waiting room open", host note | Join waiting room |
| Scheduled later | Next session > 30 min away | Local day and time ("Tonight, 7:30 PM"), host, topic; reminder count only above threshold | Remind me (push + WhatsApp/email; TagMango uses 24h, 30m, 15m) |
| Ended, replay processing | Just ended, recording not ready | "Class just ended. Replay ready in a few hours", AI quick recap if available | Notify me |
| Ended, replay ready | Recording available | Thumbnail, duration, chapter recap; "watched by" only above threshold | Watch replay |
| Nothing scheduled (member) | No future sessions | Collapse; hero falls through to replay or most-watched | Watch |
| Nothing scheduled (admin) | Same | Days since last session, member demand signals, templates | Schedule |
| Error / offline | Fetch or stream failure | Cached schedule, or "Stream interrupted, reconnecting…" | Retry |
| Locked | Not enrolled or wrong tier | Topic teaser, why it's locked | Unlock |

## 2. Presence / who's active / calls

| State | Trigger | Show | Action |
|---|---|---|---|
| Many active | ≥ threshold in a room | Avatar stack, room name, "Priya + 6 in Study Room" | Join |
| A few active | 1 to threshold − 1 | Named people: "Rahul is in Study Room" | Say hi / Join |
| Recently active | 0 now, some in last 24h | "12 members active today" or "Last call ended 2h ago" | Start a room |
| Nobody (24h) | 0 in last 24h | Collapse to a one-line invitation, or hide | Start a call |
| You're first | User opens an empty room | "You're opening the room. Followers of this space were notified." Timer, invite link | Invite / Share |
| Error | Presence service down | Hide silently. Never show "0 online" | — |

## 3. Feed / posts / discussion

| State | Show |
|---|---|
| Day 0 | Creator's pinned welcome post; a "Start here" checklist (introduce yourself, pick interests, turn on reminders); 3–5 conversation starters written or approved by the creator |
| Partial | Real posts mixed with evergreen content (best replay, resources); counts hidden below threshold; "New" badges instead of numbers |
| Stale | "While you were away" summary on top; older posts pushed down |
| You're first (in a thread) | A small prompt under the composer: "Start the conversation" with suggested openers |
| Ideal | Normal ranked feed |
| Error | Cached posts with a retry bar; drafts preserved |

## 4. Social-proof counters

Applies to members, likes, views, attendees, reactions, followers, ratings.

| Count | Show |
|---|---|
| 0 | Nothing, or a qualitative label ("New") |
| 1 to threshold − 1 (default 5) | Names or faces instead of a number ("Aisha and Dev liked this"), or nothing |
| ≥ threshold | The number, rounded for large values (1.2k) |
| Ratings with too few reviews | A "New" badge instead of stars; show stars once there are enough reviews to mean something |

Never show a count that makes the product look abandoned. Never inflate one either.

## 5. Course, library or catalog list

| State | Show | Action |
|---|---|---|
| First use (member) | Featured or recommended items; "Start with this" | Start |
| First use (admin) | Templates or an import option; preview of what members will see | Create / Import |
| Partial (1–2 items) | Larger cards, so the list looks intentional rather than sparse; "More coming soon" with a date only if it is real | Open |
| Cleared (all completed) | Celebration, certificate, next course or path | Continue |
| Locked items | Teasers with lock and access route | Unlock |
| Stale | Highlight the most useful items, not the newest | Open |

## 6. Notifications / inbox / activity

| State | Show |
|---|---|
| First use | What will arrive here and a link to notification settings |
| Cleared | "All caught up" plus what's coming next (next event, new content) |
| Quiet period | A weekly digest card instead of an empty list; skip the digest if there's too little to say |
| Error | Cached items and retry |

## 7. Search and filters

| State | Show |
|---|---|
| Before typing | Recent searches, popular topics, or suggested queries |
| No results | Echo the query; nearest matches; spelling suggestion; which filters to loosen. No "create" button |
| Partial | Results plus "Related" to make a short list feel complete |
| Error | Retry; keep the query in the box |

## 8. Chat / DMs / channels

| State | Show |
|---|---|
| New channel, no messages | Channel purpose, a pinned first message from the owner, suggested openers |
| DM with no history | Who this person is, shared context (same course, same event), one suggested opener |
| Quiet channel | Last message with honest time; a recap if there was a burst earlier; fewer channels overall (Circle, Discord onboarding) |
| You're first | Composer focused with prompt suggestions |

## 9. Leaderboards and streaks

| State | Show |
|---|---|
| Too few participants (under about 5) | Personal progress instead of a ranking: "You've practised 3 days this week" |
| User at the bottom | Their neighbourhood ("You're 3 points behind Arjun") rather than the full list |
| Streak broken | The longest streak and an easy restart, no shaming |
| Ideal | Full board |

## 10. Dashboards and charts

| State | Show |
|---|---|
| No data | What will appear and how to start generating it (connect, publish, invite) |
| Partial (under about 5 points) | Big number plus "Collecting data (2 of 7 days)" instead of a sparse chart (Hurff's awkward graph) |
| Partial (some metrics missing) | Hide empty tiles; don't show "—" across half the grid |
| Error | Last good snapshot with its timestamp |

## 11. Profile pages

| State | Show |
|---|---|
| Own profile, empty | A completion checklist with a progress ring and one next step |
| Someone else's empty profile | Who they are and shared context; hide empty sections entirely |
| Partial | Only the filled sections, in priority order |

## 12. Listings, reviews and ratings

| State | Show |
|---|---|
| No reviews | "New" badge; seller or creator credentials; a guarantee if one exists |
| Few reviews | Show the reviews themselves rather than an average built from 1–2 ratings |
| No listings in an area or category | Nearest alternatives; "Notify me when available" |

## 13. AI chat or assistant surface

| State | Show |
|---|---|
| Empty input | A greeting plus 3–4 suggested prompts that show the range of tasks (Gemini, GitLab Duo) |
| First use with context | Prompts personalised from what the product knows ("Summarise last week's class") |
| No useful answer | Say what's missing and suggest a better question; never invent content to fill space |
| Error | Keep the user's prompt and offer retry |

## 14. Home-screen composition

Build the home as a ranked stack, each module with a "has meaningful content" rule:

1. **Live now** (only if true), pinned as the hero.
2. **Starting soon / Next up**, which becomes the hero when nothing is live.
3. **Catch up**: latest replay plus recap, which becomes the hero when nothing is scheduled.
4. **Your next step**: onboarding checklist, progress, "Introduce yourself".
5. **Community**: feed or highlights.
6. **People**: who's active, only above threshold; otherwise collapsed into "Start a room".

The hero slot is never empty and never says "none". Modules below threshold collapse. The admin version of the home adds an "empty health" card listing what's empty and the one-tap fix for each.

### Day 0 to maturity

| Stage | Home emphasis | What the creator or admin does |
|---|---|---|
| Pre-launch | Waitlist; founding-member count only if impressive | Seed 5–10 posts; schedule the first 2–4 weeks; recruit a founding cohort (Circle used 100 as its bar) |
| Day 0–7 | Next-up hero, Start-here checklist, welcome post; people module collapsed | One guaranteed live moment per week at a fixed time; reply to every intro |
| Day 7–30 | Replays and recaps rise; named presence appears | Recurring formats; recaps after every session; spotlight members |
| 30+ days | Live-now and active-people modules switch on as thresholds are crossed; counts appear | Member-hosted sessions; the creator steps back as the network approaches its tipping point (Chen) |
