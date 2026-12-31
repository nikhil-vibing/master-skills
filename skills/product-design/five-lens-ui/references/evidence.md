# Evidence: who each rule comes from, and how sure we are

Built from a research pass dated 31 December 2026, with the numbers that act as hard gates re-checked against primary sources the same day. Use this when someone asks "says who?", or before repeating a claim as fact.

**Labels:** *Verified* = read in the primary source. *Secondary* = from summaries or reports of the source. *Skill's own* = a judgement made here.

## The experts

| Lens | Who | Known for | What this skill takes |
|---|---|---|---|
| Hierarchy | Steve Schoger and Adam Wathan | *Refactoring UI*; Wathan created Tailwind CSS | Quieten competitors first, work in grey, style actions by importance (*secondary*) |
| Hierarchy | Nielsen Norman Group, Raluca Budiu | Usability research; critique of iOS 26 glass, Oct 2025 | Test in real conditions; anything placed over content is harder to see |
| Hierarchy, type | Apple Human Interface design team | HIG, Dynamic Type, Liquid Glass | Text styles as hierarchy; controls float above content |
| Hierarchy, type, light | Google Material team | Material 3 | Roles over raw values; tone before shadow |
| Spacing | Bryn Jackson | "The 8-Point Grid", Spec.fm (2014 or 2015, sources differ) | Soft grid over hard grid (*secondary*) |
| Light | Josh W. Comeau | "Designing Beautiful Shadows in CSS" | One light source, tinted shadows, few levels |
| Light | Tobias Ahlin | Layered shadow technique | Several soft shadows in place of one hard one |
| Glass | Apple Liquid Glass team | WWDC25 sessions 219 and 356 | Glass on the functional layer only |
| Glass | Chris Banes | Haze, blur for Compose | Source and effect model, fallbacks by API level |

## Verified numbers

| Claim | Source |
|---|---|
| iOS controls: 44×44 pt default, 28×28 pt minimum. About 12 pt padding around controls with a bezel, 24 pt without | [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) |
| iOS text: 17 pt default, 11 pt minimum | [HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography) |
| 11 iOS text styles, Large Title 34 to Caption 2 at 11. Body becomes 53 pt at AX5 | [HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography) |
| Avoid Ultralight, Thin and Light weights | [HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography) |
| No Liquid Glass in the content layer, except for sliders and toggles while in use. Standard materials are allowed there. Use it sparingly. Clear variant only over rich media, with a 35% dark dimming layer if the content is bright | [HIG Materials](https://developer.apple.com/design/human-interface-guidelines/materials) |
| Building with Xcode 27 turns the new design on and the opt-out is being removed. A Settings slider runs from ultra clear to fully tinted | [WWDC26 session 102](https://developer.apple.com/videos/play/wwdc2026/102/) |
| Group custom glass in a `GlassEffectContainer`; limit how many effects are on screen | [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views) |
| 15 Material 3 type roles, displayLarge 57/64 to labelSmall 11/16. Elevation shown mainly through tone | [Material 3 in Compose](https://developer.android.com/develop/ui/compose/designsystems/material3) |
| Surface container roles replaced the older elevation overlays | [Material blog, 2023](https://material.io/blog/tone-based-surface-color-m3) |
| Android 17 QPR2 (API 37.2) adds `RenderNode.setBackdropRenderEffect` and `SurfaceView.setBlurRegions` | [Android Developers](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp) |
| Haze 2.2 blurs on API 31 and up and draws a scrim below that | [Haze docs](https://chrisbanes.github.io/haze/2.2.0/blur/usage/) |
| `expo-glass-effect` gives native Liquid Glass in React Native on iOS 26 and up, and a plain view elsewhere | [Expo docs](https://docs.expo.dev/versions/latest/sdk/glass-effect/) |

48 dp Android targets with 8 dp between come from Material and Android accessibility docs. The Material page wouldn't load for re-checking, so treat this as reported by the research pass; it's also the default that Compose Material components enforce.

## The skill's own judgement

Say so if challenged on any of these:
- "At most 4 sizes per screen, 5 to 7 roles per app". The original "4 font sizes, 2 weights" wording comes from community AI rule files. Apple ships 11 styles and Material 15, and neither sets a limit of 4.
- The cap of 4 elevation levels, the shadow values, and the ambient source recipe (percentages, reach, one per screen).
- "One separator per surface" and its order.
- The two dials, the rubric weights and the verdict bands.
- Treating glass as optional on Android even though the platform now supports it.

## Known gaps and conflicts

- *Refactoring UI* was read through summaries. They disagree on how many type sizes the book recommends, so don't quote a number from it.
- The 16 and 20 pt iOS margins are widely repeated but not given as numbers in Apple's docs. Use system margins.
- Reports that iOS 27 made glass less transparent by default are secondary. Apple confirms only the slider.
- Haze measurements on a Pixel 8a showed the native Android blur path costing more CPU than Haze's own in single-surface tests. "Native" doesn't mean faster, so measure.
- No controlled study was found showing that these five rules together improve conversion or retention. Don't promise that.

## Patterns the experts share

1. **Constrain, then compose.** Choose a small closed set, then only pick from it.
2. **Roles over values.** Names based on purpose survive dark mode, text scaling and AI generation.
3. **Subtract before adding.**
4. **Content first, chrome defers.**
5. **Accessibility settings define the design range,** they aren't an edge case.
