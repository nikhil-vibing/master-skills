# State taxonomy

The twelve states, how to detect each one, what to show, and how to write the copy. States 1–6 are covered by general design systems. States 7–12 are specific to live, social and community products, and they are the ones that usually get missed.

## Contents
1. The twelve states in depth
2. Telling states apart (detection order)
3. Copy rules
4. Good and bad examples
5. Banned phrases
6. Where the sources disagree

---

## 1. The twelve states in depth

### 1. First use / zero data
- **Trigger:** nothing has been created yet, by anyone or by this user.
- **Show:** what will appear here and why it's worth it; starter or sample content (labelled and deletable, per Material); or a preview of the ideal state (Hurff's Basecamp example).
- **Action:** one primary action (Polaris). For members, the action consumes or takes a small step. For admins, it creates.
- **Avoid:** an empty frame with a heading; three equal buttons.
- **Sources:** Hurff, NN/g, Material, Carbon, Polaris.

### 2. Cleared
- **Trigger:** the user finished everything (inbox zero, all lessons done, all tasks closed).
- **Show:** a celebration sized to the achievement, plus the next suggestion.
- **Action:** the next most valuable thing, or nothing if rest is the right answer.
- **Sources:** Hurff, Atlassian.

### 3. No results
- **Trigger:** search or filters returned nothing.
- **Show:** the query or filters echoed back; the nearest matches; which terms didn't match (Amazon, via Hurff); one-tap ways to loosen the filters.
- **Action:** edit the search or clear filters. Do not offer "Create" here (GitLab).

### 4. Locked
- **Trigger:** paywall, role, membership, age, region, or not yet unlocked by progress.
- **Show:** a teaser of what's inside, why it's locked, and exactly how to get access.
- **Action:** unlock, join, upgrade, or "ask admin".
- **Sources:** Carbon (permissions under error management).

### 5. Error / offline
- **Trigger:** request failed, timeout, server error, no network, stream interrupted.
- **Show:** what went wrong in plain words; cached data if you have it (a stale schedule is better than nothing); keep anything the user typed.
- **Action:** retry, or an alternative route.
- **Rule:** never let an error render as an empty state. A failed fetch that shows "No classes" is lying, and users will believe it.
- **Sources:** Hurff (quoting Jef Raskin), Primer.

### 6. Loading
- **Trigger:** data in flight.
- **Show:** skeletons shaped like the real content; inline loaders for small updates.
- **Rule:** never flash the empty state before the first load completes. Resolve the state only once you know the data is truly empty.
- **Source:** Hurff (Apple TV example).

### 7. Not live (between events)
- **Trigger:** nothing on air right now, but something is scheduled or something recently ended.
- **Show:** the next event with a countdown and a reminder button; or the latest replay with a recap. Starting-soon (about 15–30 minutes before) gets its own variant: waiting room open, host note.
- **Action:** remind me, join waiting room, or watch replay.
- **Sources:** Twitch offline screens, YouTube Premieres, Clubhouse "Upcoming", Graphy and Classplus recordings, TagMango reminders.

### 8. Nothing scheduled
- **Trigger:** no future events exist.
- **Member view:** collapse the module, or swap it for the archive ("Catch up: latest replay", "Most-watched class"). Never "No upcoming classes".
- **Creator/admin view:** say what's empty and offer one-tap scheduling with templates (AMA, Q&A, office hours).
- **Why:** the creator is the hard side (Chen). Fixing their calendar fixes the member screen.

### 9. Nobody around
- **Trigger:** zero people online or in calls right now.
- **Show:** recent activity ("12 members active today", "Last call ended 2 hours ago"); "last active" rather than "online now". If even that is empty, collapse the module into a one-line invitation ("Start a 15-minute study call").
- **Never:** "0 online", a grey empty avatar row.

### 10. You're the first
- **Trigger:** the user opens or enters an empty room, call, thread or space.
- **Show:** frame being first as a role ("You're opening the room. We've let members who follow this space know."), an ambient timer, and a share or invite action.
- **Rule:** only promise notifications you actually send.

### 11. Partial / low density
- **Trigger:** some content exists but not enough to look healthy (3 posts, 2 members, 1 like, a chart with 2 points).
- **Show:** hide or round small counts; name people instead of counting them; compress the module; blend in evergreen content (best replay, top resources); show a "New" badge instead of a zero rating.
- **Sources:** Hurff ("partial"), NN/g social proof, the Taloon test.

