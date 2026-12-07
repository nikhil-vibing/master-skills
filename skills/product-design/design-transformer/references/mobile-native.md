# Mobile: Native-Feeling Design Rules

Read this at Step 6 for any app. The universal rules apply everywhere; the platform and framework sections follow them.

API names change between SDK releases. Verify component and prop names against current docs before shipping. Expo, SwiftUI and Compose all moved quickly in 2025–26.

## Contents
1. Universal mobile rules
2. Cross-platform: choose a strategy
3. iOS (HIG, iOS 26 / Liquid Glass)
4. Android (Material 3)
5. Expo / React Native
6. SwiftUI
7. Flutter
8. Mobile platform checklist

---

## 1. Universal mobile rules

**Touch**
- Hit targets must be at least **44×44 pt on iOS** and **48×48 dp on Android**, with **8 dp or more** between them. You can expand the hit area beyond the visible shape.
- Every tappable element gets a **pressed state**. Touch has no hover.
- Primary, frequent actions go in the lower, thumb-reachable half. Top corners suit occasional actions.

**Navigation**
- Use a bottom tab bar (iOS) or navigation bar (Android) for 3–5 top-level destinations, with a navigation stack inside each tab.
- Screen titles belong in the native header, not in custom text at the top of a scroll view.
- Secondary tasks open in sheets, not full-screen pushes or centered modals. Reserve alerts for destructive or irreversible confirmations.
- Never break the system back gesture (iOS edge swipe, Android back and predictive back).

**Layout**
- Handle safe areas at the **top and bottom**. Let content scroll under translucent bars; don't pad twice.
- Use a 4-pt spacing scale. Screen edge padding is typically 16.
- Use grouped or inset lists with separators for settings and collections. Cards are only for distinct objects: media, products, people.
- Test on the smallest supported device and with the keyboard open.

**Type**
- Use the platform text styles and their scale.
- Support Dynamic Type / font scaling and **never disable it app-wide**. Test at the largest size.
- The minimum readable size is about 11 pt (iOS caption2) or 11 sp (Material Label Small).

**Color**
- Build on platform semantic colors for text, backgrounds, separators and fills, which adapt to dark mode and accessibility settings automatically.
- Keep the brand set tiny (≤3). The accent means "act here".
- Design light and dark together, and check contrast in both.

**Icons**
- SF Symbols on iOS; Material Symbols on Android. One icon set only, and never emoji as icons.
- Tab icons get text labels.

**Feedback and states**
- Every data screen has loading, empty, error and success states.
- For loading, prefer skeletons or keeping the previous content visible while refreshing. Avoid full-screen spinners.
- Use optimistic updates for low-risk actions.
- Use haptics only on meaningful moments: confirm, success, milestone, record start or stop. Not on every tap.

**Motion**
- Springs for gesture-driven motion (sheets, drags, swipes). A short ease-out (about 200–300 ms) for state changes.
- Honor Reduce Motion by crossfading instead of sliding or scaling.

**Forms**
- Use the correct keyboard type and autofill/content type.
- The return key advances to the next field or submits.
- Keep fields visible above the keyboard.

## 2. Cross-platform: choose a strategy (write it in DESIGN.md)

- **Platform-adaptive:** each OS gets its own conventions. Use this for utility and productivity apps, and anything people use daily alongside system apps.
- **Unified brand system:** one look on both OSes. Fine for brand-led, media, game-like or highly visual apps. It must still respect each platform's **behaviors**: back gesture, safe areas, target sizes, font scaling, haptics and system sheets.

Accidental mixing, such as iOS chevrons and switches on Android, reads as slop. Deliberate unification does not.

## 3. iOS (HIG, iOS 26 / Liquid Glass)

- **Liquid Glass belongs on navigation and controls only, never on content.** Standard system components (tab bars, toolbars, navigation bars, sheets) get it automatically. Don't fake it with blur on content cards.
- **Corners:** use continuous (squircle) corners.
- **Grid:** an 8-pt grid, sub-divided by 4 where needed.
- **Text styles** (default size, Large content size):
  - largeTitle 34
  - title1 28, title2 22, title3 20
  - headline 17 semibold, body 17
  - callout 16, subheadline 15, footnote 13
  - caption1 12, caption2 11
- **Semantic colors:**
  - text: label / secondaryLabel / tertiaryLabel
  - backgrounds: systemBackground / secondarySystemBackground, systemGroupedBackground (for grouped lists)
  - separator, and tint for the accent
- **Navigation:**
  - Large titles on top-level screens that collapse on scroll.
  - Search in the navigation bar.
  - Context menus, swipe actions and pull-to-refresh where they fit.
- **Sheets:** use detents (medium and large). Show the grabber when the sheet is resizable.
- **Minimums:** 44×44 pt targets; 11 pt text.

## 4. Android (Material 3)

- **Dynamic color** (Android 12+) derives the scheme from the wallpaper. Always ship a brand fallback scheme.
- **Color roles:**
  - primary / onPrimary, primaryContainer / onPrimaryContainer
  - secondary and tertiary families
  - surface, the surfaceContainer (Lowest → Highest) family, onSurface, onSurfaceVariant
  - outline / outlineVariant, and error roles
- **Type scale** (sp):
  - Display 57 / 45 / 36
  - Headline 32 / 28 / 24
  - Title 22 / 16 / 14
  - Body 16 / 14 / 12
  - Label 14 / 12 / 11
- **Navigation:**
  - A navigation bar for 3–5 destinations; a navigation rail on large screens.
  - Top app bars (small, medium, large). A FAB only when there is one dominant action.
