# Airbnb (mobile web) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#FFFFFF", // light mode — 24 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=72 y=594 w=1026 h=1209
  other: "#FCFAFA", // light mode — 0.37 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=359 y=660 w=192 h=96
  separator: "#DCDCDC", // light mode — 0.21 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
  chromatic: "#0073E5", // light mode — 0.2 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=886 y=69 w=238 h=78
  other2: "#ECF8EE", // light mode — 0.18 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=114 y=1683 w=315 h=60
  other3: "#E5DAD3", // light mode — 0.17 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=642 y=828 w=225 h=72
  chromatic2: "#FF385C", // light mode — 0.15 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120
  other4: "#DBC7C8", // light mode — 0.07 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=254 y=618 w=159 h=39
  icon: "#CFBABB", // light mode — 0.03 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1015 y=633 w=58 h=61
  icon2: "#353631", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1038 y=2156 w=36 h=56
  icon3: "#C8ACA1", // light mode — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=96 y=800 w=33 h=44
  icon4: "#E6E5E2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=202 y=828 w=21 h=31
  icon5: "#B7BFBD", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1007 y=1900 w=46 h=27
  icon6: "#CEB8A0", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=516 y=1205 w=26 h=49
  textPrimary: "#222222", // light mode — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. airbnb_search.png @ x=790 y=1416 w=28 h=26
  icon7: "#251807", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1048 y=2264 w=26 h=41
  icon8: "#C1BDB8", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=920 y=1962 w=36 h=19
  icon9: "#CDB3B2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=589 y=727 w=16 h=19
  icon10: "#E0BEB2", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=730 y=618 w=39 h=13
  icon11: "#764B2B", // light mode — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1029 y=2114 w=23 h=22
  icon12: "#C5C1B6", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=875 y=1981 w=26 h=15
  icon13: "#A8A5A2", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=134 y=1344 w=84 h=9
  icon14: "#C8ACA9", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=116 y=766 w=29 h=16
  icon15: "#898578", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=244 y=789 w=36 h=15
  icon16: "#C0ACAB", // light mode — 2 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=113 y=747 w=30 h=10
  icon17: "#31362F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=1052 y=2145 w=22 h=15
  icon18: "#837B5F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=149 y=789 w=22 h=26
  icon19: "#DBBEB8", // light mode — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=586 y=772 w=21 h=8
  icon20: "#605E5A", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=961 y=1961 w=27 h=18
  textSecondary: "#6C6C6C", // light mode — 2 occurrences · 2/2 screens · confidence 0.9 · e.g. airbnb_home.png @ x=293 y=1410 w=14 h=14
  icon21: "#899096", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=161 y=1924 w=21 h=14
  icon22: "#A69992", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=424 y=2114 w=23 h=21
  icon23: "#44463E", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=603 y=1999 w=28 h=11
  icon24: "#BDB5B0", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=417 y=2022 w=14 h=20
  icon25: "#474143", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=879 y=2140 w=11 h=22
  icon26: "#937E79", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=138 y=2072 w=18 h=11
  icon27: "#443531", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=810 y=2066 w=15 h=24
  icon28: "#AAA6A8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=545 y=1873 w=23 h=14
  icon29: "#6F615F", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=891 y=2019 w=13 h=20
  icon30: "#4A3E33", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=719 y=2018 w=18 h=13
  icon31: "#BCC4C8", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=472 y=1843 w=13 h=21
  icon32: "#D8C3C0", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_search.png @ x=549 y=796 w=21 h=12
  icon33: "#584741", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=829 y=1998 w=12 h=22
  icon34: "#AEA09A", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=427 y=2086 w=16 h=13
  icon35: "#4D484C", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=72 y=2070 w=21 h=17
  icon36: "#A58680", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=467 y=2142 w=7 h=20
  icon37: "#5C5458", // light mode — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=922 y=2146 w=12 h=16
  chromatic3: "#038026", // light mode — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
  accent: "#DA1249", // light mode — 2 occurrences · 2/2 screens · confidence 0.7 · e.g. airbnb_home.png @ x=296 y=2470 w=108 h=29
  // not measured: surface: no neutral surface color above 1% of the pixels
  // not measured: text_tertiary: no text of this contrast found
  // not measured: on_accent: no text found on the accent color
} as const;

