# Mastodon (iOS) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#FFFFFF", // light mode — 79 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=0 y=519 w=1170 h=1836
  chromatic: "#705DD6", // light mode — 1.6 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=49 y=2181 w=928 h=120
  separator: "#E2DFF7", // light mode — 0.69 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=0 y=1926 w=1170 h=3
  other: "#FEF7FF", // light mode — 0.43 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=440 y=389 w=289 h=127
  other2: "#F6F6F7", // light mode — 0.33 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=1002 y=2181 w=120 h=120
  other3: "#000000", // light mode — 0.33 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=195 y=1115 w=220 h=229
  chromatic2: "#5F57F0", // light mode — 0.28 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=156 w=405 h=56
  other4: "#CDD7E1", // light mode — 0.19 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=206 y=208 w=197 h=160
  other5: "#F3EAE1", // light mode — 0.18 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=440 y=197 w=38 h=127
  other6: "#F6F6FA", // light mode — 0.16 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=96 y=381 w=138 h=138
  textSecondary: "#64646B", // light mode — 0.14 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=3
  chromatic3: "#3E7F63", // light mode — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=232 w=92 h=69
  other7: "#788062", // light mode — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1046 y=364 w=85 h=72
  chromatic4: "#5D50E9", // light mode — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1066 y=255 w=104 h=80
  other8: "#F4F2FC", // light mode — 0.11 % of screen area · 2/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=1029 y=1707 w=60 h=36
  chromatic5: "#5E54EE", // light mode — 0.09 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=198 w=230 h=69
  other9: "#6A6A6A", // light mode — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=215 y=1317 w=187 h=26
  other10: "#FAFAFB", // light mode — 0.03 % of screen area · 2/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=759 y=156 w=13 h=360
  chromatic6: "#5C905D", // light mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=0 y=468 w=58 h=48
  chromatic7: "#5C4DE6", // light mode — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1094 y=323 w=46 h=47
  accent: "#47309C", // light mode — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=137 y=483 w=116 h=9
  other11: "#7B574A", // light mode — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. mastodon_profile.png @ x=1077 y=440 w=22 h=44
  textPrimary: "#21212C", // light mode — 4 occurrences · 3/3 screens · confidence 0.9 · e.g. mastodon_profile.png @ x=345 y=648 w=18 h=36
  other12: "#4D4D56", // light mode — 2 occurrences · 3/3 screens · confidence 0.9 · e.g. mastodon_explore.png @ x=757 y=1997 w=11 h=12
  other13: "#6F7073", // light mode — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. mastodon_explore.png @ x=631 y=1997 w=13 h=15
  other14: "#434343", // light mode — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=950 y=1379 w=122 h=36
  other15: "#333333", // light mode — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=369 y=1018 w=101 h=34
  other16: "#3C3C3C", // light mode — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. mastodon_explore.png @ x=970 y=941 w=92 h=44
  // not measured: surface: no neutral surface color above 1% of the pixels
  // not measured: text_tertiary: no text of this contrast found
  // not measured: on_accent: no text found on the accent color
} as const;

// Font family: SF Pro (assumed) — font family cannot be identified reliably from pixels; platform default assumed
// Letter spacing: not measured
export const typography = {
  title3: { fontSize: 18.5, fontWeight: "600" }, // line height not measured: no multi-line text block; 6 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_explore.png @ x=491 y=63 w=191 h=51
  body: { fontSize: 16, fontWeight: "400", lineHeight: 20 }, // 17 occurrences · 3/3 screens · confidence 0.93 · e.g. mastodon_profile.png @ x=50 y=974 w=924 h=44
  headline: { fontSize: 15.5, fontWeight: "600" }, // line height not measured: no multi-line text block; 8 occurrences · 3/3 screens · confidence 0.94 · e.g. mastodon_tags.png @ x=48 y=1582 w=386 h=41
  subheadline: { fontSize: 14.5, fontWeight: "600" }, // line height not measured: no multi-line text block; 25 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_profile.png @ x=75 y=1710 w=329 h=38
  footnote: { fontSize: 13.5, fontWeight: "400" }, // line height not measured: no multi-line text block; 21 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_profile.png @ x=51 y=821 w=171 h=28
  caption: { fontSize: 12.5, fontWeight: "400" }, // line height not measured: no multi-line text block; 3 occurrences · 3/3 screens · confidence 0.93 · e.g. mastodon_explore.png @ x=50 y=2469 w=424 h=34
  caption2: { fontSize: 8, fontWeight: "600" }, // line height not measured: no multi-line text block; 2 occurrences · 1/3 screens · confidence 0.87 · e.g. mastodon_explore.png @ x=369 y=1018 w=101 h=34
} as const;

export const spacing = {
  margin: 16.5, // 34 occurrences · 3/3 screens · confidence 0.89 · e.g. mastodon_profile.png @ x=48 y=1028 w=595 h=44
  // not measured: card_padding: no text inside a shape
  gutter: 8, // 1 occurrence · 1/3 screens · confidence 0.65 · e.g. mastodon_profile.png @ x=48 y=2181 w=1074 h=120
  stackGap: 6.5, // 1 occurrence · 1/3 screens · confidence 0.57 · e.g. mastodon_profile.png @ x=1046 y=266 w=124 h=170
  listRowHeight: 69, // 7 occurrences · 1/3 screens · confidence 0.89 · e.g. mastodon_tags.png @ x=0 y=696 w=1170 h=210
  separatorThickness: 1, // 24 occurrences · 3/3 screens · confidence 0.95 · e.g. mastodon_explore.png @ x=76 y=204 w=1018 h=3
  // not measured: grid: absent from tokens
  // not measured: status_bar_height: no status bar in the capture (e.g. web page)
  // not measured: nav_bar_height: no full-width hairline or bar region in the top quarter
  tabBarHeight: 59, // 1 occurrence · 1/3 screens · confidence 0.8 · e.g. mastodon_profile.png @ x=0 y=2355 w=1170 h=177
} as const;

export const radii = {
  pill16: 16, // 3 occurrences · 3/3 screens · confidence 0.79 · e.g. mastodon_explore.png @ x=777 y=2397 w=225 h=96
  pill20: 20, // 2 occurrences · 1/3 screens · confidence 0.66 · e.g. mastodon_profile.png @ x=1002 y=2181 w=120 h=120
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
  // card: omitted — not measured: surface color, card radius and card padding not measured
  title: {
    ...typography.title3,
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
    borderRadius: radii.pill16,
    minHeight: 40,
  },
});
```

## 3. Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `mastodon_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_profile.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_tags.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