- **Layout:** draw edge-to-edge with insets. Support predictive back.
- **Targets:** at least 48×48 dp, 8 dp or more apart.
- **Shape:** use the M3 shape scale (extra-small to extra-large, plus full) by component role.
- **M3 Expressive:** on GitHub, the phone-app "M3 Expressive" agent skills are community-made. Google's own Android agent skills (github.com/android/skills) should be checked for current coverage.

## 5. Expo / React Native

Summarized from Expo's official agent skills: expo-design-system, expo-native-ui, expo-router and expo-animation. If the agent environment supports plugins, install Expo's official skills. At the time of research that was `claude plugin install expo@claude-plugins-official`; verify the current command.

**Navigation (Expo Router)**
- Native tabs, with a Stack inside each tab.
- Use the stack header title, not a custom Text element on the page. Turn on large titles (`headerLargeTitle`) on top-level iOS screens.
- For sheets and modals, use `presentation: "formSheet"` with sheet detents, or `"modal"`, instead of custom centered modals.
- Use link previews and context menus to follow iOS conventions.

**Safe areas and scrolling**
- Use `contentInsetAdjustmentBehavior="automatic"` on ScrollView and FlatList instead of manual padding.
- Use `react-native-safe-area-context`, not React Native's legacy `SafeAreaView`.
- Handle both the top and bottom insets.

**Tokens**
- Keep the theme in one place (e.g. `src/theme/`). Never hardcode hex values, font sizes or spacing multiples outside it.
- Use platform semantic colors (`PlatformColor` for iOS system colors and Android Material/dynamic colors), plus a tiny brand set.
- Use a 4-pt spacing scale and a type ramp mirroring the Apple text styles (34 / 17 / 12, etc.).

**Type:** never set `allowFontScaling={false}` app-wide, and avoid clamping `maxFontSizeMultiplier` to 1.

**Touch and feedback**
- `Pressable` with a pressed style on every tappable element.
- `expo-haptics` on meaningful moments (commonly iOS-conditional).

**Motion:** Reanimated plus Gesture Handler for gestures and sheets. Decide between spring and timing per interaction, and make sure gestures hand off cleanly.

**Details**
- `borderCurve: 'continuous'` on rounded corners.
- The `boxShadow` style prop instead of legacy `elevation` / `shadow*` props (RN 0.76+ / New Architecture).
- `fontVariant: ['tabular-nums']` for counters and timers.
- `accessibilityLabel` and `accessibilityRole` on icon-only controls.

**Icons:** SF Symbols via expo-symbols, or expo-image with `sf:` sources. Sources disagree on which is current, so check the Expo docs.

**Native components:** Expo UI renders real SwiftUI and Jetpack Compose components. Consider it for pickers, menus and native controls where parity matters.

**Review:** screenshot the running simulator and critique the images. Multimodal agents can read them.

## 6. SwiftUI

- **Prefer system containers:** `NavigationStack`, `TabView`, `List` with `.insetGrouped`, `.sheet` with `presentationDetents`, and `toolbar`. On iOS 26 they get Liquid Glass and correct behavior automatically.
- **Glass:** apply `.glassEffect` only to custom floating controls or navigation elements, never to content.
- **Type:** use `.font(.body)` and the other text styles. For custom fonts, use `Font.custom(_:size:relativeTo:)` so they scale with Dynamic Type.
- **Color:** use `.primary` / `.secondary`, UIKit semantic colors, and asset-catalog colors with dark variants.
- **Layout:** an 8-pt grid. Keep targets at 44 pt or more, using `.contentShape` to expand the hit area.
- **Icons:** SF Symbols with an appropriate rendering mode and weight matched to the adjacent text.
- **Haptics:** `.sensoryFeedback` (iOS 17+) on meaningful state changes.
- **Motion:** use the system springs (`.smooth`, `.snappy`, `.bouncy`, used sparingly), and check `accessibilityReduceMotion`.

## 7. Flutter

- **Theme:** use Material 3 (the default in current Flutter). Build the `ColorScheme` from a brand seed, and use the `dynamic_color` package for Android 12+. Keep all theme tokens in one `ThemeData`.
- **Type:** use the M3 `TextTheme` roles, not hand-set sizes everywhere. Respect `MediaQuery.textScaler`, and never force `TextScaler.noScaling` app-wide.
- **Adaptive widgets:** use `.adaptive` constructors (Switch, Slider, CircularProgressIndicator, dialogs) and Cupertino widgets on iOS, where the platform-adaptive strategy is chosen.
- **Layout:** `SafeArea`, M3 `NavigationBar` or `NavigationRail`, and `showModalBottomSheet` with drag handles instead of centered dialogs.
- **Feedback:** ink ripples on Android and highlight or opacity feedback on iOS. Haptics via `HapticFeedback`, sparingly.

## 8. Mobile platform checklist

- [ ] Native tabs (3–5), a stack per tab, and native header titles (large titles on iOS top-level screens).
- [ ] Sheets with detents for secondary tasks. No centered custom modals. Alerts only for destructive actions.
- [ ] Safe areas are correct at the top and bottom, and nothing sits under the home indicator.
- [ ] Targets are 44 pt / 48 dp or larger and 8 dp or more apart, with a pressed state on everything.
- [ ] Platform text styles; scaling works at the largest size.
- [ ] Semantic colors plus a brand set of 3 or fewer; light and dark are both correct.
- [ ] One icon set (SF Symbols or Material Symbols), no emoji, and labels on tab icons.
- [ ] Grouped or inset lists instead of a card per row.
- [ ] Four states per data screen, and no spinner blink.
- [ ] Springs for gestures, ease-out for state changes, and Reduce Motion honored.
- [ ] Glass or blur only on navigation and controls.
- [ ] The back gesture works everywhere, including predictive back on Android.
- [ ] Keyboard types, autofill and return-key behavior are set on forms.
- [ ] Icon-only controls have accessibility labels.
