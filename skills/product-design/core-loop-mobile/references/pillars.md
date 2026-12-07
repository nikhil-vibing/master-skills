# The 10 Pillars in Detail

Read only the pillars you need. Each section has the same shape: what it means on mobile, why (evidence), where the landing-page rule breaks (pillars 1–5 and 10), do's, don'ts, specs, apps doing it well, and the generic failure mode.

## Contents
1. Type System
2. Structure
3. Color & Surfaces
4. Content, Not Copy
5. Signature Loop
6. States
7. Speed
8. Access
9. Return Paths
10. Craft & Motion

---

## 1. Type System: brand in display, legibility in reading

**What it means on mobile.** "Avoid Inter" becomes "don't let the default be your only decision." Pick a display face (and optionally a serif or distinctive reading face) that carries personality in titles, section headers, numbers and editorial moments. Body text, UI labels and controls use a face tuned for small sizes, often the system face (SF Pro on iOS, Roboto or the product's Google Sans on Android), and must scale with the user's text-size setting.

**Why.**
- Apple's iOS text styles at the default (Large) size: Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25, Headline 17/22 semibold, Body 17/22, Callout 16/21, Subhead 15/20, Footnote 13/18, Caption 1 12/16, Caption 2 11/13. The HIG notes that text styles with system fonts support Dynamic Type and the larger accessibility sizes. With Larger Accessibility Sizes on, there are 12 sizes (7 standard plus AX1–AX5). Secondary sources put Body at about 53pt at AX5, roughly 310% (not confirmed on an Apple page).
- Material 3 baseline type scale (sp, size/line height): Display L 57/64, M 45/52, S 36/44; Headline L 32/40, M 28/36, S 24/32; Title L 22/28, M 16/24, S 14/20; Body L 16/24, M 14/20, S 12/16; Label L 14/20, M 12/16, S 11/16. Verify on m3.material.io if precision matters.
- WCAG 1.4.4 requires text to resize up to 200% without loss of content or functionality.
- Apple ships New York, a serif with optical sizes that works as a reading face at small sizes and a display face at large ones. It shows a platform-native serif can carry reading-first personality with no custom-font loading or licensing cost.

**Where the landing-page rule breaks.** A custom body font that doesn't scale with Dynamic Type, has thin strokes at 15–17pt, or adds loading cost is a regression on mobile. Custom fonts are fine, but register them to scale (`UIFontMetrics` or `.custom(_:size:relativeTo:)` on iOS; `sp` units on Android) and test at AX sizes.

**Do**
- Define semantic text styles (Display, Title, Headline, Body, Callout, Caption, Label) mapped to platform styles. Design at the default size and at AX3 or higher.
- Put personality in the display face, numerals (tabular figures for data), weight and case, not the body face.
- For reading-first apps, offer 2–3 reading faces (a serif, a sans, optionally a dyslexia-friendly one) plus size, line-spacing and theme controls.

**Don't**
- Hard-code point sizes, or set body text below 16pt/sp, or any text below 11pt.
- Use more than two families plus one mono, or thin weights for body text.
- Rely on ALL CAPS for hierarchy. (iOS 26 section headers are no longer uppercase by default.)

**Specs:** Body 16–18pt (iOS default 17pt; Android 16sp). Secondary text 13–15pt. Minimum 11pt. Line height about 1.3–1.5× in UI and 1.4–1.6× in long-form reading (practitioner range; WCAG 1.4.12 only requires layouts to survive 1.5× set by the user).

**Doing it well:** Apple News and Apple Books (editorial serif titles over system body), iA Writer (2025 ADA Interaction finalist; its typographic identity is the product), Medium and Substack (serif reading text with restrained chrome).

**Generic failure mode:** one sans for everything at one or two sizes, hierarchy made from gray values only, and truncation or overlap at larger text sizes.

---

## 2. Structure: thumb-first, shallow, predictable

**What it means on mobile.** "Break the centered layout" becomes: keep navigation conventional and put intentional variety into content composition. That means editorial rhythm, mixed module sizes, a big lead item followed by a compact list, horizontal shelves only where they earn their place, and type-led headers.

**Why.**
- Steven Hoober's field study (1,333 observations, 2013): 49% one-handed, 36% cradled, 15% two-handed; 67% of one-handed use was the right thumb. People change grip very often, sometimes every few seconds, and prefer to scroll content toward the center of the screen before tapping it.
- iOS 26 floats an inset tab bar and toolbars as Liquid Glass above scrolling content. Apple reserves Liquid Glass for the navigation layer; lists and content stay opaque.
- NN/g's critique of iOS 26 documents the cost of changing conventions (tab bars that shrink or collapse, less predictable controls). Your app shouldn't add more of that.

**Where the landing-page rule breaks.** Centered, single-column content is ergonomically correct on a phone. "Dynamic structure" on mobile means hierarchy variation inside a predictable frame, not off-grid controls.

**Do**
- Use a bottom tab bar (iOS) or navigation bar (Android) with 3–5 top-level destinations. Keep core tasks two or three levels deep. Put primary actions in the bottom half, a floating toolbar, or a FAB.
- Keep system back behavior: the iOS edge swipe and Android predictive back.
- Vary module scale on long screens (hero item, compact rows, one shelf, a section break) to create rhythm.

**Don't**
- Hide primary destinations in a hamburger menu, or put the most-used action top-right on a large phone.
- Build gesture-only navigation without visible affordances.
- Make every section a horizontal carousel. They hide content and add interaction cost (widely reported practitioner guidance, not a specific study).

**Doing it well:** Things 3 (the Magic Plus button, dragged to where you want the new item), Instagram and Threads (thumb-reach creation and navigation), Apple News (editorial lead then compact rows).

**Generic failure mode:** every screen is header, search bar, chip row, carousel of identical cards, vertical list of identical cards, all with the same 16px radius and shadow.

---

## 3. Color & Surfaces: semantic tokens, one accent, reserved status colors, two modes

**What it means on mobile.** "Grayscale plus one accent" survives as a brand rule but becomes a token system: neutral surface and label tokens for light and dark, one brand accent for interactive emphasis, and a reserved set of semantic colors (success, warning, error, info) that are never decorative. On iOS 26, also plan for glass controls floating over content.

**Why.**
- WCAG: body text needs 4.5:1; large text and meaningful graphics or controls need 3:1.
- Apple's semantic colors (label, secondaryLabel, systemBackground and so on) adapt to light, dark and Increased Contrast automatically.
- NN/g on iOS 26: transparency lowers effective contrast; anything layered on something else is harder to see.
- The 2026 ADA Inclusivity winner Guitar Wiz was cited for supporting Dynamic Type, Increased Contrast and Differentiate Without Color. The last one is the direct test of any one-accent system that encodes meaning in color.

**Where the landing-page rule breaks.** (a) One accent can't also carry success, error and warning. (b) An accent tuned for white often fails or glows on dark surfaces, so it needs a dark-mode value; Material's dark-theme guidance has long advised desaturated colors on dark surfaces. (c) On Android, dynamic color may re-theme neutrals and accents from the wallpaper, so decide which brand elements stay fixed.

**Do**
- Build tokens in pairs: `surface`, `surface-raised`, `label-primary/secondary/tertiary`, `accent`, `accent-on-dark`, `success/warning/error/info`. Check every pair with `scripts/contrast_check.py` in both modes.
- Use the accent sparingly: primary action, selected state, one key data highlight.
- Always pair status color with an icon, shape or word.

**Don't**
- Use gradient headers on the home tab, or tinted backgrounds for every section.
- Use the brand accent for destructive actions, or red for decoration.
- Put text directly on glass or images without a scrim.

**Doing it well:** Flighty (neutral base, vivid status colors borrowed from airport signage), Tide Guide (2026 ADA Visuals and Graphics; color encodes data), Linear mobile (monochrome plus one accent).

**Generic failure mode:** purple-to-blue gradients, a different pastel per card, a dark mode that just inverts, and an accent under 3:1 on dark surfaces.

---

## 4. Content, Not Copy: show the thing itself

**What it means on mobile.** Replace vague copy ("Discover amazing content tailored for you") and helper paragraphs with the actual content, actual numbers and state-bearing components: progress rings, counts, badges, timestamps, reading time, availability, ETA. The screen explains the product by showing its data.

**Why.**
- NN/g's mobile reading research ties small-screen difficulty to working-memory load, because users see less context at once. Every line of helper copy competes with content for that memory.
- Flighty puts key information front and center with an immediately understandable interface built on airport design conventions. It's a data display, not an explanation.

**Where the landing-page rule breaks.** On a landing page, better copy is the fix. In an app, the fix is usually *less* copy: the content itself is the UI.

**Do**
- Write labels as verbs and nouns ("Save", "Resume ch. 7", "3 new in Design"), not sentences.
- Show numbers and state ("12 min left", "Arrives 18:40", "2 left").
- Keep microcopy for real ambiguity: permissions, destructive actions, errors.

**Don't**
- Show feature-describing onboarding carousels, explainer paragraphs above lists, or marketing lines inside the app.
- Open screens with "Welcome back, Alex! 👋" headers that push content below the fold.

**Doing it well:** Flighty (a flight rendered as a timeline), Duolingo (a path with visible progress instead of instructions), Inshorts (news cut to a fixed short summary per card; the format is the value proposition).

**Generic failure mode:** every screen opens with greeting, headline and subheading, and content starts halfway down. For a deep dive on cutting copy, use visual-first-ui if installed.

---

## 5. Signature Loop: the hero is the core loop

**What it means on mobile.** A landing-page hero demonstrates value once. An app delivers it on every open, so the centerpiece is the interaction users repeat most, made exceptional: capture a to-do, track a flight, finish a lesson, save and highlight a passage, save a pin, check out in two taps. It often extends beyond the app into widgets, Live Activities and notifications.

**How to define it.** Write one sentence: *"[trigger] → open → [see state] → [act] → [feedback / done]"*, then count the taps from launch. Aim for 3 or fewer. Measure time-to-value on first use and on the tenth use.

**Why and examples.**
- **Flighty** (2023 ADA, Interaction): the Live Activity and Dynamic Island treatment is the signature. Before takeoff, when connectivity will drop, it switches to on-device progress bars and counters, because the team assumes they won't hear from the phone again until landing. Its stated goal is for the app to work so well it feels almost boringly obvious.
- **Readwise Reader:** highlight, then resurface later. The team built "paged scroll" rather than horizontal page flips because flipping broke cross-page highlighting and swipe-to-open side panels. They protected the loop at the expense of a familiar convention. 2026 updates added document chat on mobile and per-category offline control.
- **CapWords** (2025 ADA, Delight and Fun): photograph an object to learn its name. Snap, animation, sticker. The loop is the product.
- **Things 3:** the draggable Magic Plus button places the new item exactly where you drop it.
- **Instagram:** double-tap to like, the most imitated micro-signature on mobile. **Pinterest:** save to board from a masonry grid.
- **Kindle / Apple Books:** tap zones and instant resume at the last position, synced across devices.
- **Duolingo:** question, feedback sound and haptic, progress bar, streak. The feedback is the brand.
- **Moonlitt** (2026 ADA Interaction winner) and **Taobao** (2025, Vision Pro) show the Interaction category rewards controls tailored to the platform, not novelty alone.
- Indian examples (general product knowledge, not independently verified): Inshorts' swipe-through summaries, Zepto's ETA-first checkout and tracking, CRED's NeoPOP system and tactile payment moments.

**Do**
- Put your best motion, haptics and sound on the loop's completion moment.
- Extend the loop into system surfaces: widgets, Live Activities, share sheets, App Intents/Siri, Android widgets, ongoing notifications.
- Make the loop work offline or degrade gracefully where connectivity is unreliable.

**Don't**
- Treat an animated splash screen or a Lottie mascot as the signature.
- Spread craft evenly while the loop stays generic.
- Confuse the signature loop with engagement hooks. It's about delivering value, not maximizing sessions.

**Generic failure mode:** a beautiful onboarding with a plain CRUD list behind it.

---

## 6. States: design every state as a screen

**What it means.** Content apps spend much of their life empty, loading, partially loaded, offline, erroring or just-succeeded. Each needs a design, not a default. AI generators almost never produce these, so they're one of the fastest ways to look professional.

**Why.** NN/g: skeleton screens help users build a mental model of the page structure and suit full-page loads under about 10 seconds; spinners suit 2–10 seconds; progress bars are strongly recommended beyond 10 seconds. Flighty's offline pre-takeoff switch shows that designing for offline can be the product.

**State inventory, per screen**
- **Empty (first use):** show what will appear here, with one primary action ("Save your first article" plus how the share sheet works).
- **Empty (no results):** echo the query, suggest spelling fixes and relaxed filters, link to nearby categories.
- **Loading:** cached content first; then a skeleton matching the real layout; then a progress bar beyond 10 seconds.
- **Partial:** show what loaded and placeholder the rest. Never block the whole screen for one failed module.
- **Offline:** a quiet persistent banner; saved content fully usable; actions queued.
- **Error:** what happened in plain language, a retry, and the user's input preserved.
- **Success:** confirm inline (check mark, haptic, undo toast), not with a modal.

**Don't:** show a blank white screen, "Something went wrong" with no action, a spinner over cached content, or a skeleton that flickers for under 300ms.

**Generic failure mode:** only the happy path exists.

---

## 7. Speed: perceived performance is a design surface

**What it means.** Users judge speed by first meaningful paint and instant feedback, not backend latency.

**Why.** NN/g's limits: 0.1s feels instantaneous, 1s keeps the flow of thought, 10s is the limit for attention. Material 3 Expressive research specifically tested which progress indicators made waits feel shorter.

**Do**
- Acknowledge every touch within 100ms (pressed state or haptic). Use optimistic UI for like, save and follow.
- Prefetch the next item in a feed or reader; cache the last session; open to the last position.
- Load images progressively (blur-up or dominant color) inside fixed aspect ratios so nothing reflows.

**Don't:** block launch on network calls, show full-screen loaders for in-screen updates, or play entrance animations that delay content.

**Specs:** touch feedback under 100ms; screen transitions about 200–400ms; show a loader only when work exceeds about 300ms–1s (practitioner convention); percent-done indicators beyond 10s.

---

## 8. Access: accessibility is a spec

**Specs**
- **Touch targets:** 44×44pt (iOS); 48×48dp (about 9mm) with 8dp spacing (Material); WCAG 2.2 AA floor 24×24 CSS px (SC 2.5.8). NN/g cites roughly 1cm × 1cm targets with about 0.4cm spacing.
- **Contrast:** 4.5:1 body text; 3:1 large text and meaningful non-text elements.
- **Text:** support Dynamic Type through AX5 and Android font scaling to 200%. Layouts must reflow: stack horizontal rows, allow multi-line labels, never fix card heights.
- **Spacing robustness (WCAG 1.4.12):** no loss of content at 1.5× line height, 2× paragraph spacing, 0.12× letter spacing, 0.16× word spacing.
- **Screen readers:** every icon-only button labeled. Make each feed item one focusable element with custom actions (save, share), not six separate stops.
- **Motion and transparency:** respect Reduce Motion (swap springs and parallax for fades) and Reduce Transparency.

**Evidence of payoff:** Google reports older users spotting key elements as fast as younger users in expressive designs (vendor research). Apple's Inclusivity winners (Speechify 2025, Guitar Wiz 2026) show accessibility treated as design.

**How to test (the "not observable" list for audits)**
- iOS: Settings → Accessibility → Display & Text Size → Larger Text (AX3 and AX5), Bold Text, Increase Contrast, Reduce Transparency, Differentiate Without Color; Motion → Reduce Motion; VoiceOver with the rotor.
- Android: font size and display size at maximum; TalkBack; Remove animations; dark theme.
- Both: airplane mode mid-task; a slow network (Network Link Conditioner on iOS, emulator network throttling on Android); Low Data Mode.

**Generic failure mode:** icon-only tab bars, gray-on-gray secondary text, fixed-height cards that clip at larger sizes, gesture-only actions.

---

## 9. Return Paths: onboarding, save/resume, notifications, personalization

**What it means.** An app's value accumulates over sessions, so design the way back in.

**Do**
- **Onboarding:** reach the core loop in the first session. Ask for permissions in context, when needed. Ask for preferences (topics, level) only if they visibly change the next screen.
- **Save/resume:** one-tap save everywhere; a "Continue" row at the top of home; exact-position resume (scroll offset, page, timestamp); cross-device sync.
- **Notifications:** content-bearing (headline, progress, status) and tunable by category. Use Live Activities or ongoing notifications for time-bound events.
- **Personalization:** say why something is recommended ("Because you saved X") and give controls (hide, less like this).

**Don't:** four-screen feature carousels before value, permission prompts on launch, streak guilt in every notification, or opaque recommendation feeds with no way to reach Following or Latest.

**Doing it well:** Duolingo (reminders tied to the loop; its tone is brand-specific and not a universal template), Readwise (daily review of highlights), Flighty (delay predictions from the inbound aircraft, per the company's own claims).

For streaks, notification strategy and dark-pattern risk, hand off to engagement-loop-architect if installed.

---

## 10. Craft & Motion: one physics, one system, every screen

**What it means on mobile.** "Extend the hero's logic through the page" becomes: define motion, spacing, radius, elevation and state tokens once and apply them to every screen and transition. Motion explains spatial relationships (where something came from and went) and confirms actions. It doesn't perform.

**Why.**
- Material 3 Expressive formalizes a motion-physics system: springs instead of duration curves, with *spatial* tokens (position, size, rotation, corner radius; may overshoot) and *effects* tokens (color and opacity; no overshoot), each in fast, default and slow. An "expressive" or "standard" scheme applies product-wide, so you can switch schemes without retagging components. Springs handle gestures, interruptions and retargeting cleanly, which fixed-duration easing can't. Pull current values from m3.material.io or Compose's `MotionScheme`.
- SwiftUI animations are spring-based by default, with presets such as `.smooth`, `.snappy` and `.bouncy`; Liquid Glass controls morph between states.
- NN/g's counterweight: delight turns into distraction on the tenth, twentieth or hundredth time.

**Do**
- **Shared-element transitions** from list thumbnail to detail hero, so the tapped item becomes the next screen (iOS zoom navigation transition with `matchedTransitionSource`; Android `SharedTransitionLayout` in Compose).
- **One spring family:** snappy for direct manipulation, default for navigation, gentle for large surfaces. No overshoot on color, opacity or determinate progress.
- **Haptics as punctuation:** selection ticks on pickers, success on completion, warning on destructive actions. Use platform types (`UISelectionFeedbackGenerator`, `UINotificationFeedbackGenerator`, SwiftUI `.sensoryFeedback`; Android `HapticFeedbackConstants`). Never haptics on scroll.
- **Token parity:** one spacing scale (4/8pt), radius scale, elevation and state layers across all screens, documented.

**Don't:** looping idle animations, staggered fade-ins on every visit, parallax on reading surfaces, bouncy springs on utilitarian controls, or a different transition per screen.

**Specs (practitioner consensus):** micro-interactions 100–200ms; navigation 250–400ms; large surfaces up to about 500ms; everything interruptible.

**Generic failure mode:** motion added screen by screen by whoever built it (a fade here, a slide there, Lottie confetti on an ordinary save).
