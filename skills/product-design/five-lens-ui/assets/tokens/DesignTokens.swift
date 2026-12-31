// Five-Lens starter tokens for SwiftUI. Starting values, not a published standard.
// Replace the accent, and merge into the project's own tokens if it has them.
import SwiftUI

enum Space {
    static let xxs: CGFloat = 4    // icon to label, title to subtitle
    static let xs: CGFloat = 8     // related items
    static let sm: CGFloat = 12    // row padding
    static let md: CGFloat = 16    // card padding
    static let lg: CGFloat = 24    // between groups
    static let xl: CGFloat = 32    // between sections
    static let xxl: CGFloat = 48
    static let xxxl: CGFloat = 64
}

enum Target { static let min: CGFloat = 44 }

enum Radius {
    static let sm: CGFloat = 8
    static let md: CGFloat = 16
    static let lg: CGFloat = 24
}

/// Use at most four different sizes on one screen. All of these scale with Dynamic Type.
enum TypeRole {
    static let screenTitle = Font.largeTitle.bold()             // 34
    static let sectionTitle = Font.title3.weight(.semibold)     // 20
    static let rowTitle = Font.headline                         // 17 semibold, same size as body
    static let body = Font.body                                 // 17
    static let secondary = Font.subheadline                     // 15
    static let caption = Font.caption                           // 12
}

enum Surface {
    static let base = Color(.systemGroupedBackground)
    static let raised = Color(.secondarySystemGroupedBackground)
    /// White in light mode, a lighter grey in dark mode, for custom floating bars and menus.
    /// System sheets lift themselves, so they don't need this.
    static let overlay = Color(uiColor: UIColor { traits in
        traits.userInterfaceStyle == .dark ? .tertiarySystemBackground : .systemBackground
    })
}

/// One light from above: x is always 0. Dark mode relies on Surface tones.
struct ElevationShadow {
    let opacity: Double, radius: CGFloat, y: CGFloat
    static let floating = ElevationShadow(opacity: 0.10, radius: 16, y: 4)
    static let overlay = ElevationShadow(opacity: 0.16, radius: 32, y: 12)
}

extension View {
    func elevation(_ e: ElevationShadow) -> some View {
        shadow(color: .black.opacity(e.opacity), radius: e.radius, x: 0, y: e.y)
    }
}
