# Spotify (mobile web) — SwiftUI values, measured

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
    static let icon = Color(hex: 0xEFEFEF) // #EFEFEF — dark mode — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1359 w=116 h=124
    static let other6 = Color(hex: 0x0C0D11) // #0C0D11 — dark mode — 0.07 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2405 w=144 h=63
    static let icon2 = Color(hex: 0xC1DCE6) // #C1DCE6 — dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=135 y=1848 w=57 h=75
    static let icon3 = Color(hex: 0x050505) // #050505 — dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
    static let other7 = Color(hex: 0xB3B3B3) // #B3B3B3 — dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
    static let icon4 = Color(hex: 0x707070) // #707070 — dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=661 y=623 w=102 h=61
    static let icon5 = Color(hex: 0x031601) // #031601 — dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2383 w=48 h=20
    static let icon6 = Color(hex: 0x031201) // #031201 — dark mode — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2399 w=14 h=19
    static let icon7 = Color(hex: 0x414145) // #414145 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1018 y=2327 w=50 h=15
    static let icon8 = Color(hex: 0x040106) // #040106 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1657 w=36 h=12
    static let icon9 = Color(hex: 0x343434) // #343434 — dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=449 y=876 w=14 h=14
    static let icon10 = Color(hex: 0x0F0907) // #0F0907 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
    static let icon11 = Color(hex: 0x171821) // #171821 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=2355 w=20 h=20
    static let icon12 = Color(hex: 0x010C18) // #010C18 — dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
    static let icon13 = Color(hex: 0xC5D6DE) // #C5D6DE — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
    static let icon14 = Color(hex: 0x020F20) // #020F20 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2399 w=12 h=17
    static let icon15 = Color(hex: 0x656565) // #656565 — dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=804 y=671 w=15 h=13
    static let textSecondary = Color(hex: 0x939393) // #939393 — dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
    // not measured: separator: no hairline found
    // not measured: text_tertiary: no text of this contrast found
}
```

## 2. Typography

```swift
// Font family: SF Pro (assumed) — iOS Safari system font assumed
// Letter spacing: not measured
enum AppFont {
    /// large_title — 24 pt, weight 700 (2 occurrences · 2/3 screens · confidence 0.79 · e.g. spotify_playlist.png @ x=49 y=749 w=504 h=66)
    static let largeTitle = Font.system(size: 24, weight: .bold)
    // not measured: no multi-line text block (largeTitleLineSpacing)
    /// title_1 — 20 pt, weight 700 (4 occurrences · 1/3 screens · confidence 0.78 · e.g. spotify_home.png @ x=48 y=1099 w=405 h=57)
    static let title1 = Font.system(size: 20, weight: .bold)
    static let title1LineSpacing: CGFloat = 4 // line height 24 − size 20
    /// title_2 — 18 pt, weight 700 (2 occurrences · 2/3 screens · confidence 0.8 · e.g. spotify_home.png @ x=135 y=63 w=176 h=48)
    static let title2 = Font.system(size: 18, weight: .bold)
    // not measured: no multi-line text block (title2LineSpacing)
    /// title_3 — 16.5 pt, weight 500 (21 occurrences · 3/3 screens · confidence 0.79 · e.g. spotify_search.png @ x=75 y=672 w=125 h=37)
    static let title3 = Font.system(size: 16.5, weight: .medium)
    static let title3LineSpacing: CGFloat = 5.5 // line height 22 − size 16.5
    /// body — 13 pt, weight 500 (10 occurrences · 2/3 screens · confidence 0.79 · e.g. spotify_playlist.png @ x=49 y=866 w=589 h=29)
    static let body = Font.system(size: 13, weight: .medium)
    static let bodyLineSpacing: CGFloat = 4.8 // line height 17.8 − size 13
    /// headline — 13 pt, weight 700 (7 occurrences · 3/3 screens · confidence 0.77 · e.g. spotify_home.png @ x=166 y=277 w=156 h=32)
    static let headline = Font.system(size: 13, weight: .bold)
    // not measured: no multi-line text block (headlineLineSpacing)
    /// subheadline — 11 pt, weight 500 (15 occurrences · 3/3 screens · confidence 0.8 · e.g. spotify_home.png @ x=98 y=795 w=946 h=30)
    static let subheadline = Font.system(size: 11, weight: .medium)
    static let subheadlineLineSpacing: CGFloat = 4.2 // line height 15.2 − size 11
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
    // not measured: grid: fewer than 3 distinct spacing values to detect a grid
}

enum Radius {
    static let rounded6: CGFloat = 6 // 7 occurrences · 2/3 screens · confidence 0.86 · e.g. spotify_search.png @ x=48 y=1281 w=514 h=276
    // pill: use Capsule() (fully rounded; 4 occurrences · 2/3 screens · confidence 0.84 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96)
    // 1: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=649 y=216 w=170 h=292)
    // 4: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132)
    // 8.5: observed, not confirmed (2 occurrences · 1/3 screens · confidence 0.62 · e.g. spotify_search.png @ x=48 y=633 w=512 h=276)
    // 14.5: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276)
    // 19: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276)
}
```

## 4. Bars & Touch Targets

```swift
enum Bars {
    // not measured: status_bar_height: not applicable: web page capture (no system status bar)
    static let navBarHeight: CGFloat = 56 // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
    // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
}

// touch target (button): 32 pt, meets_minimum: false — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
// touch target (button): 44 pt, meets_minimum: true — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
```

## 5. Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
