# Spotify (iOS) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are iOS points used as dp (1 pt ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFF121212) // #121212 — dark mode — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=0 y=0 w=1170 h=2322
    val surface = Color(0xFF2A2A2A) // #2A2A2A — dark mode — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=48 y=216 w=1074 h=798
    val surface2 = Color(0xFFFFFFFF) // #FFFFFF — dark mode — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    val surface3 = Color(0xFF000000) // #000000 — dark mode — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    val other = Color(0xFF3B3B3B) // #3B3B3B — dark mode — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=0 y=0 w=1170 h=168
    val chromatic = Color(0xFFE8115B) // #E8115B — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=633 w=513 h=276
    val other2 = Color(0xFF777777) // #777777 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1929 w=513 h=276
    val chromatic2 = Color(0xFF006450) // #006450 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=633 w=513 h=276
    val chromatic3 = Color(0xFF8400E7) // #8400E7 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
    val chromatic4 = Color(0xFF1E3264) // #1E3264 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=957 w=513 h=276
    val chromatic5 = Color(0xFF608108) // #608108 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1605 w=513 h=276
    val chromatic6 = Color(0xFF8C1932) // #8C1932 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
    val accent = Color(0xFF1ED760) // #1ED760 — dark mode — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=97 y=666 w=442 h=96
    val chromatic7 = Color(0xFF148A08) // #148A08 — dark mode — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=2253 w=513 h=69
    val chromatic8 = Color(0xFF0D73EC) // #0D73EC — dark mode — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=2253 w=513 h=69
    val other3 = Color(0xFF050505) // #050505 — dark mode — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
    val other4 = Color(0xFFB3B3B3) // #B3B3B3 — dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
    val other5 = Color(0xFF131515) // #131515 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=362 y=2420 w=20 h=12
    val other6 = Color(0xFF2D2D2D) // #2D2D2D — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=118 y=970 w=31 h=16
    val other7 = Color(0xFF100F0E) // #100F0E — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=169 y=2481 w=23 h=18
    val other8 = Color(0xFF272727) // #272727 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=64 y=1048 w=20 h=19
    val other9 = Color(0xFF26090B) // #26090B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=643 y=1369 w=23 h=16
    val other10 = Color(0xFF0F0907) // #0F0907 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
    val other11 = Color(0xFF010C18) // #010C18 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
    val other12 = Color(0xFFC5D6DE) // #C5D6DE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
    val other13 = Color(0xFF212325) // #212325 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=376 y=2391 w=16 h=8
    val other14 = Color(0xFF1F1619) // #1F1619 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1100 y=2079 w=15 h=13
    val other15 = Color(0xFF1C1618) // #1C1618 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1158 y=2092 w=12 h=14
    val other16 = Color(0xFF2D3033) // #2D3033 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=256 y=2356 w=16 h=12
    val other17 = Color(0xFF0E1013) // #0E1013 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=910 y=2497 w=10 h=17
    val other18 = Color(0xFF141519) // #141519 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=2403 w=14 h=15
    val other19 = Color(0xFF343434) // #343434 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=285 y=876 w=12 h=14
    val other20 = Color(0xFF29090C) // #29090C — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=661 y=1368 w=12 h=14
    val other21 = Color(0xFF191923) // #191923 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=89 y=2355 w=17 h=16
    val other22 = Color(0xFFF0F4FE) // #F0F4FE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=126 y=2090 w=15 h=15
    val other23 = Color(0xFF232627) // #232627 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=355 y=2383 w=15 h=10
    val other24 = Color(0xFF140C0A) // #140C0A — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=474 y=1658 w=12 h=12
    val other25 = Color(0xFFCBDCE3) // #CBDCE3 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=100 y=2301 w=17 h=10
    val other26 = Color(0xFF656565) // #656565 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=804 y=671 w=15 h=13
    val textSecondary = Color(0xFF939393) // #939393 — dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
    val other27 = Color(0xFFF1F1F1) // #F1F1F1 — dark mode — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. spotify_playlist.png @ x=244 y=1454 w=670 h=36
    // not measured: separator: no hairline found
    // not measured: text_tertiary: no text of this contrast found
}
```

## 2. Typography

```kotlin
import androidx.compose.material3.Typography
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
object AppText {
    val title = TextStyle(fontSize = 24.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.94 · e.g. spotify_playlist.png @ x=49 y=749 w=504 h=66
    val title2 = TextStyle(fontSize = 20.sp, fontWeight = FontWeight.Bold, lineHeight = 24.sp) // 4 occurrences · 1/3 screens · confidence 0.93 · e.g. spotify_home.png @ x=48 y=1099 w=405 h=57
    val title3 = TextStyle(fontSize = 18.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.95 · e.g. spotify_home.png @ x=135 y=63 w=176 h=48
    val title4 = TextStyle(fontSize = 16.5.sp, fontWeight = FontWeight.Medium) // line height not measured: no multi-line text block; 9 occurrences · 3/3 screens · confidence 0.93 · e.g. spotify_home.png @ x=50 y=1713 w=358 h=37
    val title5 = TextStyle(fontSize = 16.5.sp, fontWeight = FontWeight.Bold, lineHeight = 22.sp) // 12 occurrences · 1/3 screens · confidence 0.94 · e.g. spotify_search.png @ x=75 y=672 w=125 h=37
    val body = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.Medium, lineHeight = 17.8.sp) // 10 occurrences · 2/3 screens · confidence 0.94 · e.g. spotify_playlist.png @ x=49 y=866 w=589 h=29
    val headline = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 7 occurrences · 3/3 screens · confidence 0.92 · e.g. spotify_home.png @ x=166 y=277 w=156 h=32
    val caption = TextStyle(fontSize = 11.5.sp, fontWeight = FontWeight.Medium, lineHeight = 15.2.sp) // 15 occurrences · 3/3 screens · confidence 0.94 · e.g. spotify_home.png @ x=98 y=795 w=946 h=30
}

val AppTypography = Typography(bodyLarge = AppText.body)
```

## 3. Spacing & Shapes

```kotlin
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.unit.dp

object Spacing {
    val margin = 16.dp // 10 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
    val cardPadding = 16.5.dp // 9 occurrences · 2/3 screens · confidence 0.88 · e.g. spotify_home.png @ x=96 y=666 w=444 h=96
    val gutter = 16.dp // 3 occurrences · 1/3 screens · confidence 0.85 · e.g. spotify_search.png @ x=48 y=957 w=1074 h=276
    val stackGap = 16.dp // 3 occurrences · 1/3 screens · confidence 0.81 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
    // not measured: list_row_height: no stacked hairlines with equal spacing
    // not measured: separator_thickness: no hairline found
    val grid = 4.dp // 9 occurrences · 3/3 screens · confidence 0.84 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
}

object Shapes {
    val rounded4 = RoundedCornerShape(4.dp) // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    val rounded6 = RoundedCornerShape(6.dp) // 4 occurrences · 2/3 screens · confidence 0.85 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
    val rounded85 = RoundedCornerShape(8.5.dp) // 2 occurrences · 1/3 screens · confidence 0.62 · e.g. spotify_search.png @ x=48 y=633 w=512 h=276
    val rounded145 = RoundedCornerShape(14.5.dp) // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
    val pill16 = RoundedCornerShape(16.dp) // 3 occurrences · 2/3 screens · confidence 0.73 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
    val rounded19 = RoundedCornerShape(19.dp) // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
    val pill28 = RoundedCornerShape(28.dp) // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=954 y=1119 w=168 h=168
}
```

## 4. Bars & Touch Targets

```kotlin
object Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    val navBarHeight = 56.dp // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
}

// touch target (button): 32 dp, meets_minimum: false — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
// touch target (button): 44 dp, meets_minimum: true — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
