# Implementation by platform

Code for each lens on SwiftUI, Compose, React Native/Expo, Flutter, and HTML mockups. Checked December 2026. Glass APIs change often, so confirm the version in the project first (Podfile, `libs.versions.toml`, `package.json`, `pubspec.yaml`) and check current docs if you can.

## Contents
1. SwiftUI
2. Jetpack Compose
3. React Native and Expo
4. Flutter
5. HTML mockups
6. Tests and guards per platform

Token starters are in `assets/tokens/`. If the project already has tokens, extend those and don't add a second system.

---

## 1. SwiftUI

```swift
// Hierarchy + type + spacing: one size step, the rest is weight and colour
VStack(alignment: .leading, spacing: Space.xxs) {
    Text(item.title).font(.headline)                 // 17 semibold
    Text(item.detail).font(.subheadline)             // 15
        .foregroundStyle(.secondary)
}
.padding(.vertical, Space.sm)
.frame(minHeight: 44)                                // minimum, never fixed

// Small icon, full-size target
Button(action: share) { Image(systemName: "square.and.arrow.up") }
    .frame(minWidth: 44, minHeight: 44)
    .contentShape(.rect)
```

- **Custom typeface:** `.font(.custom("Brand-Semibold", size: 17, relativeTo: .headline))`.
- **Spacing that grows with text:** `@ScaledMetric(relativeTo: .body) private var gap = Space.xs`.
- **Rows at large text:** read `@Environment(\.dynamicTypeSize)` and switch `HStack` to `VStack` when `isAccessibilitySize` is true, or use `ViewThatFits`.
- **Surfaces:** `Color(.systemBackground)`, `Color(.secondarySystemBackground)`, or the grouped versions. They lift correctly in dark mode.
- **Floating shadow:** `.shadow(color: .black.opacity(0.10), radius: 16, x: 0, y: 4)`.

**Glass, iOS 26 and up**

```swift
// First choice: let TabView, NavigationStack toolbars and .sheet bring their own.
// Remove custom .toolbarBackground and bar colours so they can.

struct FloatingControls: View {
    @Environment(\.accessibilityReduceTransparency) private var reduceTransparency
    var body: some View {
        if #available(iOS 26, *), !reduceTransparency {
            GlassEffectContainer(spacing: Space.xs) {
                HStack(spacing: Space.md) { controls }
                    .padding(Space.sm)
                    .glassEffect(.regular.interactive(), in: .capsule)   // last modifier
            }
        } else {
            HStack(spacing: Space.md) { controls }
                .padding(Space.sm)
                .background(reduceTransparency ? AnyShapeStyle(Color(.secondarySystemBackground))
                                               : AnyShapeStyle(.regularMaterial), in: .capsule)
        }
    }
}
```

- `.glassEffect()` defaults to Regular in a capsule. Apply it after the modifiers that affect appearance.
- Buttons: `.buttonStyle(.glass)`, and `.glassProminent` for the one main action.
- Clear variant only over media: `.glassEffect(.clear, in: .capsule)` with `Color.black.opacity(0.35)` behind it when the media is bright.
- Several glass views near each other: put them in one `GlassEffectContainer`.
- Below iOS 26: `.regularMaterial` or `.thinMaterial`.
- System components already respond to accessibility settings. The check above is for your own layers.

**Ambient source from artwork**

```swift
// `tint` = dominant colour, already clamped for saturation and lightness
RadialGradient(colors: [tint.opacity(scheme == .dark ? 0.22 : 0.10), .clear],
               center: .init(x: 0.5, y: 0.28), startRadius: 0, endRadius: 320)
    .ignoresSafeArea()
    .opacity(contrast == .increased || reduceTransparency ? 0 : 1)
    .accessibilityHidden(true)
```

Get the colour with Core Image `CIAreaAverage`, then clamp it in HSB. An average of a varied photo goes muddy, so a dominant-colour pass is better when the brand depends on it.

---

## 2. Jetpack Compose

```kotlin
Column(verticalArrangement = Arrangement.spacedBy(Space.xxs),
       modifier = Modifier.padding(vertical = Space.sm).heightIn(min = 48.dp)) {
    Text(item.title, style = MaterialTheme.typography.titleMedium)        // 16 medium
    Text(item.detail, style = MaterialTheme.typography.bodyMedium,        // 14
         color = MaterialTheme.colorScheme.onSurfaceVariant)
}
```

- **Targets:** Material components already reserve 48 dp. For custom ones use `Modifier.minimumInteractiveComponentSize()`.
- **Type:** sizes in `sp`, set once in `Typography(...)`. Preview with `@PreviewFontScale`. Android 14 and up scales to 200% on a non-linear curve.
- **Surfaces:** prefer the container roles, `surface`, `surfaceContainerLow`, `surfaceContainer`, `surfaceContainerHigh`, `surfaceContainerHighest`. Add `shadowElevation` only to things that float.
- **Wide screens:** window size classes; cap reading width.

```kotlin
Surface(color = MaterialTheme.colorScheme.surfaceContainerHigh,
        shadowElevation = 3.dp, shape = CircleShape) { /* floating controls */ }
```

**Blur, only over media.** Haze 2.2 names; older versions used `hazeEffect`, so check the installed one.

```kotlin
val hazeState = rememberHazeState()
LazyColumn(Modifier.hazeSource(hazeState)) { /* photos */ }
Box(Modifier.hazeBlur(
        input = HazeInput.Sources(hazeState),
        style = HazeBlurStyle {
            blurRadius(20.dp)
            backgroundColor(surface)
            fallbackColorEffect(/* near-opaque surface tint */)
        }))
```

