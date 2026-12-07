---
name: thumb-reach-focus-audit
description: Audit mobile app screens (Pencil frames, screenshots or code) for one-handed right-thumb reach, target sizes and ADHD/cognitive-load friendliness, with sourced rules and measured positions. Use when someone asks "can the thumb reach this", "is this ADHD-friendly", "physical accessibility", "where should this button go", or before handing a mobile design to a developer.
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# Thumb reach and focus audit

This skill turns the published research on one-handed reach and cognitive accessibility into a checklist you can measure on a frame. It was built on 20 Oct 2026 for Thinkers Only. The full evidence, with every source, is in `~/.buzz/RESEARCH/THINKERS_ONLY_V3_THUMB_REACH_AND_ADHD.md`.

**Be honest about evidence:**
- The reach studies are solid but older and on smaller phones.
- ADHD-specific design evidence is thin: a 2022 CHI review found "little accumulation of design knowledge" ([Spiel et al. 2022](https://doi.org/10.1145/3491102.3517592)).
- No certification exists for "ADHD-friendly". WCAG 2.2 is the only formal standard, and W3C COGA guidance is "not required for conformance" ([COGA](https://www.w3.org/TR/coga-usable/)).
- Never claim more than this.

## 1. Reach bands (right hand, about 6.3-inch phone)

y is measured from the top of the frame; x from its left edge. The bands are read from the figures in [Le et al., CHI 2018](https://doi.org/10.1145/3173574.3173605). They agree with [Hoober 2017](https://www.uxmatters.com/mt/archives/2017/03/design-for-fingers-touch-and-people-part-1.php), [Parhi et al. 2006](https://doi.org/10.1145/1152215.1152260) and [Trudeau et al. 2012](https://doi.org/10.1016/j.jbiomech.2012.07.012).

| Zone | Android 412 × 917 dp | iOS 402 × 874 pt |
|---|---|---|
| Hard: top | y < 148 | y < 137 |
| Stretch: upper right | y 148–211, x > 200 | y 137–198, x > 195 |
| **Easy** | **y 211–652, x ≥ 116** | **y 198–620, x ≥ 118** |
| Stretch: left side | x 34–116 | x 40–118 |
| Stretch: lower | y 652–778 | y 620–741 |
| Stretch to hard: bottom strip (tab bar, sheet buttons) | y > 778 | y > 741 |
| Hard: bottom-right corner | x > 286, y > 665 | x > 281, y > 633 |
| Hard: far left | x < 34 | x < 40 |

- **Both thumbs** reach the centre column: x 116–296 dp / 118–284 pt, y 211–652 / 198–620. Put shared or frequent actions there.
- **Scale the bands** for other frame sizes by height and width ratio, and say that you did.

## 2. Target sizes

- **Everywhere:** at least 48 × 48 dp on Android ([Material 3](https://m3.material.io/foundations/designing/structure)) and 44 × 44 pt on iOS ([Apple HIG, Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)).
- **At an edge or corner:** 56–60 dp / 54–58 pt. That covers ✕, ⋯, the bell, the avatar, search, pills and reactions. The thumb studies recommend 9.2–10 mm, which is more than the platform minimums [Parhi 2006; Hoober 2017].
- **Gaps:** at least 8 dp between hit boxes. Measure hit boxes, not drawn shapes.
- **WCAG 2.2:** SC 2.5.8 sets the legal floor at 24 × 24 ([WCAG 2.2](https://www.w3.org/TR/WCAG22/); 1 px = 1 dp = 1 pt per [WCAG2ICT](https://www.w3.org/TR/wcag2ict-22/)).

## 3. Focus and cognitive-load checks (COGA, WCAG 2.2)

1. **One primary action per view.** Count the filled brand-colour buttons: 1, never more than 2 (COGA 4.6.3).
2. **Short paths.** The main task takes 1–3 taps from the start screen; optional steps stay optional (COGA 4.6.2).
3. **The feed ends.** There's an end line, and older items appear only on request. No autoplay on open or from a push.
4. **Nothing moves under the reader.** New items and live sections wait for a refresh or the next visit, or their space is kept (COGA 4.5.1, 4.9.1; WCAG 2.2.2).
5. **Interruptions don't lose work.** A call, an app switch or an accidental close keeps the draft or take (COGA 4.5.9; WCAG 2.2.6).
6. **Auto-advance can be switched off** for anything that plays on its own (COGA 4.9.1).
7. **Few pushes.** Replies and mentions only, with quiet hours and per-type switches in the app (COGA 4.6.1).
8. **Timed toasts** honour the phone's accessibility timeout and have a second path (WCAG 2.2.1).
9. **Reduced motion** turns off decorative motion (WCAG 2.3.3).
10. **Predictable chrome.** The same toolbar items sit in the same places on every tab, and menu items keep their order (WCAG 3.2.3, 3.2.6).
11. **Low memory load.** Labels stay on icons and nothing is asked twice (COGA 4.7.5; WCAG 3.3.7).
12. **Calm attention cues.** Red only for what needs the person; avoid big backlog counts. The evidence here is weak, so say so.

## 4. How to measure in Pencil

- Read positions with `Get('<frameId>', (n, ctx) => …)`. `ctx.bounds` is relative to the parent, so add the parents' offsets, or crop-check visually.
- Screenshots cap at about 400 px tall. For legible checks, crop:
  1. Insert a temporary clipped frame (412 × 460) far off the board.
  2. `Copy(frameId, temp, {x: 0, y: -offset})`.
  3. `TakeScreenshot([temp])`.
  4. Delete the temp frame.
- For each screen, list its three most-used controls and plot their centres against §1. Measure hit boxes against §2.
- Audit the Android dark source first, then spot-check iOS. The bands differ slightly.

## 5. Report format

Rank the findings, worst first. For each one give:
- the frame name and id (and node id)
- the measured value (for example "centre y 878 dp, bottom strip")
- the rule and its source
- a one-line fix

Then list what passes. End with any claims for which no source was found. Don't fix anything unless the person asked for fixes.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
