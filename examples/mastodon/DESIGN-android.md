# Mastodon (iOS) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are iOS points used as dp (1 pt ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFFFFFFFF) // #FFFFFF — light mode — 79 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=0 y=519 w=1170 h=1836
    val chromatic = Color(0xFF705DD6) // #705DD6 — light mode — 1.6 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=49 y=2181 w=928 h=120
    val separator = Color(0xFFE2DFF7) // #E2DFF7 — light mode — 0.69 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=0 y=1926 w=1170 h=3
    val other = Color(0xFFFEF7FF) // #FEF7FF — light mode — 0.43 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=440 y=389 w=289 h=127
    val other2 = Color(0xFFF6F6F7) // #F6F6F7 — light mode — 0.33 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=1002 y=2181 w=120 h=120
    val other3 = Color(0xFF000000) // #000000 — light mode — 0.33 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=195 y=1115 w=220 h=229
    val chromatic2 = Color(0xFF5F57F0) // #5F57F0 — light mode — 0.28 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=156 w=405 h=56
    val other4 = Color(0xFFCDD7E1) // #CDD7E1 — light mode — 0.19 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=206 y=208 w=197 h=160
    val other5 = Color(0xFFF3EAE1) // #F3EAE1 — light mode — 0.18 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=440 y=197 w=38 h=127
    val other6 = Color(0xFFF6F6FA) // #F6F6FA — light mode — 0.16 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=96 y=381 w=138 h=138
    val textSecondary = Color(0xFF64646B) // #64646B — light mode — 0.14 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=3
    val chromatic3 = Color(0xFF3E7F63) // #3E7F63 — light mode — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=232 w=92 h=69
    val other7 = Color(0xFF788062) // #788062 — light mode — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1046 y=364 w=85 h=72
    val chromatic4 = Color(0xFF5D50E9) // #5D50E9 — light mode — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1066 y=255 w=104 h=80
    val other8 = Color(0xFFF4F2FC) // #F4F2FC — light mode — 0.11 % of screen area · 2/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=1029 y=1707 w=60 h=36
    val chromatic5 = Color(0xFF5E54EE) // #5E54EE — light mode — 0.09 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=198 w=230 h=69
    val other9 = Color(0xFF6A6A6A) // #6A6A6A — light mode — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=215 y=1317 w=187 h=26
    val other10 = Color(0xFFFAFAFB) // #FAFAFB — light mode — 0.03 % of screen area · 2/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=759 y=156 w=13 h=360
    val chromatic6 = Color(0xFF5C905D) // #5C905D — light mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=468 w=58 h=48
    val chromatic7 = Color(0xFF5C4DE6) // #5C4DE6 — light mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1094 y=323 w=46 h=47
    val accent = Color(0xFF47309C) // #47309C — light mode — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=137 y=483 w=116 h=9
    val other11 = Color(0xFF7B574A) // #7B574A — light mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1077 y=440 w=22 h=44
    val textPrimary = Color(0xFF21212C) // #21212C — light mode — 4 occurrences · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=345 y=648 w=18 h=36
    val other12 = Color(0xFF4D4D56) // #4D4D56 — light mode — 2 occurrences · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=757 y=1997 w=11 h=12
    val other13 = Color(0xFF6F7073) // #6F7073 — light mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=631 y=1997 w=13 h=15
    val other14 = Color(0xFF434343) // #434343 — light mode — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=950 y=1379 w=122 h=36
    val other15 = Color(0xFF333333) // #333333 — light mode — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=369 y=1018 w=101 h=34
    val other16 = Color(0xFF3C3C3C) // #3C3C3C — light mode — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=970 y=941 w=92 h=44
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

// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
object AppText {
    val title3 = TextStyle(fontSize = 18.5.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 6 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_explore.png @ x=491 y=63 w=191 h=51
    val body = TextStyle(fontSize = 16.sp, fontWeight = FontWeight.Normal, lineHeight = 20.sp) // 17 occurrences · 3/3 screens · confidence 0.93 · e.g. mastodon_profile.png @ x=50 y=974 w=924 h=44
    val headline = TextStyle(fontSize = 15.5.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 8 occurrences · 3/3 screens · confidence 0.94 · e.g. mastodon_tags.png @ x=48 y=1582 w=386 h=41
    val subheadline = TextStyle(fontSize = 14.5.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 25 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_profile.png @ x=75 y=1710 w=329 h=38
    val footnote = TextStyle(fontSize = 13.5.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 21 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_profile.png @ x=51 y=821 w=171 h=28
    val caption = TextStyle(fontSize = 12.5.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 3 occurrences · 3/3 screens · confidence 0.93 · e.g. mastodon_explore.png @ x=50 y=2469 w=424 h=34
    val caption2 = TextStyle(fontSize = 8.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 2 occurrences · 1/3 screens · confidence 0.87 · e.g. mastodon_explore.png @ x=369 y=1018 w=101 h=34
}

val AppTypography = Typography(bodyLarge = AppText.body)
```

## 3. Spacing & Shapes

```kotlin
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.unit.dp

object Spacing {
    val margin = 16.5.dp // 34 occurrences · 3/3 screens · confidence 0.89 · e.g. mastodon_profile.png @ x=48 y=1028 w=595 h=44
    // not measured: card_padding: no text inside a shape
    val gutter = 8.dp // 1 occurrence · 1/3 screens · confidence 0.65 · e.g. mastodon_profile.png @ x=48 y=2181 w=1074 h=120
    val stackGap = 6.5.dp // 1 occurrence · 1/3 screens · confidence 0.57 · e.g. mastodon_profile.png @ x=1046 y=266 w=124 h=170
    val listRowHeight = 69.dp // 7 occurrences · 1/3 screens · confidence 0.89 · e.g. mastodon_tags.png @ x=0 y=696 w=1170 h=210
    val separatorThickness = 1.dp // 24 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=3
    // not measured: grid: absent from tokens
}

object Shapes {
    val pill16 = RoundedCornerShape(16.dp) // 3 occurrences · 3/3 screens · confidence 0.79 · e.g. mastodon_explore.png @ x=777 y=2397 w=225 h=96
    val pill20 = RoundedCornerShape(20.dp) // 2 occurrences · 1/3 screens · confidence 0.66 · e.g. mastodon_profile.png @ x=1002 y=2181 w=120 h=120
}
```

## 4. Bars & Touch Targets

```kotlin
object Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    // not measured: nav_bar_height: no full-width hairline or bar region in the top quarter
    val tabBarHeight = 59.dp // 1 occurrence · 1/3 screens · confidence 0.8 · e.g. mastodon_profile.png @ x=0 y=2355 w=1170 h=177 content height 25
}

// touch target (button): 40 dp, meets_minimum: false — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. mastodon_profile.png @ x=48 y=2181 w=930 h=120
// touch target (list_row): 69 dp, meets_minimum: true — 7 occurrences · 1/3 screens · confidence 0.88 · e.g. mastodon_tags.png @ x=0 y=696 w=1170 h=210
// touch target (list_row): 49 dp, meets_minimum: true — 3 occurrences · 1/3 screens · confidence 0.73 · e.g. mastodon_profile.png @ x=65 y=1626 w=497 h=150
// touch target (list_row): 38 dp, meets_minimum: false — 2 occurrences · 2/3 screens · confidence 0.62 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=117
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `mastodon_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_profile.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_tags.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
