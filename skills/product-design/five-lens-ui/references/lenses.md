# The five lenses: method, values, fixes

Each lens has the same shape: what it decides, the method, values to use, symptom-to-fix table, and what the masters warn against. Read only the ones you're working on. Values marked † are this skill's starting points, not a published standard.

## Contents
1. Hierarchy
2. Spacing (8 with 4)
3. Type (4 sizes per screen)
4. Light and elevation, including the ambient source
5. Glass and layering
6. How the lenses affect each other

---

## 1. Hierarchy

**Decides:** what gets read first, second and third. Everything else serves this.

**Method** (Schoger and Wathan for the moves, NN/g for the testing)
1. Write the screen's job in one sentence, then name the primary, secondary and tertiary elements.
2. Work in grey. Colour and effects hide weak structure.
3. **Quieten before you amplify.** Lower the competitors: lighter colour role, lighter weight, smaller size, no container. Only then raise the primary if it still needs it.
4. Use the levers in this order: position and space, weight, colour role, size. Size is last because it costs the most room and adds type sizes.
5. Style actions by importance, not by meaning. A destructive action that isn't the main one stays quiet until its confirmation step.
6. Run the squint test. If the wrong thing wins, go back to 3.

**Emphasis ladder**

| Level | iOS | Android | Use for |
|---|---|---|---|
| Primary | `.primary`, semibold or bold | `onSurface`, medium or bold | The value, the title, the one action |
| Secondary | `.secondary`, regular | `onSurfaceVariant` | Supporting facts, metadata |
| Tertiary | `.tertiary` or caption size | `onSurfaceVariant` at `labelMedium` | Timestamps, hints. Must still pass 4.5:1 |

Action ladder: one filled button, then tonal or bordered, then plain text. Never two filled buttons side by side.

| Symptom | Change | Why |
|---|---|---|
| Three loud buttons in a row | One filled, the rest plain icon-and-label or tonal | Equal emphasis is no emphasis |
| Label louder than its value ("BALANCE" bold, amount regular) | Swap them, or merge into one phrase ("12 left in stock") | People came for the value |
| Every section is an identical rounded card | Remove most containers; group with space; keep a card for the one thing that is an object | Identical cards are a common AI tell |
| A greeting or banner owns the top third | Shrink it to one line or remove it, and move the main content up | Content outranks chrome |
| Grey text on a coloured background looks washed out | Use a tint of that background colour instead of grey | Keeps the contrast without looking dead |

**Warned against:** size as the only lever; colour as the only cue; adding decoration to fix structure.

---

## 2. Spacing (8 with 4)

**Decides:** what belongs together, and the rhythm of the screen.

**Scale:** 4, 8, 12, 16, 24, 32, 48, 64. The gaps grow with size because small differences only show up at small values.

| Token | Value | Typical use † |
|---|---|---|
| xxs | 4 | Icon to its label, title to its subtitle |
| xs | 8 | Between related items, chip gaps, minimum between targets |
| sm | 12 | Row padding, padding inside compact controls |
| md | 16 | Card padding, compact screen margin |
| lg | 24 | Between groups |
| xl | 32 | Between sections |
| xxl | 48 | Around a hero or empty state |
| xxxl | 64 | Rare. Large screens |

**Method** (Jackson for the soft grid, Material and Apple for the floors)
1. Use a **soft grid**: measure the space between elements and don't try to snap everything to a background lattice. Auto Layout and Compose position by constraints, so this is what survives in code.
2. Start with too much space, then remove it.
3. **Inside is smaller than outside.** Space within a group should be half or less of the space around it. This is what makes groups visible without boxes.
4. Let the system own screen edges, safe areas and bar heights.
5. Check targets last, on the hit area rather than the drawn icon.

**Targets**
- iOS: 44×44 pt default, 28×28 pt minimum. Around 12 pt of padding around controls with a visible shape, and around 24 pt around ones without (Apple HIG, Accessibility).
- Android: 48×48 dp, with 8 dp or more between.
- A 24 pt icon inside a 44 pt target is normal. Grow the hit area, not the icon.

