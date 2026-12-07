# Emerging Habits and Breaking Conventions

## Contents
1. Habits forming in 2024–2026
2. How new conventions form
3. Successful breaks: the break is the core value
4. Failed breaks: the scaffolding moved
5. Safe-innovation playbook
6. Break Test (detailed)

---

## 1. Habits forming in 2024–2026

| Emerging habit | Evidence | What to do |
|---|---|---|
| **AI chat as a default interface** | ChatGPT 900M weekly active users (OpenAI, Feb 2026); 44% of Indian internet users have used AI features (IAMAI–Kantar) | Offer a conversational entry point that follows ChatGPT's layout. Keep conventional UI for known, repeated tasks, because chat is slower for them. |
| **Sparkle = AI** | Google has nearly 100 sparkle icons across its products; users recognise it in context. NN/g calls it ambiguous out of context. | Use the sparkle together with a text label. |
| **Passkeys and biometrics** | FIDO 2026: about 5B passkeys, 90% awareness, 75% have enabled one | Offer passkey or biometric sign-in with a password or OTP fallback. |
| **Vertical short video as the default content unit** | TikTok → Reels → Shorts | Use 9:16 for product videos, tutorials and onboarding, with a right-side action rail. |
| **Bottom-sheet-heavy UIs** | Maps, ride-hailing, commerce filters | Use draggable sheets with a visible grabber, rather than full-screen modals for secondary tasks. |
| **Gesture navigation** | iOS since 2017, Android since 2019 | Keep screen edges clear, and give every gesture a visible alternative. |
| **Conversational / WhatsApp commerce** | 500M+ Indian WhatsApp users; WhatsApp Pay's user cap lifted in Dec 2024 | Send order updates, catalogues, reorder and support over WhatsApp. |
| **Super-app / mini-app entry** | WeChat and Alipay in China; Paytm, PhonePe and Tata Neu in India | Design for entry via deep links and embedding, not only via the home screen. |
| **Streaks with forgiveness** | Duolingo: 15.4M streak revivals in one event (Q2 2026) | Streaks need freezes or repair so they don't punish users. |
| **Voice in Indic languages** | Voice notes; Google's research on mic plus sparkle for AI voice | Put a mic in every input and support Indic voice search. |
| **Command palettes** | Slack, Linear, Notion, GitHub | Use Cmd/Ctrl+K for power users in any SaaS product. |
| **Year-in-review sharing** | Spotify Wrapped, then copied widely | Periodic shareable recap cards. |

Treat claims of "1B ChatGPT weekly users" or similar from secondary trackers as unconfirmed. Re-check volatile numbers before quoting them.

## 2. How new conventions form
- **Each takes years and several major products.** The hamburger took about a decade to become recognisable, and it is still not universal. The sparkle has been ramping up since 2023.
- **Platforms absorb winning breaks.** Pull-to-refresh started in Tweetie and became native to iOS. Stories went from Snapchat to Instagram, WhatsApp, LinkedIn and YouTube. The vertical feed went from TikTok to Reels and Shorts. Once two or three dominant players copy a pattern, it becomes a convention.
- **Implication:** a single new product can *start* a convention only if the pattern is its core value and it gets to massive scale. Everyone else should ride existing conventions.

## 3. Successful breaks: the break is the core value
- **Snapchat opens straight to the camera.** Ephemeral visual messaging made the camera the product, so the first screen was the value.
- **TikTok's full-screen algorithmic feed.** Entertainment with zero setup and no follow graph needed. Instagram and YouTube copied it and it became the convention.
- **Tinder's swipe.** A binary gesture for a binary decision: a perfect mapping, instantly learnable.
- **Pull-to-refresh and swipe-to-archive.** Faster versions of frequent actions that made the gesture obvious through physical feedback. Brichter added visual feedback *because* the gesture was new.

**The pattern:** each break was (a) the core value proposition, (b) felt better immediately without instructions, and (c) left the surrounding scaffolding conventional.

## 4. Failed breaks: the scaffolding moved
- **Snapchat's 2018 redesign.**
  - It reordered the inbox algorithmically and split friends from publisher content. The familiar layout moved while the core value didn't improve.
  - More than 1.2M people signed a Change.org petition.
  - On 21 February 2018 Kylie Jenner tweeted that she no longer opened Snapchat. Snap closed down 6.1% the next day (after falling up to 8.5% intraday), wiping out about $1.3B in market value.
  - Caveat: Citi had already downgraded the stock over a jump in negative app reviews, so the tweet alone didn't cause the fall. The petition and the review backlash are the cleaner evidence.
- **Mystery-meat navigation.** Icon-only or hidden menus reduce discovery and lengthen tasks (NN/g: hidden navigation cut discoverability almost in half, based on 179 participants across 6 sites in 2016).
- **Centred logos.** 6× the one-click home-navigation failure rate (NN/g).
- **Reusing a known icon for a new meaning.** A three-line icon that opened a list instead of a menu was misread (NN/g). The more familiar a pattern, the stronger the interference.
- **Missing regional conventions.** No UPI in India or no wallet in the US reads as broken or untrustworthy, not as innovative.

## 5. Safe-innovation playbook
1. **Familiar scaffolding + novel core.** Keep navigation, back, logo, search, cart, send and payment confirmation conventional. Innovate only in the interaction that delivers your unique value.
2. **Require a large, measurable gain** that needs no explanation (Krug, Nielsen). "Slightly better" never repays the learning cost.
3. **Teach in context.** Use peek animations (a card that half-swipes on first load), a single coach mark, or an obvious first-use state. Never rely on a tutorial carousel alone.
4. **Always keep a visible conventional fallback:** a button for every gesture, labels on novel icons, a temporary "classic view".
5. **Roll out gradually and reversibly:** A/B tests, betas, staged percentages, a kill switch.
6. **Measure the right things:** task success, time on task, rage taps, back-tracking, support tickets, and review sentiment, not just engagement.
7. **Redesigns of existing products carry extra risk.** You are fighting habits *your own* product trained. Migrate gradually, announce changes, and keep old muscle memory working where possible (same positions for top actions).

## 6. Break Test (detailed)

**Automatic fail:** the change gives a known icon, colour or gesture a new meaning. Verdict: **Don't break.**

| # | Question | Pass looks like | Fail looks like |
|---|---|---|---|
| 1 | Core or scaffolding? | The break *is* the product's unique value | Navigation, back, logo, search, cart, send, payment status, login |
| 2 | Large, immediately felt gain? | Users feel faster, simpler or more delightful on first use, without explanation | "It's cleaner", "it's more on-brand", "it's different" |
| 3 | Teachable in one exposure? | Physical feedback or a peek makes it self-evident | Needs a tutorial, or is discovered only by accident |
| 4 | Visible conventional fallback? | A button or label path exists | Gesture-only, or unlabelled icon-only |
| 5 | Reversible and measurable rollout? | A/B test, staged rollout, metrics defined | Big-bang launch |

**Verdicts:**
- **Break:** all five pass.
- **Break with scaffolding:** questions 1 and 2 pass and 3–5 can be fixed. Name the scaffolding to add.
- **Don't break:** question 1 or 2 fails. Give the conventional alternative, and suggest where the brand can express itself instead (colour, type, motion, illustration, tone).
