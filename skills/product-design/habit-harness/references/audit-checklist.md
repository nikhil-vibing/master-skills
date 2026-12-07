# Habit Harness Audit Checklist

Use this in AUDIT mode, and as the final check on any PROPOSE output. Mark each applicable item:
- ✅ conventional
- ⚠️ deliberate deviation (it must pass the Break Test in `emerging-and-breaking.md`)
- ❌ unintended deviation (fix it)
- — not applicable

## Severity scale
- **Critical:** blocks a core task, touches money or trust, traps the user, or reuses a known pattern with a new meaning. Examples: unclear payment status, broken back, undiscoverable primary navigation, no success confirmation, missing UPI or OTP autofill for an Indian audience.
- **Major:** slows or confuses the user, or causes errors. Examples: unlabelled non-universal icons, non-standard button order, gesture-only actions, placeholder-only labels.
- **Minor:** polish or consistency. Examples: off-grid spacing, inconsistent icon style, badge not clearing.

---

## A. Context
- [ ] Habit donors named (the 3–5 apps these users live in) and their conventions listed.
- [ ] Platforms, device tier, languages and scripts (RTL?), literacy and age are known.
- [ ] Regional must-haves identified:
  - India: UPI/QR, OTP autofill, WhatsApp share, vernacular.
  - China: QR, mini-programs.
  - US/EU: wallets, BNPL, GDPR consent.

## B. Novelty budget
- [ ] One core novel interaction named; everything else defaults to convention.
- [ ] Novelty is not spread across navigation, icons, gestures and layout at once.

## C. Navigation and layout
- [ ] Logo top-left, linking home (web).
- [ ] Mobile: 3–5 labelled bottom tabs, Home leftmost, Profile rightmost.
- [ ] Desktop: visible top navigation, with no hamburger-only menu.
- [ ] Search at the top.
- [ ] Web: cart, account and notifications top-right.
- [ ] Back works everywhere: platform back, edge swipe, browser history.
- [ ] Primary actions sit in the thumb zone; sticky CTAs where the task needs them.
- [ ] Dialog button order follows the platform; primary is filled, secondary outlined, destructive red.
- [ ] 4/8-pt spacing grid; touch targets ≥44 pt / 48 dp (never below 24 CSS px).
- [ ] Passes Krug's trunk test on every key page.

## D. Icons and colour
- [ ] Only home, search and print appear without labels; everything else is labelled or unmistakable by position.
- [ ] No known icon is used with a new meaning.
- [ ] Platform-native share and overflow icons (iOS vs Android).
- [ ] Colour semantics: green = success, red = error/destructive/badge, amber = warning, blue = interactive, grey = disabled. Cultural flips checked (for example red = up in mainland China).
- [ ] Colour is never the only signal; contrast meets WCAG.
- [ ] Dark mode follows the OS setting.

## E. Feedback and status
- [ ] Every action responds within about 0.1 s. Longer tasks show a skeleton, spinner or progress bar (determinate beyond a few seconds).
- [ ] Success on money or irreversible actions: green tick plus details, reference ID and share. Pending and failed states explained, including whether money was deducted.
- [ ] Reversible actions use an undo toast rather than an "Are you sure?" dialog.
- [ ] Chat: sent, delivered and read ticks; typing indicator.
- [ ] Badges clear on view.
- [ ] Haptics and sound used where the platform and category expect them.

## F. Gestures
- [ ] Pull-to-refresh on refreshable lists; swipe row actions offer undo; pinch-zoom on media and maps (never disabled on web).
- [ ] Every gesture has a visible alternative.
- [ ] No custom gestures on screen edges that conflict with system back or home.
- [ ] Double-tap and long-press each have one meaning per content type.

## G. Domain patterns (check the relevant rows)
- [ ] **Social:** profile has Follow/Connect plus Message; Stories ring; like/comment/share/save action row; @mentions; verified badge.
- [ ] **Chat:** bubbles (own messages right, in colour); input at the bottom; mic that becomes send; swipe to reply; voice notes; long-press reactions.
- [ ] **AI:** input at the bottom with send and stop; starter chips; streaming output; copy, regenerate, 👍/👎; history sidebar with "New chat"; sparkle plus label for embedded AI.
- [ ] **Commerce:** 2-column card grid with "+"/ADD; strikethrough price and %; cart badge; filter sheet with chips; guest checkout; no surprise costs; delivery date; reviews histogram.
- [ ] **Quick-commerce:** ADD turns into a −/+ stepper; sticky "View cart" bar; ETA in the header; free-delivery threshold nudge.
- [ ] **Payments:** big amount keypad; "Scan QR" entry; PIN dots; green-tick success with share; history with status chips.
- [ ] **Media:** standard player controls; double-tap to skip 10 s; muted autoplay with tap for sound; skip intro/ad; continue watching; mini-player.
- [ ] **Maps and delivery:** blue dot; recentre button; live rider with ETA and driver card (call/chat); trip OTP and SOS (India ride-hailing).
- [ ] **Community:** channel sidebar with unread bold and mention badges; threads; reactions; roles; RSVP.
- [ ] **SaaS:** Cmd/Ctrl+K; Share top-right with collaborator avatars; "/" commands; auto-save indicator; settings danger zone.

## H. Forms and login
- [ ] Visible labels, not placeholder-only; inline validation on blur; correct keyboard types.
- [ ] Eye icon to show or hide passwords.
- [ ] OTP auto-read/autofill with a resend countdown.
- [ ] "Continue with Google/Apple" above email; passkeys or biometrics with a fallback.
- [ ] Form element count near Baymard's ideal (12–14 for checkout); optional fields cut.
- [ ] Controls used correctly: toggle = instant, checkbox = multi-select, radio = single choice.

## I. Onboarding, empty states, permissions, notifications
- [ ] Onboarding of three screens or fewer, with Skip, or value shown before signup.
- [ ] Permissions requested in context, primed with the reason first.
- [ ] Empty states have one line and one CTA.
- [ ] Push notifications deep-link to the item; per-category notification controls exist.
- [ ] Offline and error states: plain language, retry, cached content.

## J. Ethics
- [ ] Streaks and variable rewards only for behaviour the user wants for themselves; streaks allow freezes.
- [ ] No confirm-shaming, hidden costs, pre-ticked consents or roach-motel cancellations.
- [ ] "Reject all" is as easy as "Accept all" wherever consent is required.

## K. Validation plan
- [ ] 5-second test: do users recognise the category and trust it?
- [ ] Icon comprehension test, both in context and out of context.
- [ ] Task tests on target devices, including low-end Android for India, with 5 users per round.
- [ ] Staged rollout with metrics (task success, rage taps, back-tracks, support tickets, review sentiment) and a rollback path.

---

## Audit report template

```
**Verdict:** [one line — how well the design harnesses existing habits and the biggest risk]
**Counts:** N conventional · N deliberate deviations · N unintended (C critical / M major / m minor)
**Habit context:** [audience · platforms · regions · habit donors]

| # | Where | Users expect (trained by) | This design does | Severity | Fix |
|---|---|---|---|---|---|
| 1 | ... | ... | ... | Critical | ... |

**Deliberate deviations → Break Test verdicts**
- [Deviation]: Break / Break with scaffolding (add …) / Don't break (use …)

**Keep as-is:** [the few things that already match habits well; don't touch these in the redesign]

**Next:** [validation tests to run]
```
