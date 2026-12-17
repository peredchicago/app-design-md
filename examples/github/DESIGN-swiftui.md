# GitHub (iOS) — SwiftUI values, measured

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

    static let background = Color(hex: 0xFFFFFF) // #FFFFFF — light mode — 49 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=0 y=456 w=1170 h=2076
    static let surface = Color(hex: 0xF6F8FA) // #F6F8FA — light mode — 12 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=0 y=159 w=1170 h=294
    static let surface2 = Color(hex: 0x000000) // #000000 — light mode — 4.3 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=168 y=0 w=666 h=156
    static let other = Color(hex: 0xDDF4FF) // #DDF4FF — light mode — 0.64 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=750 y=1191 w=336 h=78
    static let chromatic = Color(hex: 0x1F883D) // #1F883D — light mode — 0.31 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=732 y=2190 w=267 h=90
    static let separator = Color(hex: 0xD1D9E0) // #D1D9E0 — light mode — 0.27 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=51 y=2490 w=1068 h=3
    static let other2 = Color(hex: 0xE6EAEF) // #E6EAEF — light mode — 0.21 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=204 y=1032 w=99 h=90
    static let other3 = Color(hex: 0xDFE4E9) // #DFE4E9 — light mode — 0.11 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=48 y=753 w=1074 h=3
    static let other4 = Color(hex: 0xF0F1F2) // #F0F1F2 — light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=909 y=2073 w=123 h=60
    static let other5 = Color(hex: 0xE5E5E5) // #E5E5E5 — light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=0 y=357 w=1170 h=3
    static let other6 = Color(hex: 0xDCE2E8) // #DCE2E8 — light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_issues.png @ x=84 y=1149 w=1011 h=3
    static let accent = Color(hex: 0x0969DA) // #0969DA — light mode — 0.02 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_issues.png @ x=75 y=1152 w=9 h=331
    static let textSecondary = Color(hex: 0x59636E) // #59636E — light mode — 0.01 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_issues.png @ x=934 y=697 w=46 h=46
    static let chromatic2 = Color(hex: 0xFD8C73) // #FD8C73 — light mode — 0.01 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=219 y=450 w=243 h=6
    static let other7 = Color(hex: 0x191F1B) // #191F1B — light mode — 3 occurrences · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=1167 y=0 w=3 h=159
    static let chromatic3 = Color(hex: 0xF1E05A) // #F1E05A — light mode — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=496 y=2461 w=28 h=28
    static let other8 = Color(hex: 0x25292E) // #25292E — light mode — 1 occurrence · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=81 y=558 w=6 h=42
    static let textPrimary = Color(hex: 0x1F2328) // #1F2328 — light mode — 20 occurrences · 3/4 screens · confidence 0.7 · e.g. github_repo.png @ x=49 y=930 w=970 h=47
    static let darkBackground = Color(hex: 0x0D1117) // #0D1117 — dark mode — 15 % of screen area · 1/4 screens · confidence 0.9 · e.g. github_repo_dark.png @ x=0 y=456 w=1170 h=2076
    static let darkSurface = Color(hex: 0x010409) // #010409 — dark mode — 2.7 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=0 y=159 w=1170 h=294
    static let darkSurface2 = Color(hex: 0x000000) // #000000 — dark mode — 1.4 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=168 y=0 w=666 h=156
    static let darkSurface3 = Color(hex: 0x151B23) // #151B23 — dark mode — 1.2 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2334 w=1068 h=156
    static let darkOther = Color(hex: 0x212830) // #212830 — dark mode — 0.64 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2190 w=312 h=90
    static let darkOther2 = Color(hex: 0x111D2E) // #111D2E — dark mode — 0.6 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=750 y=1191 w=336 h=78
    static let darkChromatic = Color(hex: 0x238636) // #238636 — dark mode — 0.16 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=732 y=2190 w=267 h=90
    static let darkOther3 = Color(hex: 0x2F363E) // #2F363E — dark mode — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=840 y=621 w=123 h=54
    static let darkSeparator = Color(hex: 0x3D444D) // #3D444D — dark mode — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2490 w=1068 h=3
    static let darkOther4 = Color(hex: 0x191F1B) // #191F1B — dark mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=0 y=156 w=1167 h=3
    static let darkOther5 = Color(hex: 0x15191F) // #15191F — dark mode — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=381 y=357 w=57 h=54
    static let darkOther6 = Color(hex: 0xFFFFFF) // #FFFFFF — dark mode — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=50 y=46 w=68 h=64
    static let darkTextSecondary = Color(hex: 0x9198A1) // #9198A1 — dark mode — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=891 y=2400 w=48 h=24
    static let darkTextPrimary = Color(hex: 0xF0F6FC) // #F0F6FC — dark mode — 12 occurrences · 1/4 screens · confidence 0.5 · e.g. github_repo_dark.png @ x=48 y=930 w=971 h=47
    static let darkAccent = Color(hex: 0x4493F8) // #4493F8 — dark mode — 8 occurrences · 1/4 screens · confidence 0.5 · e.g. github_repo_dark.png @ x=120 y=1108 w=465 h=42
    // not measured: text_tertiary: no text of this contrast found
    // not measured: on_accent: no text found on the accent color
}
```

## 2. Typography

```swift
// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
enum AppFont {
    /// title_3 — 18 pt, weight 600 (5 occurrences · 3/4 screens · confidence 0.94 · e.g. github_explore.png @ x=52 y=521 w=977 h=53)
    static let title3 = Font.system(size: 18, weight: .semibold)
    static let title3LineSpacing: CGFloat = 9 // line height 27 − size 18
    /// title_2 — 18 pt, weight 500 (3 occurrences · 3/4 screens · confidence 0.93 · e.g. github_repo.png @ x=903 y=63 w=36 h=39)
    static let title2 = Font.system(size: 18, weight: .medium)
    // not measured: no multi-line text block (title2LineSpacing)
    /// title_4 — 16 pt, weight 400 (5 occurrences · 3/4 screens · confidence 0.94 · e.g. github_issues.png @ x=392 y=1673 w=390 h=37)
    static let title4 = Font.system(size: 16, weight: .regular)
    static let title4LineSpacing: CGFloat = 8 // line height 24 − size 16
    /// title_5 — 16 pt, weight 600 (4 occurrences · 3/4 screens · confidence 0.94 · e.g. github_repo.png @ x=48 y=822 w=134 h=36)
    static let title5 = Font.system(size: 16, weight: .semibold)
    static let title5LineSpacing: CGFloat = 8 // line height 24 − size 16
    /// body — 14 pt, weight 400 (43 occurrences · 4/4 screens · confidence 0.94 · e.g. github_repo.png @ x=122 y=1582 w=306 h=32)
    static let body = Font.system(size: 14, weight: .regular)
    static let bodyLineSpacing: CGFloat = 7 // line height 21 − size 14
    /// headline — 14 pt, weight 600 (13 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=73 y=370 w=97 h=32)
    static let headline = Font.system(size: 14, weight: .semibold)
    // not measured: no multi-line text block (headlineLineSpacing)
    /// caption — 12.5 pt, weight 400 (12 occurrences · 2/4 screens · confidence 0.94 · e.g. github_explore.png @ x=408 y=288 w=172 h=27)
    static let caption = Font.system(size: 12.5, weight: .regular)
    // not measured: no multi-line text block (captionLineSpacing)
    /// caption_2 — 12.5 pt, weight 600 (6 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=304 y=534 w=96 h=27)
    static let caption2 = Font.system(size: 12.5, weight: .semibold)
    // not measured: no multi-line text block (caption2LineSpacing)
    /// caption_3 — 11.5 pt, weight 600 (17 occurrences · 3/4 screens · confidence 0.95 · e.g. github_repo.png @ x=88 y=1215 w=75 h=27)
    static let caption3 = Font.system(size: 11.5, weight: .semibold)
    // not measured: no multi-line text block (caption3LineSpacing)
    /// caption_4 — 10.5 pt, weight 700 (1 occurrence · 1/4 screens · confidence 0.94 · e.g. github_explore.png @ x=99 y=1293 w=392 h=41)
    static let caption4 = Font.system(size: 10.5, weight: .bold)
    // not measured: no multi-line text block (caption4LineSpacing)
}
```

## 3. Spacing & Radii

```swift
enum Spacing {
    static let margin: CGFloat = 16 // 6 occurrences · 3/4 screens · confidence 0.88 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
    static let cardPadding: CGFloat = 16.5 // 6 occurrences · 2/4 screens · confidence 0.84 · e.g. github_repo_dark.png @ x=741 y=1191 w=345 h=78
    static let gutter: CGFloat = 8 // 4 occurrences · 2/4 screens · confidence 0.95 · e.g. github_repo.png @ x=47 y=608 w=599 h=89
    static let stackGap: CGFloat = 8 // 8 occurrences · 2/4 screens · confidence 0.87 · e.g. github_repo.png @ x=48 y=1191 w=243 h=177
    // not measured: list_row_height: no stacked hairlines with equal spacing
    static let separatorThickness: CGFloat = 1 // 23 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=195 y=453 w=975 h=3
    // not measured: grid: absent from tokens
}

