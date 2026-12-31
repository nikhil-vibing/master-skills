<!-- Paste into CLAUDE.md, AGENTS.md, .cursor/rules or DESIGN.md. Replace the <angle brackets>.
     This is a working rule set, not a published standard. -->

# UI rules: five lenses

Read this and the token files before any UI work. Use tokens and platform components. If a value you need isn't here, ask; don't invent one.

**App:** <name> · **Platform:** <iOS / Android / both> · **Stack:** <SwiftUI / Compose / Expo / Flutter>
**Tokens:** <path> · **Accent:** <role or hex> · **Glass dial:** <0 none / 1 system / 2 expressive> · **Light dial:** <0 flat / 1 elevation / 2 atmosphere>

## Scope
- Build only what the brief lists. Suggest missing states or features in your message; don't add them to the screen.
- Keep existing copy, features and behaviour unless told otherwise.

## 1. Hierarchy
- Start each screen by writing: "Job: … · Read first: … · Primary action: …".
- One filled primary button per view. Others are tonal, bordered or plain.
- Make the main thing stand out by quietening what's around it. Use space, weight and colour role before size.
- Values are stronger than their labels.
- Group with space. Use a card only when the thing is a real object the user can act on.

## 2. Spacing
- Allowed values: 4, 8, 12, 16, 24, 32, 48, 64, through tokens. No others.
- Space inside a group is half or less of the space around it.
- System margins and safe areas for screen edges.
- Tap area at least 44×44 pt on iOS and 48×48 dp on Android, even when the icon is smaller. At least 8 between targets.
- Minimum heights on rows, never fixed heights.

## 3. Type
- Every text uses a role: screenTitle, sectionTitle, body, secondary, caption (plus display if the screen has one big number).
- At most 4 sizes visible per screen. Use weight or colour for extra levels.
- Nothing lighter than Regular. Nothing under 11 pt / 11 sp.
- Never switch off text scaling. Rows stack and lines wrap at the largest text setting.

## 4. Light
- One light, from straight above. Use the elevation tokens only: base, raised, floating, overlay.
- Dark mode raises surfaces by making them lighter, not with shadow.
- One separator per surface: space, then tone, then hairline, then shadow.
- No decorative gradients, glows or coloured shadows. With the light dial at 2: one ambient source, colour taken from this screen's content, behind its object, faded out before body text, off for Increase Contrast.

## 5. Glass
- Only on bars, sheets and floating controls. Never on cards, rows, backgrounds or on other glass.
- iOS: system components first. Custom `.glassEffect` only for <list, or "none">. Never mix regular and clear.
- Android: `surfaceContainer*` roles. Blur only over photos or video.
- Every glass surface ships with a solid fallback for Reduce Transparency and older OS versions.

## Done means
1. No raw spacing, font size or hex values in views.
2. A blurred greyscale screenshot shows the intended element first.
3. Text contrast 4.5:1 (large text and icons 3:1), in light and dark, over the worst background.
4. Checked at the largest text size and on the smallest supported phone.
5. You listed what you didn't test.
