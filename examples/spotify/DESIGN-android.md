# Spotify (mobile web) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are CSS px used as dp (1 px ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFF121212) // #121212 — dark mode — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=0 y=0 w=1170 h=2322
    val surface = Color(0xFF2A2A2A) // #2A2A2A — dark mode — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=48 y=216 w=1074 h=798
    val surface2 = Color(0xFF1F1F1F) // #1F1F1F — dark mode — 3.4 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=1281 w=513 h=276
    val surface3 = Color(0xFFFFFFFF) // #FFFFFF — dark mode — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    val other = Color(0xFF000000) // #000000 — dark mode — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    val other2 = Color(0xFF3B3B3B) // #3B3B3B — dark mode — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=0 y=0 w=1170 h=168
    val chromatic = Color(0xFFE8115B) // #E8115B — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=633 w=513 h=276
    val other3 = Color(0xFF777777) // #777777 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1929 w=513 h=276
    val chromatic2 = Color(0xFF006450) // #006450 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=633 w=513 h=276
    val chromatic3 = Color(0xFF8400E7) // #8400E7 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
    val chromatic4 = Color(0xFF1E3264) // #1E3264 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=957 w=513 h=276
    val chromatic5 = Color(0xFF608108) // #608108 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1605 w=513 h=276
    val chromatic6 = Color(0xFF8C1932) // #8C1932 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
    val other4 = Color(0xFFDEDEDE) // #DEDEDE — dark mode — 0.7 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=658 y=216 w=161 h=283
    val accent = Color(0xFF1ED760) // #1ED760 — dark mode — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=97 y=666 w=442 h=96
    val chromatic7 = Color(0xFF148A08) // #148A08 — dark mode — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=2253 w=513 h=69
    val chromatic8 = Color(0xFF0D73EC) // #0D73EC — dark mode — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=2253 w=513 h=69
    val other5 = Color(0xFF31333B) // #31333B — dark mode — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=356 y=2147 w=148 h=175
    val icon = Color(0xFFEFEFEF) // #EFEFEF — dark mode — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1359 w=116 h=124
    val other6 = Color(0xFF0C0D11) // #0C0D11 — dark mode — 0.07 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2405 w=144 h=63
    val icon2 = Color(0xFFC1DCE6) // #C1DCE6 — dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=135 y=1848 w=57 h=75
    val icon3 = Color(0xFF050505) // #050505 — dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
    val other7 = Color(0xFFB3B3B3) // #B3B3B3 — dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
    val icon4 = Color(0xFF707070) // #707070 — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=661 y=623 w=102 h=61
    val icon5 = Color(0xFF031601) // #031601 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2383 w=48 h=20
    val icon6 = Color(0xFF031201) // #031201 — dark mode — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2399 w=14 h=19
    val icon7 = Color(0xFF414145) // #414145 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1018 y=2327 w=50 h=15
    val icon8 = Color(0xFF040106) // #040106 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1657 w=36 h=12
    val icon9 = Color(0xFF343434) // #343434 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=449 y=876 w=14 h=14
    val icon10 = Color(0xFF0F0907) // #0F0907 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
    val icon11 = Color(0xFF171821) // #171821 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=2355 w=20 h=20
    val icon12 = Color(0xFF010C18) // #010C18 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
    val icon13 = Color(0xFFC5D6DE) // #C5D6DE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
    val icon14 = Color(0xFF020F20) // #020F20 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2399 w=12 h=17
    val icon15 = Color(0xFF656565) // #656565 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=804 y=671 w=15 h=13
    val textSecondary = Color(0xFF939393) // #939393 — dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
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

// Font family: SF Pro (assumed) — iOS Safari system font assumed
// Letter spacing: not measured
object AppText {
    val largeTitle = TextStyle(fontSize = 24.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.79 · e.g. spotify_playlist.png @ x=49 y=749 w=504 h=66
    val title1 = TextStyle(fontSize = 20.sp, fontWeight = FontWeight.Bold, lineHeight = 24.sp) // 4 occurrences · 1/3 screens · confidence 0.78 · e.g. spotify_home.png @ x=48 y=1099 w=405 h=57
    val title2 = TextStyle(fontSize = 18.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.8 · e.g. spotify_home.png @ x=135 y=63 w=176 h=48
    val title3 = TextStyle(fontSize = 16.5.sp, fontWeight = FontWeight.Medium, lineHeight = 22.sp) // 21 occurrences · 3/3 screens · confidence 0.79 · e.g. spotify_search.png @ x=75 y=672 w=125 h=37
    val body = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.Medium, lineHeight = 17.8.sp) // 10 occurrences · 2/3 screens · confidence 0.79 · e.g. spotify_playlist.png @ x=49 y=866 w=589 h=29
    val headline = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 7 occurrences · 3/3 screens · confidence 0.77 · e.g. spotify_home.png @ x=166 y=277 w=156 h=32
    val subheadline = TextStyle(fontSize = 11.sp, fontWeight = FontWeight.Medium, lineHeight = 15.2.sp) // 15 occurrences · 3/3 screens · confidence 0.8 · e.g. spotify_home.png @ x=98 y=795 w=946 h=30
}

val AppTypography = Typography(bodyLarge = AppText.body)
```

## 3. Spacing & Shapes

```kotlin
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.unit.dp

object Spacing {
    val margin = 16.dp // 13 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1281 w=514 h=276
    val cardPadding = 9.dp // 12 occurrences · 1/3 screens · confidence 0.88 · e.g. spotify_search.png @ x=48 y=1605 w=514 h=276
    val gutter = 16.dp // 5 occurrences · 1/3 screens · confidence 0.95 · e.g. spotify_search.png @ x=48 y=1281 w=1075 h=276
    val stackGap = 16.dp // 8 occurrences · 1/3 screens · confidence 0.92 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
    // not measured: list_row_height: no stacked hairlines with equal spacing
    // not measured: separator_thickness: no hairline found
    // not measured: grid: fewer than 3 distinct spacing values to detect a grid
}

object Shapes {
    val rounded6 = RoundedCornerShape(6.dp) // 7 occurrences · 2/3 screens · confidence 0.86 · e.g. spotify_search.png @ x=48 y=1281 w=514 h=276
    // pill: use CircleShape / RoundedCornerShape(50) (fully rounded; 4 occurrences · 2/3 screens · confidence 0.84 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96)
    // 1: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=649 y=216 w=170 h=292)
    // 4: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132)
    // 8.5: observed, not confirmed (2 occurrences · 1/3 screens · confidence 0.62 · e.g. spotify_search.png @ x=48 y=633 w=512 h=276)
    // 14.5: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276)
    // 19: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276)
}
```

## 4. Bars & Touch Targets

```kotlin
object Bars {
    // not measured: status_bar_height: not applicable: web page capture (no system status bar)
    val navBarHeight = 56.dp // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
}

// touch target (button): 32 dp, meets_minimum: false — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
// touch target (button): 44 dp, meets_minimum: true — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
```

## 5. Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