enum Radius {
    static let rounded65: CGFloat = 6.5 // 9 occurrences · 3/4 screens · confidence 0.84 · e.g. github_repo.png @ x=47 y=2186 w=320 h=101
    static let rounded95: CGFloat = 9.5 // 1 occurrence · 1/4 screens · confidence 0.5 · e.g. github_issues.png @ x=996 y=671 w=103 h=98
    static let rounded115: CGFloat = 11.5 // 6 occurrences · 4/4 screens · confidence 0.83 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
    static let pill13: CGFloat = 13 // 14 occurrences · 2/4 screens · confidence 0.86 · e.g. github_repo.png @ x=48 y=1293 w=243 h=75
    static let rounded145: CGFloat = 14.5 // 2 occurrences · 2/4 screens · confidence 0.61 · e.g. github_repo.png @ x=47 y=2330 w=1076 h=169
    static let rounded19: CGFloat = 19 // 1 occurrence · 1/4 screens · confidence 0.5 · e.g. github_issues.png @ x=71 y=815 w=1028 h=343
}
```

## 4. Bars & Touch Targets

```swift
enum Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    static let navBarHeight: CGFloat = 52 // 1 occurrence · 1/4 screens · confidence 0.6 · e.g. github_repo_dark.png @ x=0 y=0 w=1170 h=159
    // not measured: tab_bar_height: not a tab bar: edge at 14 pt from the bottom is outside the plausible tab bar range 44-100 pt
}

// touch target (button): 32 pt, meets_minimum: false — 5 occurrences · 3/4 screens · confidence 0.86 · e.g. github_repo.png @ x=728 y=2186 w=275 h=98
// touch target (button): 28.5 pt, meets_minimum: false — 4 occurrences · 2/4 screens · confidence 0.85 · e.g. github_repo_dark.png @ x=47 y=608 w=251 h=86
// touch target (button): 52 pt, meets_minimum: true — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. github_repo.png @ x=837 y=0 w=165 h=156
// touch target (button): 56 pt, meets_minimum: true — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. github_repo.png @ x=47 y=2330 w=1076 h=169
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `github_repo.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_issues.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_repo_dark.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
