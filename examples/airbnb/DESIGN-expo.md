# Airbnb (iOS) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#FFFFFF", // light mode — 24 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
  other: "#FCFAFA", // light mode — 0.33 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=359 y=660 w=192 h=96
  separator: "#DCDCDC", // light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
  chromatic: "#0073E5", // light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
  other2: "#ECF8EE", // light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
  other3: "#E5DAD3", // light mode — 0.17 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=642 y=828 w=225 h=72
  other4: "#F2F2F2", // light mode — 0.16 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1014 y=657 w=84 h=84
  chromatic2: "#FF385C", // light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
  other5: "#DFD7D2", // light mode — 0.1 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1692 w=137 h=85
  other6: "#DBC7C8", // light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=254 y=618 w=159 h=39
  other7: "#E5E3DF", // light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=111 y=828 w=95 h=72
  other8: "#FCFCFD", // light mode — 0.06 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=257 y=705 w=118 h=51
  other9: "#EBEBEB", // light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=3
  other10: "#E8E8E6", // light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=235 y=828 w=67 h=72
  other11: "#F8F8F8", // light mode — 0.05 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=94 y=517 w=154 h=59
  other12: "#CFBABB", // light mode — 0.04 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1015 y=633 w=58 h=61
  other13: "#D8D3CF", // light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=828 y=1692 w=75 h=42
  other14: "#100B0B", // light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=107 y=2111 w=42 h=52
  other15: "#E7E5E2", // light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=199 y=828 w=40 h=72
  other16: "#353631", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1038 y=2156 w=36 h=56
  other17: "#ACC3D1", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=485 y=1692 w=45 h=46
  other18: "#DABFBA", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=548 y=770 w=59 h=23
  other19: "#180E0F", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=107 y=2067 w=47 h=55
  chromatic3: "#B19872", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=1123 w=41 h=47
  other20: "#D5BFA7", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=357 y=1214 w=51 h=43
  other21: "#545D62", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=479 y=1741 w=45 h=46
  other22: "#D8C2AA", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=349 y=1184 w=39 h=46
  other23: "#DFE3D8", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=194 y=2038 w=45 h=33
  other24: "#C0A88C", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=255 y=1184 w=64 h=28
  other25: "#D7DAD4", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=402 y=2042 w=52 h=27
  other26: "#C8ACA1", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=800 w=33 h=44
  other27: "#ACA9A6", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=121 y=1334 w=122 h=14
  other28: "#BFC3C2", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1006 y=1928 w=67 h=31
  other29: "#CBB59D", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=497 y=1201 w=33 h=57
  other30: "#140B0C", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=106 y=2094 w=45 h=69
  other31: "#AFC2D1", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=529 y=1740 w=38 h=47
  other32: "#CDB5B5", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=557 y=699 w=46 h=47
  other33: "#B7BFBD", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1007 y=1900 w=46 h=27
  other34: "#E1DBD5", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=619 y=1692 w=46 h=31
  other35: "#D3BAA3", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=397 y=1200 w=33 h=41
  other36: "#9F9995", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=274 y=2002 w=82 h=22
  other37: "#D2D8CE", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=434 y=2069 w=49 h=26
  other38: "#D8BBB6", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=548 y=759 w=59 h=17
  other39: "#CEB8A0", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=516 y=1205 w=26 h=49
  other40: "#150F11", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=75 y=2069 w=38 h=33
  other41: "#C7C2BA", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=879 y=1976 w=45 h=29
  other42: "#9FA3A1", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=529 y=1938 w=39 h=32
  textPrimary: "#222222", // light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
  other43: "#E0BEB2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
  other44: "#C2AEAF", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=704 w=37 h=41
  other45: "#BEBDBB", // light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=1082 y=1840 w=16 h=40
  other46: "#CBAFA4", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=109 y=790 w=36 h=55
  other47: "#BBC3C0", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1010 y=1924 w=44 h=14
  other48: "#CFB8B8", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=555 y=696 w=41 h=18
  other49: "#D4D9D3", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=436 y=2043 w=28 h=28
  other50: "#D6BCBD", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=512 y=771 w=35 h=16
  other51: "#251807", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1048 y=2264 w=26 h=41
  other52: "#BBB4B2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=203 y=1298 w=61 h=23
  other53: "#B7B0AF", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=199 y=1315 w=68 h=13
  other54: "#FCFFFF", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=218 y=843 w=35 h=35
  other55: "#84795B", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=114 y=789 w=42 h=26
  other56: "#A6C1D2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=532 y=1701 w=31 h=36
  other57: "#D7CBCF", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=380 y=841 w=24 h=37
  other58: "#D7C6C6", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=223 y=634 w=38 h=23
  other59: "#BBBBB9", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1949 w=44 h=11
  chromatic4: "#B69E7C", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=256 y=1123 w=27 h=23
  other60: "#575F63", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=466 y=1742 w=34 h=49
  other61: "#A8A5A2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=134 y=1344 w=84 h=9
  other62: "#F8F9FB", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1147 y=1754 w=22 h=31
  other63: "#CDC7C5", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1039 y=1803 w=57 h=13
  other64: "#C5C4C0", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1041 y=1818 w=41 h=26
  other65: "#C1BDB8", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
  other66: "#93807C", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=162 y=2056 w=33 h=15
  chromatic5: "#764B2B", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1029 y=2114 w=23 h=22
  chromatic6: "#B9632A", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1058 y=1168 w=15 h=37
  chromatic7: "#CB9E77", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=876 y=1262 w=40 h=12
  other67: "#848377", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=243 y=798 w=56 h=17
  other68: "#F4F8FA", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1145 y=1705 w=23 h=32
  other69: "#65615F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1027 y=1744 w=26 h=34
  other70: "#F2F4F6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1138 y=1737 w=32 h=21
  other71: "#CDD3C9", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=435 y=2092 w=40 h=17
  other72: "#949492", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=411 y=1981 w=50 h=14
  other73: "#CFB4B9", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=554 y=729 w=30 h=16
  other74: "#C5C1B6", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=875 y=1981 w=26 h=15
  other75: "#D1BDBF", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=264 y=838 w=17 h=39
  other76: "#E8CDC4", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=854 w=39 h=9
  other77: "#C8ACA9", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
  other78: "#898578", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=244 y=789 w=36 h=15
  other79: "#D4BAB6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=549 y=751 w=57 h=14
  other80: "#959DA0", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=415 y=1904 w=29 h=12
  other81: "#96999E", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=411 y=1919 w=31 h=12
  other82: "#C0ACAB", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
  other83: "#94959A", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=402 y=1927 w=41 h=11
  other84: "#CDB3B2", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=589 y=727 w=16 h=19
  other85: "#D2BABA", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=556 y=692 w=40 h=10
  other86: "#E0CFD3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=446 y=859 w=19 h=24
  other87: "#ADB1B2", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=528 y=1915 w=47 h=12
  other88: "#AFC6D4", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=485 y=1706 w=21 h=23
  other89: "#D9BFA8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=423 y=1192 w=27 h=18
  other90: "#D7C5C3", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=222 y=635 w=16 h=19
  other91: "#DCCACA", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=268 y=618 w=19 h=19
  other92: "#B7B9B6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=878 y=1950 w=46 h=11
  other93: "#31362F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1052 y=2145 w=22 h=15
  other94: "#D5BBBA", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=555 y=687 w=32 h=13
  other95: "#E1E0DB", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=247 y=2040 w=25 h=26
  other96: "#837B5F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=149 y=789 w=22 h=26
  other97: "#DBC6B1", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=446 y=1086 w=22 h=10
  other98: "#D9C1BF", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=460 y=644 w=16 h=13
  other99: "#D1CCB8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=695 y=2056 w=34 h=16
  other100: "#AEABA9", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=224 y=1333 w=32 h=8
  other101: "#DBD4CF", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=997 y=1692 w=20 h=14
  other102: "#95928D", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=357 y=1998 w=41 h=10
  other103: "#CAAA9D", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=1006 w=13 h=15
  other104: "#605E5A", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=961 y=1961 w=27 h=18
  textSecondary: "#6C6C6C", // light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
  other105: "#A18577", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=271 y=2069 w=34 h=9
  other106: "#D9C7CB", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=445 y=826 w=21 h=20
  other107: "#C5A99C", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=788 w=14 h=19
  other108: "#FFFCFB", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=327 y=683 w=16 h=18
  other109: "#899096", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
  other110: "#937E79", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
  other111: "#BF9A8A", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=634 w=16 h=19
  other112: "#D4B7B3", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=585 y=752 w=22 h=9
  other113: "#150C0F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=74 y=2091 w=35 h=14
  other114: "#DBC8C2", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=536 y=839 w=14 h=10
  other115: "#D9BBB9", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=550 y=766 w=35 h=9
  other116: "#BBBBB3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=860 y=1965 w=20 h=14
  other117: "#A0A5A9", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=382 y=1899 w=20 h=15
  other118: "#D8D8CE", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=205 y=2104 w=30 h=11
  other119: "#D7BCB3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=650 y=818 w=26 h=9
  other120: "#CFAFA2", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=979 w=13 h=19
  other121: "#DCBEB6", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=450 y=618 w=24 h=8
  other122: "#9C9A9B", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=418 y=1968 w=23 h=11
  other123: "#A5A9AA", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=599 y=1928 w=18 h=10
  other124: "#AAB9B4", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=716 y=1938 w=21 h=14
  other125: "#DDBCB3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=981 w=19 h=9
  other126: "#B9CCD3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=551 y=1811 w=16 h=15
  other127: "#D9DCD7", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=389 y=2042 w=31 h=19
  other128: "#C8C1B7", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=921 y=1987 w=22 h=10
  other129: "#A18175", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=248 y=2068 w=20 h=12
  other130: "#C3D1D4", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=330 y=1714 w=8 h=23
  other131: "#8F7D7B", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=147 y=2055 w=18 h=12
  other132: "#D4CDC8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1059 y=1759 w=11 h=17
  other133: "#676461", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1037 y=1742 w=17 h=13
  other134: "#C1D1DA", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=1735 w=23 h=8
  other135: "#B0BCB8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=772 y=1935 w=27 h=12
  other136: "#867F6D", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=218 y=790 w=9 h=19
  other137: "#9C9B97", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=404 y=1995 w=20 h=8
  other138: "#9B9692", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=321 y=2017 w=25 h=10
  other139: "#E0CFD7", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=439 y=858 w=10 h=19
  other140: "#E2E4D9", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=204 y=2035 w=22 h=9
  other141: "#928889", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=184 y=2023 w=14 h=11
  other142: "#878B8E", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=115 y=1938 w=17 h=8
  other143: "#DFCCC6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=535 y=851 w=15 h=9
  other144: "#C3D4DE", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=392 y=1724 w=11 h=14
  other145: "#DFE0D8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=236 y=2042 w=6 h=24
  other146: "#EBE5E1", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1779 w=38 h=6
  other147: "#C0A8A6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=748 w=12 h=9
  other148: "#C6A9A1", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=770 w=12 h=10
  other149: "#948781", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=166 y=2030 w=15 h=12
  other150: "#9CA09F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=443 y=1921 w=20 h=11
  other151: "#999798", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=406 y=1969 w=15 h=11
  other152: "#9F9289", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=297 y=2030 w=26 h=11
  other153: "#91847E", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2035 w=13 h=12
  chromatic8: "#038026", // light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
  accent: "#DA1249", // light mode — 2 occurrences · 2/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=296 y=2470 w=108 h=29
  // not measured: surface: no neutral surface color above 1% of the pixels
  // not measured: text_tertiary: no text of this contrast found
  // not measured: on_accent: no text found on the accent color
} as const;

// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
export const typography = {
  title3: { fontSize: 18, fontWeight: "600" }, // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=79 y=677 w=717 h=52
  title2: { fontSize: 16.5, fontWeight: "400" }, // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.92 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
  headline: { fontSize: 14.5, fontWeight: "600", lineHeight: 21 }, // 8 occurrences · 2/2 screens · confidence 0.92 · e.g. airbnb_search.png @ x=448 y=80 w=282 h=32
  body: { fontSize: 14, fontWeight: "400" }, // line height not measured: no multi-line text block; 6 occurrences · 1/2 screens · confidence 0.89 · e.g. airbnb_home.png @ x=918 y=93 w=176 h=30
  footnote: { fontSize: 13.5, fontWeight: "600", lineHeight: 16 }, // 9 occurrences · 1/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=616 y=1291 w=402 h=37
  caption: { fontSize: 12.5, fontWeight: "500" }, // line height not measured: no multi-line text block; 9 occurrences · 2/2 screens · confidence 0.94 · e.g. airbnb_home.png @ x=84 y=1347 w=383 h=28
  caption2: { fontSize: 12.5, fontWeight: "600" }, // line height not measured: no multi-line text block; 1 occurrence · 1/2 screens · confidence 0.94 · e.g. airbnb_search.png @ x=390 y=135 w=396 h=35
  caption3: { fontSize: 11, fontWeight: "600" }, // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=141 y=851 w=226 h=26
  caption4: { fontSize: 10, fontWeight: "700" }, // line height not measured: no multi-line text block; 3 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
  caption5: { fontSize: 10, fontWeight: "400" }, // line height not measured: no multi-line text block; 4 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=522 y=2470 w=125 h=23
} as const;

