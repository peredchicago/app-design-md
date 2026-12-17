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
    static let surface2 = Color(hex: 0xFFFFFF) // #FFFFFF — dark mode — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    static let surface3 = Color(hex: 0x000000) // #000000 — dark mode — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    static let other = Color(hex: 0x3B3B3B) // #3B3B3B — dark mode — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=0 y=0 w=1170 h=168
    static let chromatic = Color(hex: 0xE8115B) // #E8115B — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=633 w=513 h=276
    static let other2 = Color(hex: 0x777777) // #777777 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1929 w=513 h=276
    static let chromatic2 = Color(hex: 0x006450) // #006450 — dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=633 w=513 h=276
    static let chromatic3 = Color(hex: 0x8400E7) // #8400E7 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
    static let chromatic4 = Color(hex: 0x1E3264) // #1E3264 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=957 w=513 h=276
    static let chromatic5 = Color(hex: 0x608108) // #608108 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1605 w=513 h=276
    static let chromatic6 = Color(hex: 0x8C1932) // #8C1932 — dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
    static let accent = Color(hex: 0x1ED760) // #1ED760 — dark mode — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=97 y=666 w=442 h=96
    static let chromatic7 = Color(hex: 0x148A08) // #148A08 — dark mode — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=2253 w=513 h=69
    static let chromatic8 = Color(hex: 0x0D73EC) // #0D73EC — dark mode — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=2253 w=513 h=69
    static let other3 = Color(hex: 0x050505) // #050505 — dark mode — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
    static let other4 = Color(hex: 0xB3B3B3) // #B3B3B3 — dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
    static let other5 = Color(hex: 0x131515) // #131515 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=362 y=2420 w=20 h=12
    static let other6 = Color(hex: 0x2D2D2D) // #2D2D2D — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=118 y=970 w=31 h=16
    static let other7 = Color(hex: 0x100F0E) // #100F0E — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=169 y=2481 w=23 h=18
    static let other8 = Color(hex: 0x272727) // #272727 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=64 y=1048 w=20 h=19
    static let other9 = Color(hex: 0x26090B) // #26090B — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=643 y=1369 w=23 h=16
    static let other10 = Color(hex: 0x0F0907) // #0F0907 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
    static let other11 = Color(hex: 0x010C18) // #010C18 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
    static let other12 = Color(hex: 0xC5D6DE) // #C5D6DE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
    static let other13 = Color(hex: 0x212325) // #212325 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=376 y=2391 w=16 h=8
    static let other14 = Color(hex: 0x1F1619) // #1F1619 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1100 y=2079 w=15 h=13
    static let other15 = Color(hex: 0x1C1618) // #1C1618 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1158 y=2092 w=12 h=14
    static let other16 = Color(hex: 0x2D3033) // #2D3033 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=256 y=2356 w=16 h=12
    static let other17 = Color(hex: 0x0E1013) // #0E1013 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=910 y=2497 w=10 h=17
    static let other18 = Color(hex: 0x141519) // #141519 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=2403 w=14 h=15
    static let other19 = Color(hex: 0x343434) // #343434 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=285 y=876 w=12 h=14
    static let other20 = Color(hex: 0x29090C) // #29090C — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=661 y=1368 w=12 h=14
    static let other21 = Color(hex: 0x191923) // #191923 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=89 y=2355 w=17 h=16
    static let other22 = Color(hex: 0xF0F4FE) // #F0F4FE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=126 y=2090 w=15 h=15
    static let other23 = Color(hex: 0x232627) // #232627 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=355 y=2383 w=15 h=10
    static let other24 = Color(hex: 0x140C0A) // #140C0A — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=474 y=1658 w=12 h=12
    static let other25 = Color(hex: 0xCBDCE3) // #CBDCE3 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=100 y=2301 w=17 h=10
    static let other26 = Color(hex: 0x656565) // #656565 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=804 y=671 w=15 h=13
    static let textSecondary = Color(hex: 0x939393) // #939393 — dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
    static let other27 = Color(hex: 0xF1F1F1) // #F1F1F1 — dark mode — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. spotify_playlist.png @ x=244 y=1454 w=670 h=36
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
    static let margin: CGFloat = 16 // 10 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
    static let cardPadding: CGFloat = 16.5 // 9 occurrences · 2/3 screens · confidence 0.88 · e.g. spotify_home.png @ x=96 y=666 w=444 h=96
    static let gutter: CGFloat = 16 // 3 occurrences · 1/3 screens · confidence 0.85 · e.g. spotify_search.png @ x=48 y=957 w=1074 h=276
    static let stackGap: CGFloat = 16 // 3 occurrences · 1/3 screens · confidence 0.81 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
    // not measured: list_row_height: no stacked hairlines with equal spacing
    // not measured: separator_thickness: no hairline found
    static let grid: CGFloat = 4 // 9 occurrences · 3/3 screens · confidence 0.84 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
}

enum Radius {
    static let rounded4: CGFloat = 4 // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
    static let rounded6: CGFloat = 6 // 4 occurrences · 2/3 screens · confidence 0.85 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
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
