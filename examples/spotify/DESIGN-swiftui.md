# Spotify (iOS) — SwiftUI values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, never a made-up number.

## 1. Color Tokens

```swift
import SwiftUI

extension Color {
    init(hex: UInt32, opacity: Double = 1) {
        self.init(.sRGB,
                  red: Double((hex >> 16) & 0xFF) / 255,
                  green: Double((hex >> 8) & 0xFF) / 255,
                  blue: Double(hex & 0xFF) / 255,
                  opacity: opacity)
    }

    static let background = Color(hex: 0x121212) // #121212 — dark mode — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=0 y=0 w=1170 h=2322
    static let surface = Color(hex: 0x2A2A2A) // #2A2A2A — dark mode — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=48 y=216 w=1074 h=798
    static let surface2 = Color(hex: 0x1F1F1F) // #1F1F1F — dark mode — 3.4 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=1281 w=513 h=276
    static let surface3 = Color(hex: 0xFFFFFF) // #FFFFFF — dark mode — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    static let other = Color(hex: 0x000000) // #000000 — dark mode — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    static let other2 = Color(hex: 0x3B3B3B) // #3B3B3B — dark mode — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=0 y=0 w=1170 h=168
    static let chromatic = Color(hex: 0xE8115B) // #E8115B — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=633 w=513 h=276
    static let other3 = Color(hex: 0x777777) // #777777 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1929 w=513 h=276
    static let chromatic2 = Color(hex: 0x006450) // #006450 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=633 w=513 h=276
    static let chromatic3 = Color(hex: 0x8400E7) // #8400E7 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
    static let chromatic4 = Color(hex: 0x1E3264) // #1E3264 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=957 w=513 h=276
    static let chromatic5 = Color(hex: 0x608108) // #608108 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1605 w=513 h=276
    static let chromatic6 = Color(hex: 0x8C1932) // #8C1932 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
    static let other4 = Color(hex: 0xDEDEDE) // #DEDEDE — dark mode — 0.7 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=658 y=216 w=161 h=283
    static let accent = Color(hex: 0x1ED760) // #1ED760 — dark mode — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=97 y=666 w=442 h=96
    static let chromatic7 = Color(hex: 0x148A08) // #148A08 — dark mode — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=2253 w=513 h=69
    static let chromatic8 = Color(hex: 0x0D73EC) // #0D73EC — dark mode — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=2253 w=513 h=69
    static let other5 = Color(hex: 0x31333B) // #31333B — dark mode — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=356 y=2147 w=148 h=175
    static let other6 = Color(hex: 0xEFEFEF) // #EFEFEF — dark mode — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1359 w=116 h=124
    static let other7 = Color(hex: 0x0C0D11) // #0C0D11 — dark mode — 0.08 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2405 w=144 h=63
    static let other8 = Color(hex: 0xC1DCE6) // #C1DCE6 — dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=135 y=1848 w=57 h=75
    static let other9 = Color(hex: 0xF3F3F3) // #F3F3F3 — dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1463 w=135 h=40
    static let other10 = Color(hex: 0x0B0C0D) // #0B0C0D — dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=351 y=2334 w=153 h=55
    static let other11 = Color(hex: 0x050505) // #050505 — dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
    static let other12 = Color(hex: 0x2E2E36) // #2E2E36 — dark mode — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=447 y=2058 w=57 h=116
    static let other13 = Color(hex: 0x10150F) // #10150F — dark mode — 0.03 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1108 y=1380 w=62 h=106
    static let other14 = Color(hex: 0x060708) // #060708 — dark mode — 0.03 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=412 y=2389 w=43 h=28
    static let other15 = Color(hex: 0xC5DDE7) // #C5DDE7 — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=137 y=1812 w=55 h=59
    static let other16 = Color(hex: 0xB3B3B3) // #B3B3B3 — dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
    static let other17 = Color(hex: 0x707070) // #707070 — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=661 y=623 w=102 h=61
    static let other18 = Color(hex: 0xECECEC) // #ECECEC — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=131 y=1359 w=61 h=72
    static let other19 = Color(hex: 0x1B1B1B) // #1B1B1B — dark mode — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=207 y=1208 w=42 h=19
    static let other20 = Color(hex: 0x181711) // #181711 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1066 y=1633 w=49 h=41
    static let other21 = Color(hex: 0x686868) // #686868 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=767 y=622 w=52 h=57
    static let other22 = Color(hex: 0x100F15) // #100F15 — dark mode — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2393 w=69 h=27
    static let other23 = Color(hex: 0x1A1415) // #1A1415 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1123 y=2058 w=47 h=39
    static let other24 = Color(hex: 0xF3FBFE) // #F3FBFE — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=134 y=2202 w=104 h=44
    static let other25 = Color(hex: 0xD3DFE9) // #D3DFE9 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=168 y=2290 w=75 h=32
    static let other26 = Color(hex: 0x181922) // #181922 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=92 y=2355 w=43 h=32
    static let other27 = Color(hex: 0xE2EDF5) // #E2EDF5 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=174 y=2253 w=79 h=35
    static let other28 = Color(hex: 0x130B0A) // #130B0A — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=453 y=1617 w=43 h=53
    static let other29 = Color(hex: 0xF8FCFE) // #F8FCFE — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=121 y=2058 w=53 h=49
    static let other30 = Color(hex: 0x031601) // #031601 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2383 w=48 h=20
    static let other31 = Color(hex: 0x131516) // #131516 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=383 y=2420 w=40 h=12
    static let other32 = Color(hex: 0xFCFDFF) // #FCFDFF — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=149 y=2058 w=29 h=43
    static let other33 = Color(hex: 0xD5E1ED) // #D5E1ED — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=206 y=2296 w=51 h=23
    static let other34 = Color(hex: 0x0E1012) // #0E1012 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=937 y=2497 w=34 h=17
    static let other35 = Color(hex: 0xFBFBFB) // #FBFBFB — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=433 y=761 w=39 h=26
    static let other36 = Color(hex: 0x031201) // #031201 — dark mode — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2399 w=14 h=19
    static let other37 = Color(hex: 0xF1F8FD) // #F1F8FD — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=177 y=2230 w=83 h=32
    static let other38 = Color(hex: 0x414145) // #414145 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1018 y=2327 w=50 h=15
    static let other39 = Color(hex: 0xECF5FC) // #ECF5FC — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=175 y=2236 w=79 h=33
    static let other40 = Color(hex: 0xCFDEE5) // #CFDEE5 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=69 y=2281 w=62 h=24
    static let other41 = Color(hex: 0x6B6B6B) // #6B6B6B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=770 y=660 w=46 h=24
    static let other42 = Color(hex: 0x131218) // #131218 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=61 y=2378 w=43 h=25
    static let other43 = Color(hex: 0x030103) // #030103 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1664 w=39 h=22
    static let other44 = Color(hex: 0x3B3C3F) // #3B3C3F — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1012 y=2340 w=44 h=14
    static let other45 = Color(hex: 0x15141B) // #15141B — dark mode — 2 occurrences · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=68 y=2369 w=25 h=22
    static let other46 = Color(hex: 0x1C1E1F) // #1C1E1F — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=378 y=2399 w=30 h=15
    static let other47 = Color(hex: 0xDFEAF3) // #DFEAF3 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=175 y=2261 w=36 h=24
    static let other48 = Color(hex: 0x2D2D2D) // #2D2D2D — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=118 y=970 w=31 h=16
    static let other49 = Color(hex: 0x646464) // #646464 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=760 y=652 w=14 h=31
    static let other50 = Color(hex: 0x26090B) // #26090B — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=643 y=1369 w=23 h=16
    static let other51 = Color(hex: 0x040106) // #040106 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1657 w=36 h=12
    static let other52 = Color(hex: 0x100F0E) // #100F0E — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=169 y=2481 w=23 h=18
    static let other53 = Color(hex: 0x161819) // #161819 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=381 y=2412 w=37 h=12
    static let other54 = Color(hex: 0x1C1618) // #1C1618 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1119 y=2074 w=18 h=23
    static let other55 = Color(hex: 0xDCE7EF) // #DCE7EF — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=180 y=2277 w=32 h=17
    static let other56 = Color(hex: 0x272727) // #272727 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=64 y=1048 w=20 h=19
    static let other57 = Color(hex: 0x08090B) // #08090B — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=418 y=2374 w=31 h=11
    static let other58 = Color(hex: 0x15161E) // #15161E — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=93 y=2379 w=24 h=16
    static let other59 = Color(hex: 0x343434) // #343434 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=449 y=876 w=14 h=14
    static let other60 = Color(hex: 0x0F0907) // #0F0907 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
    static let other61 = Color(hex: 0xEBF1FE) // #EBF1FE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=116 y=2114 w=22 h=23
    static let other62 = Color(hex: 0x160C0B) // #160C0B — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=447 y=1643 w=17 h=17
    static let other63 = Color(hex: 0x13160F) // #13160F — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1105 y=1422 w=24 h=32
    static let other64 = Color(hex: 0x1E080A) // #1E080A — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=592 y=1441 w=21 h=18
    static let other65 = Color(hex: 0x21080B) // #21080B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=592 y=1450 w=24 h=23
    static let other66 = Color(hex: 0x041901) // #041901 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=131 y=2377 w=32 h=10
    static let other67 = Color(hex: 0x010C18) // #010C18 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
    static let other68 = Color(hex: 0xC5D6DE) // #C5D6DE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
    static let other69 = Color(hex: 0xE9E9E9) // #E9E9E9 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=143 y=1359 w=15 h=16
    static let other70 = Color(hex: 0xF8F8F8) // #F8F8F8 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=433 y=750 w=9 h=15
    static let other71 = Color(hex: 0x020F20) // #020F20 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2399 w=12 h=17
    static let other72 = Color(hex: 0x2E0A0B) // #2E0A0B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=654 y=1531 w=20 h=16
    static let other73 = Color(hex: 0x212325) // #212325 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=376 y=2391 w=16 h=8
    static let other74 = Color(hex: 0x0D140D) // #0D140D — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1162 y=1416 w=8 h=27
    static let other75 = Color(hex: 0x1F1619) // #1F1619 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1100 y=2079 w=15 h=13
    static let other76 = Color(hex: 0xECEBE9) // #ECEBE9 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=2197 w=20 h=11
    static let other77 = Color(hex: 0x021225) // #021225 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2391 w=12 h=12
    static let other78 = Color(hex: 0x021328) // #021328 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2381 w=12 h=14
    static let other79 = Color(hex: 0xE1E1E1) // #E1E1E1 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=480 y=302 w=9 h=16
    static let other80 = Color(hex: 0x3E3E42) // #3E3E42 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1017 y=2338 w=33 h=6
    static let other81 = Color(hex: 0x2D3033) // #2D3033 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=256 y=2356 w=16 h=12
    static let other82 = Color(hex: 0x29090C) // #29090C — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=661 y=1368 w=12 h=14
    static let other83 = Color(hex: 0x020E1C) // #020E1C — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2412 w=12 h=10
    static let other84 = Color(hex: 0xF0F4FE) // #F0F4FE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=126 y=2090 w=15 h=15
    static let other85 = Color(hex: 0x232627) // #232627 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=355 y=2383 w=15 h=10
    static let other86 = Color(hex: 0xCBDCE3) // #CBDCE3 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=100 y=2301 w=17 h=10
    static let textSecondary = Color(hex: 0x939393) // #939393 — dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
    // not measured: separator: no hairline found
    // not measured: text_tertiary: no text of this contrast found
}
```

