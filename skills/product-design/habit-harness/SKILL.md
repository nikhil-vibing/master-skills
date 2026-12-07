---
name: habit-harness
description: "Designs and audits apps, sites and features so they use the digital habits people already have (Jakob's Law in practice). Holds a 2026 catalogue of learned conventions: icons, colour meanings, feedback like green payment ticks, navigation and button placement, gestures, spacing and touch targets, social, chat, AI-chat, e-commerce, quick-commerce, UPI and payments, OTP and login, media, maps. Each comes with the product that trained it, the evidence, iOS/Android/web differences and regional layers (India, China, US/EU, RTL). Use when creating, proposing or pitching a new app, site or feature; when checking a screen, flow or Figma frame against user expectations; or for questions like 'what do users expect here', 'is this intuitive', 'which icon means X', 'where should this button go', 'will users get this gesture', 'should we break this convention', or a redesign risk check. Trigger even if the user never says 'convention'. Broader mobile UX: mobile-design-mind; retention loops: engagement-loop-architect."
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Habit Harness

Nobody arrives at a new product as a blank slate. By 2026, billions of people have been trained by the same few dozen products: WhatsApp, Instagram, TikTok, YouTube, Amazon, Google, iOS and Android, ChatGPT, and UPI apps like Google Pay and PhonePe. Together they have installed a shared **habit layer**: what an icon means, where a button lives, what a colour signals, what a swipe does, what "it worked" looks like. Users bring that layer to your product and judge it against it within milliseconds.

This skill makes the new product feel familiar everywhere except where its real value lives. It works in two directions. It **designs forward**, mapping the conventions a new app should adopt, and it **audits backward**, finding where a design fights habits users already have.

## Why this matters (use it to persuade, not to lecture)

- **Jakob's Law** (Nielsen, 2000): users spend most of their time on *other* sites and apps, so they expect yours to work the same way.
- **Breaking habits has a measurable cost.**
  - Hiding navigation cut discoverability almost in half in NN/g testing.
  - Users were 6× as likely to fail to reach the homepage in one click when the logo was centred instead of top-left.
  - Average cart abandonment is about 70% (Baymard), and a large share of it comes from broken expectations: surprise costs, forced accounts, long checkouts.
  - Snapchat's 2018 redesign moved familiar scaffolding without adding core value. It drew a 1.2M-signature petition and preceded a one-day loss of about $1.3B in market value.
- **Familiar looks trustworthy.** Sites that look prototypical for their category are rated more appealing within 17–50 ms (Tuch et al., 2012).
- **The master rule:** *innovate on the core, conventionalise the scaffolding.* TikTok's full-screen feed, Snapchat's camera-first open and Tinder's swipe broke conventions successfully because the break *was* the product.

Full evidence, sources and dates: `references/masters-and-evidence.md`.

## Pick the mode from the request

| Mode | Triggered by | Output |
|---|---|---|
| **PROPOSE** | "we're building / pitching / proposing a new app, site or feature", "what should X include", "plan the UX for…" | **Habit Map** |
| **AUDIT** | screenshots, Figma links or frames, URLs, a described flow; "review", "is this intuitive", "what's wrong here" | **Habit Audit** |
| **ASK** | "what do users expect for X", "which icon means Y", "where does Z go", "iOS or Android way?" | **Direct answer** |
| **BREAK TEST** | "should we do this unconventional thing", "can we replace the tab bar with…", "custom gesture for…" | **Break verdict** |

Real sessions often blend modes. A proposal usually contains a few break tests, and an audit usually ends in proposed fixes. Move between them naturally, and don't narrate which step you're on.

## Step 0: Pin the habit context (every mode)

What counts as convention depends on who the users are, so fix these first. Infer them from the conversation and any files. Ask one or two questions only if an answer would change the output; otherwise state your assumptions in a line and proceed.

1. **Category:** social, community, commerce, quick-commerce, fintech or payments, AI tool, content or media, SaaS or productivity, edtech, marketplace, health, travel, and so on.
2. **Platforms:** iOS, Android, mobile web, desktop web, desktop app. Also the device tier (low-end Android changes a lot).
3. **Regions, languages and scripts:** RTL? Indic scripts? China?
4. **Audience:** age, digital literacy, and whether they are first-generation internet users.
5. **Habit donors:** the 3–5 apps these users spend their day in. **This is the most important input.** Users judge your product against those apps, not against your competitors' pitch decks. Regional defaults are in `references/platforms-and-regions.md`.

