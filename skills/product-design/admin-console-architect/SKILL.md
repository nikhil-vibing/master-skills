---
name: "admin-console-architect"
description: "Designs or audits admin/control consoles (back-office panels for apps, platforms, communities, hardware): IA, priority, roles, emergency controls, Home KPIs, onboarding, anti-patterns."
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Admin Console Architect

Use this skill whenever someone is designing, restructuring or critiquing an **admin / control / configuration dashboard**: the back-office surface where an operator configures and runs a product that end users never see. Examples include a community or creator app admin (tiers, members, feeds, moderation), a SaaS workspace admin, a white-label app an agency hands to a client, a store admin, a feature-flag console, or a fleet, robot or hardware control panel.

Trigger on phrases like "admin panel", "admin dashboard", "control panel", "back office", "CMS for my app", "settings structure", "what goes in the sidebar", "roles and permissions", "kill switch", "maintenance mode", "how should admins moderate", or "audit our admin". It also applies when the user lists admin categories (management, content, platform) and asks how to organise them.

This skill is about **structure, priority, safety and flow**. For pixel-level visual styling of metrics/finance dashboards, pair it with a visual dashboard skill if one is available.

---

## Core thesis (state this early in every engagement)

Great admin consoles converge on three ideas:

1. **Home answers "what needs me today?"** It is an exception list plus a few deltas, not a wall of charts.
2. **Normal is quiet (dark cockpit).** Colour, badges and space are reserved for deviation. If everything shouts, nothing is heard.
3. **Friction scales with blast radius.** Emergency actions are one step, time-boxed and undoable. Irreversible actions are far from the default path, owner-only, and need typed confirmation. (GitHub Primer: match the amount of friction to the blast radius.)

The structural move that follows: **separate operations (things you do to users/content daily) from configuration (things you set about the platform rarely).** Shopify, Discord, Stripe, GitHub and Skool all do this.

---

## Workflow

### Step 1: Intake (ask only what you can't infer; max ~5 questions, one round)

- What is being administered (software, community, store, hardware/robot)? Who are the end users?
- Admin personas: solo owner, ops/moderator team, agency handing over to a client, brand-new admin, finance? Which is primary?
- Current categories/features (ask for their list, or use what they gave).
- Platforms: desktop only, or must parts work on mobile?
- Mode: **design new** or **audit existing** (if audit, ask for screenshots, a Figma link or a feature list).

If the user already provided this, skip straight to Step 2. If working unattended, state the assumptions in one line and proceed.

### Step 2: Classify every control by tier

Build a table of every feature/control and assign a tier using **frequency × urgency × risk (blast radius)**:

| Tier | Meaning | Placement | Visual weight |
|---|---|---|---|
| 0 Emergency | Rare × immediate × high (raid, outage, compromised admin, viral harmful content) | Persistent Safety button in top bar + Home incident banner + Cmd+K + mobile | Neutral when idle; red persistent banner when active, with end time and Undo |
| 1 Needs attention | Daily × hours × medium (reports, approvals, failed payments, disconnected integration, expiring cert) | Top of Home as an action list; sidebar badges | Colour only on the item; always count + icon + verb |
| 2 Routine ops | Daily × low × low (post, pin, invite, change tier, reply) | Primary sidebar sections, inline row actions, bulk actions | Standard; one primary button per page |
| 3 Periodic config | Monthly × low × medium (pricing, branding, forms, integrations) | Settings hub, annotated two-column layout | Calm; explicit save |
| 4 Rare & destructive | Rare × low urgency × very high (delete app, transfer ownership, change payout account, delete tier with subscribers) | Danger zone at the bottom of the relevant settings page; owner-only | Red-outlined section, spaced away from benign controls; type-to-confirm |

Rule: the riskier the action, the further from the default click path. **Exception:** Tier 0 gets proximity plus reversibility, not distance.

### Step 3: Information architecture

Default shell (validated by Shopify, Stripe, Vercel, Discord): **Home + left sidebar + main canvas**, with Settings as a separate hub that has its own secondary nav.

Rules:
- **Group by object first** (Members, Content, Payments); create task sections only when a task has its own queue (Moderation, Inbox).
- **Order the sidebar by urgency:** queues that need action first, set-once configuration last.
- **About 7 primary items** plus Settings and Help. Put sub-areas into tabs inside a section, not new sidebar items.
- **Never let integrations or plugins add top-level nav items** (the WordPress sprawl problem). **Never mirror internal services or org charts** (the AWS console problem).
- **Progressive disclosure: max two levels.** NN/g finds usability drops beyond that. Whatever appears up front signals importance, so decide placement from frequency-of-use data.
- **Cmd+K / search is an accelerator**, never the only path to a feature.
- **Workspace/app switcher top-left** if one person manages several instances (agencies, multi-brand).
- **Inline admin in the live product** (Skool-style pin/hide from the feed) supplements the console for content actions but does not replace it for global config.

