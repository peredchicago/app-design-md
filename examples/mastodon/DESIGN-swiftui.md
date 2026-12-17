# Mastodon (iOS) — SwiftUI values, measured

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

    static let background = Color(hex: 0xFFFFFF) // #FFFFFF — light mode — 79 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=0 y=519 w=1170 h=1836
    static let chromatic = Color(hex: 0x705DD6) // #705DD6 — light mode — 1.6 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=49 y=2181 w=928 h=120
    static let separator = Color(hex: 0xE2DFF7) // #E2DFF7 — light mode — 0.69 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=0 y=1926 w=1170 h=3
    static let other = Color(hex: 0xFEF7FF) // #FEF7FF — light mode — 0.43 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=440 y=389 w=289 h=127
    static let other2 = Color(hex: 0xF6F6F7) // #F6F6F7 — light mode — 0.33 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=1002 y=2181 w=120 h=120
    static let other3 = Color(hex: 0x000000) // #000000 — light mode — 0.33 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=195 y=1115 w=220 h=229
    static let chromatic2 = Color(hex: 0x5F57F0) // #5F57F0 — light mode — 0.28 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=156 w=405 h=56
    static let other4 = Color(hex: 0xCDD7E1) // #CDD7E1 — light mode — 0.19 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=206 y=208 w=197 h=160
    static let other5 = Color(hex: 0xF3EAE1) // #F3EAE1 — light mode — 0.18 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=440 y=197 w=38 h=127
    static let other6 = Color(hex: 0xF6F6FA) // #F6F6FA — light mode — 0.16 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=96 y=381 w=138 h=138
    static let textSecondary = Color(hex: 0x64646B) // #64646B — light mode — 0.14 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=3
    static let chromatic3 = Color(hex: 0x3E7F63) // #3E7F63 — light mode — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=232 w=92 h=69
    static let other7 = Color(hex: 0x788062) // #788062 — light mode — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1046 y=364 w=85 h=72
    static let chromatic4 = Color(hex: 0x5D50E9) // #5D50E9 — light mode — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1066 y=255 w=104 h=80
    static let other8 = Color(hex: 0xF4F2FC) // #F4F2FC — light mode — 0.11 % of screen area · 2/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=1029 y=1707 w=60 h=36
    static let chromatic5 = Color(hex: 0x5E54EE) // #5E54EE — light mode — 0.09 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=198 w=230 h=69
    static let other9 = Color(hex: 0x6A6A6A) // #6A6A6A — light mode — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=215 y=1317 w=187 h=26
    static let other10 = Color(hex: 0xFAFAFB) // #FAFAFB — light mode — 0.03 % of screen area · 2/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=759 y=156 w=13 h=360
    static let chromatic6 = Color(hex: 0x5C905D) // #5C905D — light mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=468 w=58 h=48
    static let chromatic7 = Color(hex: 0x5C4DE6) // #5C4DE6 — light mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1094 y=323 w=46 h=47
    static let accent = Color(hex: 0x47309C) // #47309C — light mode — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=137 y=483 w=116 h=9
    static let other11 = Color(hex: 0x7B574A) // #7B574A — light mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1077 y=440 w=22 h=44
    static let textPrimary = Color(hex: 0x21212C) // #21212C — light mode — 4 occurrences · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=345 y=648 w=18 h=36
    static let other12 = Color(hex: 0x4D4D56) // #4D4D56 — light mode — 2 occurrences · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=757 y=1997 w=11 h=12
    static let other13 = Color(hex: 0x6F7073) // #6F7073 — light mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=631 y=1997 w=13 h=15
    static let other14 = Color(hex: 0x434343) // #434343 — light mode — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=950 y=1379 w=122 h=36
    static let other15 = Color(hex: 0x333333) // #333333 — light mode — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=369 y=1018 w=101 h=34
    static let other16 = Color(hex: 0x3C3C3C) // #3C3C3C — light mode — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=970 y=941 w=92 h=44
    // not measured: surface: no neutral surface color above 1% of the pixels
    // not measured: text_tertiary: no text of this contrast found
    // not measured: on_accent: no text found on the accent color
}
```

## 2. Typography

```swift
// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
enum AppFont {
    /// title_3 — 18.5 pt, weight 600 (6 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_explore.png @ x=491 y=63 w=191 h=51)
    static let title3 = Font.system(size: 18.5, weight: .semibold)
    // not measured: no multi-line text block (title3LineSpacing)
    /// body — 16 pt, weight 400 (17 occurrences · 3/3 screens · confidence 0.93 · e.g. mastodon_profile.png @ x=50 y=974 w=924 h=44)
    static let body = Font.system(size: 16, weight: .regular)
    static let bodyLineSpacing: CGFloat = 4 // line height 20 − size 16
    /// headline — 15.5 pt, weight 600 (8 occurrences · 3/3 screens · confidence 0.94 · e.g. mastodon_tags.png @ x=48 y=1582 w=386 h=41)
    static let headline = Font.system(size: 15.5, weight: .semibold)
    // not measured: no multi-line text block (headlineLineSpacing)
    /// subheadline — 14.5 pt, weight 600 (25 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_profile.png @ x=75 y=1710 w=329 h=38)
    static let subheadline = Font.system(size: 14.5, weight: .semibold)
    // not measured: no multi-line text block (subheadlineLineSpacing)
    /// footnote — 13.5 pt, weight 400 (21 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_profile.png @ x=51 y=821 w=171 h=28)
    static let footnote = Font.system(size: 13.5, weight: .regular)
    // not measured: no multi-line text block (footnoteLineSpacing)
    /// caption — 12.5 pt, weight 400 (3 occurrences · 3/3 screens · confidence 0.93 · e.g. mastodon_explore.png @ x=50 y=2469 w=424 h=34)
    static let caption = Font.system(size: 12.5, weight: .regular)
    // not measured: no multi-line text block (captionLineSpacing)
    /// caption_2 — 8 pt, weight 600 (2 occurrences · 1/3 screens · confidence 0.87 · e.g. mastodon_explore.png @ x=369 y=1018 w=101 h=34)
    static let caption2 = Font.system(size: 8, weight: .semibold)
    // not measured: no multi-line text block (caption2LineSpacing)
}
```

## 3. Spacing & Radii

```swift
enum Spacing {
    static let margin: CGFloat = 16.5 // 34 occurrences · 3/3 screens · confidence 0.89 · e.g. mastodon_profile.png @ x=48 y=1028 w=595 h=44
    // not measured: card_padding: no text inside a shape
    static let gutter: CGFloat = 8 // 1 occurrence · 1/3 screens · confidence 0.65 · e.g. mastodon_profile.png @ x=48 y=2181 w=1074 h=120
    static let stackGap: CGFloat = 6.5 // 1 occurrence · 1/3 screens · confidence 0.57 · e.g. mastodon_profile.png @ x=1046 y=266 w=124 h=170
    static let listRowHeight: CGFloat = 69 // 7 occurrences · 1/3 screens · confidence 0.89 · e.g. mastodon_tags.png @ x=0 y=696 w=1170 h=210
    static let separatorThickness: CGFloat = 1 // 24 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=3
    // not measured: grid: absent from tokens
}