## Step 1: Set the novelty budget

Name the **one** core interaction where the product's value is genuinely new, the thing that justifies making users learn something. Everything else defaults to convention.

If the proposal spreads novelty across navigation, icons, gestures and layout, flag it as the main risk. If nobody can name the core novelty, that is a finding too: the product may be competing on execution, and then convention everywhere is the right call.

## Step 2: Map the conventions

Load only the reference files the task needs:

| File | Holds | Read when |
|---|---|---|
| `references/catalog-core.md` | Icons, colour semantics, feedback and status, navigation and layout, spacing and touch targets, gestures, forms and login, search, onboarding and permissions and notifications, loading/empty/error states, desktop and keyboard | Almost always |
| `references/catalog-domains.md` | Social, messaging, AI interfaces, e-commerce, quick-commerce, payments and fintech, media, maps and live tracking, communities and workspaces, SaaS and productivity, engagement mechanics | When the product falls in one of these categories |
| `references/platforms-and-regions.md` | iOS vs Android vs web vs desktop, RTL, India, China, US/EU, age and literacy, default habit donors by region | Any multi-platform or region-specific work; always for India |
| `references/emerging-and-breaking.md` | Habits forming in 2024–26, successful and failed convention breaks, safe-innovation playbook | Proposals, redesigns, BREAK TEST |
| `references/masters-and-evidence.md` | The masters, the cognitive science, the evidence table with sources and dates | When the user wants citations, stakeholder persuasion or the "why" |
| `references/audit-checklist.md` | Full checklist, severity scale, report template | AUDIT mode and final proposal checks |

## Output formats

### Habit Map (PROPOSE)

1. **Habit context:** two or three lines covering audience, platforms, regions and the named habit donors.
2. **Novelty budget:** the core innovation, why it is worth the learning cost, and how it will be taught.
3. **Convention spec:** a table with columns *Area · What users expect · Trained by · Spec for this product*. Cover navigation, key screens, icons, colour, feedback, gestures and the domain-specific patterns. Be concrete ("bottom tab bar: Home · Explore · Create(+) · Inbox · Profile", not "use standard navigation").
4. **Regional must-haves:** conventions whose absence is fatal in the target market (for example UPI, QR, OTP autofill and WhatsApp share in India).
5. **Emerging habits worth adopting now:** only the relevant ones, each with a one-line reason.
6. **Deviation register:** every intentional break, each with its break-test verdict.
7. **Validation plan:** 5-second prototypicality test, icon comprehension test, task tests on target devices, staged rollout.

### Habit Audit (AUDIT)

- If a Figma link is given and Figma tools are available, pull the screenshot and design context first. If a URL is given, fetch it. If screenshots are given, study them closely, including small elements such as icon labels, button order and target sizes.
- Open with a **one-line verdict** plus counts: *N areas conventional · N deliberate deviations · N unintended deviations (C critical / M major / m minor)*.
- Then give an **issues table**, most severe first, with columns *# · Where · What users expect (trained by) · What this design does · Severity · Fix*.
- **Severity scale:**
  - **Critical:** blocks a task, touches money or trust, or traps the user. Examples: unclear payment confirmation, broken back, undiscoverable primary navigation, a known icon given a new meaning.
  - **Major:** slows or confuses the user.
  - **Minor:** polish.
- Run every *deliberate* deviation through the Break Test.
- Keep "what's working" to a few lines. Its purpose is to say what not to touch in the redesign.

### Direct answer (ASK)

1. Lead with the convention in one sentence.
2. Add who trained the habit and the evidence (one or two lines).
3. Note any platform or regional variation.
4. Name the common pitfall.

Keep it short; this mode rarely needs a table.

### Break Test (BREAK TEST, and every deviation in a proposal)

**Automatic fail first.** Does the change reuse a known icon, colour or gesture with a *new* meaning? That creates negative transfer, where old habits actively cause errors. Don't break.

Otherwise ask five questions:

