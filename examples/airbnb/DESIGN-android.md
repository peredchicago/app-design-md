# Airbnb (mobile web) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are CSS px used as dp (1 px ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFFFFFFFF) // #FFFFFF — light mode — 24 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
    val other = Color(0xFFFCFAFA) // #FCFAFA — light mode — 0.37 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=359 y=660 w=192 h=96
    val separator = Color(0xFFDCDCDC) // #DCDCDC — light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    val chromatic = Color(0xFF0073E5) // #0073E5 — light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
    val other2 = Color(0xFFECF8EE) // #ECF8EE — light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
    val other3 = Color(0xFFE5DAD3) // #E5DAD3 — light mode — 0.17 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=642 y=828 w=225 h=72
    val chromatic2 = Color(0xFFFF385C) // #FF385C — light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    val other4 = Color(0xFFDBC7C8) // #DBC7C8 — light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=254 y=618 w=159 h=39
    val icon = Color(0xFFCFBABB) // #CFBABB — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1015 y=633 w=58 h=61
    val icon2 = Color(0xFF353631) // #353631 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1038 y=2156 w=36 h=56
    val icon3 = Color(0xFFC8ACA1) // #C8ACA1 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=800 w=33 h=44
    val icon4 = Color(0xFFE6E5E2) // #E6E5E2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=202 y=828 w=21 h=31
    val icon5 = Color(0xFFB7BFBD) // #B7BFBD — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1007 y=1900 w=46 h=27
    val icon6 = Color(0xFFCEB8A0) // #CEB8A0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=516 y=1205 w=26 h=49
    val textPrimary = Color(0xFF222222) // #222222 — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
    val icon7 = Color(0xFF251807) // #251807 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1048 y=2264 w=26 h=41
    val icon8 = Color(0xFFC1BDB8) // #C1BDB8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
    val icon9 = Color(0xFFCDB3B2) // #CDB3B2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=589 y=727 w=16 h=19
    val icon10 = Color(0xFFE0BEB2) // #E0BEB2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
    val icon11 = Color(0xFF764B2B) // #764B2B — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1029 y=2114 w=23 h=22
    val icon12 = Color(0xFFC5C1B6) // #C5C1B6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=875 y=1981 w=26 h=15
    val icon13 = Color(0xFFA8A5A2) // #A8A5A2 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=134 y=1344 w=84 h=9
    val icon14 = Color(0xFFC8ACA9) // #C8ACA9 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
    val icon15 = Color(0xFF898578) // #898578 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=244 y=789 w=36 h=15
    val icon16 = Color(0xFFC0ACAB) // #C0ACAB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
    val icon17 = Color(0xFF31362F) // #31362F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1052 y=2145 w=22 h=15
    val icon18 = Color(0xFF837B5F) // #837B5F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=149 y=789 w=22 h=26
    val icon19 = Color(0xFFDBBEB8) // #DBBEB8 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=772 w=21 h=8
    val icon20 = Color(0xFF605E5A) // #605E5A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=961 y=1961 w=27 h=18
    val textSecondary = Color(0xFF6C6C6C) // #6C6C6C — light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
    val icon21 = Color(0xFF899096) // #899096 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
    val icon22 = Color(0xFFA69992) // #A69992 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=424 y=2114 w=23 h=21
    val icon23 = Color(0xFF44463E) // #44463E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1999 w=28 h=11
    val icon24 = Color(0xFFBDB5B0) // #BDB5B0 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=417 y=2022 w=14 h=20
    val icon25 = Color(0xFF474143) // #474143 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=879 y=2140 w=11 h=22
    val icon26 = Color(0xFF937E79) // #937E79 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
    val icon27 = Color(0xFF443531) // #443531 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=810 y=2066 w=15 h=24
    val icon28 = Color(0xFFAAA6A8) // #AAA6A8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=545 y=1873 w=23 h=14
    val icon29 = Color(0xFF6F615F) // #6F615F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=891 y=2019 w=13 h=20
    val icon30 = Color(0xFF4A3E33) // #4A3E33 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=719 y=2018 w=18 h=13
    val icon31 = Color(0xFFBCC4C8) // #BCC4C8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=472 y=1843 w=13 h=21
    val icon32 = Color(0xFFD8C3C0) // #D8C3C0 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=549 y=796 w=21 h=12
    val icon33 = Color(0xFF584741) // #584741 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=829 y=1998 w=12 h=22
    val icon34 = Color(0xFFAEA09A) // #AEA09A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=427 y=2086 w=16 h=13
    val icon35 = Color(0xFF4D484C) // #4D484C — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=2070 w=21 h=17
    val icon36 = Color(0xFFA58680) // #A58680 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=467 y=2142 w=7 h=20
    val icon37 = Color(0xFF5C5458) // #5C5458 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=922 y=2146 w=12 h=16
    val chromatic3 = Color(0xFF038026) // #038026 — light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
    val accent = Color(0xFFDA1249) // #DA1249 — light mode — 2 occurrences · 2/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=296 y=2470 w=108 h=29
    // not measured: surface: no neutral surface color above 1% of the pixels
    // not measured: text_tertiary: no text of this contrast found
    // not measured: on_accent: no text found on the accent color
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
    val title2 = TextStyle(fontSize = 18.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=79 y=677 w=717 h=52
    val title3 = TextStyle(fontSize = 16.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
    val body = TextStyle(fontSize = 14.sp, fontWeight = FontWeight.Medium) // line height not measured: no multi-line text block; 5 occurrences · 1/2 screens · confidence 0.74 · e.g. airbnb_home.png @ x=918 y=93 w=176 h=30
    val headline = TextStyle(fontSize = 14.5.sp, fontWeight = FontWeight.SemiBold, lineHeight = 21.sp) // 8 occurrences · 2/2 screens · confidence 0.78 · e.g. airbnb_search.png @ x=448 y=80 w=282 h=32
    val callout = TextStyle(fontSize = 13.sp, fontWeight = FontWeight.SemiBold, lineHeight = 16.sp) // 8 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=616 y=1291 w=402 h=37
    val subheadline = TextStyle(fontSize = 12.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 11 occurrences · 2/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=84 y=1347 w=383 h=28
    val footnote = TextStyle(fontSize = 11.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=141 y=851 w=226 h=26
    val caption1 = TextStyle(fontSize = 10.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 7 occurrences · 2/2 screens · confidence 0.8 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
}

val AppTypography = Typography(bodyLarge = AppText.body)
```

## 3. Spacing & Shapes

```kotlin
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.unit.dp

object Spacing {
    val margin = 28.5.dp // 6 occurrences · 2/2 screens · confidence 0.86 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
    val cardPadding = 11.5.dp // 1 occurrence · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
    // not measured: gutter: no side-by-side shapes
    // not measured: stack_gap: no stacked shapes
    // not measured: list_row_height: no stacked hairlines with equal spacing
    val separatorThickness = 1.dp // 6 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    // not measured: grid: fewer than 3 distinct spacing values to detect a grid
}

object Shapes {
    // 1: observed, not confirmed (1 occurrence · 1/2 screens · confidence 0.52 · e.g. airbnb_home.png @ x=208 y=824 w=103 h=79)
    // 7: observed, not confirmed (2 occurrences · 1/2 screens · confidence 0.64 · e.g. airbnb_home.png @ x=108 y=824 w=107 h=80)
    // 10: observed, not confirmed (1 occurrence · 1/2 screens · confidence 0.52 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120)
    // pill (capsule): observed, not confirmed (3 occurrences · 1/2 screens · confidence 0.76 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78)
    // not measured: no confirmed corner radius in tokens
}
```

## 4. Bars & Touch Targets

```kotlin
object Bars {
    // not measured: status_bar_height: not applicable: web page capture (no system status bar)
    val navBarHeight = 72.dp // 1 occurrence · 1/2 screens · confidence 0.6 · e.g. airbnb_home.png @ x=0 y=0 w=1170 h=219
    val tabBarHeight = 65.dp // 1 occurrence · 1/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=195
}

// not measured: touch targets: none in tokens
```

## 5. Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `airbnb_home.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `airbnb_search.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
