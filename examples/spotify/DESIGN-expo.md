# Spotify (iOS) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#121212", // dark mode — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=0 y=0 w=1170 h=2322
  surface: "#2A2A2A", // dark mode — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=48 y=216 w=1074 h=798
  surface2: "#1F1F1F", // dark mode — 3.4 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=1281 w=513 h=276
  surface3: "#FFFFFF", // dark mode — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
  other: "#000000", // dark mode — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
  other2: "#3B3B3B", // dark mode — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=0 y=0 w=1170 h=168
  chromatic: "#E8115B", // dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=633 w=513 h=276
  other3: "#777777", // dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1929 w=513 h=276
  chromatic2: "#006450", // dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=633 w=513 h=276
  chromatic3: "#8400E7", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
  chromatic4: "#1E3264", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=957 w=513 h=276
  chromatic5: "#608108", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1605 w=513 h=276
  chromatic6: "#8C1932", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
  other4: "#DEDEDE", // dark mode — 0.7 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=658 y=216 w=161 h=283
  accent: "#1ED760", // dark mode — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=97 y=666 w=442 h=96
  chromatic7: "#148A08", // dark mode — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=2253 w=513 h=69
  chromatic8: "#0D73EC", // dark mode — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=2253 w=513 h=69
  other5: "#31333B", // dark mode — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=356 y=2147 w=148 h=175
  other6: "#EFEFEF", // dark mode — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1359 w=116 h=124
  other7: "#0C0D11", // dark mode — 0.08 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2405 w=144 h=63
  other8: "#C1DCE6", // dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=135 y=1848 w=57 h=75
  other9: "#F3F3F3", // dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1463 w=135 h=40
  other10: "#0B0C0D", // dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=351 y=2334 w=153 h=55
  other11: "#050505", // dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
  other12: "#2E2E36", // dark mode — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=447 y=2058 w=57 h=116
  other13: "#10150F", // dark mode — 0.03 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1108 y=1380 w=62 h=106
  other14: "#060708", // dark mode — 0.03 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=412 y=2389 w=43 h=28
  other15: "#C5DDE7", // dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=137 y=1812 w=55 h=59
  other16: "#B3B3B3", // dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
  other17: "#707070", // dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=661 y=623 w=102 h=61
  other18: "#ECECEC", // dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=131 y=1359 w=61 h=72
  other19: "#1B1B1B", // dark mode — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=207 y=1208 w=42 h=19
  other20: "#181711", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1066 y=1633 w=49 h=41
  other21: "#686868", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=767 y=622 w=52 h=57
  other22: "#100F15", // dark mode — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2393 w=69 h=27
  other23: "#1A1415", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1123 y=2058 w=47 h=39
  other24: "#F3FBFE", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=134 y=2202 w=104 h=44
  other25: "#D3DFE9", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=168 y=2290 w=75 h=32
  other26: "#181922", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=92 y=2355 w=43 h=32
  other27: "#E2EDF5", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=174 y=2253 w=79 h=35
  other28: "#130B0A", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=453 y=1617 w=43 h=53
  other29: "#F8FCFE", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=121 y=2058 w=53 h=49
  other30: "#031601", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2383 w=48 h=20
  other31: "#131516", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=383 y=2420 w=40 h=12
  other32: "#FCFDFF", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=149 y=2058 w=29 h=43
  other33: "#D5E1ED", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=206 y=2296 w=51 h=23
  other34: "#0E1012", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=937 y=2497 w=34 h=17
  other35: "#FBFBFB", // dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=433 y=761 w=39 h=26
  other36: "#031201", // dark mode — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2399 w=14 h=19
  other37: "#F1F8FD", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=177 y=2230 w=83 h=32
  other38: "#414145", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1018 y=2327 w=50 h=15
  other39: "#ECF5FC", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=175 y=2236 w=79 h=33
  other40: "#CFDEE5", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=69 y=2281 w=62 h=24
  other41: "#6B6B6B", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=770 y=660 w=46 h=24
  other42: "#131218", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=61 y=2378 w=43 h=25
  other43: "#030103", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1664 w=39 h=22
  other44: "#3B3C3F", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1012 y=2340 w=44 h=14
  other45: "#15141B", // dark mode — 2 occurrences · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=68 y=2369 w=25 h=22
  other46: "#1C1E1F", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=378 y=2399 w=30 h=15
  other47: "#DFEAF3", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=175 y=2261 w=36 h=24
  other48: "#2D2D2D", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=118 y=970 w=31 h=16
  other49: "#646464", // dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=760 y=652 w=14 h=31
  other50: "#26090B", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=643 y=1369 w=23 h=16
  other51: "#040106", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1657 w=36 h=12
  other52: "#100F0E", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=169 y=2481 w=23 h=18
  other53: "#161819", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=381 y=2412 w=37 h=12
  other54: "#1C1618", // dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1119 y=2074 w=18 h=23
  other55: "#DCE7EF", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=180 y=2277 w=32 h=17
  other56: "#272727", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=64 y=1048 w=20 h=19
  other57: "#08090B", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=418 y=2374 w=31 h=11
  other58: "#15161E", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=93 y=2379 w=24 h=16
  other59: "#343434", // dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=449 y=876 w=14 h=14
  other60: "#0F0907", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
  other61: "#EBF1FE", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=116 y=2114 w=22 h=23
  other62: "#160C0B", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=447 y=1643 w=17 h=17
  other63: "#13160F", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1105 y=1422 w=24 h=32
  other64: "#1E080A", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=592 y=1441 w=21 h=18
  other65: "#21080B", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=592 y=1450 w=24 h=23
  other66: "#041901", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=131 y=2377 w=32 h=10
  other67: "#010C18", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
  other68: "#C5D6DE", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
  other69: "#E9E9E9", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=143 y=1359 w=15 h=16
  other70: "#F8F8F8", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=433 y=750 w=9 h=15
  other71: "#020F20", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2399 w=12 h=17
  other72: "#2E0A0B", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=654 y=1531 w=20 h=16
  other73: "#212325", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=376 y=2391 w=16 h=8
  other74: "#0D140D", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1162 y=1416 w=8 h=27
  other75: "#1F1619", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1100 y=2079 w=15 h=13
  other76: "#ECEBE9", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=2197 w=20 h=11
  other77: "#021225", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2391 w=12 h=12
  other78: "#021328", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2381 w=12 h=14
  other79: "#E1E1E1", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=480 y=302 w=9 h=16
  other80: "#3E3E42", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1017 y=2338 w=33 h=6
  other81: "#2D3033", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=256 y=2356 w=16 h=12
  other82: "#29090C", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=661 y=1368 w=12 h=14
  other83: "#020E1C", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2412 w=12 h=10
  other84: "#F0F4FE", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=126 y=2090 w=15 h=15
  other85: "#232627", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=355 y=2383 w=15 h=10
  other86: "#CBDCE3", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=100 y=2301 w=17 h=10
  textSecondary: "#939393", // dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
  // not measured: separator: no hairline found
  // not measured: text_tertiary: no text of this contrast found
} as const;

// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
export const typography = {
  title: { fontSize: 24, fontWeight: "700" }, // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.94 · e.g. spotify_playlist.png @ x=49 y=749 w=504 h=66
  title2: { fontSize: 20, fontWeight: "700", lineHeight: 24 }, // 4 occurrences · 1/3 screens · confidence 0.93 · e.g. spotify_home.png @ x=48 y=1099 w=405 h=57
  title3: { fontSize: 18, fontWeight: "700" }, // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.95 · e.g. spotify_home.png @ x=135 y=63 w=176 h=48
  title4: { fontSize: 16.5, fontWeight: "500" }, // line height not measured: no multi-line text block; 9 occurrences · 3/3 screens · confidence 0.93 · e.g. spotify_home.png @ x=50 y=1713 w=358 h=37
  title5: { fontSize: 16.5, fontWeight: "700", lineHeight: 22 }, // 12 occurrences · 1/3 screens · confidence 0.94 · e.g. spotify_search.png @ x=75 y=672 w=125 h=37
  body: { fontSize: 13, fontWeight: "500", lineHeight: 17.8 }, // 10 occurrences · 2/3 screens · confidence 0.94 · e.g. spotify_playlist.png @ x=49 y=866 w=589 h=29
  headline: { fontSize: 13, fontWeight: "700" }, // line height not measured: no multi-line text block; 7 occurrences · 3/3 screens · confidence 0.92 · e.g. spotify_home.png @ x=166 y=277 w=156 h=32
  caption: { fontSize: 11.5, fontWeight: "500", lineHeight: 15.2 }, // 15 occurrences · 3/3 screens · confidence 0.94 · e.g. spotify_home.png @ x=98 y=795 w=946 h=30
} as const;

export const spacing = {
  margin: 16, // 13 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1281 w=514 h=276
  cardPadding: 9, // 12 occurrences · 1/3 screens · confidence 0.88 · e.g. spotify_search.png @ x=48 y=1605 w=514 h=276
  gutter: 16, // 5 occurrences · 1/3 screens · confidence 0.95 · e.g. spotify_search.png @ x=48 y=1281 w=1075 h=276
  stackGap: 16, // 8 occurrences · 1/3 screens · confidence 0.92 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
  // not measured: list_row_height: no stacked hairlines with equal spacing
  // not measured: separator_thickness: no hairline found
  // not measured: grid: absent from tokens
  // not measured: status_bar_height: no status bar in the capture (e.g. web page)
  navBarHeight: 56, // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
  // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
} as const;

export const radii = {
  rounded1: 1, // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=649 y=216 w=170 h=292
  rounded4: 4, // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
  rounded6: 6, // 7 occurrences · 2/3 screens · confidence 0.86 · e.g. spotify_search.png @ x=48 y=1281 w=514 h=276
  rounded85: 8.5, // 2 occurrences · 1/3 screens · confidence 0.62 · e.g. spotify_search.png @ x=48 y=633 w=512 h=276
  rounded145: 14.5, // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
  pill16: 16, // 3 occurrences · 2/3 screens · confidence 0.73 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
  rounded19: 19, // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
  pill28: 28, // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=954 y=1119 w=168 h=168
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
    backgroundColor: colors.surface,
    padding: spacing.cardPadding,
  },
  title: {
    ...typography.title,
    color: colors.surface3,
  },
  body: {
    ...typography.body,
    color: colors.surface3,
  },
  caption: {
    ...typography.caption,
    color: colors.textSecondary,
  },
  button: {
    backgroundColor: colors.accent,
    borderRadius: radii.pill16,
    minHeight: 32,
  },
});
```

## 3. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