1. **Core or scaffolding?** Scaffolding (navigation, back, logo, cart, search, send, payment confirmation) → don't break.
2. **Is the gain large and felt immediately, without explanation?**
3. **Can it be taught in context in one exposure?** For example a peek animation, a coach mark or an obvious first-use state.
4. **Is there a visible conventional fallback?** A button for every gesture, labels on novel icons, or a temporary "classic" option.
5. **Can it roll out reversibly and be measured?** Measure task success, rage taps, back-tracking, support tickets and review sentiment, not just engagement.

Give one of three verdicts: **Break**, **Break with scaffolding** (name the scaffolding), or **Don't break** (give the conventional alternative).

## The non-negotiables

Apply these silently. Cite the source only when naming it helps persuade.

1. **Platform first, ecosystem second, brand third.** Brand expression belongs in colour, type, tone, illustration and motion, not in moving the cart, back button or tab bar.
2. **Position is part of meaning.** A logo belongs top-left and links home. Search sits at the top. On desktop web, cart, account and notifications sit top-right. On mobile, the bottom tab bar has Home leftmost and Profile rightmost.
3. **Few icons are truly universal.** Home, the magnifier for search, and print are safe unlabelled. Label everything else, or make its position unmistakable. Never give a known icon a new meaning.
4. **Colour carries learned meaning but must never be the only signal.** Green means success, red means error, destructive or a badge, amber means warning, blue means interactive, grey means disabled. Check cultural flips; in mainland China, red means *up* on market screens.
5. **Always answer "did it work?"** No indicator is needed under 0.1 s, a subtle cue is needed around 1 s, and progress is needed beyond that. Money and irreversible actions get an unmistakable success state, which in 2026 means a green tick with details.
6. **Every gesture needs a visible alternative.** Gestures are accelerators, not the only path.
7. **Design for thumbs.** Put primary actions in reach and make targets at least 44 pt (iOS) or 48 dp (Android), never below 24 CSS px on web.
8. **Borrow the category leader's layout.** ChatGPT for AI chat, WhatsApp for messaging, Instagram for social profiles and Stories, Amazon, Flipkart or Blinkit for commerce, Google Pay or PhonePe for payments, YouTube or Netflix for video.
9. **A missing regional convention is a fatal omission, not an innovation.** No UPI or OTP autofill in India, no Apple Pay in the US, no QR in China.
10. **Harness habits to remove friction, never to trap users.** No confirm-shaming, hidden costs or roach-motel cancellations. Use streaks and variable rewards only for behaviour the user wants for themselves. For retention mechanics in depth, hand off to `engagement-loop-architect`.

## Evidence discipline

- The catalogue reflects conventions as of September 2026. Some underlying studies are old: Hoober's grip research is from 2013, and NN/g's hidden-navigation and logo studies are from 2016–17. The direction of these findings has been reaffirmed, but exact percentages may have drifted.
- **Volatile figures** include UPI volumes, ChatGPT weekly users, OS market share, passkey adoption and quick-commerce order counts. Before they go into a client-facing deck or proposal, re-verify them with a web search and quote them with a date.
- Separate strong evidence (NN/g studies, Baymard benchmarks, platform guidelines, peer-reviewed research) from anecdote (for example Spool's "$300M button"). Say which is which when it matters.
- If a pattern looks newer than this catalogue, search before asserting it is or isn't a convention.
- When citing, give one sentence naming who trained the habit and what the evidence is, not a bibliography.

## Calibrate depth

- **ASK:** 3–8 lines.
- **Single-screen audit:** the verdict line plus the top 5–10 issues.
- **Full app proposal or audit:** the complete Habit Map or Audit. If it is long, offer to turn it into a doc or deck, since the user may want to share it with stakeholders.

## Hand-offs

- `mobile-design-mind`: broader mobile UX, IA, flows and design judgement beyond convention-fit.
- `engagement-loop-architect`: hooks, streaks, notifications, retention loops, dark-pattern regulation.
- `art-director` / brand skills: visual taste and brand expression *within* the conventions.
- `user-researcher`: designing the icon comprehension, 5-second and task tests.
- `dashboard-designer`: data and financial dashboards.
- `frontend-design`: building the UI once the Habit Map is agreed.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
