# Spotify (iOS) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are iOS points used as dp (1 pt ≈ 1 dp).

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
    val other6 = Color(0xFFEFEFEF) // #EFEFEF — dark mode — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1359 w=116 h=124
    val other7 = Color(0xFF0C0D11) // #0C0D11 — dark mode — 0.08 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2405 w=144 h=63
    val other8 = Color(0xFFC1DCE6) // #C1DCE6 — dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=135 y=1848 w=57 h=75
    val other9 = Color(0xFFF3F3F3) // #F3F3F3 — dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1463 w=135 h=40
    val other10 = Color(0xFF0B0C0D) // #0B0C0D — dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=351 y=2334 w=153 h=55
    val other11 = Color(0xFF050505) // #050505 — dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
    val other12 = Color(0xFF2E2E36) // #2E2E36 — dark mode — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=447 y=2058 w=57 h=116
    val other13 = Color(0xFF10150F) // #10150F — dark mode — 0.03 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1108 y=1380 w=62 h=106
    val other14 = Color(0xFF060708) // #060708 — dark mode — 0.03 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=412 y=2389 w=43 h=28
    val other15 = Color(0xFFC5DDE7) // #C5DDE7 — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=137 y=1812 w=55 h=59
    val other16 = Color(0xFFB3B3B3) // #B3B3B3 — dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
    val other17 = Color(0xFF707070) // #707070 — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=661 y=623 w=102 h=61
    val other18 = Color(0xFFECECEC) // #ECECEC — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=131 y=1359 w=61 h=72
    val other19 = Color(0xFF1B1B1B) // #1B1B1B — dark mode — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=207 y=1208 w=42 h=19
    val other20 = Color(0xFF181711) // #181711 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1066 y=1633 w=49 h=41
    val other21 = Color(0xFF686868) // #686868 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=767 y=622 w=52 h=57
    val other22 = Color(0xFF100F15) // #100F15 — dark mode — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2393 w=69 h=27
    val other23 = Color(0xFF1A1415) // #1A1415 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1123 y=2058 w=47 h=39
    val other24 = Color(0xFFF3FBFE) // #F3FBFE — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=134 y=2202 w=104 h=44
    val other25 = Color(0xFFD3DFE9) // #D3DFE9 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=168 y=2290 w=75 h=32
    val other26 = Color(0xFF181922) // #181922 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=92 y=2355 w=43 h=32
    val other27 = Color(0xFFE2EDF5) // #E2EDF5 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=174 y=2253 w=79 h=35
    val other28 = Color(0xFF130B0A) // #130B0A — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=453 y=1617 w=43 h=53
    val other29 = Color(0xFFF8FCFE) // #F8FCFE — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=121 y=2058 w=53 h=49
    val other30 = Color(0xFF031601) // #031601 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2383 w=48 h=20
    val other31 = Color(0xFF131516) // #131516 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=383 y=2420 w=40 h=12
    val other32 = Color(0xFFFCFDFF) // #FCFDFF — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=149 y=2058 w=29 h=43
    val other33 = Color(0xFFD5E1ED) // #D5E1ED — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=206 y=2296 w=51 h=23
    val other34 = Color(0xFF0E1012) // #0E1012 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=937 y=2497 w=34 h=17
    val other35 = Color(0xFFFBFBFB) // #FBFBFB — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=433 y=761 w=39 h=26
    val other36 = Color(0xFF031201) // #031201 — dark mode — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2399 w=14 h=19
    val other37 = Color(0xFFF1F8FD) // #F1F8FD — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=177 y=2230 w=83 h=32
    val other38 = Color(0xFF414145) // #414145 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1018 y=2327 w=50 h=15
    val other39 = Color(0xFFECF5FC) // #ECF5FC — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=175 y=2236 w=79 h=33
    val other40 = Color(0xFFCFDEE5) // #CFDEE5 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=69 y=2281 w=62 h=24
    val other41 = Color(0xFF6B6B6B) // #6B6B6B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=770 y=660 w=46 h=24
    val other42 = Color(0xFF131218) // #131218 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=61 y=2378 w=43 h=25
    val other43 = Color(0xFF030103) // #030103 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1664 w=39 h=22
    val other44 = Color(0xFF3B3C3F) // #3B3C3F — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1012 y=2340 w=44 h=14
    val other45 = Color(0xFF15141B) // #15141B — dark mode — 2 occurrences · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=68 y=2369 w=25 h=22
    val other46 = Color(0xFF1C1E1F) // #1C1E1F — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=378 y=2399 w=30 h=15
    val other47 = Color(0xFFDFEAF3) // #DFEAF3 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=175 y=2261 w=36 h=24
    val other48 = Color(0xFF2D2D2D) // #2D2D2D — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=118 y=970 w=31 h=16
    val other49 = Color(0xFF646464) // #646464 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=760 y=652 w=14 h=31
    val other50 = Color(0xFF26090B) // #26090B — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=643 y=1369 w=23 h=16
    val other51 = Color(0xFF040106) // #040106 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1657 w=36 h=12
    val other52 = Color(0xFF100F0E) // #100F0E — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=169 y=2481 w=23 h=18
    val other53 = Color(0xFF161819) // #161819 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=381 y=2412 w=37 h=12
    val other54 = Color(0xFF1C1618) // #1C1618 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1119 y=2074 w=18 h=23
    val other55 = Color(0xFFDCE7EF) // #DCE7EF — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=180 y=2277 w=32 h=17
    val other56 = Color(0xFF272727) // #272727 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=64 y=1048 w=20 h=19
    val other57 = Color(0xFF08090B) // #08090B — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=418 y=2374 w=31 h=11
    val other58 = Color(0xFF15161E) // #15161E — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=93 y=2379 w=24 h=16
    val other59 = Color(0xFF343434) // #343434 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=449 y=876 w=14 h=14
    val other60 = Color(0xFF0F0907) // #0F0907 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
    val other61 = Color(0xFFEBF1FE) // #EBF1FE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=116 y=2114 w=22 h=23
    val other62 = Color(0xFF160C0B) // #160C0B — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=447 y=1643 w=17 h=17
    val other63 = Color(0xFF13160F) // #13160F — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1105 y=1422 w=24 h=32
    val other64 = Color(0xFF1E080A) // #1E080A — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=592 y=1441 w=21 h=18
    val other65 = Color(0xFF21080B) // #21080B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=592 y=1450 w=24 h=23
    val other66 = Color(0xFF041901) // #041901 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=131 y=2377 w=32 h=10
    val other67 = Color(0xFF010C18) // #010C18 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
    val other68 = Color(0xFFC5D6DE) // #C5D6DE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
    val other69 = Color(0xFFE9E9E9) // #E9E9E9 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=143 y=1359 w=15 h=16
    val other70 = Color(0xFFF8F8F8) // #F8F8F8 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=433 y=750 w=9 h=15
    val other71 = Color(0xFF020F20) // #020F20 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2399 w=12 h=17
    val other72 = Color(0xFF2E0A0B) // #2E0A0B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=654 y=1531 w=20 h=16
    val other73 = Color(0xFF212325) // #212325 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=376 y=2391 w=16 h=8
    val other74 = Color(0xFF0D140D) // #0D140D — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1162 y=1416 w=8 h=27
    val other75 = Color(0xFF1F1619) // #1F1619 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1100 y=2079 w=15 h=13
    val other76 = Color(0xFFECEBE9) // #ECEBE9 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=2197 w=20 h=11
    val other77 = Color(0xFF021225) // #021225 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2391 w=12 h=12
    val other78 = Color(0xFF021328) // #021328 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2381 w=12 h=14
    val other79 = Color(0xFFE1E1E1) // #E1E1E1 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=480 y=302 w=9 h=16
    val other80 = Color(0xFF3E3E42) // #3E3E42 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1017 y=2338 w=33 h=6
    val other81 = Color(0xFF2D3033) // #2D3033 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=256 y=2356 w=16 h=12
    val other82 = Color(0xFF29090C) // #29090C — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=661 y=1368 w=12 h=14
    val other83 = Color(0xFF020E1C) // #020E1C — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2412 w=12 h=10
    val other84 = Color(0xFFF0F4FE) // #F0F4FE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=126 y=2090 w=15 h=15
    val other85 = Color(0xFF232627) // #232627 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=355 y=2383 w=15 h=10
    val other86 = Color(0xFFCBDCE3) // #CBDCE3 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=100 y=2301 w=17 h=10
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
    val margin = 16.dp // 13 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1281 w=514 h=276
    val cardPadding = 9.dp // 12 occurrences · 1/3 screens · confidence 0.88 · e.g. spotify_search.png @ x=48 y=1605 w=514 h=276
    val gutter = 16.dp // 5 occurrences · 1/3 screens · confidence 0.95 · e.g. spotify_search.png @ x=48 y=1281 w=1075 h=276
    val stackGap = 16.dp // 8 occurrences · 1/3 screens · confidence 0.92 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
    // not measured: list_row_height: no stacked hairlines with equal spacing
    // not measured: separator_thickness: no hairline found
    // not measured: grid: absent from tokens
}

object Shapes {
    val rounded1 = RoundedCornerShape(1.dp) // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=649 y=216 w=170 h=292
    val rounded4 = RoundedCornerShape(4.dp) // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    val rounded6 = RoundedCornerShape(6.dp) // 7 occurrences · 2/3 screens · confidence 0.86 · e.g. spotify_search.png @ x=48 y=1281 w=514 h=276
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
