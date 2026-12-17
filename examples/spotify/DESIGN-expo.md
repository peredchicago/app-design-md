# Spotify (iOS) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#121212", // dark mode — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=0 y=0 w=1170 h=2322
  surface: "#2A2A2A", // dark mode — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=48 y=216 w=1074 h=798
  surface2: "#FFFFFF", // dark mode — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
  surface3: "#000000", // dark mode — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
  other: "#3B3B3B", // dark mode — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=0 y=0 w=1170 h=168
  chromatic: "#E8115B", // dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=633 w=513 h=276
  other2: "#777777", // dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1929 w=513 h=276
  chromatic2: "#006450", // dark mode — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=633 w=513 h=276
  chromatic3: "#8400E7", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=957 w=513 h=276
  chromatic4: "#1E3264", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=957 w=513 h=276
  chromatic5: "#608108", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=1605 w=513 h=276
  chromatic6: "#8C1932", // dark mode — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
  accent: "#1ED760", // dark mode — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=97 y=666 w=442 h=96
  chromatic7: "#148A08", // dark mode — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=48 y=2253 w=513 h=69
  chromatic8: "#0D73EC", // dark mode — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=609 y=2253 w=513 h=69
  other3: "#050505", // dark mode — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. spotify_home.png @ x=1008 y=2322 w=48 h=51
  other4: "#B3B3B3", // dark mode — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. spotify_search.png @ x=117 y=2383 w=60 h=47
  other5: "#131515", // dark mode — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=362 y=2420 w=20 h=12
  other6: "#2D2D2D", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=118 y=970 w=31 h=16
  other7: "#100F0E", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=169 y=2481 w=23 h=18
  other8: "#272727", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=64 y=1048 w=20 h=19
  other9: "#26090B", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=643 y=1369 w=23 h=16
  other10: "#0F0907", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=1642 w=14 h=23
  other11: "#010C18", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_search.png @ x=708 y=2420 w=12 h=11
  other12: "#C5D6DE", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=80 y=2311 w=38 h=11
  other13: "#212325", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=376 y=2391 w=16 h=8
  other14: "#1F1619", // dark mode — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1100 y=2079 w=15 h=13
  other15: "#1C1618", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=1158 y=2092 w=12 h=14
  other16: "#2D3033", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=256 y=2356 w=16 h=12
  other17: "#0E1013", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=910 y=2497 w=10 h=17
  other18: "#141519", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=490 y=2403 w=14 h=15
  other19: "#343434", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=285 y=876 w=12 h=14
  other20: "#29090C", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=661 y=1368 w=12 h=14
  other21: "#191923", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=89 y=2355 w=17 h=16
  other22: "#F0F4FE", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=126 y=2090 w=15 h=15
  other23: "#232627", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=355 y=2383 w=15 h=10
  other24: "#140C0A", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=474 y=1658 w=12 h=12
  other25: "#CBDCE3", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_home.png @ x=100 y=2301 w=17 h=10
  other26: "#656565", // dark mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. spotify_playlist.png @ x=804 y=671 w=15 h=13
  textSecondary: "#939393", // dark mode — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=97 y=840 w=905 h=30
  other27: "#F1F1F1", // dark mode — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. spotify_playlist.png @ x=244 y=1454 w=670 h=36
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
  margin: 16, // 10 occurrences · 2/3 screens · confidence 0.93 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
  cardPadding: 16.5, // 9 occurrences · 2/3 screens · confidence 0.88 · e.g. spotify_home.png @ x=96 y=666 w=444 h=96
  gutter: 16, // 3 occurrences · 1/3 screens · confidence 0.85 · e.g. spotify_search.png @ x=48 y=957 w=1074 h=276
  stackGap: 16, // 3 occurrences · 1/3 screens · confidence 0.81 · e.g. spotify_search.png @ x=48 y=633 w=513 h=600
  // not measured: list_row_height: no stacked hairlines with equal spacing
  // not measured: separator_thickness: no hairline found
  grid: 4, // 9 occurrences · 3/3 screens · confidence 0.84 · e.g. spotify_search.png @ x=609 y=1605 w=514 h=276
  // not measured: status_bar_height: no status bar in the capture (e.g. web page)
  navBarHeight: 56, // 2 occurrences · 2/3 screens · confidence 0.5 · e.g. spotify_home.png @ x=0 y=0 w=1170 h=168
  // not measured: tab_bar_height: no full-width hairline or bar region in the bottom 20 %
} as const;

export const radii = {
  rounded4: 4, // 1 occurrence · 1/3 screens · confidence 0.51 · e.g. spotify_search.png @ x=48 y=279 w=1074 h=132
  rounded6: 6, // 4 occurrences · 2/3 screens · confidence 0.85 · e.g. spotify_search.png @ x=48 y=1929 w=513 h=276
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
    color: colors.surface2,
  },
  body: {
    ...typography.body,
    color: colors.surface2,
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
