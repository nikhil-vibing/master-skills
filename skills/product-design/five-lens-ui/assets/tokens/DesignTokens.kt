// Five-Lens starter tokens for Compose. Starting values, not a published standard.
// Type and colour stay in MaterialTheme; this file adds what Material doesn't name.
package design.tokens

import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp

object Space {
    val xxs = 4.dp    // icon to label, title to subtitle
    val xs = 8.dp     // related items
    val sm = 12.dp    // row padding
    val md = 16.dp    // card padding
    val lg = 24.dp    // between groups
    val xl = 32.dp    // between sections
    val xxl = 48.dp
    val xxxl = 64.dp
}

object Target { val min = 48.dp }

/** Use at most four different sizes on one screen. */
object TypeRole {
    val screenTitle: TextStyle @Composable get() = MaterialTheme.typography.headlineMedium                     // 28
    val sectionTitle: TextStyle @Composable get() = MaterialTheme.typography.titleLarge                        // 22
    val rowTitle: TextStyle @Composable get() = MaterialTheme.typography.titleMedium                           // 16 medium
    val body: TextStyle @Composable get() = MaterialTheme.typography.bodyLarge                                 // 16
    val secondary: TextStyle @Composable get() = MaterialTheme.typography.bodyMedium                           // 14
    val caption: TextStyle @Composable get() = MaterialTheme.typography.labelMedium.copy(fontWeight = FontWeight.Normal) // 12
}

/** Tone first. Add a shadow only to things that float. */
object SurfaceLevel {
    val base: Color @Composable get() = MaterialTheme.colorScheme.surface
    val raised: Color @Composable get() = MaterialTheme.colorScheme.surfaceContainerLow
    val floating: Color @Composable get() = MaterialTheme.colorScheme.surfaceContainerHigh
    val overlay: Color @Composable get() = MaterialTheme.colorScheme.surfaceContainerHighest
}

object ShadowLevel {
    val none = 0.dp
    val floating = 3.dp
    val overlay = 6.dp
}
