# GitHub (mobile web) — Expo / React Native values, measured

Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in Provenance; a value that could not be measured is a `// not measured: <reason>` comment, and a style whose value is not measured is omitted.

## 1. theme.ts

```ts
// theme.ts
export const colors = {
  background: "#FFFFFF", // light mode — 49 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=0 y=456 w=1170 h=2076
  surface: "#F6F8FA", // light mode — 12 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=0 y=159 w=1170 h=294
  surface2: "#000000", // light mode — 4.3 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=168 y=0 w=666 h=156
  other: "#DDF4FF", // light mode — 0.64 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=750 y=1191 w=336 h=78
  chromatic: "#1F883D", // light mode — 0.31 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_repo.png @ x=732 y=2190 w=267 h=90
  separator: "#D1D9E0", // light mode — 0.27 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_repo.png @ x=51 y=2490 w=1068 h=3
  icon: "#E6EAEF", // light mode — 0.21 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=204 y=1032 w=99 h=90
  other2: "#E5E5E5", // light mode — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=0 y=357 w=1170 h=3
  accent: "#0969DA", // light mode — 0.02 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_issues.png @ x=75 y=1152 w=9 h=331
  textSecondary: "#59636E", // light mode — 0.01 % of screen area · 3/4 screens · confidence 0.9 · e.g. github_issues.png @ x=934 y=697 w=46 h=46
  chromatic2: "#FD8C73", // light mode — 0.01 % of screen area · 2/4 screens · confidence 0.9 · e.g. github_issues.png @ x=219 y=450 w=243 h=6
  icon2: "#F1E05A", // light mode — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. github_explore.png @ x=496 y=2461 w=28 h=28
  textPrimary: "#1F2328", // light mode — 18 occurrences · 3/4 screens · confidence 0.7 · e.g. github_repo.png @ x=49 y=930 w=970 h=47
  darkBackground: "#0D1117", // dark mode — 15 % of screen area · 1/4 screens · confidence 0.9 · e.g. github_repo_dark.png @ x=0 y=456 w=1170 h=2076
  darkSurface: "#010409", // dark mode — 2.7 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=0 y=159 w=1170 h=294
  darkSurface2: "#000000", // dark mode — 1.4 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=168 y=0 w=666 h=156
  darkSurface3: "#151B23", // dark mode — 1.2 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2334 w=1068 h=156
  darkOther: "#212830", // dark mode — 0.64 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2190 w=312 h=90
  darkOther2: "#111D2E", // dark mode — 0.6 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=750 y=1191 w=336 h=78
  darkChromatic: "#238636", // dark mode — 0.16 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=732 y=2190 w=267 h=90
  darkOther3: "#2F363E", // dark mode — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=840 y=621 w=123 h=54
  darkSeparator: "#3D444D", // dark mode — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=51 y=2490 w=1068 h=3
  darkOther4: "#FFFFFF", // dark mode — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=50 y=46 w=68 h=64
  darkTextSecondary: "#9198A1", // dark mode — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. github_repo_dark.png @ x=891 y=2400 w=48 h=24
  darkTextPrimary: "#F0F6FC", // dark mode — 11 occurrences · 1/4 screens · confidence 0.5 · e.g. github_repo_dark.png @ x=48 y=930 w=971 h=47
  darkAccent: "#4493F8", // dark mode — 8 occurrences · 1/4 screens · confidence 0.5 · e.g. github_repo_dark.png @ x=120 y=1108 w=465 h=42
  // not measured: text_tertiary: no text of this contrast found
  // not measured: on_accent: no text found on the accent color
} as const;

// Font family: Segoe UI (given) — font as rendered in the capture, given with --font
// Letter spacing: not measured
export const typography = {
  title2: { fontSize: 18, fontWeight: "600", lineHeight: 27 }, // 5 occurrences · 3/4 screens · confidence 0.79 · e.g. github_repo.png @ x=903 y=63 w=36 h=39
  title3: { fontSize: 16, fontWeight: "400", lineHeight: 24 }, // 10 occurrences · 4/4 screens · confidence 0.79 · e.g. github_explore.png @ x=556 y=2219 w=267 h=45
  body: { fontSize: 14, fontWeight: "400", lineHeight: 21 }, // 44 occurrences · 4/4 screens · confidence 0.79 · e.g. github_repo.png @ x=122 y=1582 w=306 h=32
  headline: { fontSize: 14, fontWeight: "600" }, // line height not measured: no multi-line text block; 11 occurrences · 4/4 screens · confidence 0.8 · e.g. github_repo.png @ x=73 y=370 w=97 h=32
  subheadline: { fontSize: 12, fontWeight: "600" }, // line height not measured: no multi-line text block; 36 occurrences · 4/4 screens · confidence 0.79 · e.g. github_repo.png @ x=137 y=637 w=132 h=34
  footnote: { fontSize: 11, fontWeight: "700" }, // line height not measured: no multi-line text block; 1 occurrence · 1/4 screens · confidence 0.79 · e.g. github_explore.png @ x=99 y=1293 w=392 h=41
} as const;

export const spacing = {
  margin: 16, // 6 occurrences · 3/4 screens · confidence 0.88 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
  cardPadding: 16.5, // 6 occurrences · 2/4 screens · confidence 0.84 · e.g. github_repo_dark.png @ x=741 y=1191 w=345 h=78
  gutter: 8, // 4 occurrences · 2/4 screens · confidence 0.95 · e.g. github_repo.png @ x=47 y=608 w=599 h=89
  stackGap: 8, // 8 occurrences · 2/4 screens · confidence 0.87 · e.g. github_repo.png @ x=48 y=1191 w=243 h=177
  // not measured: list_row_height: no stacked hairlines with equal spacing
  separatorThickness: 1, // 23 occurrences · 4/4 screens · confidence 0.95 · e.g. github_repo.png @ x=195 y=453 w=975 h=3
  grid: 8, // 24 occurrences · 4/4 screens · confidence 0.9 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
  // not measured: status_bar_height: not applicable: web page capture (no system status bar)
  navBarHeight: 52, // 1 occurrence · 1/4 screens · confidence 0.6 · e.g. github_repo_dark.png @ x=0 y=0 w=1170 h=159
  // not measured: tab_bar_height: not a tab bar: edge at 14 pt from the bottom is outside the plausible tab bar range 44-100 pt
} as const;

export const radii = {
  rounded65: 6.5, // 9 occurrences · 3/4 screens · confidence 0.84 · e.g. github_repo.png @ x=47 y=2186 w=320 h=101
  rounded115: 11.5, // 6 occurrences · 4/4 screens · confidence 0.83 · e.g. github_explore.png @ x=46 y=1907 w=1078 h=388
  pill: 9999, // capsule (fully rounded); 14 occurrences · 2/4 screens · confidence 0.86 · e.g. github_repo.png @ x=48 y=1191 w=162 h=78
  // 9.5: observed, not confirmed (1 occurrence · 1/4 screens · confidence 0.5 · e.g. github_issues.png @ x=996 y=671 w=103 h=98)
  // 14: observed, not confirmed (2 occurrences · 2/4 screens · confidence 0.61 · e.g. github_repo.png @ x=47 y=2330 w=1076 h=169)
  // 19: observed, not confirmed (1 occurrence · 1/4 screens · confidence 0.5 · e.g. github_issues.png @ x=71 y=815 w=1028 h=343)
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
    ...typography.title2,
    color: colors.textPrimary,
  },
  body: {
    ...typography.body,
    color: colors.textPrimary,
  },
  caption: {
    ...typography.footnote,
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
| `github_repo.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `github_issues.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `github_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `github_repo_dark.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |

Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.
