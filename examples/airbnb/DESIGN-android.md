# Airbnb (iOS) — Jetpack Compose values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment.

Values are iOS points used as dp (1 pt ≈ 1 dp).

## 1. Color Tokens

```kotlin
import androidx.compose.ui.graphics.Color

object AppColors {
    val background = Color(0xFFFFFFFF) // #FFFFFF — light mode — 24 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
    val other = Color(0xFFFCFAFA) // #FCFAFA — light mode — 0.33 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=359 y=660 w=192 h=96
    val separator = Color(0xFFDCDCDC) // #DCDCDC — light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
    val chromatic = Color(0xFF0073E5) // #0073E5 — light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
    val other2 = Color(0xFFECF8EE) // #ECF8EE — light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
    val other3 = Color(0xFFE5DAD3) // #E5DAD3 — light mode — 0.17 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=642 y=828 w=225 h=72
    val other4 = Color(0xFFF2F2F2) // #F2F2F2 — light mode — 0.16 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1014 y=657 w=84 h=84
    val chromatic2 = Color(0xFFFF385C) // #FF385C — light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    val other5 = Color(0xFFDFD7D2) // #DFD7D2 — light mode — 0.1 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1692 w=137 h=85
    val other6 = Color(0xFFDBC7C8) // #DBC7C8 — light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=254 y=618 w=159 h=39
    val other7 = Color(0xFFE5E3DF) // #E5E3DF — light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=111 y=828 w=95 h=72
    val other8 = Color(0xFFFCFCFD) // #FCFCFD — light mode — 0.06 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=257 y=705 w=118 h=51
    val other9 = Color(0xFFEBEBEB) // #EBEBEB — light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=3
    val other10 = Color(0xFFE8E8E6) // #E8E8E6 — light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=235 y=828 w=67 h=72
    val other11 = Color(0xFFF8F8F8) // #F8F8F8 — light mode — 0.05 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=94 y=517 w=154 h=59
    val other12 = Color(0xFFCFBABB) // #CFBABB — light mode — 0.04 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1015 y=633 w=58 h=61
    val other13 = Color(0xFFD8D3CF) // #D8D3CF — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=828 y=1692 w=75 h=42
    val other14 = Color(0xFF100B0B) // #100B0B — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=107 y=2111 w=42 h=52
    val other15 = Color(0xFFE7E5E2) // #E7E5E2 — light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=199 y=828 w=40 h=72
    val other16 = Color(0xFF353631) // #353631 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1038 y=2156 w=36 h=56
    val other17 = Color(0xFFACC3D1) // #ACC3D1 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=485 y=1692 w=45 h=46
    val other18 = Color(0xFFDABFBA) // #DABFBA — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=548 y=770 w=59 h=23
    val other19 = Color(0xFF180E0F) // #180E0F — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=107 y=2067 w=47 h=55
    val chromatic3 = Color(0xFFB19872) // #B19872 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=1123 w=41 h=47
    val other20 = Color(0xFFD5BFA7) // #D5BFA7 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=357 y=1214 w=51 h=43
    val other21 = Color(0xFF545D62) // #545D62 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=479 y=1741 w=45 h=46
    val other22 = Color(0xFFD8C2AA) // #D8C2AA — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=349 y=1184 w=39 h=46
    val other23 = Color(0xFFDFE3D8) // #DFE3D8 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=194 y=2038 w=45 h=33
    val other24 = Color(0xFFC0A88C) // #C0A88C — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=255 y=1184 w=64 h=28
    val other25 = Color(0xFFD7DAD4) // #D7DAD4 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=402 y=2042 w=52 h=27
    val other26 = Color(0xFFC8ACA1) // #C8ACA1 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=800 w=33 h=44
    val other27 = Color(0xFFACA9A6) // #ACA9A6 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=121 y=1334 w=122 h=14
    val other28 = Color(0xFFBFC3C2) // #BFC3C2 — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1006 y=1928 w=67 h=31
    val other29 = Color(0xFFCBB59D) // #CBB59D — light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=497 y=1201 w=33 h=57
    val other30 = Color(0xFF140B0C) // #140B0C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=106 y=2094 w=45 h=69
    val other31 = Color(0xFFAFC2D1) // #AFC2D1 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=529 y=1740 w=38 h=47
    val other32 = Color(0xFFCDB5B5) // #CDB5B5 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=557 y=699 w=46 h=47
    val other33 = Color(0xFFB7BFBD) // #B7BFBD — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1007 y=1900 w=46 h=27
    val other34 = Color(0xFFE1DBD5) // #E1DBD5 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=619 y=1692 w=46 h=31
    val other35 = Color(0xFFD3BAA3) // #D3BAA3 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=397 y=1200 w=33 h=41
    val other36 = Color(0xFF9F9995) // #9F9995 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=274 y=2002 w=82 h=22
    val other37 = Color(0xFFD2D8CE) // #D2D8CE — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=434 y=2069 w=49 h=26
    val other38 = Color(0xFFD8BBB6) // #D8BBB6 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=548 y=759 w=59 h=17
    val other39 = Color(0xFFCEB8A0) // #CEB8A0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=516 y=1205 w=26 h=49
    val other40 = Color(0xFF150F11) // #150F11 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=75 y=2069 w=38 h=33
    val other41 = Color(0xFFC7C2BA) // #C7C2BA — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=879 y=1976 w=45 h=29
    val other42 = Color(0xFF9FA3A1) // #9FA3A1 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=529 y=1938 w=39 h=32
    val textPrimary = Color(0xFF222222) // #222222 — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
    val other43 = Color(0xFFE0BEB2) // #E0BEB2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
    val other44 = Color(0xFFC2AEAF) // #C2AEAF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=704 w=37 h=41
    val other45 = Color(0xFFBEBDBB) // #BEBDBB — light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=1082 y=1840 w=16 h=40
    val other46 = Color(0xFFCBAFA4) // #CBAFA4 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=109 y=790 w=36 h=55
    val other47 = Color(0xFFBBC3C0) // #BBC3C0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1010 y=1924 w=44 h=14
    val other48 = Color(0xFFCFB8B8) // #CFB8B8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=555 y=696 w=41 h=18
    val other49 = Color(0xFFD4D9D3) // #D4D9D3 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=436 y=2043 w=28 h=28
    val other50 = Color(0xFFD6BCBD) // #D6BCBD — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=512 y=771 w=35 h=16
    val other51 = Color(0xFF251807) // #251807 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1048 y=2264 w=26 h=41
    val other52 = Color(0xFFBBB4B2) // #BBB4B2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=203 y=1298 w=61 h=23
    val other53 = Color(0xFFB7B0AF) // #B7B0AF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=199 y=1315 w=68 h=13
    val other54 = Color(0xFFFCFFFF) // #FCFFFF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=218 y=843 w=35 h=35
    val other55 = Color(0xFF84795B) // #84795B — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=114 y=789 w=42 h=26
    val other56 = Color(0xFFA6C1D2) // #A6C1D2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=532 y=1701 w=31 h=36
    val other57 = Color(0xFFD7CBCF) // #D7CBCF — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=380 y=841 w=24 h=37
    val other58 = Color(0xFFD7C6C6) // #D7C6C6 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=223 y=634 w=38 h=23
    val other59 = Color(0xFFBBBBB9) // #BBBBB9 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1949 w=44 h=11
    val chromatic4 = Color(0xFFB69E7C) // #B69E7C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=256 y=1123 w=27 h=23
    val other60 = Color(0xFF575F63) // #575F63 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=466 y=1742 w=34 h=49
    val other61 = Color(0xFFA8A5A2) // #A8A5A2 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=134 y=1344 w=84 h=9
    val other62 = Color(0xFFF8F9FB) // #F8F9FB — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1147 y=1754 w=22 h=31
    val other63 = Color(0xFFCDC7C5) // #CDC7C5 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1039 y=1803 w=57 h=13
    val other64 = Color(0xFFC5C4C0) // #C5C4C0 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1041 y=1818 w=41 h=26
    val other65 = Color(0xFFC1BDB8) // #C1BDB8 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
    val other66 = Color(0xFF93807C) // #93807C — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=162 y=2056 w=33 h=15
    val chromatic5 = Color(0xFF764B2B) // #764B2B — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1029 y=2114 w=23 h=22
    val chromatic6 = Color(0xFFB9632A) // #B9632A — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1058 y=1168 w=15 h=37
    val chromatic7 = Color(0xFFCB9E77) // #CB9E77 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=876 y=1262 w=40 h=12
    val other67 = Color(0xFF848377) // #848377 — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=243 y=798 w=56 h=17
    val other68 = Color(0xFFF4F8FA) // #F4F8FA — light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1145 y=1705 w=23 h=32
    val other69 = Color(0xFF65615F) // #65615F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1027 y=1744 w=26 h=34
    val other70 = Color(0xFFF2F4F6) // #F2F4F6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1138 y=1737 w=32 h=21
    val other71 = Color(0xFFCDD3C9) // #CDD3C9 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=435 y=2092 w=40 h=17
    val other72 = Color(0xFF949492) // #949492 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=411 y=1981 w=50 h=14
    val other73 = Color(0xFFCFB4B9) // #CFB4B9 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=554 y=729 w=30 h=16
    val other74 = Color(0xFFC5C1B6) // #C5C1B6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=875 y=1981 w=26 h=15
    val other75 = Color(0xFFD1BDBF) // #D1BDBF — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=264 y=838 w=17 h=39
    val other76 = Color(0xFFE8CDC4) // #E8CDC4 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=854 w=39 h=9
    val other77 = Color(0xFFC8ACA9) // #C8ACA9 — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
    val other78 = Color(0xFF898578) // #898578 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=244 y=789 w=36 h=15
    val other79 = Color(0xFFD4BAB6) // #D4BAB6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=549 y=751 w=57 h=14
    val other80 = Color(0xFF959DA0) // #959DA0 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=415 y=1904 w=29 h=12
    val other81 = Color(0xFF96999E) // #96999E — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=411 y=1919 w=31 h=12
    val other82 = Color(0xFFC0ACAB) // #C0ACAB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
    val other83 = Color(0xFF94959A) // #94959A — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=402 y=1927 w=41 h=11
    val other84 = Color(0xFFCDB3B2) // #CDB3B2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=589 y=727 w=16 h=19
    val other85 = Color(0xFFD2BABA) // #D2BABA — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=556 y=692 w=40 h=10
    val other86 = Color(0xFFE0CFD3) // #E0CFD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=446 y=859 w=19 h=24
    val other87 = Color(0xFFADB1B2) // #ADB1B2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=528 y=1915 w=47 h=12
    val other88 = Color(0xFFAFC6D4) // #AFC6D4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=485 y=1706 w=21 h=23
    val other89 = Color(0xFFD9BFA8) // #D9BFA8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=423 y=1192 w=27 h=18
    val other90 = Color(0xFFD7C5C3) // #D7C5C3 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=222 y=635 w=16 h=19
    val other91 = Color(0xFFDCCACA) // #DCCACA — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=268 y=618 w=19 h=19
    val other92 = Color(0xFFB7B9B6) // #B7B9B6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=878 y=1950 w=46 h=11
    val other93 = Color(0xFF31362F) // #31362F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1052 y=2145 w=22 h=15
    val other94 = Color(0xFFD5BBBA) // #D5BBBA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=555 y=687 w=32 h=13
    val other95 = Color(0xFFE1E0DB) // #E1E0DB — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=247 y=2040 w=25 h=26
    val other96 = Color(0xFF837B5F) // #837B5F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=149 y=789 w=22 h=26
    val other97 = Color(0xFFDBC6B1) // #DBC6B1 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=446 y=1086 w=22 h=10
    val other98 = Color(0xFFD9C1BF) // #D9C1BF — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=460 y=644 w=16 h=13
    val other99 = Color(0xFFD1CCB8) // #D1CCB8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=695 y=2056 w=34 h=16
    val other100 = Color(0xFFAEABA9) // #AEABA9 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=224 y=1333 w=32 h=8
    val other101 = Color(0xFFDBD4CF) // #DBD4CF — light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=997 y=1692 w=20 h=14
    val other102 = Color(0xFF95928D) // #95928D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=357 y=1998 w=41 h=10
    val other103 = Color(0xFFCAAA9D) // #CAAA9D — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=1006 w=13 h=15
    val other104 = Color(0xFF605E5A) // #605E5A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=961 y=1961 w=27 h=18
    val textSecondary = Color(0xFF6C6C6C) // #6C6C6C — light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
    val other105 = Color(0xFFA18577) // #A18577 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=271 y=2069 w=34 h=9
    val other106 = Color(0xFFD9C7CB) // #D9C7CB — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=445 y=826 w=21 h=20
    val other107 = Color(0xFFC5A99C) // #C5A99C — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=788 w=14 h=19
    val other108 = Color(0xFFFFFCFB) // #FFFCFB — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=327 y=683 w=16 h=18
    val other109 = Color(0xFF899096) // #899096 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
    val other110 = Color(0xFF937E79) // #937E79 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
    val other111 = Color(0xFFBF9A8A) // #BF9A8A — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=634 w=16 h=19
    val other112 = Color(0xFFD4B7B3) // #D4B7B3 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=585 y=752 w=22 h=9
    val other113 = Color(0xFF150C0F) // #150C0F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=74 y=2091 w=35 h=14
    val other114 = Color(0xFFDBC8C2) // #DBC8C2 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=536 y=839 w=14 h=10
    val other115 = Color(0xFFD9BBB9) // #D9BBB9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=550 y=766 w=35 h=9
    val other116 = Color(0xFFBBBBB3) // #BBBBB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=860 y=1965 w=20 h=14
    val other117 = Color(0xFFA0A5A9) // #A0A5A9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=382 y=1899 w=20 h=15
    val other118 = Color(0xFFD8D8CE) // #D8D8CE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=205 y=2104 w=30 h=11
    val other119 = Color(0xFFD7BCB3) // #D7BCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=650 y=818 w=26 h=9
    val other120 = Color(0xFFCFAFA2) // #CFAFA2 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=979 w=13 h=19
    val other121 = Color(0xFFDCBEB6) // #DCBEB6 — light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=450 y=618 w=24 h=8
    val other122 = Color(0xFF9C9A9B) // #9C9A9B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=418 y=1968 w=23 h=11
    val other123 = Color(0xFFA5A9AA) // #A5A9AA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=599 y=1928 w=18 h=10
    val other124 = Color(0xFFAAB9B4) // #AAB9B4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=716 y=1938 w=21 h=14
    val other125 = Color(0xFFDDBCB3) // #DDBCB3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=981 w=19 h=9
    val other126 = Color(0xFFB9CCD3) // #B9CCD3 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=551 y=1811 w=16 h=15
    val other127 = Color(0xFFD9DCD7) // #D9DCD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=389 y=2042 w=31 h=19
    val other128 = Color(0xFFC8C1B7) // #C8C1B7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=921 y=1987 w=22 h=10
    val other129 = Color(0xFFA18175) // #A18175 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=248 y=2068 w=20 h=12
    val other130 = Color(0xFFC3D1D4) // #C3D1D4 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=330 y=1714 w=8 h=23
    val other131 = Color(0xFF8F7D7B) // #8F7D7B — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=147 y=2055 w=18 h=12
    val other132 = Color(0xFFD4CDC8) // #D4CDC8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1059 y=1759 w=11 h=17
    val other133 = Color(0xFF676461) // #676461 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1037 y=1742 w=17 h=13
    val other134 = Color(0xFFC1D1DA) // #C1D1DA — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=1735 w=23 h=8
    val other135 = Color(0xFFB0BCB8) // #B0BCB8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=772 y=1935 w=27 h=12
    val other136 = Color(0xFF867F6D) // #867F6D — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=218 y=790 w=9 h=19
    val other137 = Color(0xFF9C9B97) // #9C9B97 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=404 y=1995 w=20 h=8
    val other138 = Color(0xFF9B9692) // #9B9692 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=321 y=2017 w=25 h=10
    val other139 = Color(0xFFE0CFD7) // #E0CFD7 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=439 y=858 w=10 h=19
    val other140 = Color(0xFFE2E4D9) // #E2E4D9 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=204 y=2035 w=22 h=9
    val other141 = Color(0xFF928889) // #928889 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=184 y=2023 w=14 h=11
    val other142 = Color(0xFF878B8E) // #878B8E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=115 y=1938 w=17 h=8
    val other143 = Color(0xFFDFCCC6) // #DFCCC6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=535 y=851 w=15 h=9
    val other144 = Color(0xFFC3D4DE) // #C3D4DE — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=392 y=1724 w=11 h=14
    val other145 = Color(0xFFDFE0D8) // #DFE0D8 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=236 y=2042 w=6 h=24
    val other146 = Color(0xFFEBE5E1) // #EBE5E1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1779 w=38 h=6
    val other147 = Color(0xFFC0A8A6) // #C0A8A6 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=748 w=12 h=9
    val other148 = Color(0xFFC6A9A1) // #C6A9A1 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=770 w=12 h=10
    val other149 = Color(0xFF948781) // #948781 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=166 y=2030 w=15 h=12
    val other150 = Color(0xFF9CA09F) // #9CA09F — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=443 y=1921 w=20 h=11
    val other151 = Color(0xFF999798) // #999798 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=406 y=1969 w=15 h=11
    val other152 = Color(0xFF9F9289) // #9F9289 — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=297 y=2030 w=26 h=11
    val other153 = Color(0xFF91847E) // #91847E — light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2035 w=13 h=12
    val chromatic8 = Color(0xFF038026) // #038026 — light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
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
    val rounded7 = RoundedCornerShape(7.dp) // 2 occurrences · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=108 y=824 w=107 h=80
    val rounded10 = RoundedCornerShape(10.dp) // 1 occurrence · 1/2 screens · confidence 0.53 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
    val pill14 = RoundedCornerShape(14.dp) // 3 occurrences · 1/2 screens · confidence 0.78 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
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