enum Radius {
    static let pill16: CGFloat = 16 // 3 occurrences · 3/3 screens · confidence 0.79 · e.g. mastodon_explore.png @ x=777 y=2397 w=225 h=96
    static let pill20: CGFloat = 20 // 2 occurrences · 1/3 screens · confidence 0.66 · e.g. mastodon_profile.png @ x=1002 y=2181 w=120 h=120
}
```

## 4. Bars & Touch Targets

```swift
enum Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    // not measured: nav_bar_height: no full-width hairline or bar region in the top quarter
    static let tabBarHeight: CGFloat = 59 // 1 occurrence · 1/3 screens · confidence 0.8 · e.g. mastodon_profile.png @ x=0 y=2355 w=1170 h=177 content height 25
}

// touch target (button): 40 pt, meets_minimum: false — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. mastodon_profile.png @ x=48 y=2181 w=930 h=120
// touch target (list_row): 69 pt, meets_minimum: true — 7 occurrences · 1/3 screens · confidence 0.88 · e.g. mastodon_tags.png @ x=0 y=696 w=1170 h=210
// touch target (list_row): 49 pt, meets_minimum: true — 3 occurrences · 1/3 screens · confidence 0.73 · e.g. mastodon_profile.png @ x=65 y=1626 w=497 h=150
// touch target (list_row): 38 pt, meets_minimum: false — 2 occurrences · 2/3 screens · confidence 0.62 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=117
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `mastodon_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_profile.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_tags.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
