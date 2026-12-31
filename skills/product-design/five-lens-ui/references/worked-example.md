# Worked example: podcast home screen

An invented iOS screen, taken through the whole method. Use it to match the level of detail, not to copy the look.

**Intake.** Input: one HTML mockup and its screenshot. Job: get back to the episode you were in the middle of. Read first: the current episode. Primary action: Play. Dials: Glass 2 and Light 2, because it's a media app and the person asked for both.

## Audit

**Verdict.** The content is right and the order makes sense, but nothing leads: the greeting, three identical gradient buttons and five identical frosted cards all compete. The subtitle can barely be read. Not ready to ship.

| Lens | Before |
|---|---|
| Hierarchy | 20 |
| Spacing | 12 |
| Type | 0 |
| Light and elevation | 25 |
| Glass and layering | 0 |
| **Total** | **12** |

**Blockers (★)**
- **H1** Squint test: the artwork strip shows up, but no button registers at all. Play has to win.
- **H5** Subtitle contrast is 2.4:1 and row details are 2.9:1. Both need 4.5:1.
- **S2** Row play buttons are 28 pt and the main buttons 36 pt. Both need 44.
- **G1** Blur on every card and row. It belongs on the tab bar only.
- **G2** Label contrast on the glass changes with the gradient behind it.

**Top fixes**
1. Three filled buttons → one filled Play, with Save and Share as plain 44 pt icons. *Equal emphasis is no emphasis (Refactoring UI).*
2. Five frosted cards → no cards. Group with 24 to 32 of space. *Glass stays out of content (Apple HIG).*
3. Seven sizes (26, 16, 14, 13, 11, 10, 9) → four (28, 20, 17, 15). *Weight and colour carry the rest.*
4. Greeting from 26 bold → 15 secondary. *Content outranks chrome.*
5. Paddings of 13, 15 and 18 → 12, 16 and 16, through tokens.
6. Purple gradient, coloured shadows and pink buttons → removed. One warm glow, taken from the artwork's sky. *The light has to come from something.*

**Keep:** the order of the content, the row layout with artwork on the left, "24 min left".

**Test on a device:** AX5 text, Reduce Transparency, Increase Contrast, the Liquid Glass slider at both ends, scrolling under the tab bar.

## Redesign, in order

| Step | What changed | Gate result |
|---|---|---|
| Hierarchy | Artwork 92 → 232 tall, title to 28 bold (Title 1), one filled button, week card became one line | Squint: artwork first, Play second |
| Spacing | All values on the scale; 4 inside a row, 24 to 32 between groups; 44 and 48 pt targets | Lint clean |
| Type | 28, 20, 17, 15 (the tab bar's own labels don't count) | Holds at 200%, titles wrap |
| Colour | Neutral ink as the accent, so the artwork is the only colour | Lowest text contrast 6.0:1 light, 8.3:1 dark |
| Light | No shadows on content. Ambient glow from the artwork's sky, 12% light and 28% dark at its centre | Greeting on the glow still passes |
| Glass | Tab bar only, with a solid fallback | Labels at least 4.9:1 with bright artwork scrolled underneath |

**Result:** 12 → 98, no failed blockers. G2, G3 and G5 left as "test on a device", because CSS only imitates Liquid Glass.

**Told the person, not hidden:** two lines of copy were cut ("Ready to continue your listening journey?" and "You are on a roll! Keep it up."), plus the waving-hand emoji. They can go back at 15 secondary if the brand wants them.

**Suggested, not added:** a progress bar for the current episode, empty and offline states.

## What made the difference

Most of the gains came from removing things. The glass and glow the person asked for look better than before because each appears once, on the right layer, with real content behind it.