| Symptom | Change | Why |
|---|---|---|
| Paddings of 13, 15, 18, 22 | Snap to 12, 16, 16, 24 | Nobody can name what's wrong, but it looks careless |
| Everything 16 apart | 8 inside, 24 between groups, 32 between sections | Even spacing hides structure |
| Fixed row height of 56 | Minimum height, plus vertical padding | Fixed heights clip large text |
| Icon button drawn at 24×24 | Same icon, 44 or 48 frame | Missed taps |
| Cards at 16, header at 20, list at 12 | One screen margin | Ragged edges read as noise |

**Warned against:** shrinking targets to match icons; hard-coding screen edges; new values in each file (the usual AI failure).

---

## 3. Type (4 sizes per screen)

**Decides:** how the hierarchy is read, and whether it survives the user's text size setting.

**Roles, not sizes.** An app has about 5 to 7 roles; a screen shows at most 4 of them.

| Role | iOS style (default size/line) | Android M3 role (size/line) |
|---|---|---|
| Screen title | Large Title 34/41, bold | headlineMedium 28/36 |
| Section title | Title 3 20/25, semibold | titleLarge 22/28 |
| Body, row title | Body 17/22; Headline is 17 semibold | bodyLarge 16/24; titleMedium is 16 medium |
| Secondary | Subheadline 15/20 | bodyMedium 14/20 |
| Caption | Caption 1 12/16 (floor: Caption 2, 11) | labelMedium 12/16 (floor: labelSmall, 11) |

Headline and Body share a size on iOS, and so do titleMedium and bodyLarge on Android. That's the trick for staying at 4 sizes: **use weight and colour for the extra levels**.

**Method**
1. List every size on the screen in order. Merge neighbours that are within 2 of each other.
2. Assign each text to a role. If a text fits no role, question the text first.
3. If you still have 5, turn one into a weight or colour change.
4. Custom typefaces scale through the platform styles. Keep the brand face for titles if it's hard to read small.
5. Test at the largest setting. On iOS body text goes from 17 to 53 pt at AX5, so rows must stack and lines must wrap.

A screen that needs one big number (a balance, a score, a timer) can use a display size. Count it in the 4 and drop another role.

| Symptom | Change | Why |
|---|---|---|
| 17, 16, 15, 14, 13 and 12 all in use | 17, 15, 12 plus weight | Near-duplicates look like mistakes |
| `font(.system(size: 15))` | `.font(.subheadline)` | Raw sizes ignore the user's setting |
| Thin or light body text | Regular or heavier | Apple advises against light weights, most of all when small |
| All-caps tracked label above every section | Sentence-case section title, or nothing | Extra role with little information |
| Text truncates at large sizes | Allow wrapping, switch the row to a stack | Truncated text is lost content |

**Warned against:** strict ratio scales for interface text (they give awkward in-between sizes; fine for a display size); turning scaling off to protect a layout.

---

## 4. Light and elevation

**Decides:** which surface is above which. "Ambient light" gets used for four different things, so be clear which one you mean:

1. **Elevation lighting:** shadow and tone that show height. Every app needs this answered, even if the answer is "flat".
2. **Atmosphere:** a soft colour glow or gradient behind content. A brand choice.
3. **Content-derived colour:** a tint taken from artwork, a photo or the wallpaper. The best form of 2, because it means something.
4. **The phone's light sensor.** The OS already handles it.

