---
name: empty-state-architect
description: Designs every non-ideal state of an app or site before launch (empty, first-run, not-live, nothing scheduled, nobody online, low-density, stale, loading, error, offline, locked) so content, live and community products never look dead on day one. Built on Hurff's UI Stack, NN/g, Andrew Chen's Cold Start Problem, Material, Carbon, Polaris, Primer and GitLab, plus how Twitch, YouTube Premieres, Clubhouse, Discord, Slack, Circle, Graphy and TagMango handle quiet moments, including AI recaps and prompts. Use whenever someone designs or audits a home screen, feed, dashboard, live class, call or presence module; says the app looks empty, feels dead, has no content yet, nobody is online or there are no classes; asks about empty or zero states, cold-start UI, day-0 or launch-day design, edge cases, hiding zero counts, state matrices, Figma state variants or sparse seed data; or is about to launch a content or community product. Use it even if they never say "empty state".
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Empty State Architect

Most products get designed in their ideal state: a class is live, people are in a call, the feed is busy, and the mock data is always full. Launch day is the opposite. Nothing is scheduled, nobody is online, counters read zero, and modules that looked great in Figma turn into blank boxes or sad "No items" messages. Scott Hurff calls this "Awkward UI". Nielsen Norman Group warns that a totally empty container leaves people unsure whether the page is still loading or broken.

This skill designs those other states on purpose, before launch, and rescues products that already look dead. Three ideas run through everything:

1. **The ideal state is the exception.** Every module has a stack of states. Design the stack, not the screenshot.
2. **Liveness is programmed, not hoped for.** The UI can only show activity that someone schedules or seeds. Emptiness on the member side usually traces back to an empty creator or admin side.
3. **AI fills gaps honestly or not at all.** AI can summarise, suggest, draft and remind. It should never pose as people or fake activity.

## The laws (and who proved them)

Use these as the reasoning behind every recommendation, and name the source when you explain a decision to the user. Full evidence and links are in `references/masters.md`.

