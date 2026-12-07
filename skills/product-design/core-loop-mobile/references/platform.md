# Platform Differences (iOS vs Android)

Principle: **share tokens and content design across platforms; render navigation, sheets, pickers, back behavior and system surfaces natively.** Cross-platform apps that force iOS patterns onto Android (or the reverse) are a common "unprofessional" tell.

| Area | iOS (HIG, iOS 26) | Android (Material 3 / Expressive) |
|---|---|---|
| Text scaling | Dynamic Type text styles; Body 17pt default; AX1–AX5 | `sp` units; font scale up to 200% (non-linear scaling on Android 14+) |
| Default faces | SF Pro, SF Pro Rounded, New York (serif), SF Mono | Roboto / Google Sans (Flex) per product; custom via type tokens |
| Touch target | 44×44pt | 48×48dp (about 9mm), 8dp spacing |
| Navigation | Inset floating Liquid Glass tab bar; search as a separate control or tab; edge-swipe back; large titles that collapse | Navigation bar or rail; predictive back gesture; M3 Expressive floating toolbars |
| Surfaces | Liquid Glass reserved for the navigation layer; content stays opaque; honor Reduce Transparency and Increase Contrast | Tonal surfaces and elevation; dynamic color from wallpaper (Material You) |
| Sheets | Sheets with detents (medium, large, custom) | Modal and standard bottom sheets |
| Motion | Spring-based SwiftUI animations (`.smooth`, `.snappy`, `.bouncy`); zoom navigation transitions; morphing glass controls | Motion-physics spring tokens (spatial/effects × fast/default/slow; expressive vs standard scheme) |
| Shared elements | `.navigationTransition(.zoom(...))` with `matchedTransitionSource` (iOS 18+) | `SharedTransitionLayout` in Compose |
| Haptics | `UIFeedbackGenerator` family; SwiftUI `.sensoryFeedback` | `HapticFeedbackConstants`; quality varies more by device |
| System surfaces | Widgets, Live Activities, Dynamic Island, App Intents/Siri, share extensions | Widgets, ongoing / live-update notifications, share targets |

## Cross-platform notes

- **React Native / Expo:** use platform-native navigation (native stack, native tabs) rather than JS-drawn look-alikes; respect `allowFontScaling` and test at maximum font scale; use platform-specific sheet and haptic modules.
- **Flutter:** Material widgets render the same on iOS unless you branch; use Cupertino or adaptive widgets for iOS navigation, pickers and switches, and `MediaQuery.textScaler` for scaling.
- **One token file, two renderings:** keep type roles, color tokens, spacing and motion intent shared; map them to each platform's native styles.

## When platform guidance may have moved

iOS 26 (Liquid Glass) and Material 3 Expressive both shipped in 2025 and Apple adjusted Liquid Glass through later releases. If an answer depends on exactly how a current control behaves, check the live HIG or m3.material.io when search is available.