## 2. Typography

```swift
// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
enum AppFont {
    /// title — 24 pt, weight 700 (2 occurrences · 2/3 screens · confidence 0.94 · e.g. spotify_playlist.png @ x=49 y=749 w=504 h=66)
    static let title = Font.system(size: 24, weight: .bold)
    // not measured: no multi-line text block (titleLineSpacing)
    /// title_2 — 20 pt, weight 700 (4 occurrences · 1/3 screens · confidence 0.93 · e.g. spotify_home.png @ x=48 y=1099 w=405 h=57)
    static let title2 = Font.system(size: 20, weight: .bold)
    static let title2LineSpacing: CGFloat = 4 // line height 24 − size 20
    /// title_3 — 18 pt, weight 700 (2 occurrences · 2/3 screens · confidence 0.95 · e.g. spotify_home.png @ x=135 y=63 w=176 h=48)
    static let title3 = Font.system(size: 18, weight: .bold)
    // not measured: no multi-line text block (title3LineSpacing)
    /// title_4 — 16.5 pt, weight 500 (9 occurrences · 3/3 screens · confidence 0.93 · e.g. spotify_home.png @ x=50 y=1713 w=358 h=37)
    static let title4 = Font.system(size: 16.5, weight: .medium)
    // not measured: no multi-line text block (title4LineSpacing)
    /// title_5 — 16.5 pt, weight 700 (12 occurrences · 1/3 screens · confidence 0.94 · e.g. spotify_search.png @ x=75 y=672 w=125 h=37)
    static let title5 = Font.system(size: 16.5, weight: .bold)
    static let title5LineSpacing: CGFloat = 5.5 // line height 22 − size 16.5
    /// body — 13 pt, weight 500 (10 occurrences · 2/3 screens · confidence 0.94 · e.g. spotify_playlist.png @ x=49 y=866 w=589 h=29)
    static let body = Font.system(size: 13, weight: .medium)
    static let bodyLineSpacing: CGFloat = 4.8 // line height 17.8 − size 13
    /// headline — 13 pt, weight 700 (7 occurrences · 3/3 screens · confidence 0.92 · e.g. spotify_home.png @ x=166 y=277 w=156 h=32)
    static let headline = Font.system(size: 13, weight: .bold)
    // not measured: no multi-line text block (headlineLineSpacing)
    /// caption — 11.5 pt, weight 500 (15 occurrences · 3/3 screens · confidence 0.94 · e.g. spotify_home.png @ x=98 y=795 w=946 h=30)
    static let caption = Font.system(size: 11.5, weight: .medium)
    static let captionLineSpacing: CGFloat = 3.7 // line height 15.2 − size 11.5
}
```

