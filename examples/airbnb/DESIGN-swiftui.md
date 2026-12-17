# Airbnb (mobile web) — SwiftUI values, measured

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

    static let background = Color(hex: 0xFFFFFF) // #FFFFFF — light mode — 24 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
    static let other = Color(hex: 0xFCFAFA) // #FCFAFA — light mode — 0.37 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=359 y=660 w=192 h=96
    static let separator = Color(hex: 0xDCDCDC) // #DCDCDC — light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    static let chromatic = Color(hex: 0x0073E5) // #0073E5 — light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
    static let other2 = Color(hex: 0xECF8EE) // #ECF8EE — light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
    static let other3 = Color(hex: 0xE5DAD3) // #E5DAD3 — light mode — 0.17 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=642 y=828 w=225 h=72
    static let chromatic2 = Color(hex: 0xFF385C) // #FF385C — light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    static let other4 = Color(hex: 0xDBC7C8) // #DBC7C8 — light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=254 y=618 w=159 h=39
    static let icon = Color(hex: 0xCFBABB) // #CFBABB — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1015 y=633 w=58 h=61
    static let icon2 = Color(hex: 0x353631) // #353631 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1038 y=2156 w=36 h=56
    static let icon3 = Color(hex: 0xC8ACA1) // #C8ACA1 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=800 w=33 h=44
    static let icon4 = Color(hex: 0xE6E5E2) // #E6E5E2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=202 y=828 w=21 h=31
    static let icon5 = Color(hex: 0xB7BFBD) // #B7BFBD — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1007 y=1900 w=46 h=27
    static let icon6 = Color(hex: 0xCEB8A0) // #CEB8A0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=516 y=1205 w=26 h=49
    static let textPrimary = Color(hex: 0x222222) // #222222 — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
    static let icon7 = Color(hex: 0x251807) // #251807 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1048 y=2264 w=26 h=41
    static let icon8 = Color(hex: 0xC1BDB8) // #C1BDB8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
    static let icon9 = Color(hex: 0xCDB3B2) // #CDB3B2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=589 y=727 w=16 h=19
    static let icon10 = Color(hex: 0xE0BEB2) // #E0BEB2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
    static let icon11 = Color(hex: 0x764B2B) // #764B2B — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1029 y=2114 w=23 h=22
    static let icon12 = Color(hex: 0xC5C1B6) // #C5C1B6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=875 y=1981 w=26 h=15
    static let icon13 = Color(hex: 0xA8A5A2) // #A8A5A2 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=134 y=1344 w=84 h=9
    static let icon14 = Color(hex: 0xC8ACA9) // #C8ACA9 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
    static let icon15 = Color(hex: 0x898578) // #898578 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=244 y=789 w=36 h=15
    static let icon16 = Color(hex: 0xC0ACAB) // #C0ACAB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
    static let icon17 = Color(hex: 0x31362F) // #31362F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1052 y=2145 w=22 h=15
    static let icon18 = Color(hex: 0x837B5F) // #837B5F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=149 y=789 w=22 h=26
    static let icon19 = Color(hex: 0xDBBEB8) // #DBBEB8 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=772 w=21 h=8
    static let icon20 = Color(hex: 0x605E5A) // #605E5A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=961 y=1961 w=27 h=18
    static let textSecondary = Color(hex: 0x6C6C6C) // #6C6C6C — light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
    static let icon21 = Color(hex: 0x899096) // #899096 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
    static let icon22 = Color(hex: 0xA69992) // #A69992 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=424 y=2114 w=23 h=21
    static let icon23 = Color(hex: 0x44463E) // #44463E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1999 w=28 h=11
    static let icon24 = Color(hex: 0xBDB5B0) // #BDB5B0 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=417 y=2022 w=14 h=20
    static let icon25 = Color(hex: 0x474143) // #474143 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=879 y=2140 w=11 h=22
    static let icon26 = Color(hex: 0x937E79) // #937E79 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
    static let icon27 = Color(hex: 0x443531) // #443531 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=810 y=2066 w=15 h=24
    static let icon28 = Color(hex: 0xAAA6A8) // #AAA6A8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=545 y=1873 w=23 h=14
    static let icon29 = Color(hex: 0x6F615F) // #6F615F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=891 y=2019 w=13 h=20
    static let icon30 = Color(hex: 0x4A3E33) // #4A3E33 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=719 y=2018 w=18 h=13
    static let icon31 = Color(hex: 0xBCC4C8) // #BCC4C8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=472 y=1843 w=13 h=21
    static let icon32 = Color(hex: 0xD8C3C0) // #D8C3C0 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=549 y=796 w=21 h=12
    static let icon33 = Color(hex: 0x584741) // #584741 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=829 y=1998 w=12 h=22
    static let icon34 = Color(hex: 0xAEA09A) // #AEA09A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=427 y=2086 w=16 h=13
    static let icon35 = Color(hex: 0x4D484C) // #4D484C — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=2070 w=21 h=17
    static let icon36 = Color(hex: 0xA58680) // #A58680 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=467 y=2142 w=7 h=20
    static let icon37 = Color(hex: 0x5C5458) // #5C5458 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=922 y=2146 w=12 h=16
    static let chromatic3 = Color(hex: 0x038026) // #038026 — light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
    static let accent = Color(hex: 0xDA1249) // #DA1249 — light mode — 2 occurrences · 2/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=296 y=2470 w=108 h=29
    // not measured: surface: no neutral surface color above 1% of the pixels
    // not measured: text_tertiary: no text of this contrast found
    // not measured: on_accent: no text found on the accent color
}
```

## 2. Typography

```swift
// Font family: SF Pro (assumed) — iOS Safari system font assumed
// Letter spacing: not measured
enum AppFont {
    /// title_2 — 18 pt, weight 600 (2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=79 y=677 w=717 h=52)
    static let title2 = Font.system(size: 18, weight: .semibold)
    // not measured: no multi-line text block (title2LineSpacing)
    /// title_3 — 16 pt, weight 400 (2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28)
    static let title3 = Font.system(size: 16, weight: .regular)
    // not measured: no multi-line text block (title3LineSpacing)
    /// body — 14 pt, weight 500 (5 occurrences · 1/2 screens · confidence 0.74 · e.g. airbnb_home.png @ x=918 y=93 w=176 h=30)
    static let body = Font.system(size: 14, weight: .medium)
    // not measured: no multi-line text block (bodyLineSpacing)
    /// headline — 14.5 pt, weight 600 (8 occurrences · 2/2 screens · confidence 0.78 · e.g. airbnb_search.png @ x=448 y=80 w=282 h=32)
    static let headline = Font.system(size: 14.5, weight: .semibold)
    static let headlineLineSpacing: CGFloat = 6.5 // line height 21 − size 14.5
    /// callout — 13 pt, weight 600 (8 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=616 y=1291 w=402 h=37)
    static let callout = Font.system(size: 13, weight: .semibold)
    static let calloutLineSpacing: CGFloat = 3 // line height 16 − size 13
    /// subheadline — 12 pt, weight 400 (11 occurrences · 2/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=84 y=1347 w=383 h=28)
    static let subheadline = Font.system(size: 12, weight: .regular)
    // not measured: no multi-line text block (subheadlineLineSpacing)
    /// footnote — 11 pt, weight 600 (2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=141 y=851 w=226 h=26)
    static let footnote = Font.system(size: 11, weight: .semibold)
    // not measured: no multi-line text block (footnoteLineSpacing)
    /// caption_1 — 10 pt, weight 700 (7 occurrences · 2/2 screens · confidence 0.8 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26)
    static let caption1 = Font.system(size: 10, weight: .bold)
    // not measured: no multi-line text block (caption1LineSpacing)
}
```

## 3. Spacing & Radii

```swift
enum Spacing {
    static let margin: CGFloat = 28.5 // 6 occurrences · 2/2 screens · confidence 0.86 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
    static let cardPadding: CGFloat = 11.5 // 1 occurrence · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
    // not measured: gutter: no side-by-side shapes
    // not measured: stack_gap: no stacked shapes
    // not measured: list_row_height: no stacked hairlines with equal spacing
    static let separatorThickness: CGFloat = 1 // 6 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    // not measured: grid: fewer than 3 distinct spacing values to detect a grid
}

enum Radius {
    // 1: observed, not confirmed (1 occurrence · 1/2 screens · confidence 0.52 · e.g. airbnb_home.png @ x=208 y=824 w=103 h=79)
    // 7: observed, not confirmed (2 occurrences · 1/2 screens · confidence 0.64 · e.g. airbnb_home.png @ x=108 y=824 w=107 h=80)
    // 10: observed, not confirmed (1 occurrence · 1/2 screens · confidence 0.52 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120)
    // pill (capsule): observed, not confirmed (3 occurrences · 1/2 screens · confidence 0.76 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78)
    // not measured: no confirmed corner radius in tokens
}
```

## 4. Bars & Touch Targets

```swift
enum Bars {
    // not measured: status_bar_height: not applicable: web page capture (no system status bar)
    static let navBarHeight: CGFloat = 72 // 1 occurrence · 1/2 screens · confidence 0.6 · e.g. airbnb_home.png @ x=0 y=0 w=1170 h=219
    static let tabBarHeight: CGFloat = 65 // 1 occurrence · 1/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=195
}

// not measured: touch targets: none in tokens
```

## 5. Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `airbnb_home.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `airbnb_search.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
