# Airbnb (iOS) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are iOS points used as dp (1 pt ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFFFFFFFF) // #FFFFFF — light mode — 23 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
    val separator = Color(0xFFDCDCDC) // #DCDCDC — light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    val chromatic = Color(0xFF0073E5) // #0073E5 — light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
    val other = Color(0xFFECF8EE) // #ECF8EE — light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
    val chromatic2 = Color(0xFFFF385C) // #FF385C — light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    val other2 = Color(0xFFF2F2F2) // #F2F2F2 — light mode — 0.14 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1014 y=657 w=84 h=84
    val other3 = Color(0xFFEBEBEB) // #EBEBEB — light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=3
    val chromatic3 = Color(0xFFB19872) // #B19872 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=1123 w=41 h=47
    val other4 = Color(0xFF0F0A0C) // #0F0A0C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=83 y=2107 w=27 h=46
    val other5 = Color(0xFF9F9995) // #9F9995 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=274 y=2002 w=82 h=22
    val textPrimary = Color(0xFF222222) // #222222 — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
    val other6 = Color(0xFFE0BEB2) // #E0BEB2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
    val other7 = Color(0xFFC2AEAF) // #C2AEAF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=704 w=37 h=41
    val other8 = Color(0xFFFBFBFB) // #FBFBFB — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=92 y=2200 w=22 h=19
    val other9 = Color(0xFFA6C1D2) // #A6C1D2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=532 y=1701 w=31 h=36
    val other10 = Color(0xFFC1BDB8) // #C1BDB8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
    val chromatic4 = Color(0xFFB9632A) // #B9632A — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1058 y=1168 w=15 h=37
    val other11 = Color(0xFFF4F8FA) // #F4F8FA — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1145 y=1705 w=23 h=32
    val other12 = Color(0xFFF2F4F6) // #F2F4F6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1138 y=1737 w=32 h=21
    val other13 = Color(0xFF93807C) // #93807C — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=162 y=2056 w=33 h=15
    val other14 = Color(0xFFC8ACA9) // #C8ACA9 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
    val other15 = Color(0xFFC0ACAB) // #C0ACAB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
    val other16 = Color(0xFFE0CFD3) // #E0CFD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=446 y=859 w=19 h=24
    val other17 = Color(0xFFDBC6B1) // #DBC6B1 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=446 y=1086 w=22 h=10
    val other18 = Color(0xFFD9C1BF) // #D9C1BF — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=460 y=644 w=16 h=13
    val other19 = Color(0xFFBDBCB7) // #BDBCB7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=891 y=1959 w=33 h=11
    val other20 = Color(0xFF95928D) // #95928D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=357 y=1998 w=41 h=10
    val textSecondary = Color(0xFF6C6C6C) // #6C6C6C — light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
    val other21 = Color(0xFFAAA7A6) // #AAA7A6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=219 y=1338 w=38 h=8
    val other22 = Color(0xFF959DA0) // #959DA0 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=415 y=1904 w=29 h=12
    val other23 = Color(0xFFA18577) // #A18577 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=271 y=2069 w=34 h=9
    val other24 = Color(0xFF899096) // #899096 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
    val other25 = Color(0xFFBF9A8A) // #BF9A8A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=634 w=16 h=19
    val other26 = Color(0xFFCCB49D) // #CCB49D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=545 y=1102 w=16 h=17
    val other27 = Color(0xFFDBC8C2) // #DBC8C2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=536 y=839 w=14 h=10
    val other28 = Color(0xFFD9BBB9) // #D9BBB9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=550 y=766 w=35 h=9
    val other29 = Color(0xFFBBBBB3) // #BBBBB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=860 y=1965 w=20 h=14
    val other30 = Color(0xFFA0A5A9) // #A0A5A9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=382 y=1899 w=20 h=15
    val other31 = Color(0xFFCCB2B1) // #CCB2B1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=611 y=726 w=9 h=22
    val other32 = Color(0xFFD2B9BC) // #D2B9BC — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=530 y=751 w=17 h=14
    val other33 = Color(0xFFA9A6A3) // #A9A6A3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=253 y=1340 w=20 h=11
    val other34 = Color(0xFFB5AEAD) // #B5AEAD — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=200 y=1326 w=38 h=7
    val other35 = Color(0xFFD7BCB3) // #D7BCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=650 y=818 w=26 h=9
    val other36 = Color(0xFFE1DAD7) // #E1DAD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=607 y=1719 w=14 h=16
    val other37 = Color(0xFFCFAFA2) // #CFAFA2 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=979 w=13 h=19
    val other38 = Color(0xFFDCBEB6) // #DCBEB6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=450 y=618 w=24 h=8
    val other39 = Color(0xFF9C9A9B) // #9C9A9B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=418 y=1968 w=23 h=11
    val other40 = Color(0xFF979A9F) // #979A9F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=399 y=1920 w=19 h=11
    val other41 = Color(0xFF937E79) // #937E79 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
    val other42 = Color(0xFFA5A9AA) // #A5A9AA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=599 y=1928 w=18 h=10
    val other43 = Color(0xFFDDBCB3) // #DDBCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=981 w=19 h=9
    val other44 = Color(0xFFB9CCD3) // #B9CCD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=551 y=1811 w=16 h=15
    val other45 = Color(0xFFD8C4C3) // #D8C4C3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=213 y=619 w=19 h=12
    val other46 = Color(0xFFA18175) // #A18175 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=248 y=2068 w=20 h=12
    val other47 = Color(0xFFC3D1D4) // #C3D1D4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=330 y=1714 w=8 h=23
    val other48 = Color(0xFF8F7D7B) // #8F7D7B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=147 y=2055 w=18 h=12
    val other49 = Color(0xFFD4CDC8) // #D4CDC8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1059 y=1759 w=11 h=17
    val other50 = Color(0xFFC1D1DA) // #C1D1DA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=1735 w=23 h=8
    val other51 = Color(0xFFB0BCB8) // #B0BCB8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=772 y=1935 w=27 h=12
    val other52 = Color(0xFF867F6D) // #867F6D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=218 y=790 w=9 h=19
    val other53 = Color(0xFF949293) // #949293 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=279 y=1959 w=28 h=8
    val other54 = Color(0xFF9C9B97) // #9C9B97 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=404 y=1995 w=20 h=8
    val other55 = Color(0xFFD2B5B1) // #D2B5B1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=747 w=21 h=8
    val other56 = Color(0xFF9B9692) // #9B9692 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=321 y=2017 w=25 h=10
    val other57 = Color(0xFFE0CFD7) // #E0CFD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=439 y=858 w=10 h=19
    val other58 = Color(0xFF928889) // #928889 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=184 y=2023 w=14 h=11
    val other59 = Color(0xFF878B8E) // #878B8E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=115 y=1938 w=17 h=8
    val other60 = Color(0xFFCBD1C9) // #CBD1C9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=2092 w=24 h=7
    val other61 = Color(0xFFDFCCC6) // #DFCCC6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=535 y=851 w=15 h=9
    val other62 = Color(0xFFC3D4DE) // #C3D4DE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=392 y=1724 w=11 h=14
    val other63 = Color(0xFFC7ACA3) // #C7ACA3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=111 y=784 w=14 h=10
    val other64 = Color(0xFFEBE5E1) // #EBE5E1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1779 w=38 h=6
    val other65 = Color(0xFFC0A8A6) // #C0A8A6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=748 w=12 h=9
    val other66 = Color(0xFFFBF9F8) // #FBF9F8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=379 y=706 w=10 h=12
    val other67 = Color(0xFFC6A9A1) // #C6A9A1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=770 w=12 h=10
    val other68 = Color(0xFFDBD4CE) // #DBD4CE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1064 y=1707 w=18 h=10
    val other69 = Color(0xFFC5C2BB) // #C5C2BB — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=896 y=1972 w=23 h=7
    val other70 = Color(0xFF948781) // #948781 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=166 y=2030 w=15 h=12
    val other71 = Color(0xFF9CA09F) // #9CA09F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=443 y=1921 w=20 h=11
    val other72 = Color(0xFF999798) // #999798 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=406 y=1969 w=15 h=11
    val other73 = Color(0xFF9F9289) // #9F9289 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=297 y=2030 w=26 h=11
    val other74 = Color(0xFF91847E) // #91847E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2035 w=13 h=12
    val chromatic5 = Color(0xFF038026) // #038026 — light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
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

// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
object AppText {
    val title3 = TextStyle(fontSize = 18.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=79 y=677 w=717 h=52
    val title2 = TextStyle(fontSize = 16.5.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.92 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
    val headline = TextStyle(fontSize = 14.5.sp, fontWeight = FontWeight.SemiBold, lineHeight = 21.sp) // 8 occurrences · 2/2 screens · confidence 0.92 · e.g. airbnb_search.png @ x=448 y=80 w=282 h=32
    val body = TextStyle(fontSize = 14.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 6 occurrences · 1/2 screens · confidence 0.89 · e.g. airbnb_home.png @ x=918 y=93 w=176 h=30
    val footnote = TextStyle(fontSize = 13.5.sp, fontWeight = FontWeight.SemiBold, lineHeight = 16.sp) // 9 occurrences · 1/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=616 y=1291 w=402 h=37
    val caption = TextStyle(fontSize = 12.5.sp, fontWeight = FontWeight.Medium) // line height not measured: no multi-line text block; 9 occurrences · 2/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=84 y=1347 w=383 h=28
    val caption2 = TextStyle(fontSize = 12.5.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 1 occurrence · 1/2 screens · confidence 0.94 · e.g. airbnb_search.png @ x=390 y=135 w=396 h=35
    val caption3 = TextStyle(fontSize = 11.sp, fontWeight = FontWeight.SemiBold) // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=141 y=851 w=226 h=26
    val caption4 = TextStyle(fontSize = 10.sp, fontWeight = FontWeight.Bold) // line height not measured: no multi-line text block; 3 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
    val caption5 = TextStyle(fontSize = 10.sp, fontWeight = FontWeight.Normal) // line height not measured: no multi-line text block; 4 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=522 y=2470 w=125 h=23
}

val AppTypography = Typography(bodyLarge = AppText.body)
```

## 3. Spacing & Shapes

```kotlin
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.ui.unit.dp

object Spacing {
    val margin = 28.5.dp // 7 occurrences · 2/2 screens · confidence 0.86 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
    val cardPadding = 11.5.dp // 1 occurrence · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
    // not measured: gutter: no side-by-side shapes
    // not measured: stack_gap: no stacked shapes
    // not measured: list_row_height: no stacked hairlines with equal spacing
    val separatorThickness = 1.dp // 6 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    val grid = 4.dp // 5 occurrences · 2/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
}

object Shapes {
    val rounded10 = RoundedCornerShape(10.dp) // 1 occurrence · 1/2 screens · confidence 0.54 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    val pill14 = RoundedCornerShape(14.dp) // 3 occurrences · 1/2 screens · confidence 0.81 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
}
```

## 4. Bars & Touch Targets

```kotlin
object Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    val navBarHeight = 72.dp // 1 occurrence · 1/2 screens · confidence 0.6 · e.g. airbnb_home.png @ x=0 y=0 w=1170 h=219
    val tabBarHeight = 65.dp // 1 occurrence · 1/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=195 content height 31
}

// not measured: touch targets: none in tokens
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `airbnb_home.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `airbnb_search.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
