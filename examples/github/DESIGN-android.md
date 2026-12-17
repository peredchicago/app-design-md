# GitHub (iOS) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are iOS points used as dp (1 pt ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFFFFFFFF) // #FFFFFF — light mode — 49 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=0 y=456 w=1170 h=2076
    val surface = Color(0xFFF6F8FA) // #F6F8FA — light mode — 12 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=0 y=159 w=1170 h=294
    val surface2 = Color(0xFF000000) // #000000 — light mode — 4.3 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=168 y=0 w=666 h=156
    val other = Color(0xFFDDF4FF) // #DDF4FF — light mode — 0.64 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=750 y=1191 w=336 h=78
    val chromatic = Color(0xFF1F883D) // #1F883D — light mode — 0.31 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=732 y=2190 w=267 h=90
    val separator = Color(0xFFD1D9E0) // #D1D9E0 — light mode — 0.27 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=51 y=2490 w=1068 h=3
    val other2 = Color(0xFFE6EAEF) // #E6EAEF — light mode — 0.21 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=204 y=1032 w=99 h=90
    val other3 = Color(0xFFDFE4E9) // #DFE4E9 — light mode — 0.11 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=48 y=753 w=1074 h=3
    val other4 = Color(0xFFF0F1F2) // #F0F1F2 — light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=909 y=2073 w=123 h=60
    val other5 = Color(0xFFE5E5E5) // #E5E5E5 — light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=0 y=357 w=1170 h=3
    val other6 = Color(0xFFDCE2E8) // #DCE2E8 — light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_issues.png @ x=84 y=1149 w=1011 h=3
    val accent = Color(0xFF0969DA) // #0969DA — light mode — 0.02 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_issues.png @ x=75 y=1152 w=9 h=331
    val textSecondary = Color(0xFF59636E) // #59636E — light mode — 0.01 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_issues.png @ x=934 y=697 w=46 h=46
    val chromatic2 = Color(0xFFFD8C73) // #FD8C73 — light mode — 0.01 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=219 y=450 w=243 h=6
    val other7 = Color(0xFF191F1B) // #191F1B — light mode — 3 occurrences · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=1167 y=0 w=3 h=159
    val chromatic3 = Color(0xFFF1E05A) // #F1E05A — light mode — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=496 y=2461 w=28 h=28
    val other8 = Color(0xFF25292E) // #25292E — light mode — 1 occurrence · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=81 y=558 w=6 h=42
    val textPrimary = Color(0xFF1F2328) // #1F2328 — light mode — 20 occurrences · 3/4 screens · confidence 0.7 · e.g. github_repo.png @ x=49 y=930 w=970 h=47
    val darkBackground = Color(0xFF0D1117) // #0D1117 — dark mode — 15 % of screen area · 1/4 screens · confidence 0.9 · e.g. github_repo_dark.png @ x=0 y=456 w=1170 h=2076
    val darkSurface = Color(0xFF010409) // #010409 — dark mode — 2.7 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=0 y=159 w=1170 h=294
    val darkSurface2 = Color(0xFF000000) // #000000 — dark mode — 1.4 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=168 y=0 w=666 h=156
    val darkSurface3 = Color(0xFF151B23) // #151B23 — dark mode — 1.2 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2334 w=1068 h=156
    val darkOther = Color(0xFF212830) // #212830 — dark mode — 0.64 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2190 w=312 h=90
    val darkOther2 = Color(0xFF111D2E) // #111D2E — dark mode — 0.6 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=750 y=1191 w=336 h=78
    val darkChromatic = Color(0xFF238636) // #238636 — dark mode — 0.16 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=732 y=2190 w=267 h=90
    val darkOther3 = Color(0xFF2F363E) // #2F363E — dark mode — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=840 y=621 w=123 h=54
    val darkSeparator = Color(0xFF3D444D) // #3D444D — dark mode — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2490 w=1068 h=3
    val darkOther4 = Color(0xFF191F1B) // #191F1B — dark mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=0 y=156 w=1167 h=3
    val darkOther5 = Color(0xFF15191F) // #15191F — dark mode — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=381 y=357 w=57 h=54
    val darkOther6 = Color(0xFFFFFFFF) // #FFFFFF — dark mode — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=50 y=46 w=68 h=64
    val darkTextSecondary = Color(0xFF9198A1) // #9198A1 — dark mode — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=891 y=2400 w=48 h=24
    val darkTextPrimary = Color(0xFFF0F6FC) // #F0F6FC — dark mode — 12 occurrences · 1/4 screens · confidence 0.5 · e.g. github_repo_dark.png @ x=48 y=930 w=971 h=47
    val darkAccent = Color(0xFF4493F8) // #4493F8 — dark mode — 8 occurrences · 1/4 screens · confidence 0.5 · e.g. github_repo_dark.png @ x=120 y=1108 w=465 h=42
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
    val title3 = TextStyle(fontSize = 18.sp, fontWeight = FontWeight.SemiBold, lineHeight = 27.sp) // 5 occurrences · 3/4 screens · confidence 0.94 · e.g. github_explore.png @ x=52 y=521 w=977 h=53
    val title2 = TextStyle(fontSize = 18.sp, fontWeight = FontWeight.Medium) // line height not measured: no multi-line text block; 3 occurrences · 3/4 screens · confidence 0.93 · e.g. github_repo.png @ x=903 y=63 w=36 h=39
    val title4 = TextStyle(fontSize = 16.sp, fontWeight = FontWeight.Normal, lineHeight = 24.sp) // 5 occurrences · 3/4 screens · confidence 0.94 · e.g. github_issues.png @ x=392 y=1673 w=390 h=37
    val title5 = TextStyle(fontSize = 16.sp, fontWeight = FontWeight.SemiBold, lineHeight = 24.sp) // 4 occurrences · 3/4 screens · confidence 0.94 · e.g. github_repo.png @ x=48 y=822 w=134 h=36
    val body = TextStyle(fontSize = 14.sp, fontWeight = FontWeight.Normal, lineHeight = 21.sp) // 43 occurrences · 4/4 screens · confidence 0.94 · e.g. github_repo.png @ x=122 y=1582 w=306 h=32
    val headline = TextStyle(fontSize = 14.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 13 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=73 y=370 w=97 h=32
    val caption = TextStyle(fontSize = 12.5.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 12 occurrences · 2/4 screens · confidence 0.94 · e.g. github_explore.png @ x=408 y=288 w=172 h=27
    val caption2 = TextStyle(fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 6 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=304 y=534 w=96 h=27
    val caption3 = TextStyle(fontSize = 11.5.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 17 occurrences · 3/4 screens · confidence 0.95 · e.g. github_repo.png @ x=88 y=1215 w=75 h=27
    val caption4 = TextStyle(fontSize = 10.5.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 1 occurrence · 1/4 screens · confidence 0.94 · e.g. github_explore.png @ x=99 y=1293 w=392 h=41
}

val AppTypography = Typography(bodyLarge = AppText.body)
```

## 3. Spacing & Shapes

```kotlin
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.unit.dp

object Spacing {
    val margin = 16.dp // 6 occurrences · 3/4 screens · confidence 0.88 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
    val cardPadding = 16.5.dp // 6 occurrences · 2/4 screens · confidence 0.84 · e.g. github_repo_dark.png @ x=741 y=1191 w=345 h=78
    val gutter = 8.dp // 4 occurrences · 2/4 screens · confidence 0.95 · e.g. github_repo.png @ x=47 y=608 w=599 h=89
    val stackGap = 8.dp // 8 occurrences · 2/4 screens · confidence 0.87 · e.g. github_repo.png @ x=48 y=1191 w=243 h=177
    // not measured: list_row_height: no stacked hairlines with equal spacing
    val separatorThickness = 1.dp // 23 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=195 y=453 w=975 h=3
    // not measured: grid: absent from tokens
}

object Shapes {
    val rounded65 = RoundedCornerShape(6.5.dp) // 9 occurrences · 3/4 screens · confidence 0.84 · e.g. github_repo.png @ x=47 y=2186 w=320 h=101
    val rounded95 = RoundedCornerShape(9.5.dp) // 1 occurrence · 1/4 screens · confidence 0.5 · e.g. github_issues.png @ x=996 y=671 w=103 h=98
    val rounded115 = RoundedCornerShape(11.5.dp) // 6 occurrences · 4/4 screens · confidence 0.83 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
    val pill13 = RoundedCornerShape(13.dp) // 14 occurrences · 2/4 screens · confidence 0.86 · e.g. github_repo.png @ x=48 y=1293 w=243 h=75
    val rounded145 = RoundedCornerShape(14.5.dp) // 2 occurrences · 2/4 screens · confidence 0.61 · e.g. github_repo.png @ x=47 y=2330 w=1076 h=169
    val rounded19 = RoundedCornerShape(19.dp) // 1 occurrence · 1/4 screens · confidence 0.5 · e.g. github_issues.png @ x=71 y=815 w=1028 h=343
}
```

## 4. Bars & Touch Targets

```kotlin
object Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    val navBarHeight = 52.dp // 1 occurrence · 1/4 screens · confidence 0.6 · e.g. github_repo_dark.png @ x=0 y=0 w=1170 h=159
    // not measured: tab_bar_height: not a tab bar: edge at 14 pt from the bottom is outside the plausible tab bar range 44-100 pt
}

// touch target (button): 32 dp, meets_minimum: false — 5 occurrences · 3/4 screens · confidence 0.86 · e.g. github_repo.png @ x=728 y=2186 w=275 h=98
// touch target (button): 28.5 dp, meets_minimum: false — 4 occurrences · 2/4 screens · confidence 0.85 · e.g. github_repo_dark.png @ x=47 y=608 w=251 h=86
// touch target (button): 52 dp, meets_minimum: true — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. github_repo.png @ x=837 y=0 w=165 h=156
// touch target (button): 56 dp, meets_minimum: true — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. github_repo.png @ x=47 y=2330 w=1076 h=169
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `github_repo.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_issues.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_repo_dark.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
