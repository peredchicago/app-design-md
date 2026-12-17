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

    static let background = Color(hex: 0xFFFFFF) // #FFFFFF — light mode — 24 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
    static let other = Color(hex: 0xFCFAFA) // #FCFAFA — light mode — 0.33 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=359 y=660 w=192 h=96
    static let separator = Color(hex: 0xDCDCDC) // #DCDCDC — light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    static let chromatic = Color(hex: 0x0073E5) // #0073E5 — light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
    static let other2 = Color(hex: 0xECF8EE) // #ECF8EE — light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
    static let other3 = Color(hex: 0xE5DAD3) // #E5DAD3 — light mode — 0.17 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=642 y=828 w=225 h=72
    static let other4 = Color(hex: 0xF2F2F2) // #F2F2F2 — light mode — 0.16 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1014 y=657 w=84 h=84
    static let chromatic2 = Color(hex: 0xFF385C) // #FF385C — light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    static let other5 = Color(hex: 0xDFD7D2) // #DFD7D2 — light mode — 0.1 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1692 w=137 h=85
    static let other6 = Color(hex: 0xDBC7C8) // #DBC7C8 — light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=254 y=618 w=159 h=39
    static let other7 = Color(hex: 0xE5E3DF) // #E5E3DF — light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=111 y=828 w=95 h=72
    static let other8 = Color(hex: 0xFCFCFD) // #FCFCFD — light mode — 0.06 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=257 y=705 w=118 h=51
    static let other9 = Color(hex: 0xEBEBEB) // #EBEBEB — light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=3
    static let other10 = Color(hex: 0xE8E8E6) // #E8E8E6 — light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=235 y=828 w=67 h=72
    static let other11 = Color(hex: 0xF8F8F8) // #F8F8F8 — light mode — 0.05 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=94 y=517 w=154 h=59
    static let other12 = Color(hex: 0xCFBABB) // #CFBABB — light mode — 0.04 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1015 y=633 w=58 h=61
    static let other13 = Color(hex: 0xD8D3CF) // #D8D3CF — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=828 y=1692 w=75 h=42
    static let other14 = Color(hex: 0x100B0B) // #100B0B — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=107 y=2111 w=42 h=52
    static let other15 = Color(hex: 0xE7E5E2) // #E7E5E2 — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=199 y=828 w=40 h=72
    static let other16 = Color(hex: 0x353631) // #353631 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1038 y=2156 w=36 h=56
    static let other17 = Color(hex: 0xACC3D1) // #ACC3D1 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=485 y=1692 w=45 h=46
    static let other18 = Color(hex: 0xDABFBA) // #DABFBA — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=548 y=770 w=59 h=23
    static let other19 = Color(hex: 0x180E0F) // #180E0F — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=107 y=2067 w=47 h=55
    static let chromatic3 = Color(hex: 0xB19872) // #B19872 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=1123 w=41 h=47
    static let other20 = Color(hex: 0xD5BFA7) // #D5BFA7 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=357 y=1214 w=51 h=43
    static let other21 = Color(hex: 0x545D62) // #545D62 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=479 y=1741 w=45 h=46
    static let other22 = Color(hex: 0xD8C2AA) // #D8C2AA — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=349 y=1184 w=39 h=46
    static let other23 = Color(hex: 0xDFE3D8) // #DFE3D8 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=194 y=2038 w=45 h=33
    static let other24 = Color(hex: 0xC0A88C) // #C0A88C — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=255 y=1184 w=64 h=28
    static let other25 = Color(hex: 0xD7DAD4) // #D7DAD4 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=402 y=2042 w=52 h=27
    static let other26 = Color(hex: 0xC8ACA1) // #C8ACA1 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=800 w=33 h=44
    static let other27 = Color(hex: 0xACA9A6) // #ACA9A6 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=121 y=1334 w=122 h=14
    static let other28 = Color(hex: 0xBFC3C2) // #BFC3C2 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1006 y=1928 w=67 h=31
    static let other29 = Color(hex: 0xCBB59D) // #CBB59D — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=497 y=1201 w=33 h=57
    static let other30 = Color(hex: 0x140B0C) // #140B0C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=106 y=2094 w=45 h=69
    static let other31 = Color(hex: 0xAFC2D1) // #AFC2D1 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=529 y=1740 w=38 h=47
    static let other32 = Color(hex: 0xCDB5B5) // #CDB5B5 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=557 y=699 w=46 h=47
    static let other33 = Color(hex: 0xB7BFBD) // #B7BFBD — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1007 y=1900 w=46 h=27
    static let other34 = Color(hex: 0xE1DBD5) // #E1DBD5 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=619 y=1692 w=46 h=31
    static let other35 = Color(hex: 0xD3BAA3) // #D3BAA3 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=397 y=1200 w=33 h=41
    static let other36 = Color(hex: 0x9F9995) // #9F9995 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=274 y=2002 w=82 h=22
    static let other37 = Color(hex: 0xD2D8CE) // #D2D8CE — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=434 y=2069 w=49 h=26
    static let other38 = Color(hex: 0xD8BBB6) // #D8BBB6 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=548 y=759 w=59 h=17
    static let other39 = Color(hex: 0xCEB8A0) // #CEB8A0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=516 y=1205 w=26 h=49
    static let other40 = Color(hex: 0x150F11) // #150F11 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=75 y=2069 w=38 h=33
    static let other41 = Color(hex: 0xC7C2BA) // #C7C2BA — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=879 y=1976 w=45 h=29
    static let other42 = Color(hex: 0x9FA3A1) // #9FA3A1 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=529 y=1938 w=39 h=32
    static let textPrimary = Color(hex: 0x222222) // #222222 — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
    static let other43 = Color(hex: 0xE0BEB2) // #E0BEB2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
    static let other44 = Color(hex: 0xC2AEAF) // #C2AEAF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=704 w=37 h=41
    static let other45 = Color(hex: 0xBEBDBB) // #BEBDBB — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=1082 y=1840 w=16 h=40
    static let other46 = Color(hex: 0xCBAFA4) // #CBAFA4 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=109 y=790 w=36 h=55
    static let other47 = Color(hex: 0xBBC3C0) // #BBC3C0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1010 y=1924 w=44 h=14
    static let other48 = Color(hex: 0xCFB8B8) // #CFB8B8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=555 y=696 w=41 h=18
    static let other49 = Color(hex: 0xD4D9D3) // #D4D9D3 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=436 y=2043 w=28 h=28
    static let other50 = Color(hex: 0xD6BCBD) // #D6BCBD — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=512 y=771 w=35 h=16
    static let other51 = Color(hex: 0x251807) // #251807 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1048 y=2264 w=26 h=41
    static let other52 = Color(hex: 0xBBB4B2) // #BBB4B2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=203 y=1298 w=61 h=23
    static let other53 = Color(hex: 0xB7B0AF) // #B7B0AF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=199 y=1315 w=68 h=13
    static let other54 = Color(hex: 0xFCFFFF) // #FCFFFF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=218 y=843 w=35 h=35
    static let other55 = Color(hex: 0x84795B) // #84795B — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=114 y=789 w=42 h=26
    static let other56 = Color(hex: 0xA6C1D2) // #A6C1D2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=532 y=1701 w=31 h=36
    static let other57 = Color(hex: 0xD7CBCF) // #D7CBCF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=380 y=841 w=24 h=37
    static let other58 = Color(hex: 0xD7C6C6) // #D7C6C6 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=223 y=634 w=38 h=23
    static let other59 = Color(hex: 0xBBBBB9) // #BBBBB9 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1949 w=44 h=11
    static let chromatic4 = Color(hex: 0xB69E7C) // #B69E7C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=256 y=1123 w=27 h=23
    static let other60 = Color(hex: 0x575F63) // #575F63 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=466 y=1742 w=34 h=49
    static let other61 = Color(hex: 0xA8A5A2) // #A8A5A2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=134 y=1344 w=84 h=9
    static let other62 = Color(hex: 0xF8F9FB) // #F8F9FB — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1147 y=1754 w=22 h=31
    static let other63 = Color(hex: 0xCDC7C5) // #CDC7C5 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1039 y=1803 w=57 h=13
    static let other64 = Color(hex: 0xC5C4C0) // #C5C4C0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1041 y=1818 w=41 h=26
    static let other65 = Color(hex: 0xC1BDB8) // #C1BDB8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
    static let other66 = Color(hex: 0x93807C) // #93807C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=162 y=2056 w=33 h=15
    static let chromatic5 = Color(hex: 0x764B2B) // #764B2B — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1029 y=2114 w=23 h=22
    static let chromatic6 = Color(hex: 0xB9632A) // #B9632A — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1058 y=1168 w=15 h=37
    static let chromatic7 = Color(hex: 0xCB9E77) // #CB9E77 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=876 y=1262 w=40 h=12
    static let other67 = Color(hex: 0x848377) // #848377 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=243 y=798 w=56 h=17
    static let other68 = Color(hex: 0xF4F8FA) // #F4F8FA — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1145 y=1705 w=23 h=32
    static let other69 = Color(hex: 0x65615F) // #65615F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1027 y=1744 w=26 h=34
    static let other70 = Color(hex: 0xF2F4F6) // #F2F4F6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1138 y=1737 w=32 h=21
    static let other71 = Color(hex: 0xCDD3C9) // #CDD3C9 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=435 y=2092 w=40 h=17
    static let other72 = Color(hex: 0x949492) // #949492 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=411 y=1981 w=50 h=14
    static let other73 = Color(hex: 0xCFB4B9) // #CFB4B9 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=554 y=729 w=30 h=16
    static let other74 = Color(hex: 0xC5C1B6) // #C5C1B6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=875 y=1981 w=26 h=15
    static let other75 = Color(hex: 0xD1BDBF) // #D1BDBF — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=264 y=838 w=17 h=39
    static let other76 = Color(hex: 0xE8CDC4) // #E8CDC4 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=854 w=39 h=9
    static let other77 = Color(hex: 0xC8ACA9) // #C8ACA9 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
    static let other78 = Color(hex: 0x898578) // #898578 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=244 y=789 w=36 h=15
    static let other79 = Color(hex: 0xD4BAB6) // #D4BAB6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=549 y=751 w=57 h=14
    static let other80 = Color(hex: 0x959DA0) // #959DA0 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=415 y=1904 w=29 h=12
    static let other81 = Color(hex: 0x96999E) // #96999E — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=411 y=1919 w=31 h=12
    static let other82 = Color(hex: 0xC0ACAB) // #C0ACAB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
    static let other83 = Color(hex: 0x94959A) // #94959A — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=402 y=1927 w=41 h=11
    static let other84 = Color(hex: 0xCDB3B2) // #CDB3B2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=589 y=727 w=16 h=19
    static let other85 = Color(hex: 0xD2BABA) // #D2BABA — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=556 y=692 w=40 h=10
    static let other86 = Color(hex: 0xE0CFD3) // #E0CFD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=446 y=859 w=19 h=24
    static let other87 = Color(hex: 0xADB1B2) // #ADB1B2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=528 y=1915 w=47 h=12
    static let other88 = Color(hex: 0xAFC6D4) // #AFC6D4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=485 y=1706 w=21 h=23
    static let other89 = Color(hex: 0xD9BFA8) // #D9BFA8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=423 y=1192 w=27 h=18
    static let other90 = Color(hex: 0xD7C5C3) // #D7C5C3 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=222 y=635 w=16 h=19
    static let other91 = Color(hex: 0xDCCACA) // #DCCACA — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=268 y=618 w=19 h=19
    static let other92 = Color(hex: 0xB7B9B6) // #B7B9B6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=878 y=1950 w=46 h=11
    static let other93 = Color(hex: 0x31362F) // #31362F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1052 y=2145 w=22 h=15
    static let other94 = Color(hex: 0xD5BBBA) // #D5BBBA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=555 y=687 w=32 h=13
    static let other95 = Color(hex: 0xE1E0DB) // #E1E0DB — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=247 y=2040 w=25 h=26
    static let other96 = Color(hex: 0x837B5F) // #837B5F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=149 y=789 w=22 h=26
    static let other97 = Color(hex: 0xDBC6B1) // #DBC6B1 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=446 y=1086 w=22 h=10
    static let other98 = Color(hex: 0xD9C1BF) // #D9C1BF — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=460 y=644 w=16 h=13
    static let other99 = Color(hex: 0xD1CCB8) // #D1CCB8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=695 y=2056 w=34 h=16
    static let other100 = Color(hex: 0xAEABA9) // #AEABA9 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=224 y=1333 w=32 h=8
    static let other101 = Color(hex: 0xDBD4CF) // #DBD4CF — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=997 y=1692 w=20 h=14
    static let other102 = Color(hex: 0x95928D) // #95928D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=357 y=1998 w=41 h=10
    static let other103 = Color(hex: 0xCAAA9D) // #CAAA9D — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=1006 w=13 h=15
    static let other104 = Color(hex: 0x605E5A) // #605E5A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=961 y=1961 w=27 h=18
    static let textSecondary = Color(hex: 0x6C6C6C) // #6C6C6C — light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
    static let other105 = Color(hex: 0xA18577) // #A18577 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=271 y=2069 w=34 h=9
    static let other106 = Color(hex: 0xD9C7CB) // #D9C7CB — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=445 y=826 w=21 h=20
    static let other107 = Color(hex: 0xC5A99C) // #C5A99C — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=788 w=14 h=19
    static let other108 = Color(hex: 0xFFFCFB) // #FFFCFB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=327 y=683 w=16 h=18
    static let other109 = Color(hex: 0x899096) // #899096 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
    static let other110 = Color(hex: 0x937E79) // #937E79 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
    static let other111 = Color(hex: 0xBF9A8A) // #BF9A8A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=634 w=16 h=19
    static let other112 = Color(hex: 0xD4B7B3) // #D4B7B3 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=585 y=752 w=22 h=9
    static let other113 = Color(hex: 0x150C0F) // #150C0F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=74 y=2091 w=35 h=14
    static let other114 = Color(hex: 0xDBC8C2) // #DBC8C2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=536 y=839 w=14 h=10
    static let other115 = Color(hex: 0xD9BBB9) // #D9BBB9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=550 y=766 w=35 h=9
    static let other116 = Color(hex: 0xBBBBB3) // #BBBBB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=860 y=1965 w=20 h=14
    static let other117 = Color(hex: 0xA0A5A9) // #A0A5A9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=382 y=1899 w=20 h=15
    static let other118 = Color(hex: 0xD8D8CE) // #D8D8CE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=205 y=2104 w=30 h=11
    static let other119 = Color(hex: 0xD7BCB3) // #D7BCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=650 y=818 w=26 h=9
    static let other120 = Color(hex: 0xCFAFA2) // #CFAFA2 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=979 w=13 h=19
    static let other121 = Color(hex: 0xDCBEB6) // #DCBEB6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=450 y=618 w=24 h=8
    static let other122 = Color(hex: 0x9C9A9B) // #9C9A9B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=418 y=1968 w=23 h=11
    static let other123 = Color(hex: 0xA5A9AA) // #A5A9AA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=599 y=1928 w=18 h=10
    static let other124 = Color(hex: 0xAAB9B4) // #AAB9B4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=716 y=1938 w=21 h=14
    static let other125 = Color(hex: 0xDDBCB3) // #DDBCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=981 w=19 h=9
    static let other126 = Color(hex: 0xB9CCD3) // #B9CCD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=551 y=1811 w=16 h=15
    static let other127 = Color(hex: 0xD9DCD7) // #D9DCD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=389 y=2042 w=31 h=19
    static let other128 = Color(hex: 0xC8C1B7) // #C8C1B7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=921 y=1987 w=22 h=10
    static let other129 = Color(hex: 0xA18175) // #A18175 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=248 y=2068 w=20 h=12
    static let other130 = Color(hex: 0xC3D1D4) // #C3D1D4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=330 y=1714 w=8 h=23
    static let other131 = Color(hex: 0x8F7D7B) // #8F7D7B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=147 y=2055 w=18 h=12
    static let other132 = Color(hex: 0xD4CDC8) // #D4CDC8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1059 y=1759 w=11 h=17
    static let other133 = Color(hex: 0x676461) // #676461 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1037 y=1742 w=17 h=13
    static let other134 = Color(hex: 0xC1D1DA) // #C1D1DA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=1735 w=23 h=8
    static let other135 = Color(hex: 0xB0BCB8) // #B0BCB8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=772 y=1935 w=27 h=12
    static let other136 = Color(hex: 0x867F6D) // #867F6D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=218 y=790 w=9 h=19
    static let other137 = Color(hex: 0x9C9B97) // #9C9B97 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=404 y=1995 w=20 h=8
    static let other138 = Color(hex: 0x9B9692) // #9B9692 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=321 y=2017 w=25 h=10
    static let other139 = Color(hex: 0xE0CFD7) // #E0CFD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=439 y=858 w=10 h=19
    static let other140 = Color(hex: 0xE2E4D9) // #E2E4D9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=204 y=2035 w=22 h=9
    static let other141 = Color(hex: 0x928889) // #928889 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=184 y=2023 w=14 h=11
    static let other142 = Color(hex: 0x878B8E) // #878B8E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=115 y=1938 w=17 h=8
    static let other143 = Color(hex: 0xDFCCC6) // #DFCCC6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=535 y=851 w=15 h=9
    static let other144 = Color(hex: 0xC3D4DE) // #C3D4DE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=392 y=1724 w=11 h=14
    static let other145 = Color(hex: 0xDFE0D8) // #DFE0D8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=236 y=2042 w=6 h=24
    static let other146 = Color(hex: 0xEBE5E1) // #EBE5E1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1779 w=38 h=6
    static let other147 = Color(hex: 0xC0A8A6) // #C0A8A6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=748 w=12 h=9
    static let other148 = Color(hex: 0xC6A9A1) // #C6A9A1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=770 w=12 h=10
    static let other149 = Color(hex: 0x948781) // #948781 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=166 y=2030 w=15 h=12
    static let other150 = Color(hex: 0x9CA09F) // #9CA09F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=443 y=1921 w=20 h=11
    static let other151 = Color(hex: 0x999798) // #999798 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=406 y=1969 w=15 h=11
    static let other152 = Color(hex: 0x9F9289) // #9F9289 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=297 y=2030 w=26 h=11
    static let other153 = Color(hex: 0x91847E) // #91847E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2035 w=13 h=12
    static let chromatic8 = Color(hex: 0x038026) // #038026 — light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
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
    static let rounded7: CGFloat = 7 // 2 occurrences · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=108 y=824 w=107 h=80
    static let rounded10: CGFloat = 10 // 1 occurrence · 1/2 screens · confidence 0.53 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    static let pill14: CGFloat = 14 // 3 occurrences · 1/2 screens · confidence 0.78 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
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