export const spacing = {
  margin: 28.5, // 7 occurrences · 2/2 screens · confidence 0.86 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
  cardPadding: 11.5, // 1 occurrence · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
  // not measured: gutter: no side-by-side shapes
  // not measured: stack_gap: no stacked shapes
  // not measured: list_row_height: no stacked hairlines with equal spacing
  separatorThickness: 1, // 6 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
  grid: 4, // 5 occurrences · 2/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
  // not measured: status_bar_height: no status bar in the capture (e.g. web page)
  navBarHeight: 72, // 1 occurrence · 1/2 screens · confidence 0.6 · e.g. airbnb_home.png @ x=0 y=0 w=1170 h=219
  tabBarHeight: 65, // 1 occurrence · 1/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=195
} as const;

export const radii = {
  rounded7: 7, // 2 occurrences · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=108 y=824 w=107 h=80
  rounded10: 10, // 1 occurrence · 1/2 screens · confidence 0.53 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
  pill14: 14, // 3 occurrences · 1/2 screens · confidence 0.78 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
} as const;
```

## 2. StyleSheet

```ts
import { StyleSheet } from "react-native";
import { colors, typography, spacing, radii } from "./theme";

export const styles = StyleSheet.create({
  screen: {
    backgroundColor: colors.background,
  },
  card: {
    padding: spacing.cardPadding,
  },
  title: {
    ...typography.title2,
    color: colors.textPrimary,
  },
  body: {
    ...typography.body,
    color: colors.textPrimary,
  },
  caption: {
    ...typography.caption,
    color: colors.textSecondary,
  },
  button: {
    backgroundColor: colors.accent,
    borderRadius: radii.pill14,
  },
});
```

## 3. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `airbnb_home.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `airbnb_search.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
