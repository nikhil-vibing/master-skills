# Process and QA: designing states in advance

How a team bakes non-ideal states into the work so they exist before launch, not after.

## Contents
1. Figma setup
2. Seed-data fixtures
3. Thresholds as config
4. State-resolver contract for engineering
5. QA matrix
6. Analytics
7. Cold-start seeding plan
8. Design-review ritual

---

## 1. Figma setup

- Give every content module a variant property named `state` with values such as `live | soon | scheduled | ended-processing | ended-replay | none-member | none-admin | nobody | first | partial | stale | loading | error | locked`. Only include the values that module's data class needs.
- Add a second property `role` (`member | admin | guest`) where the views differ.
- Keep a dedicated **Day 0** page in the file showing every key screen in its launch-day state. Put it before the ideal screens, not after.
- Wire a prototype toggle (or interactive component) so stakeholders can flip a screen between Day 0, Week 2 and Ideal during reviews.
- Name frames by state, not by date or version, so handoff is unambiguous.

## 2. Seed-data fixtures

Design and build against three data sets, plus one stress set:

| Fixture | Contents (example for a community app) | Purpose |
|---|---|---|
| **Day 0** | 1 member (the user), 0 posts, 0 sessions, 0 presence, creator profile only | What launch-day users actually see |
| **Week 2** | 23 members, 6 posts, 1 replay, 1 session scheduled next week, 0 online now, a few likes per post | The sparse middle that most products live in for months |
| **Ideal** | Hundreds of members, a busy feed, a live session, people in calls | The state usually designed first |
| **Stress** | Very long names and titles, 1 item lists, 999+ counts, missing images, right-to-left text if relevant | Layout breakage |

Review the Day 0 fixture first in every critique. If the team only ever sees Ideal, the product will be designed for a day that may never come.

## 3. Thresholds as config

Keep thresholds in one place so design, engineering and growth can tune them without redesigns. Example:

```json
{
  "counters": { "hide_below": 5, "round_above": 1000 },
  "people": { "name_instead_of_count_below": 5 },
  "presence": { "collapse_if_none_active_in_hours": 24 },
  "watched_by": { "hide_below": 10 },
  "sections": { "collapse_if_items_below": 2 },
  "charts": { "show_number_instead_below_points": 5 },
  "live": { "starting_soon_minutes": 30 },
  "stale": { "hero_max_age_days": 14 },
  "digest": { "skip_if_items_below": 3 }
}
```

These numbers are starting points. Test them against real behaviour after launch.

## 4. State-resolver contract for engineering

Each module gets one function that returns exactly one state, using the detection order from `state-taxonomy.md`. Loading and error must be resolved before any "empty" state.

```
resolveLiveCardState(data, now, role, thresholds):
  if data.loading and not data.cached:      return LOADING
  if data.error:                             return ERROR (with data.cached if any)
  if not data.hasAccess:                     return LOCKED
  if data.liveSession:                       return LIVE
  if data.nextSession and minutesUntil(data.nextSession) <= thresholds.live.starting_soon_minutes:
                                             return STARTING_SOON
  if data.nextSession:                       return SCHEDULED
  if data.lastSession and data.lastSession.replayReady:
                                             return ENDED_REPLAY
  if data.lastSession and data.lastSession.ended:
                                             return ENDED_PROCESSING
  return role == ADMIN ? NONE_ADMIN : NONE_MEMBER
```

The home screen then asks each module for its state and a `hasMeaningfulContent` flag, and builds the hero fall-through and collapse rules from those answers. This keeps the logic testable and stops individual components from inventing their own empty behaviour.

## 5. QA matrix

Test each key module across these dimensions:

| Dimension | Values to test |
|---|---|
| Time | Before the first event ever; between events; starting-soon window; during; just ended; replay ready; nothing scheduled |
| Network | Online; slow (loading states visible); offline with cache; offline without cache; request error |
| Role | Member; admin or creator; guest or locked; new user vs returning user |
| Data | Day 0; Week 2; Ideal; Stress |
| Locale | Time zone different from the creator's; date formats; language length |

Add a launch gate to the QA plan: "Every home module reviewed with the Day 0 fixture, in both member and admin roles."

## 6. Analytics

GitLab's rule: empty states are funnels, so instrument them.

| Event | Properties |
|---|---|
| `empty_state_viewed` | `module`, `state`, `role`, `fixture_stage` (days since launch or community age) |
| `empty_state_cta_tapped` | `module`, `state`, `role`, `cta` |
| `hero_fallthrough_shown` | `level` (now / next / earlier / you) |
| `module_collapsed` | `module`, `reason` (below threshold, error, none) |

Review weekly after launch: which empty states are seen most, and which CTAs actually convert. The most-seen empty state deserves the most design attention.

## 7. Cold-start seeding plan

The UI can only display liveness that someone creates. Plan the operations alongside the design:

| When | Do |
|---|---|
| Before inviting anyone | Seed 5–10 real posts in the creator's voice; schedule the first 2–4 weeks of sessions; set up a Start Here space; keep the number of spaces or channels small (Circle) |
| Pre-launch | Build a waitlist and a founding cohort (Circle used 100 founding members as its bar) |
| Launch week | One guaranteed live moment at a fixed time; the creator replies to every introduction; reminders on the channels people actually use (WhatsApp and email in India) |
| Weeks 2–4 | Recurring formats; replays with recaps after every session; spotlight active members |
| Month 2+ | Invite members to host; widen spaces only as density grows |

Never seed with fake accounts or synthetic members. See `agentic-era.md`.

## 8. Design-review ritual

At every design review, ask these in order:

1. What does this screen look like on Day 0, for a member and for an admin?
2. Can the hero ever be empty?
3. Where could a zero appear?
4. What does an error look like here, and could it be mistaken for "empty"?
5. Who has to do what, upstream, for this screen to look alive?
