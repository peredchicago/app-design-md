# Airbnb (iOS) — SwiftUI values, measured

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

    static let background = Color(hex: 0xFFFFFF) // #FFFFFF — light mode — 23 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
    static let separator = Color(hex: 0xDCDCDC) // #DCDCDC — light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    static let chromatic = Color(hex: 0x0073E5) // #0073E5 — light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
    static let other = Color(hex: 0xECF8EE) // #ECF8EE — light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
    static let chromatic2 = Color(hex: 0xFF385C) // #FF385C — light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    static let other2 = Color(hex: 0xF2F2F2) // #F2F2F2 — light mode — 0.14 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1014 y=657 w=84 h=84
    static let other3 = Color(hex: 0xEBEBEB) // #EBEBEB — light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=3
    static let chromatic3 = Color(hex: 0xB19872) // #B19872 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=1123 w=41 h=47
    static let other4 = Color(hex: 0x0F0A0C) // #0F0A0C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=83 y=2107 w=27 h=46
    static let other5 = Color(hex: 0x9F9995) // #9F9995 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=274 y=2002 w=82 h=22
    static let textPrimary = Color(hex: 0x222222) // #222222 — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
    static let other6 = Color(hex: 0xE0BEB2) // #E0BEB2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
    static let other7 = Color(hex: 0xC2AEAF) // #C2AEAF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=704 w=37 h=41
    static let other8 = Color(hex: 0xFBFBFB) // #FBFBFB — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=92 y=2200 w=22 h=19
    static let other9 = Color(hex: 0xA6C1D2) // #A6C1D2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=532 y=1701 w=31 h=36
    static let other10 = Color(hex: 0xC1BDB8) // #C1BDB8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
    static let chromatic4 = Color(hex: 0xB9632A) // #B9632A — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1058 y=1168 w=15 h=37
    static let other11 = Color(hex: 0xF4F8FA) // #F4F8FA — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1145 y=1705 w=23 h=32
    static let other12 = Color(hex: 0xF2F4F6) // #F2F4F6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1138 y=1737 w=32 h=21
    static let other13 = Color(hex: 0x93807C) // #93807C — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=162 y=2056 w=33 h=15
    static let other14 = Color(hex: 0xC8ACA9) // #C8ACA9 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
    static let other15 = Color(hex: 0xC0ACAB) // #C0ACAB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
    static let other16 = Color(hex: 0xE0CFD3) // #E0CFD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=446 y=859 w=19 h=24
    static let other17 = Color(hex: 0xDBC6B1) // #DBC6B1 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=446 y=1086 w=22 h=10
    static let other18 = Color(hex: 0xD9C1BF) // #D9C1BF — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=460 y=644 w=16 h=13
    static let other19 = Color(hex: 0xBDBCB7) // #BDBCB7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=891 y=1959 w=33 h=11
    static let other20 = Color(hex: 0x95928D) // #95928D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=357 y=1998 w=41 h=10
    static let textSecondary = Color(hex: 0x6C6C6C) // #6C6C6C — light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
    static let other21 = Color(hex: 0xAAA7A6) // #AAA7A6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=219 y=1338 w=38 h=8
    static let other22 = Color(hex: 0x959DA0) // #959DA0 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=415 y=1904 w=29 h=12
    static let other23 = Color(hex: 0xA18577) // #A18577 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=271 y=2069 w=34 h=9
    static let other24 = Color(hex: 0x899096) // #899096 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
    static let other25 = Color(hex: 0xBF9A8A) // #BF9A8A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=634 w=16 h=19
    static let other26 = Color(hex: 0xCCB49D) // #CCB49D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=545 y=1102 w=16 h=17
    static let other27 = Color(hex: 0xDBC8C2) // #DBC8C2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=536 y=839 w=14 h=10
    static let other28 = Color(hex: 0xD9BBB9) // #D9BBB9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=550 y=766 w=35 h=9
    static let other29 = Color(hex: 0xBBBBB3) // #BBBBB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=860 y=1965 w=20 h=14
    static let other30 = Color(hex: 0xA0A5A9) // #A0A5A9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=382 y=1899 w=20 h=15
    static let other31 = Color(hex: 0xCCB2B1) // #CCB2B1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=611 y=726 w=9 h=22
    static let other32 = Color(hex: 0xD2B9BC) // #D2B9BC — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=530 y=751 w=17 h=14
    static let other33 = Color(hex: 0xA9A6A3) // #A9A6A3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=253 y=1340 w=20 h=11
    static let other34 = Color(hex: 0xB5AEAD) // #B5AEAD — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=200 y=1326 w=38 h=7
    static let other35 = Color(hex: 0xD7BCB3) // #D7BCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=650 y=818 w=26 h=9
    static let other36 = Color(hex: 0xE1DAD7) // #E1DAD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=607 y=1719 w=14 h=16
    static let other37 = Color(hex: 0xCFAFA2) // #CFAFA2 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=979 w=13 h=19
    static let other38 = Color(hex: 0xDCBEB6) // #DCBEB6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=450 y=618 w=24 h=8
    static let other39 = Color(hex: 0x9C9A9B) // #9C9A9B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=418 y=1968 w=23 h=11
    static let other40 = Color(hex: 0x979A9F) // #979A9F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=399 y=1920 w=19 h=11
    static let other41 = Color(hex: 0x937E79) // #937E79 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
    static let other42 = Color(hex: 0xA5A9AA) // #A5A9AA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=599 y=1928 w=18 h=10
    static let other43 = Color(hex: 0xDDBCB3) // #DDBCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=981 w=19 h=9
    static let other44 = Color(hex: 0xB9CCD3) // #B9CCD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=551 y=1811 w=16 h=15
    static let other45 = Color(hex: 0xD8C4C3) // #D8C4C3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=213 y=619 w=19 h=12
    static let other46 = Color(hex: 0xA18175) // #A18175 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=248 y=2068 w=20 h=12
    static let other47 = Color(hex: 0xC3D1D4) // #C3D1D4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=330 y=1714 w=8 h=23
    static let other48 = Color(hex: 0x8F7D7B) // #8F7D7B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=147 y=2055 w=18 h=12
    static let other49 = Color(hex: 0xD4CDC8) // #D4CDC8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1059 y=1759 w=11 h=17
    static let other50 = Color(hex: 0xC1D1DA) // #C1D1DA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=1735 w=23 h=8
    static let other51 = Color(hex: 0xB0BCB8) // #B0BCB8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=772 y=1935 w=27 h=12
    static let other52 = Color(hex: 0x867F6D) // #867F6D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=218 y=790 w=9 h=19
    static let other53 = Color(hex: 0x949293) // #949293 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=279 y=1959 w=28 h=8
    static let other54 = Color(hex: 0x9C9B97) // #9C9B97 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=404 y=1995 w=20 h=8
    static let other55 = Color(hex: 0xD2B5B1) // #D2B5B1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=747 w=21 h=8
    static let other56 = Color(hex: 0x9B9692) // #9B9692 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=321 y=2017 w=25 h=10
    static let other57 = Color(hex: 0xE0CFD7) // #E0CFD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=439 y=858 w=10 h=19
    static let other58 = Color(hex: 0x928889) // #928889 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=184 y=2023 w=14 h=11
    static let other59 = Color(hex: 0x878B8E) // #878B8E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=115 y=1938 w=17 h=8
    static let other60 = Color(hex: 0xCBD1C9) // #CBD1C9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=2092 w=24 h=7
    static let other61 = Color(hex: 0xDFCCC6) // #DFCCC6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=535 y=851 w=15 h=9
    static let other62 = Color(hex: 0xC3D4DE) // #C3D4DE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=392 y=1724 w=11 h=14
    static let other63 = Color(hex: 0xC7ACA3) // #C7ACA3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=111 y=784 w=14 h=10
    static let other64 = Color(hex: 0xEBE5E1) // #EBE5E1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1779 w=38 h=6
    static let other65 = Color(hex: 0xC0A8A6) // #C0A8A6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=748 w=12 h=9
    static let other66 = Color(hex: 0xFBF9F8) // #FBF9F8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=379 y=706 w=10 h=12
    static let other67 = Color(hex: 0xC6A9A1) // #C6A9A1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=770 w=12 h=10
    static let other68 = Color(hex: 0xDBD4CE) // #DBD4CE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1064 y=1707 w=18 h=10
    static let other69 = Color(hex: 0xC5C2BB) // #C5C2BB — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=896 y=1972 w=23 h=7
    static let other70 = Color(hex: 0x948781) // #948781 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=166 y=2030 w=15 h=12
    static let other71 = Color(hex: 0x9CA09F) // #9CA09F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=443 y=1921 w=20 h=11
    static let other72 = Color(hex: 0x999798) // #999798 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=406 y=1969 w=15 h=11
    static let other73 = Color(hex: 0x9F9289) // #9F9289 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=297 y=2030 w=26 h=11
    static let other74 = Color(hex: 0x91847E) // #91847E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2035 w=13 h=12
    static let chromatic5 = Color(hex: 0x038026) // #038026 — light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
    static let accent = Color(hex: 0xDA1249) // #DA1249 — light mode — 2 occurrences · 2/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=296 y=2470 w=108 h=29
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
    /// title_3 — 18 pt, weight 600 (2 occurrences · 1/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=79 y=677 w=717 h=52)
    static let title3 = Font.system(size: 18, weight: .semibold)
    // not measured: no multi-line text block (title3LineSpacing)
    /// title_2 — 16.5 pt, weight 400 (2 occurrences · 1/2 screens · confidence 0.92 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28)
    static let title2 = Font.system(size: 16.5, weight: .regular)
    // not measured: no multi-line text block (title2LineSpacing)
    /// headline — 14.5 pt, weight 600 (8 occurrences · 2/2 screens · confidence 0.92 · e.g. airbnb_search.png @ x=448 y=80 w=282 h=32)
    static let headline = Font.system(size: 14.5, weight: .semibold)
    static let headlineLineSpacing: CGFloat = 6.5 // line height 21 − size 14.5
    /// body — 14 pt, weight 400 (6 occurrences · 1/2 screens · confidence 0.89 · e.g. airbnb_home.png @ x=918 y=93 w=176 h=30)
    static let body = Font.system(size: 14, weight: .regular)
    // not measured: no multi-line text block (bodyLineSpacing)
    /// footnote — 13.5 pt, weight 600 (9 occurrences · 1/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=616 y=1291 w=402 h=37)
    static let footnote = Font.system(size: 13.5, weight: .semibold)
    static let footnoteLineSpacing: CGFloat = 2.5 // line height 16 − size 13.5
    /// caption — 12.5 pt, weight 500 (9 occurrences · 2/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=84 y=1347 w=383 h=28)
    static let caption = Font.system(size: 12.5, weight: .medium)
    // not measured: no multi-line text block (captionLineSpacing)
    /// caption_2 — 12.5 pt, weight 600 (1 occurrence · 1/2 screens · confidence 0.94 · e.g. airbnb_search.png @ x=390 y=135 w=396 h=35)
    static let caption2 = Font.system(size: 12.5, weight: .semibold)
    // not measured: no multi-line text block (caption2LineSpacing)
    /// caption_3 — 11 pt, weight 600 (2 occurrences · 1/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=141 y=851 w=226 h=26)
    static let caption3 = Font.system(size: 11, weight: .semibold)
    // not measured: no multi-line text block (caption3LineSpacing)
    /// caption_4 — 10 pt, weight 700 (3 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26)
    static let caption4 = Font.system(size: 10, weight: .bold)
    // not measured: no multi-line text block (caption4LineSpacing)
    /// caption_5 — 10 pt, weight 400 (4 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=522 y=2470 w=125 h=23)
    static let caption5 = Font.system(size: 10, weight: .regular)
    // not measured: no multi-line text block (caption5LineSpacing)
}
```

## 3. Spacing & Radii

```swift
enum Spacing {
    static let margin: CGFloat = 28.5 // 7 occurrences · 2/2 screens · confidence 0.86 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
    static let cardPadding: CGFloat = 11.5 // 1 occurrence · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
    // not measured: gutter: no side-by-side shapes
    // not measured: stack_gap: no stacked shapes
    // not measured: list_row_height: no stacked hairlines with equal spacing
    static let separatorThickness: CGFloat = 1 // 6 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    static let grid: CGFloat = 4 // 5 occurrences · 2/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
}

enum Radius {
    static let rounded10: CGFloat = 10 // 1 occurrence · 1/2 screens · confidence 0.54 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    static let pill14: CGFloat = 14 // 3 occurrences · 1/2 screens · confidence 0.81 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
}
```

## 4. Bars & Touch Targets

```swift
enum Bars {
    // not measured: status_bar_height: no status bar in the capture (e.g. web page)
    static let navBarHeight: CGFloat = 72 // 1 occurrence · 1/2 screens · confidence 0.6 · e.g. airbnb_home.png @ x=0 y=0 w=1170 h=219
    static let tabBarHeight: CGFloat = 65 // 1 occurrence · 1/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=195 content height 31
}

// not measured: touch targets: none in tokens
```

## 5. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `airbnb_home.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `airbnb_search.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
