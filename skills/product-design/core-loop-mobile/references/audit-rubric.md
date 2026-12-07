# Audit Rubric

Use this screen by screen, or across the core flow for a whole-app audit.

## Scoring

- Score each applicable item **0** (missing or failing), **1** (partial), or **2** (solid).
- Mark items you can't judge from the material as **N/O (not observable)**, not 0. Motion, speed, text scaling and screen-reader behavior usually can't be judged from a static screenshot. List each N/O item under "Test these" in the report with the device settings to toggle (see Pillar 8 in `pillars.md`).
- **Pillar score** = points earned ÷ points possible on scored items. **Overall** = the same across all scored items.
- A screen scoring **below 70%** goes on the redesign list.
- Items marked **★** are blockers. Report any failed ★ item regardless of the overall score.

Don't pad scores. A screen that looks polished but has no states, clips at larger text sizes, or hides navigation is not professional-grade.

## Items

**1. Type System**
- ★ Text uses semantic styles and scales at AX3+ / 200% without clipping or overlap
- Body at least 16pt/sp; nothing below 11pt; reading line height about 1.4–1.6×
- A display face or treatment carries the brand; body stays legible
- Reading measure about 40–60 characters on phone; capped on tablet

**2. Structure**
- Primary action reachable in the lower half or in native bottom controls
- 3–5 labeled top-level destinations; system back works
- ★ No primary destination hidden in a hamburger menu
- Content has deliberate rhythm, not one repeated card

**3. Color & Surfaces**
- ★ Text at least 4.5:1, large text and meaningful icons/controls at least 3:1, in both light and dark
- One accent, used for emphasis only; status colors reserved and paired with an icon or word
- No text on glass or images without a scrim; holds up with Reduce Transparency and Increase Contrast

**4. Content, Not Copy**
- Content visible without scrolling past a greeting or marketing headline
- Helper copy only where there's real ambiguity; state shown with components and numbers

**5. Signature Loop**
- The core loop completes in 3 taps or fewer from launch
- The loop's completion moment has deliberate feedback (motion, haptic, state change)
- The loop extends to at least one system surface (widget, Live Activity, notification, share sheet)

**6. States**
- ★ Designed empty (first use and no results), loading, partial, error, offline and success states
- Errors keep the user's input and offer retry

**7. Speed**
- Touch feedback under 100ms; optimistic updates for save, like, follow
- Cached content on launch; skeletons match the real layout; progress bar for waits over 10s
- No layout shift as images load

**8. Access**
- ★ Targets at least 44pt / 48dp (never below 24px) with spacing
- ★ All controls labeled for VoiceOver/TalkBack; logical focus order; feed items grouped with custom actions
- Reduce Motion honored; meaning never carried by color alone

**9. Return Paths**
- Exact-position resume and a "Continue" entry point
- One-tap save everywhere; saved items available offline
- Notifications carry content and are tunable by category; permissions requested in context
- Recommendations explained, with a non-algorithmic alternative view

**10. Craft & Motion**
- Transitions use shared spring tokens; list-to-detail uses shared-element transitions
- No decorative looping motion; no overshoot on color, opacity or progress
- Spacing, radius and elevation come from tokens, not one-off values

**Content-heavy add-ons** (score under the pillar noted)
- Reader settings: size, font, line spacing, theme, scroll vs paged (Type System)
- List layout matches how users judge items: image grid, dense rows, or spec list (Structure)
- Search is scoped, with recents and suggestions; filters show applied state and result count (Structure)
- Scroll position restored on back; landmarks in long feeds (Return Paths)
- Media has reserved aspect ratios, captions and alt text, and no autoplay with sound (Speed / Access)

## Generic tells and what professionals do instead

| Tell | Instead |
|---|---|
| "Welcome back, Name 👋" + search + chips + carousel + card list on every home | Open on the loop's current state ("Continue reading", "Your flight in 2h 14m") |
| Every card identical: 16px radius, soft shadow, image on top, 2-line title | 2–3 purpose-built item types; dense rows where right; no shadows on flat lists |
| Purple/indigo gradients; a pastel tile per category | Neutral surfaces, one accent, status colors with meaning |
| Icon-in-a-rounded-square feature tiles | Real thumbnails and data; SF Symbols / Material Symbols used consistently, with labels |
| One font at two sizes, hierarchy by gray only | A scaled type system with a display face and weight contrast |
| Only happy-path screens; a spinner for everything | Full state inventory; skeletons plus cached content |
| Dashboard stat cards with meaningless numbers ("+12.5%") | Real, actionable metrics, or none |
| Floating bottom nav with 5 unlabeled icons | Labeled tabs using the native component |
| Decorative Lottie loops; staggered fades on every load | One spring system; motion only for continuity and feedback |
| Custom controls ignoring Dynamic Type, VoiceOver, dark mode | Native components where possible; tested at AX sizes |
| Onboarding carousel of illustrated feature claims | First session drops the user into the loop with real or sample content |

These tells come from reviews of AI UI generators, landing-page "slop" audits and common UI-kit patterns. They are practitioner observations, not controlled research, so present them as patterns rather than proof.

## Redesign order after an audit

1. ★ Blockers
2. States and Speed
3. Type and Color tokens
4. Signature Loop
5. Craft and Motion polish

This order is a judgment call: it puts usability risk ahead of visual distinctiveness, the reverse of the landing-page framework's ordering. Say so if the user asks why.
