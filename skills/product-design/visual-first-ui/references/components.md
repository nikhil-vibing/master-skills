# Component Vocabulary

Use this when choosing which visual carrier replaces a piece of text, and when setting up a component library for an agent. An agent can only reach for components it knows about, so the richer this vocabulary is in its context, the less it writes.

## Contents
1. Components that replace text
2. Icons: when labels are required
3. Colour roles
4. Motion, haptics and feedback
5. Platform notes (iOS, Android)
6. Minimum library for a visual-first app

---

## 1. Components that replace text

| Component | Replaces | Use when | Watch out for |
|---|---|---|---|
| Progress ring | "You've done X of Y" | A single goal with a clear total | More than 3 concentric rings gets hard to read |
| Progress bar / stepper dots | "Step 2 of 4" text | Linear flows, uploads | Show a number too if precision matters |
| Badge | "Status: X" | Discrete states | Always icon + word, not colour alone |
| Chip (filter / choice) | Radio lists, option descriptions | 2–8 short options | Chip text 1–2 words |
| Segmented control | Tabs described in text | 2–4 mutually exclusive views | Not for navigation between sections |
| Toggle | "Enable X? Yes/No" | Immediate on/off | Label says what is on, not a question |
| Slider | "Choose a value between…" | Approximate values | Show the value; use a stepper for exact ones |
| Stepper | Numeric input with instructions | Small exact quantities | Keep the value visible between buttons |
| Avatar / avatar stack | Names in sentences ("Priya and 3 others") | People, participation | Add a count ("+3"); alt text for accessibility |
| Thumbnail list row | Descriptive cards | Browsing content | Title one line, metadata one line |
| Sparkline + delta chip | Trend sentences | Change over time | Delta chip uses semantic colour + arrow |
| Bar / donut chart | Comparison paragraphs | Shares or comparisons | Label directly on the chart; skip legends if possible |
| Timeline | Chronological text | Order tracking, history | Current step highlighted |
| Bottom sheet | Long secondary explanations | Rarely needed detail, options | Don't hide primary tasks in it |
| Skeleton | "Loading…" | Any async content | Match the final layout |
| Empty state | Instructional paragraphs | First use, cleared lists | Illustration + ≤ 6-word headline + one CTA |
| Snackbar / toast | Confirmation dialogs | Low-stakes confirmations, undo | ≤ 4 words + optional action |
| Floating action button | "Tap here to add" | One dominant creation action | Only one per screen |
| Card with image | Text-only cards | Visual content (places, products, media) | Image does the explaining |
| Map | Address descriptions | Location matters | Keep the address as text for accessibility |
| Rating stars / score | "Rated 4.5 out of 5" | Reviews | Show the number next to the stars |
| Streak / counter | "You've used the app X days in a row" | Habit loops | Pair with an icon (flame, check) |

## 2. Icons: when labels are required

NN/g and Norman agree that icon plus label is the safest default. Use this decision rule:

- **Label always**: navigation (tab bars, rails), anything the user hasn't seen before, any icon with more than one plausible meaning (heart = like or save? star = favourite or rate?).
- **Icon-only acceptable**: universally recognised actions in a familiar spot (back arrow, close ×, search magnifier, share, more ⋯, play/pause), and dense toolbars the user repeats daily, but only with an accessibility label and ideally a tooltip or long-press label.
- **Test it**: NN/g recommends testing icon recognition when in doubt. Five users identifying an icon without its label is a cheap test.

Use one icon set throughout (SF Symbols, Material Symbols, Phosphor, Lucide). Mixed sets look careless and weaken recognition.

## 3. Colour roles

Use semantic roles, following Material Design 3's pattern. Name colours by role in the design system so the agent picks by meaning, not by hue.

| Role | Encodes | Always paired with |
|---|---|---|
| primary / on-primary | The one main action; key selected state | Label text on the button |
| primary-container | Selected chips, tonal buttons, highlighted areas | Text or icon in on-primary-container |
| surface / surface-variant | Backgrounds, cards, grouping | Nothing (neutral) |
| outline | Dividers, unselected borders | — |
| success | Completed, positive delta | Check icon, "▲" or word |
| warning | Needs attention, pending | Alert or clock icon, word |
| error / on-error | Failures, destructive actions | Error icon, specific text |
| info | Neutral notices | Info icon |

Rules:
- One accent (primary). Status colours are functional, not decorative.
- Error stays static regardless of theme or dynamic colour.
- Elevation through tonal surface changes, not borders and labels.
- Contrast: 4.5:1 body text, 3:1 large text and UI components (WCAG 1.4.3, 1.4.11).
- Never colour alone (WCAG 1.4.1).
- Choose hue for brand fit and role clarity. Colour-psychology claims like "green calms" are weak evidence and depend on context.

## 4. Motion, haptics and feedback

Saffer's microinteraction model: trigger → rules → feedback → loops. Feedback belongs at the point of action.

| Moment | Instead of text | Use |
|---|---|---|
| Saved | "Saved successfully" dialog | Button morphs into a check; light haptic |
| Added to list | "Item added" message | Item animates into the list or cart icon; badge count bumps |
| Deleted | "Are you sure?" for low-stakes items | Delete immediately with an "Undo" snackbar |
| Error on field | Paragraph above the form | Field shakes subtly, turns error role, short inline message |
| Streak or achievement | Congratulatory paragraph | Celebratory animation, short headline |
| Pull to refresh | "Refreshing…" | Spinner or custom animation in the pull area |

Keep motion purposeful: it should carry information or feedback. Respect reduced-motion settings.

## 5. Platform notes

**iOS (Apple HIG)**
- Tab bar with SF Symbols + labels for top-level destinations (3–5).
- Large titles on top-level screens; they replace a subtitle.
- Sheets for secondary tasks; swipe actions on list rows instead of explanatory buttons.
- Tap targets at least 44×44 pt. SF Pro is the platform typeface and fine to use.

**Android (Material Design 3)**
- Navigation bar with icons + labels (3–5 destinations).
- FAB for the single dominant action.
- Chips, segmented buttons, bottom sheets, snackbars with undo.
- Tap targets at least 48×48 dp. Roboto is the platform default; dynamic colour works well with semantic roles.

**Cross-platform**
- Follow each platform's back behaviour and navigation placement (Jakob's law).
- Keep the same semantic colour roles and icon meanings on both.

## 6. Minimum library for a visual-first app

Give the agent these as reusable components (in Pencil, a `.lib.pen` library):

- Bottom tab bar (icon + label)
- Buttons: primary filled, secondary tonal, tertiary text, destructive
- Chip (choice, filter) and segmented control
- Toggle, slider, stepper
- Badge (success, warning, error, info, neutral), each with an icon slot
- Progress ring, progress bar, step dots
- Avatar and avatar stack
- List row: thumbnail + title + metadata + optional trailing badge or chevron
- Card with image
- Sparkline + delta chip; simple bar chart
- Bottom sheet
- Skeleton blocks (row, card, text line)
- Empty state (illustration slot, headline, CTA)
- Snackbar with action
- Top app bar (large title variant)

Plus variables: semantic colour roles, a spacing scale (4-point base), a type scale with clear size jumps, corner radii and elevation tones.