1. **Every module has a state stack.** 37signals' "Getting Real" named three states (regular, blank, error). Hurff's UI Stack expanded it to five: ideal, empty, error, partial, loading. Live and community products need more (see the taxonomy below).
2. **Never ship a dead container.** NN/g (Kate Kaplan, 2021): use empty states to show system status, teach, and give a direct path to the key task. Material Design: avoid completely empty states; use starter content or dismissible education instead.
3. **Turn "now" into "next" or "earlier".** When nothing is live, live platforms show the next moment (Twitch offline screens with schedules, YouTube Premiere countdown pages with reminders and chat, Clubhouse's "Upcoming" strip) or a past one (replays on Graphy and Classplus, Slack AI and Discord recaps).
4. **Small numbers hurt more than no numbers.** NN/g (Jen Cardello): the biggest risk of social proof is looking like too few people approve. VWO's Taloon test: removing share buttons that mostly showed zero lifted add-to-cart clicks 11.9%.
5. **Emptiness starts upstream.** Andrew Chen: start with a small "atomic network" and win the "hard side" (the minority who create most of the value). Reddit's founders seeded posts themselves. Circle's guidance: launch with fewer spaces, seeded content and a founding cohort.
6. **Empty states are funnels, so measure them.** GitLab's design system requires analytics on empty states so teams can improve them.
7. **AI may assist, never impersonate.** Slack AI recaps, Discord summaries and Gemini's suggested prompts work. Meta's AI persona accounts, removed in January 2025 after a backlash, show what happens when AI fakes community.

## Choose the mode

Work out which situation the user is in, then follow that path:

- **Design in advance**: new product, new screen, or a redesign before launch → Workflow, steps 1–9.
- **Rescue**: already launched and it looks dead → "Rescue path".
- **Audit**: a screenshot, Figma frame, URL or code to review → "Audit path".
- **One module or copy only**: a single card, list or message → go straight to the matching archetype in `references/module-playbooks.md` and the copy rules in `references/state-taxonomy.md`.
- **Team process**: Figma variants, seed fixtures, QA, thresholds, analytics → `references/process-and-qa.md`.
- **AI layer**: recaps, prompts, agents, or an AI product's own states → `references/agentic-era.md`.

If the request is vague, make sensible assumptions (platform, audience, roles), state them in one line, and proceed rather than stalling.

## Workflow: designing states in advance

### 1. Inventory the modules

List every module on the screen, starting with the home screen, because it is the one that dies first. For each module, write down what data feeds it and **who produces that data** (admin, creator, members, the system, AI). That second column is where launch-day emptiness hides.

### 2. Classify each module's data source

The class decides which states the module needs beyond ideal, loading and error:

| Class | Examples | States it must also have |
|---|---|---|
| Admin or creator authored | courses, resources, products, announcements | first-use (admin view), locked, stale |
| User-generated | posts, comments, reviews, questions | first-use, partial, stale, you're-first |
| Scheduled or live | classes, events, streams, webinars, calls | starting soon, not-live, ended (processing / replay), nothing scheduled |
| Presence | online now, in a room, typing | nobody around, few around, you're-first |
| Social-proof counts | members, likes, views, attendees, ratings | partial (below threshold) |
| Personal or progress | my courses, inbox, streak, saved items | first-use, cleared |
| Search or filter | search, filtered lists | no results |
| AI-generated | recaps, suggestions, digests | not enough input (skip it), failed, needs review |

A module can belong to more than one class. A live class card is scheduled-or-live plus social-proof counts.

### 3. Build the state matrix

Rows are modules; columns are the applicable states. Every cell gets one of: what to show, the copy, the single primary action, or an explicit **collapse** (the module disappears). Use `assets/state-matrix-template.md`. Start from the ready-made archetypes in `references/module-playbooks.md` (live card, presence, feed, counters, library, inbox, search, chat, leaderboard, dashboard, profile, listings, AI chat, home composition) rather than from a blank page.

The twelve states, in short (full handling, detection rules and copy in `references/state-taxonomy.md`):

| # | State | One-line rule |
|---|---|---|
| 1 | First use / zero data | Explain what will appear, show starter or sample content, one action |
| 2 | Cleared | Celebrate, then suggest the next thing |
| 3 | No results | Echo the query, suggest alternatives, no "create" button |
| 4 | Locked | Say why and how to get access |
| 5 | Error / offline | Be specific, show cached data, offer recovery; never disguise an error as "empty" |
| 6 | Loading | Skeletons until data is known; never flash the empty state first |
| 7 | Not live | Show the next event, countdown, reminder, or the latest replay |
| 8 | Nothing scheduled | Members see the archive; the creator sees a prompt to schedule |
| 9 | Nobody around | Hide live presence; show recent activity or an invitation |
| 10 | You're the first | Make being first a role, not a failure |
| 11 | Partial / low density | Hide or name small counts, compress the module, blend in evergreen content |
| 12 | Stale | Order honestly, add a "while you were away" summary, keep old timestamps off hero modules |

### 4. Make the screen adapt

Treat the screen as a **ranked stack of modules**, each with a "has meaningful content" rule, instead of a fixed layout. Two rules do most of the work:

- **Hero fall-through.** The top slot is never empty and never says "none". It falls through **Now → Next → Earlier → You**: happening now (live) → coming next (starting soon, scheduled) → recently happened (replay, recap, highlights) → your next step (onboarding, progress, a small action). For a community app this is Live → Next up → Catch up → Your next step. For a shop it might be Live drop → Upcoming drop → Bestsellers → Finish your profile.
- **Collapse, don't zero.** A module below its density threshold disappears or shrinks to a one-line prompt. It never renders a zero, an empty frame, or a lonely heading.

### 5. Set density thresholds as rules

Write thresholds down as product rules, and ideally as config values engineering can tune. These are starting points to test, not proven constants:

| Signal | Starting rule |
|---|---|
| Counters (members, likes, attendees) | Hide below 5; show exact numbers above it |
| People | Below 5, name them ("Rahul and Priya are here") instead of counting |
| Live presence | Collapse when 0 people were active in the last 24 hours |
| "Watched by / joined by" | Hide below 10 |
| Lists and sections | Collapse a section with fewer than 2–3 items, or merge it into a neighbour |
| Charts | Below roughly 5 data points, show the number and "collecting data", not a chart |
| Digests and recaps | Skip sending if there is too little to summarise |

### 6. Split by role

Every empty state has two audiences. **Members or consumers** need something to consume or one small action. **Creators or admins** need to know what is empty and get a one-tap fix ("No class in 9 days. Schedule one?"). Design both cells in the matrix. Fixing the creator view is usually the fastest way to fix the member view.

### 7. Write the copy

Formula: **what's true now → what's next or what you can do → one action.** Prefer the future to the absence ("Next class: Thu 7 PM", not "No live classes"). Never make people feel unsuccessful or guilty (Polaris). Avoid "Nothing to see here", "No data", "0 online", and a lone "Be the first!" in a hero slot. More examples and a banned-phrase list are in `references/state-taxonomy.md`.

### 8. Decide the AI layer

Allowed: suggested prompts, recaps and digests, auto-chaptered replays, drafts the creator approves, reminders, nudges to the creator. Allowed with a label: AI-written summaries and starter posts. Never: AI posing as members, inflated presence or counts, fake "live" status. See `references/agentic-era.md`, which also covers the state stack of agentic products themselves (idle, running, waiting for a human, done, failed, partly done).

### 9. Prove it before launch

- Build three seed-data fixtures: **Day 0** (nothing), **Week 2** (sparse) and **Ideal**. Review Day 0 first in every critique, because it is what launch-day users will see.
- Give every component a `state` variant in Figma and a prototype toggle.
- QA across time (before, during, after, none), network, role and fixture.
- Log `empty_state_viewed` and `empty_state_cta_tapped` per module and state.
- Pass the launch gate in `assets/launch-readiness-checklist.md`, including a seeded calendar and seed content.

Details, fixture specs, a state-resolver contract for engineering, and the seeding plan by stage are in `references/process-and-qa.md`.

## Rescue path: launched and it looks dead

Work in this order, because the first steps are cheap and visible within a day:

1. **Remove visible zeros.** Hide counters and presence below the thresholds.
2. **Fix the hero.** Replace any "none" or blank hero with the Now → Next → Earlier → You fall-through.
3. **Collapse dead modules** and cut the number of spaces, channels or tabs so activity concentrates.
4. **Give the creator or admin an "empty health" card** with one-tap fixes, and set one fixed weekly ritual (same day, same time) that guarantees a live moment.
5. **Recycle the past.** Turn every recording into a replay with a recap so ended events keep working for days.
6. **Seed with real people:** a founding cohort, the creator's own voice, invited regulars. No fake accounts.
7. **Instrument and review weekly** which empty variants people see and what they tap.

## Audit path

For each module on the screens provided, check:

- Does a designed variant exist for every state its data class needs (step 2)?
- Can any state show a zero, "No X", a blank frame, a lonely heading, or an endless spinner?
- Can the hero slot ever be empty?
- Does an error ever render as "empty" (for example, a failed request showing "No classes")?
- Does each state have one clear action that matches the cause?
- Do member and admin views differ where they should?
- Is anything fake: synthetic members, inflated counts, a "live" badge on nothing?

Report as: a coverage score (designed cells ÷ required cells), the missing states ranked by how visible they are on launch day, and the fixes as a state matrix.

## Output format

Default to a compact answer in chat, with tables carrying most of the content:

1. **Diagnosis**: one to three sentences on which states are missing and why the product looks dead.
2. **State matrix** per module.
3. **Fall-through and collapse rules.**
4. **Thresholds.**
5. **Copy** for the key states.
6. **AI layer**, if relevant.
7. **Pre-launch checklist** items specific to this product.

If the user wants visuals, design each state as a real variant, not a description of one. If they want a document, put the same structure in a document.

## Hand-offs to other skills

- **visual-first-ui**: making each state communicate with components and icons instead of paragraphs.
- **core-loop-mobile** or **mobile-design-mind**: a broader mobile screen or flow audit, where states are one pillar among many.
- **habit-harness**: checking whether a state pattern matches what users already expect.
- **engagement-loop-architect**: notifications, streaks and retention loops beyond state design.
- **community-platform-strategist**: positioning and market questions for community products.
- **frontend-design** or **dashboard-designer**: building the designed states in code.

## Reference files

- `references/masters.md`: every master and product cited, what they proved, links, and which claims are unverified. Read when you need evidence or a citation.
- `references/state-taxonomy.md`: the twelve states in depth, detection rules, copy formulas, good and bad examples, banned phrases.
- `references/module-playbooks.md`: ready-made state matrices for common module archetypes and home-screen composition.
- `references/agentic-era.md`: AI patterns that fill gaps, pitfalls, a disclosure policy, and states for agentic products.
- `references/process-and-qa.md`: Figma variants, fixtures, a state-resolver contract, QA matrix, analytics events, cold-start seeding by stage.
- `assets/state-matrix-template.md`: fill-in template for a module's states.
- `assets/launch-readiness-checklist.md`: the launch gate.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
