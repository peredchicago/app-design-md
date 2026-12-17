# Spotify (mobile web) — Expo / React Native values, measured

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
  icon: "#EFEFEF", // dark mode — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=1359 w=116 h=124
  other6: "#0C0D11", // dark mode — 0.07 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_playlist.png @ x=48 y=2405 w=144 h=63
  icon2: "#C1DCE6", // dark mode — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=135 y=1848 w=57 h=75
  icon3: "#050505", // dark mode — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
  other7: "#B3B3B3", // dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
  icon4: "#707070", // dark mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=661 y=623 w=102 h=61
  icon5: "#031601", // dark mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2383 w=48 h=20
  icon6: "#031201", // dark mode — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=123 y=2399 w=14 h=19
  icon7: "#414145", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=1018 y=2327 w=50 h=15
  icon8: "#040106", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=1657 w=36 h=12
  icon9: "#343434", // dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=449 y=876 w=14 h=14
  icon10: "#0F0907", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
  icon11: "#171821", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=48 y=2355 w=20 h=20
  icon12: "#010C18", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
  icon13: "#C5D6DE", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
  icon14: "#020F20", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=744 y=2399 w=12 h=17
  icon15: "#656565", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=804 y=671 w=15 h=13
  textSecondary: "#939393", // dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
  // not measured: separator: no hairline found
  // not measured: text_tertiary: no text of this contrast found
} as const;

// Font family: SF Pro (assumed) — iOS Safari system font assumed
// Letter spacing: not measured
export const typography = {
  largeTitle: { fontSize: 24, fontWeight: "700" }, // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.79 · e.g. spotify_playlist.png @ x=49 y=749 w=504 h=66
  title1: { fontSize: 20, fontWeight: "700", lineHeight: 24 }, // 4 occurrences · 1/3 screens · confidence 0.78 · e.g. spotify_home.png @ x=48 y=1099 w=405 h=57
  title2: { fontSize: 18, fontWeight: "700" }, // line height not measured: no multi-line text block; 2 occurrences · 2/3 screens · confidence 0.8 · e.g. spotify_home.png @ x=135 y=63 w=176 h=48
  title3: { fontSize: 16.5, fontWeight: "500", lineHeight: 22 }, // 21 occurrences · 3/3 screens · confidence 0.79 · e.g. spotify_search.png @ x=75 y=672 w=125 h=37
  body: { fontSize: 13, fontWeight: "500", lineHeight: 17.8 }, // 10 occurrences · 2/3 screens · confidence 0.79 · e.g. spotify_playlist.png @ x=49 y=866 w=589 h=29
  headline: { fontSize: 13, fontWeight: "700" }, // line height not measured: no multi-line text block; 7 occurrences · 3/3 screens · confidence 0.77 · e.g. spotify_home.png @ x=166 y=277 w=156 h=32
  subheadline: { fontSize: 11, fontWeight: "500", lineHeight: 15.2 }, // 15 occurrences · 3/3 screens · confidence 0.8 · e.g. spotify_home.png @ x=98 y=795 w=946 h=30
} as const;

export const spacing = {
  margin: 16, // 13 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1281 w=514 h=276
  cardPadding: 9, // 12 occurrences · 1/3 screens · confidence 0.88 · e.g. spotify_search.png @ x=48 y=1605 w=514 h=276
  gutter: 16, // 5 occurrences · 1/3 screens · confidence 0.95 · e.g. spotify_search.png @ x=48 y=1281 w=1075 h=276
  stackGap: 16, // 8 occurrences · 1/3 screens · confidence 0.92 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
  // not measured: list_row_height: no stacked hairlines with equal spacing
  // not measured: separator_thickness: no hairline found
  // not measured: grid: fewer than 3 distinct spacing values to detect a grid
  // not measured: status_bar_height: not applicable: web page capture (no system status bar)
  navBarHeight: 56, // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
  // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
} as const;

export const radii = {
  rounded6: 6, // 7 occurrences · 2/3 screens · confidence 0.86 · e.g. spotify_search.png @ x=48 y=1281 w=514 h=276
  pill: 9999, // capsule (fully rounded); 4 occurrences · 2/3 screens · confidence 0.84 · e.g. spotify_home.png @ x=651 y=36 w=279 h=96
  // 1: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_playlist.png @ x=649 y=216 w=170 h=292)
  // 4: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132)
  // 8.5: observed, not confirmed (2 occurrences · 1/3 screens · confidence 0.62 · e.g. spotify_search.png @ x=48 y=633 w=512 h=276)
  // 14.5: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276)
  // 19: observed, not confirmed (1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276)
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
    ...typography.largeTitle,
    color: colors.surface3,
  },
  body: {
    ...typography.body,
    color: colors.surface3,
  },
  caption: {
    ...typography.subheadline,
    color: colors.textSecondary,
  },
  button: {
    backgroundColor: colors.accent,
    borderRadius: radii.pill,
    minHeight: 32,
  },
});
```

## 3. Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