- Real blur on Android 12 (API 31) and up; Haze draws a scrim below that.
- Android 17 QPR2 (API 37.2) has a platform route: `RenderNode.setBackdropRenderEffect`, and `SurfaceView.setBlurRegions` for video controls. Measure before switching, since native wasn't faster in Haze's own tests.
- Android has no direct match for Reduce Transparency, so offer a solid option in the app if blur is prominent.
- **Ambient source:** `androidx.palette` on the artwork, clamp, then `Brush.radialGradient` behind the hero.

---

## 3. React Native and Expo

```tsx
<View style={{ gap: space.xxs, paddingVertical: space.sm, minHeight: 48 }}>
  <Text style={type.rowTitle}>{item.title}</Text>
  <Text style={[type.secondary, { color: c.textSecondary }]}>{item.detail}</Text>
</View>

<Pressable style={{ minWidth: 48, minHeight: 48, alignItems: 'center', justifyContent: 'center' }}
           accessibilityRole="button" accessibilityLabel="Share">
  <ShareIcon size={24} />
</Pressable>
```

- Leave `allowFontScaling` on. Use `maxFontSizeMultiplier` only on fixed bar labels, never on content.
- Shadows: iOS reads `shadowOffset`, `shadowOpacity` and `shadowRadius`; Android reads `elevation`; newer versions support `boxShadow`. Define each level once in the theme.
- Native bars: prefer a native tab navigator so iOS supplies Liquid Glass and Android supplies Material.

**Glass:** `expo-glass-effect` for real Liquid Glass. `expo-blur` is only a blur.

```tsx
const canGlass = Platform.OS === 'ios' && isLiquidGlassAvailable() && isGlassEffectAPIAvailable();
const reduce = useReduceTransparency();   // AccessibilityInfo.isReduceTransparencyEnabled() + its listener

{canGlass && !reduce
  ? <GlassView glassEffectStyle="regular" isInteractive style={styles.bar}>{controls}</GlassView>
  : <View style={[styles.bar, { backgroundColor: c.surfaceOverlay }, elevation.floating]}>{controls}</View>}
```

- `isLiquidGlassAvailable()` can return true even when the user reduced transparency, so check that separately.
- Don't fade a `GlassView` or its parent with `opacity` below 1; the glass can disappear. Animate `glassEffectStyle` instead.
- Group nearby pieces in `GlassContainer`.

---

## 4. Flutter

```dart
Padding(
  padding: const EdgeInsets.symmetric(vertical: Space.sm),
  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    Text(item.title, style: t.titleMedium),
    const SizedBox(height: Space.xxs),
    Text(item.detail, style: t.bodyMedium?.copyWith(color: cs.onSurfaceVariant)),
  ]),
)
```

- Use `kMinInteractiveDimension` (48). Respect `MediaQuery.textScalerOf(context)`, and don't pin it to `noScaling`.
- Surfaces: `cs.surfaceContainerLow` up to `surfaceContainerHighest`.
- Blur: `ClipRRect` then `BackdropFilter(filter: ImageFilter.blur(sigmaX: 20, sigmaY: 20))`, small regions only and never inside list items. It's a visual approximation, not Apple's material.

---

## 5. HTML mockups

Start from `assets/mockup.template.html`. It has the tokens, a phone frame and light, dark and large-text support.

The template's `.glass` class puts the blur on a pseudo-element that reaches 96px past the bar and is clipped by it. Keep it that way. A `backdrop-filter` placed directly on a slim bar fades out near its edges in current Chrome, so sharp text shows through and every contrast reading is wrong. Give the glass element `position: fixed`, `absolute` or `relative` plus a stacking context (`z-index` or `transform`).

- This approximates Regular glass: no refraction, no response to touch or movement. Say that when you deliver.
- Always have real content passing underneath, or you're judging a grey pill.
- Render light, dark and large text with `scripts/render.py --modes light,dark --text-scale 1,2`, and add `--solid` for the Reduce Transparency fallback.

---

## 6. Tests and guards

| | iOS | Android | React Native |
|---|---|---|---|
| Ban raw values | SwiftLint `custom_rules` for `.system(size:` and `.padding(<number>` | detekt or Android Lint for `.dp` and `.sp` outside the theme | ESLint `no-restricted-syntax`, `react-native/no-inline-styles` |
| Snapshots | swift-snapshot-testing | Paparazzi or Roborazzi | Storybook or Maestro screenshots |
| Accessibility | `performAccessibilityAudit()` in XCUITest | UI Check in Android Studio, Accessibility Scanner | Both of those |
| Smoothness | Instruments, Hitches | Macrobenchmark, `FrameTimingMetric` | Both of those |

`scripts/ui_lint.py --fail-on high` works as a first gate in CI on any of these before proper lint rules exist.

**Snapshot set for each screen:** default · dark · largest text (AX5 or 200%) · Reduce Transparency with Increase Contrast · smallest supported phone.

**Device settings to toggle by hand**
- iOS: Settings → Accessibility → Display & Text Size (Larger Text, Reduce Transparency, Increase Contrast), and Accessibility → Motion → Reduce Motion. From the 2026 releases, also move the Liquid Glass slider to both ends.
- Android: Settings → Display → Font size and Display size at maximum, Dark theme, and Remove animations under Accessibility.