## 3. Spacing & Radii

```swift
enum Spacing {
    static let margin: CGFloat = 16 // 13 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1281 w=514 h=276
    static let cardPadding: CGFloat = 9 // 12 occurrences · 1/3 screens · confidence 0.88 · e.g. spotify_search.png @ x=48 y=1605 w=514 h=276
    static let gutter: CGFloat = 16 // 5 occurrences · 1/3 screens · confidence 0.95 · e.g. spotify_search.png @ x=48 y=1281 w=1075 h=276
    static let stackGap: CGFloat = 16 // 8 occurrences · 1/3 screens · confidence 0.92 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
    // not measured: list_row_height: no stacked hairlines with equal spacing
    // not measured: separator_thickness: no hairline found
    // not measured: grid: absent from tokens
}

enum Radius {
    static let rounded1: CGFloat = 1 // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=649 y=216 w=170 h=292
    static let rounded4: CGFloat = 4 // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    static let rounded6: CGFloat = 6 // 7 occurrences · 2/3 screens · confidence 0.86 · e.g. spotify_search.png @ x=48 y=1281 w=514 h=276
    static let rounded85: CGFloat = 8.5 // 2 occurrences · 1/3 screens · confidence 0.62 · e.g. spotify_search.png @ x=48 y=633 w=512 h=276
    static let rounded145: CGFloat = 14.5 // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
    static let pill16: CGFloat = 16 // 3 occurrences · 2/3 screens · confidence 0.73 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
    static let rounded19: CGFloat = 19 // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
    static let pill28: CGFloat = 28 // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=954 y=1119 w=168 h=168
}
```

## 4. Bars & Touch Targets

```swift
enum Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    static let navBarHeight: CGFloat = 56 // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
}

// touch target (button): 32 pt, meets_minimum: false — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
// touch target (button): 44 pt, meets_minimum: true — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