Layout alternatives, for when the user asks:

| Pattern | Use it for |
|---|---|
| Sidebar + canvas | Primary shell |
| Top nav | Tabs inside a section only |
| Hub-and-spoke tiles | Mobile admin, Settings index |
| Settings page/modal | Rare configuration |
| Workspace switcher | Agencies, multi-instance |
| Edit-in-place | Content moderation in context |

**Reference blueprint: community / creator app admin** (adapt it to the user's domain):

1. Home
2. Moderation (badge): reports, held posts, approvals, appeals, bans, rules
3. Members: directory, profile drawer, invites, segments, import/export
4. Content: feeds, shorts/video, media library, drafts and scheduled (as tabs)
5. Inbox (badge): WhatsApp or other two-way messaging queue
6. Memberships & Payments: tiers, subscriptions, transactions, failed payments, refunds, payouts, coupons
7. Analytics

— divider —

8. Settings hub: General · Branding & Design (draft/preview/publish) · Domain · Integrations · Messaging connections · Forms · Assistant/AI · Notifications · Team & Roles · Billing (the product's own plan) · Audit log · Danger zone
9. Help

Persistent chrome: app switcher, global search/Cmd+K, Safety (shield) button, notifications, account menu, and a full-width **state banner whenever the system is not in its normal state** (maintenance, paused joins, sandbox/preview).

Commonly missing sections to flag: **Moderation/Safety, Analytics, Audit log, Danger zone, Team & Roles**.

### Step 4: Home page and KPIs

Order, top to bottom:

1. State banner (only when not normal)
2. Setup guide (new instances only; dismissible, resumable)
3. **Needs attention list**: rows like "12 reports to review → Review" or "3 failed payments (₹X at risk) → Retry". When empty, show a grey "All caught up".
4. Pulse metrics: a default 28-day window with comparison to the previous period
5. Content or object performance (top items, latest, unanswered)
6. Health line (integrations, domain/SSL, connections), which expands only on a problem
7. Quick actions (the 3–5 most common creates), with customisable widgets if possible (Stripe)

KPI rule: **every Home metric must change a decision or link to an action.** Prefer rates and deltas over lifetime totals; move vanity totals to Analytics.

Community/creator defaults: net member growth (joins − leaves), active members/total (or DAU/MAU), MRR and net MRR change, paid churn and **involuntary churn** (failed payments), **new-member activation** (% who post, comment or react within 7 days, usually the most actionable), and engagement per active member.

Adapt the KPIs to the domain: for SaaS, seats/activation/usage/errors; for hardware or fleet, units online/faults/uptime; for a store, orders/fulfilment/refunds.

### Step 5: Alerts and severity (from control-room practice)

- **No alert without a predefined admin response** (ABB/ISA-18.2 principle). If there's nothing to do, it goes in a log, not a badge.
- Use three severities. A healthy split is roughly 80% low, 15% medium, 5% high. If more than ~5% are critical, the model is broken.
- Budget attention. EEMUA 191 targets fewer than about 1 alarm per 10 minutes in steady state for plant operators; treat this as an analogy, not a literal number.
- Auto-resolve or downgrade **stale/standing alerts**, which teach admins to ignore everything.
- Encode status redundantly with colour, icon and text (ISA-101 and accessibility). Use a neutral base palette, red for act-now, amber for act-soon and blue for informational.
- Defer minor faults to a digest (the Airbus fault-deferral model); surface critical ones immediately.

### Step 6: Normal day vs emergency playbook

Define three system states:

| State | Trigger | UI |
|---|---|---|
| Normal | No open Tier 0–1 items above threshold | Quiet Home, "All caught up" |
| Watch | Anomaly (join spike, report spike, payment failures, integration errors) | Amber card at top of Home with plain-language anomaly vs baseline plus suggested Safety actions (Discord Activity Alerts model) |
| Incident | A Safety action is active | Red full-width banner on every admin page, plus an optional member-facing banner: what is active, who enabled it, when it ends, [End now] |

**Safety panel** contents (adapt to the domain): pause new joins/signups · require approval · slow mode or lock posting (global or per area) · raise the posting threshold (account age or level) · pause DMs and bot auto-replies · hide content by rule, retroactively over the last N minutes · bulk remove/ban by join window · maintenance mode with a custom message · per-feature and per-integration **kill switches** · roll back config/theme to a previous version, with Undo.

Rules for every emergency action:
1. One step to activate. Skip typed confirmation; add a brief, specific confirm only when members are affected.
2. Time-boxed by default (30 min / 1 h / 24 h / until off).
3. Persistent banner everywhere while active.
4. Logged with actor, reason and an optional incident note.
5. Honest copy about side effects (Cloudflare Under Attack Mode style).
6. A post-incident recovery checklist (review auto-hidden items, unban false positives, notify members, end the lockdown).
7. Automation is opt-in and conservative: suggest before auto-act, and lock automations during an incident (Vercel disables auto-assign after a rollback).
8. **Available on mobile.**

Recovery pattern: put the fix where the problem is seen, and make the fix itself undoable (Vercel Instant Rollback → Undo Rollback).

Routine moderation flow: report → queue item with context (content, author history, strikes, reporter) → actions in severity order: Dismiss · Hide · Remove · Warn · Timeout · Ban. The reason picker feeds the audit log and member notice. Prefer reversible Hide over Delete.

### Step 7: Destructive actions

- High-impact deletes go in a **Danger zone** in settings; low-impact deletes stay inline or in an overflow menu.
- Friction ladder: reversible → no confirmation, use an undo toast · single resource → simple dialog · org/app-wide → **type-to-confirm**.
- Offer **Disable / Archive / Hide** before Delete for anything with dependencies.
- Labels name the action and the object ("Delete tier"), never Yes/OK/Confirm. Say "Remove" when the thing still exists elsewhere and "Delete" when it is destroyed.
- Name consequences specifically ("84 members on this tier will be moved to Free"), never a bare "Are you sure?". Don't default focus to the destructive button.
- Never place a destructive control next to a benign one with equal weight (an NN/g top-10 mistake).
- Require step-up auth (re-login or 2FA) for Tier 4 and for granting admin.

### Step 8: Roles and permissions

Start with **presets**; add custom roles when demand appears. Reference set:

| Role | Can | Cannot |
|---|---|---|
| Owner (one, transferable) | Everything | n/a |
| Admin | All ops and settings | Danger zone, ownership, payout destination |
| Moderator (optionally scoped to areas, Circle-style) | Queue, hide/remove, timeout/ban, Safety actions | Pricing, payments, settings, roles |
| Content Editor | Create/schedule/pin/edit content, media | Private member data, bans, payments |
| Inbox Agent | Messaging inbox, limited member lookup | Content, payments |
| Finance / Billing manager (add-on grant, Skool-style) | Payments, refunds, payouts, pricing | Content, moderation |
| Analyst | Read-only Home and Analytics | Any write |
| Agency / Partner (external) | What the owner grants, time-bound | Ownership, payout destination |

UI patterns:
- A permission matrix grouped by area, with View/Manage/Delete columns, plain-language descriptions and warning labels on risky grants
- Role chosen at invite time
- "View as role/member" preview
- Disabled controls explain themselves ("Only Owners can change payouts") instead of disappearing
- An audit log of who/what/when with before→after diffs, filterable and linked from each object's history (LaunchDarkly model)
- Optional approval workflow for high-risk changes in teams

**Agency → client handover** (Shopify collaborator model):
- A partner workspace and switcher for the agency
- The client is Owner, or accepts an explicit ownership transfer
- Agency access is requested and approved, scoped, does not use a seat, can be revoked in one click, and auto-expires when inactive with a way to reactivate it
- Optional "Managed by [Agency], request change" locks on fragile settings
- A handover checklist: ownership transferred, payout set to client, agency downgraded, keys rotated, client 2FA on, audit log reviewed
- Optional white-label branding on the admin

### Step 9: New-admin onboarding

- A setup guide on Home with discrete steps that **auto-complete** when done, a progress bar, and the ability to dismiss and resume. Keep it short and visible; Shopify's review treats hidden or verbose onboarding as a failure.
- **Safe defaults from day one** (filters on, new-account rate limits), with smart suggestions as the instance grows (e.g. approval gating past a size threshold).
- **Empty states that teach**: what the section is for and the first action to take.
- Contextual help: an annotated description per setting, a "Learn more" link, and an in-product assistant if one exists.
- **Role-aware landing**: a new moderator lands on the queue with a "Your permissions" card, not on the owner's setup guide.
- Agency handover mode: "Here's what [Agency] set up" plus a "Your first week" checklist.

### Step 10: Actions, CTAs and save models

- One primary action per page, top-right; secondaries beside it or in an overflow menu.
- Inline row actions for frequent single-item tasks; destructive ones go in the overflow menu, separated.
- **Bulk actions**: selection reveals a contextual bar that shows the affected count; confirm only when the action is destructive or member-facing.
- Quick actions on Home.
- **Save models: one per surface, never mixed on a page.**
  - Settings forms → explicit save with a **contextual save bar** (appears when there are unsaved changes, saves everything on the page, persists on failure, guards navigation).
  - Operational switches → apply instantly with an undo toast.
  - Design/theme → draft → preview → publish with version history.
- A loud persistent banner for any non-default mode (Stripe test mode) and isolated sandboxes for risky config.

### Step 11: Visual and platform guidance

- Density: comfortable on Home and Settings; optional compact for queues and tables. Don't mix densities within a page.
- Tables: sticky header, sorting, saved views ("Failed payments", "New this week"); clicking a row opens a **side drawer** so the admin keeps their place.
- Settings layout: two-column annotated (explanation left, controls right), grouped into cards, with the Danger zone last.
- Colour: neutral base, semantic colour reserved for status, never colour alone.
- Mobile admin is a subset: Home, moderation queue, inbox, member lookup, quick actions and **Safety actions**. Domains, integrations and pricing stay desktop.
- Accessibility: alertdialog with managed focus, focus returned sensibly after delete, live-region announcements, a fully keyboard-operable queue, AA contrast for danger text.

---

## Audit mode

When auditing an existing console, score each item Pass / Partial / Fail with the evidence and a fix:

- [ ] Operations and configuration are separated; Settings is its own hub
- [ ] Sidebar ≤ ~7 primary items, ordered by urgency; no integration sprawl; not organised by org chart
- [ ] Home has a Needs-attention list, deltas with a comparison period, and a quiet empty state
- [ ] No alert without a defined action; ≤ ~5% critical; stale alerts clear
- [ ] Status encoded with colour, icon and text
- [ ] Emergency controls reachable in one step from anywhere, time-boxed, banner-visible, logged, and available on mobile
- [ ] Destructive actions in a Danger zone, type-to-confirm for app-wide, Disable before Delete, specific labels and consequences
- [ ] No destructive control adjacent to a benign one at equal weight
- [ ] One save model per surface; contextual save bar on settings forms
- [ ] Persistent indicator for non-normal modes
- [ ] Change history / audit log with diffs
- [ ] Granular roles (a moderator doesn't need billing access); scoped roles
- [ ] Agency/collaborator access instead of shared logins
- [ ] Disabled controls explain why
- [ ] Setup guide visible, auto-completing, resumable; teaching empty states
- [ ] ≤ 2 levels of progressive disclosure
- [ ] Draft/preview/publish and rollback for design/config
- [ ] Step-up auth for high-risk actions

Finish with the top 5 fixes ranked by (risk reduced × admin time saved) ÷ effort.

---

## Deliverable format

For a **design** engagement, produce, in this order:
1. A one-paragraph thesis applied to their product
2. A tier table of their controls (Step 2)
3. A sidebar IA with an order and one-line rationale per section, plus the Settings hub and persistent chrome; call out missing sections
4. A Home layout and KPI list (actionable only)
5. Severity model and alert rules
6. Normal / Watch / Incident playbook with Safety panel contents
7. Danger zone list and friction ladder
8. Roles table, permission UI patterns and agency handover
9. Onboarding steps specific to their product
10. CTA and save-model rules per surface
11. An anti-patterns checklist marked against their current plan
12. Open questions to validate with users (card sort of the Settings groupings, frequency-of-use instrumentation)

Use tables for tiers, roles and states. Offer to turn the IA into a sitemap/flow diagram or wireframes when helpful. When the work will be kept or shared, produce it as a document rather than a chat reply.

## Evidence notes (be honest about confidence)

- **Strongly documented:** NN/g (progressive disclosure ≤2 levels, confirmation dialogs, proximity of consequential options, operational vs analytical dashboards, heuristics #3 and #5 and #7); GitHub Primer Delete pattern; Shopify app design guidelines and Polaris (homepage, annotated settings, contextual save bar, collaborator access); Stripe Dashboard docs; Vercel Instant Rollback; LaunchDarkly kill switches, approvals and change history; Cloudflare Under Attack Mode; Discord Activity Alerts, Security Actions and Pause Invites; Skool plugins, spam controls and billing manager; Circle scoped moderators; EEMUA 191 / ISA-18.2 / ISA-101 via vendor white papers; the Airbus dark cockpit.
- **Practitioner observation only:** Slack, Patreon, Kajabi, Mighty Networks, Substack, Graphy/TagMango, Google Workspace, M365, Okta, Linear, Notion, Figma, AWS/GCP, Supabase, Firebase, Webflow, Framer. Verify before citing specifics.
- Control-room numbers are analogies for attention budgeting, not literal targets.
- Product UIs change (YouTube Studio's "Insights" test, Stripe Sandboxes replacing test mode, the Polaris save-bar deprecation); the underlying patterns are stable. Search for current docs if a specific product detail matters.
- There is no dedicated usability research on Cmd+K; recommend it as an accelerator only.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