// Font family: SF Pro (assumed) — iOS Safari system font assumed
// Letter spacing: not measured
export const typography = {
  title2: { fontSize: 18, fontWeight: "600" }, // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=79 y=677 w=717 h=52
  title3: { fontSize: 16, fontWeight: "400" }, // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
  body: { fontSize: 14, fontWeight: "500" }, // line height not measured: no multi-line text block; 5 occurrences · 1/2 screens · confidence 0.74 · e.g. airbnb_home.png @ x=918 y=93 w=176 h=30
  headline: { fontSize: 14.5, fontWeight: "600", lineHeight: 21 }, // 8 occurrences · 2/2 screens · confidence 0.78 · e.g. airbnb_search.png @ x=448 y=80 w=282 h=32
  callout: { fontSize: 13, fontWeight: "600", lineHeight: 16 }, // 8 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=616 y=1291 w=402 h=37
  subheadline: { fontSize: 12, fontWeight: "400" }, // line height not measured: no multi-line text block; 11 occurrences · 2/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=84 y=1347 w=383 h=28
  footnote: { fontSize: 11, fontWeight: "600" }, // line height not measured: no multi-line text block; 2 occurrences · 1/2 screens · confidence 0.79 · e.g. airbnb_home.png @ x=141 y=851 w=226 h=26
  caption1: { fontSize: 10, fontWeight: "700" }, // line height not measured: no multi-line text block; 7 occurrences · 2/2 screens · confidence 0.8 · e.g. airbnb_search.png @ x=128 y=1697 w=289 h=26
} as const;

export const spacing = {
  margin: 28.5, // 6 occurrences · 2/2 screens · confidence 0.86 · e.g. airbnb_home.png @ x=83 y=1401 w=306 h=28
  cardPadding: 11.5, // 1 occurrence · 1/2 screens · confidence 0.65 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78
  // not measured: gutter: no side-by-side shapes
  // not measured: stack_gap: no stacked shapes
  // not measured: list_row_height: no stacked hairlines with equal spacing
  separatorThickness: 1, // 6 occurrences · 2/2 screens · confidence 0.95 · e.g. airbnb_home.png @ x=0 y=216 w=1170 h=3
  // not measured: grid: fewer than 3 distinct spacing values to detect a grid
  // not measured: status_bar_height: not applicable: web page capture (no system status bar)
  navBarHeight: 72, // 1 occurrence · 1/2 screens · confidence 0.6 · e.g. airbnb_home.png @ x=0 y=0 w=1170 h=219
  tabBarHeight: 65, // 1 occurrence · 1/2 screens · confidence 0.8 · e.g. airbnb_home.png @ x=0 y=2337 w=1170 h=195
} as const;

export const radii = {
  // 1: observed, not confirmed (1 occurrence · 1/2 screens · confidence 0.52 · e.g. airbnb_home.png @ x=208 y=824 w=103 h=79)
  // 7: observed, not confirmed (2 occurrences · 1/2 screens · confidence 0.64 · e.g. airbnb_home.png @ x=108 y=824 w=107 h=80)
  // 10: observed, not confirmed (1 occurrence · 1/2 screens · confidence 0.52 · e.g. airbnb_home.png @ x=84 y=48 w=120 h=120)
  // pill (capsule): observed, not confirmed (3 occurrences · 1/2 screens · confidence 0.76 · e.g. airbnb_home.png @ x=885 y=69 w=240 h=78)
  // not measured: no confirmed corner radius in tokens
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
    ...typography.caption1,
    color: colors.textSecondary,
  },
  button: {
    backgroundColor: colors.accent,
  },
});
```

## 3. Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `airbnb_home.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `airbnb_search.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
