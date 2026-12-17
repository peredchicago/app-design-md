# Airbnb (iOS) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#FFFFFF", // light mode — 23 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
  separator: "#DCDCDC", // light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
  chromatic: "#0073E5", // light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
  other: "#ECF8EE", // light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
  chromatic2: "#FF385C", // light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
  other2: "#F2F2F2", // light mode — 0.14 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1014 y=657 w=84 h=84
  other3: "#EBEBEB", // light mode — 0.06 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=3
  chromatic3: "#B19872", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=1123 w=41 h=47
  other4: "#0F0A0C", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=83 y=2107 w=27 h=46
  other5: "#9F9995", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=274 y=2002 w=82 h=22
  textPrimary: "#222222", // light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
  other6: "#E0BEB2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
  other7: "#C2AEAF", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=704 w=37 h=41
  other8: "#FBFBFB", // light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=92 y=2200 w=22 h=19
  other9: "#A6C1D2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=532 y=1701 w=31 h=36
  other10: "#C1BDB8", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
  chromatic4: "#B9632A", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1058 y=1168 w=15 h=37
  other11: "#F4F8FA", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1145 y=1705 w=23 h=32
  other12: "#F2F4F6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1138 y=1737 w=32 h=21
  other13: "#93807C", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=162 y=2056 w=33 h=15
  other14: "#C8ACA9", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
  other15: "#C0ACAB", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
  other16: "#E0CFD3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=446 y=859 w=19 h=24
  other17: "#DBC6B1", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=446 y=1086 w=22 h=10
  other18: "#D9C1BF", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=460 y=644 w=16 h=13
  other19: "#BDBCB7", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=891 y=1959 w=33 h=11
  other20: "#95928D", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=357 y=1998 w=41 h=10
  textSecondary: "#6C6C6C", // light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
  other21: "#AAA7A6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=219 y=1338 w=38 h=8
  other22: "#959DA0", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=415 y=1904 w=29 h=12
  other23: "#A18577", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=271 y=2069 w=34 h=9
  other24: "#899096", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
  other25: "#BF9A8A", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=634 w=16 h=19
  other26: "#CCB49D", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=545 y=1102 w=16 h=17
  other27: "#DBC8C2", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=536 y=839 w=14 h=10
  other28: "#D9BBB9", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=550 y=766 w=35 h=9
  other29: "#BBBBB3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=860 y=1965 w=20 h=14
  other30: "#A0A5A9", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=382 y=1899 w=20 h=15
  other31: "#CCB2B1", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=611 y=726 w=9 h=22
  other32: "#D2B9BC", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=530 y=751 w=17 h=14
  other33: "#A9A6A3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=253 y=1340 w=20 h=11
  other34: "#B5AEAD", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=200 y=1326 w=38 h=7
  other35: "#D7BCB3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=650 y=818 w=26 h=9
  other36: "#E1DAD7", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=607 y=1719 w=14 h=16
  other37: "#CFAFA2", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=979 w=13 h=19
  other38: "#DCBEB6", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=450 y=618 w=24 h=8
  other39: "#9C9A9B", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=418 y=1968 w=23 h=11
  other40: "#979A9F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=399 y=1920 w=19 h=11
  other41: "#937E79", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
  other42: "#A5A9AA", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=599 y=1928 w=18 h=10
  other43: "#DDBCB3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=981 w=19 h=9
  other44: "#B9CCD3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=551 y=1811 w=16 h=15
  other45: "#D8C4C3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=213 y=619 w=19 h=12
  other46: "#A18175", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=248 y=2068 w=20 h=12
  other47: "#C3D1D4", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=330 y=1714 w=8 h=23
  other48: "#8F7D7B", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=147 y=2055 w=18 h=12
  other49: "#D4CDC8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1059 y=1759 w=11 h=17
  other50: "#C1D1DA", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=1735 w=23 h=8
  other51: "#B0BCB8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=772 y=1935 w=27 h=12
  other52: "#867F6D", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=218 y=790 w=9 h=19
  other53: "#949293", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=279 y=1959 w=28 h=8
  other54: "#9C9B97", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=404 y=1995 w=20 h=8
  other55: "#D2B5B1", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=747 w=21 h=8
  other56: "#9B9692", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=321 y=2017 w=25 h=10
  other57: "#E0CFD7", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=439 y=858 w=10 h=19
  other58: "#928889", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=184 y=2023 w=14 h=11
  other59: "#878B8E", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=115 y=1938 w=17 h=8
  other60: "#CBD1C9", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=410 y=2092 w=24 h=7
  other61: "#DFCCC6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=535 y=851 w=15 h=9
  other62: "#C3D4DE", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=392 y=1724 w=11 h=14
  other63: "#C7ACA3", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=111 y=784 w=14 h=10
  other64: "#EBE5E1", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1779 w=38 h=6
  other65: "#C0A8A6", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=748 w=12 h=9
  other66: "#FBF9F8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=379 y=706 w=10 h=12
  other67: "#C6A9A1", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=770 w=12 h=10
  other68: "#DBD4CE", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=1064 y=1707 w=18 h=10
  other69: "#C5C2BB", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=896 y=1972 w=23 h=7
  other70: "#948781", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=166 y=2030 w=15 h=12
  other71: "#9CA09F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=443 y=1921 w=20 h=11
  other72: "#999798", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=406 y=1969 w=15 h=11
  other73: "#9F9289", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=297 y=2030 w=26 h=11
  other74: "#91847E", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2035 w=13 h=12
  chromatic5: "#038026", // light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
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
  rounded10: 10, // 1 occurrence · 1/2 screens · confidence 0.54 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
  pill14: 14, // 3 occurrences · 1/2 screens · confidence 0.81 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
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