### 12. Stale
- **Trigger:** content exists but is old.
- **Show:** honest recency ordering; a "while you were away" summary on top; keep "3 weeks ago" timestamps off hero modules (they can live on detail screens).
- **Action:** catch up, or start something new.

---

## 2. Telling states apart (detection order)

Resolve a module's state in this order. Earlier checks win:

1. Still loading the first time? → **Loading**
2. Request failed or offline? → **Error / offline** (with cached data if available)
3. User lacks access? → **Locked**
4. A search or filter is active and returned nothing? → **No results**
5. Something is live now? → **Live** (ideal)
6. Something starts within the starting-soon window? → **Starting soon**
7. Something is scheduled later? → **Not live (next up)**
8. Something ended recently with a replay? → **Not live (replay)**
9. Nothing scheduled at all? → **Nothing scheduled** (member or admin variant)
10. Presence count is zero? → **Nobody around**, or **You're first** if the user is entering
11. Count below threshold? → **Partial**
12. Newest item older than the staleness window? → **Stale**
13. User completed everything? → **Cleared**
14. Nothing has ever existed? → **First use**

The order matters most for the first two lines: an error or a slow load must never fall through to "empty".

---

## 3. Copy rules

**Formula:** what's true now → what's next or what you can do → one action.

- **Prefer the future to the absence.** "Next class: Thu 7 PM" beats "No live classes".
- **Prefer specifics to categories.** "Rahul is in Study Room" beats "1 person online".
- **One action, named with a verb.** "Remind me", "Watch replay", "Start a room".
- **No guilt.** Don't imply the user failed (Polaris). "You haven't posted yet" becomes "Introduce yourself in one tap".
- **Match the cause.** First use explains; no results helps search; error explains and recovers; locked explains access (Primer, Carbon).
- **Keep it short.** A headline of up to about 6 words, one supporting line, one button. Let layout and imagery carry the rest (see visual-first-ui).
- **Localise time.** "Tonight, 7:30 PM" in the viewer's time zone, not UTC or a date string.

---

## 4. Good and bad examples

| Situation | Bad | Better |
|---|---|---|
| No live class, one scheduled | "No live classes right now" | "Next class: Tonight, 7:30 PM · Remind me" |
| Nothing scheduled (member) | "No upcoming classes" | Module collapses; hero shows "Catch up: Week 3 replay · 42 min" |
| Nothing scheduled (admin) | "No classes" | "No class in 9 days. 14 members asked about pricing. Schedule a Q&A?" |
| Nobody in calls | "0 online" | "12 members active today · Start a room" |
| You enter an empty room | "Waiting for others…" | "You're opening the room. Members who follow this space have been notified." |
| Feed with 2 posts | Like counts showing "0" and "1" | Counts hidden; "New" badges; creator's pinned welcome post on top |
| Search returns nothing | "No results" | "No results for 'excle'. Showing results for 'excel'." |
| Fetch failed | "No classes" | "Can't load classes. Showing your saved schedule · Retry" |
| Inbox zero | "No messages" | "All caught up. Here's what's coming this week." |
| Chart with 2 data points | A sparse, awkward line chart | "₹1,240 this week · Collecting data (2 of 7 days)" |

---

## 5. Banned phrases

Flag and replace these on sight:

- "Nothing to see here" (Hurff: it says nothing)
- "No data" / "No items" / "Empty" as a headline
- "0 online", "0 members", "0 likes", "0 views", "0 reviews"
- "No upcoming events" / "No live classes" on a member-facing hero
- A lone "Be the first!" as the only content of a hero slot (fine as a small prompt under a comment box)
- "Something went wrong" with no detail or recovery path
- Timestamps like "Last post 3 weeks ago" on the home hero

---

## 6. Where the sources disagree

**CTA placement.** One version of IBM Carbon advises keeping the primary CTA in the place it normally lives (for example a toolbar), so users learn its location. Polaris and Primer put the primary action inside the empty state. Practical resolution for mobile: put the action inside the empty card, but also keep the persistent entry point (a "+" button, a "Schedule" button) in the same place in every state.

**Starter content vs honesty.** Material and Carbon endorse starter content; the Meta persona episode shows the line. Starter content is fine when it is obviously sample or clearly authored by the creator or the product. It is not fine when it pretends to be activity from other users.
