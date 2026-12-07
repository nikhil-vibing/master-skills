# Visual-first UI rules

<!-- Paste this block into your project's CLAUDE.md and edit the bracketed parts.
     Keep rules concrete and checkable within one session. -->

## Design approach
- Every screen has one job and one primary action. Write both down before designing.
- Before adding any text, check whether a component, format, position, colour + icon or state change can carry the meaning. Text is the last resort.
- Use real, realistic content (names, prices, times), never descriptions of content.
- Design in three passes: layout with components and grey blocks → real content → colour roles.
- Design empty, loading, error and success states for every screen with async data or user input.

## Text budget
- Headline ≤ 5 words (onboarding ≤ 7).
- No body paragraphs on task screens. At most one supporting line, ≤ 12 words.
- Buttons: 1–3 words, verb first.
- Badges and chips: 1–2 words.
- Helper text only on fields with a known error risk.
- Errors: cause + fix in ≤ 12 words.
- Aim for under ~40 interface words per screen (real content excluded).

## Banned patterns
- Subtitles that repeat the title.
- `Label: value` pairs. Merge into the value ("3 bedrooms") or let format speak ("$19.99").
- Welcome or "happy talk" copy; "Here you can…", "This screen shows…".
- Instructions explaining how to use a control ("Tap the button below to…").
- "Success!" dialogs. Use inline state change, animation or a short snackbar.
- "Loading, please wait". Use skeletons.
- Stats written as sentences. Use rings, bars, sparklines, delta chips.
- A paragraph in every card.
- Several equal-weight filled buttons.
- [Add your aesthetic bans, e.g. purple/indigo gradients, all-card layouts, permanent dark mode.]

## Must keep
- Visible labels on navigation icons.
- Explicit verbs on destructive actions ("Delete 3 photos").
- Colour never alone: colour + icon + word for every status.
- Accessibility labels on icon-only controls; tap targets ≥ 44 pt (iOS) / 48 dp (Android).
- Contrast ≥ 4.5:1 body text, ≥ 3:1 large text and UI components.
- Core navigation visible (bottom tabs), not behind a hamburger.

## Design system
- Components come from [path/to/mobile.lib.pen]. Use them before drawing anything new.
- Colours only from semantic roles: primary, on-primary, primary-container, surface, surface-variant, outline, success, warning, error, info.
- One accent colour. Spacing on a 4-point scale. Type from the defined scale only.
- Aesthetic direction: [e.g. "Scandinavian minimal: generous whitespace, one warm accent, soft shadows, rounded 12px corners"].

## Verification
- After each screen, take a screenshot and list any text a component could replace. Fix one at a time and screenshot again.
- Report the interface word count before and after.