**Levels †** (Material's rule is a handful of levels; this skill caps it at 4)

| Level | Means | Light mode | Dark mode | Android role |
|---|---|---|---|---|
| 0 Base | The page | Base tone, no shadow | Darkest tone | `surface` |
| 1 Raised | A card or group that is an object | Lighter or white, hairline or nothing | One step lighter | `surfaceContainerLow` |
| 2 Floating | Bars, FAB, mini player | Soft shadow, or glass | Two steps lighter | `surfaceContainerHigh` + 3 to 6 dp shadow |
| 3 Overlay | Sheet, dialog, menu | Larger soft shadow plus a dimmed backdrop | Lightest tone plus a dimmed backdrop | `surfaceContainerHighest` |

**Method** (Comeau for shadows, Material for tone)
1. Decide on one light, straight above. All shadows go down: x = 0, y positive, blur about twice y or more.
2. Tint shadows towards the background hue. Pure black shadows look dirty on coloured surfaces.
3. In dark mode, raise by lightening. Black shadows disappear on dark backgrounds.
4. **One separator per surface.** Try space, then tone, then a hairline, then a shadow, and stop at the first that works.
5. Don't put a shadow on glass, and don't animate layered shadows.

Starting shadow values †: floating `0 4 16` at 10% · overlay `0 12 32` at 16% · raised `0 1 2` at 6%, or none.

### The ambient source (Light dial at 2)

Do this when the person asks for ambient light, or when the content has a colour worth using.

- **Where the colour comes from:** the artwork, photo or subject on this screen first; a written brand rule second. Never a default purple-to-blue gradient.
- **One source per screen,** behind the thing it belongs to, as if that object were giving off light. Not in every corner.
- **Shape †:** radial, centred on the object, reaching about 1.5 times its width, fading fully to the base tone before the body text starts.
- **Strength †:** 6 to 12% in light mode, 14 to 28% in dark mode. If you notice the glow before the content, halve it.
- **Clamp the extracted colour:** limit saturation, and pull lightness into a range where text still passes. Photos produce neon and mud.
- **Still by default.** If it moves, make it slow, and stop it for Reduce Motion.
- **Turn it off** for Increase Contrast and Reduce Transparency.
- **Check contrast** on the brightest point of the glow, not on the base colour.

| Symptom | Change | Why |
|---|---|---|
| Same grey shadow under every card | Remove it; use space or tone; keep a shadow for what floats | If everything floats, nothing does |
| Purple or blue glow in the corners | Delete it, or tie it to the content | The best-known AI tell |
| Dark mode is flat black with invisible cards | Tonal steps for surfaces | Dark depth is made of lightness |
| Border, shadow and gradient on one card | Keep one | Three answers to the same question |
| Coloured shadow under the main button | Neutral shadow or none | The fill already carries the emphasis |

---

## 5. Glass and layering

**Decides:** the material of the floating layer. Nothing else.

**Where it goes**

| Layer | iOS | Android |
|---|---|---|
| Navigation and floating controls | Liquid Glass, from system bars, tab bars, sheets, toolbars | Tonal surface. Blur only over media |
| Content that needs separating | Space, tone, or a **standard material** (thin to thick) | `surfaceContainer*` roles |
| Backgrounds, cards, rows, text blocks | No glass | No blur |

**Method** (Apple HIG and WWDC25 session 219; Banes for Android)
1. **Get glass by removing things.** Delete custom bar backgrounds and let system components bring their own material.
2. Add custom glass only to something that floats, is interactive and matters. Two or three pieces on a screen is plenty †.
3. **Regular** is the default and handles legibility for you. **Clear** is only for controls over photos and video. Over bright media, put a dark dimming layer behind it (Apple suggests 35%). Don't mix the two.
4. No glass on glass. Group neighbouring glass controls in one container.
5. Build the fallback at the same time: solid surface for Reduce Transparency and Increase Contrast, standard material or scrim for older versions.
6. Judge it on the worst background: a white photo, then a busy one. People can now set the transparency themselves (a slider in the 2026 releases runs from ultra clear to fully tinted), so don't design for one level.

**Expressive glass (dial at 2)** still follows the same gates. Spend it in one place, normally the control bar over media: larger radius, one tinted primary control, content scrolling visibly underneath so the effect has something to do. Glass over a plain background only looks like a grey box.

**Android:** copy the structure (floating bar, content underneath), not the material. Tonal surfaces are the native language of depth there. Blur suits app bars over photos, player controls and some bottom sheets. Real blur needs Android 12 or later in practice, and a scrim below that.

| Symptom | Change | Why |
|---|---|---|
| Frosted cards in a feed | Plain or tonal surface | Glass in content confuses what's a control |
| White label on clear glass over a photo | Regular glass, or a dimming layer | Contrast changes with every photo |
| Glass sheet with glass buttons on it | Plain fills on the sheet | No glass on glass |
| Custom frosted tab bar | The system tab bar | Free accessibility and future updates |
| Blur behind a scrolling list on a cheap phone | Solid or tonal bar | Blur is redrawn on every scrolled frame |

**Warned against:** NN/g's critique of iOS 26 found translucent controls over busy content hard to read. Treat transparency as contrast you have to pay back.

---

## 6. How the lenses affect each other

- Weak hierarchy makes people add glow, and glow lowers contrast, which weakens hierarchy further. Start from lens 1.
- Good spacing removes the need for most cards, which removes most shadows.
- Fewer sizes means weight and colour do more work, so contrast matters more.
- Dark mode is where light and glass are really tested. Look at it early.
- If glass fails its contrast check, first ask whether the control should be floating at all.
