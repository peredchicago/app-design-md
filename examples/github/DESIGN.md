# Design System of GitHub (iOS) — measured

> **Source:** Mobile website (logged out), not the native iOS app

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes GitHub (iOS) as measured on 4 screens (1 dark, 3 light).

The canvas color is `#FFFFFF`. The accent color is `#0969DA` (on 3/4 screens). Body text is 14 pt. The horizontal margin is 16 pt.

### Key Characteristics

- Screens analyzed: 4 — 1 dark, 3 light
- Canvas: `#FFFFFF`
- Accent: `#0969DA`
- Body text: 14 pt, weight 400 (estimated), font SF Pro (assumed)
- Type scale: 6 sizes — 18, 16, 14, 12.5, 11.5, 10.5 pt
- Horizontal margin: 16 pt
- Corner radii: 6.5, 9.5, 11.5, 13, 14.5, 19 pt
- Spacing grid: *not measured*
- Palette: 33 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#0969DA` — 0.02 % of screen area · 3/4 screens · confidence 0.9 · e.g. `github_issues.png` @ x=75 y=1152 w=9 h=331

### Canvas, Surfaces & Dividers

- **Background** — `#FFFFFF` — 49 % of screen area · 3/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=0 y=456 w=1170 h=2076
- **Surface** — `#F6F8FA` — 12 % of screen area · 3/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=0 y=159 w=1170 h=294
- **Surface 2** — `#000000` — 4.3 % of screen area · 3/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=168 y=0 w=666 h=156
- **Separator** — `#D1D9E0` — 0.27 % of screen area · 3/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=51 y=2490 w=1068 h=3

### Text

- **Text primary** — `#1F2328` — 20 occurrences · 3/4 screens · confidence 0.7 · e.g. `github_repo.png` @ x=49 y=930 w=970 h=47
- **Text secondary** — `#59636E` — 0.01 % of screen area · 3/4 screens · confidence 0.9 · e.g. `github_explore.png` @ x=100 y=1651 w=950 h=42
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — *not measured* (no text found on the accent color)

### Other measured colors

- `#DDF4FF` (other) — 0.64 % of screen area · 2/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=750 y=1191 w=336 h=78
- `#1F883D` (chromatic) — 0.31 % of screen area · 2/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=732 y=2190 w=267 h=90
- `#E6EAEF` (other) — 0.21 % of screen area · 2/4 screens · confidence 0.9 · e.g. `github_issues.png` @ x=204 y=1032 w=99 h=90
- `#DFE4E9` (other) — 0.11 % of screen area · 2/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=48 y=753 w=1074 h=3
- `#F0F1F2` (other) — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_explore.png` @ x=909 y=2073 w=123 h=60
- `#E5E5E5` (other) — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_explore.png` @ x=0 y=357 w=1170 h=3
- `#DCE2E8` (other) — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_issues.png` @ x=84 y=1149 w=1011 h=3
- `#FD8C73` (chromatic) — 0.01 % of screen area · 2/4 screens · confidence 0.9 · e.g. `github_issues.png` @ x=219 y=450 w=243 h=6
- `#191F1B` (other) — 3 occurrences · 3/4 screens · confidence 0.9 · e.g. `github_repo.png` @ x=1167 y=0 w=3 h=159
- `#F1E05A` (chromatic) — 1 occurrence · 1/4 screens · confidence 0.7 · e.g. `github_explore.png` @ x=496 y=2461 w=28 h=28
- `#25292E` (other) — 1 occurrence · 2/4 screens · confidence 0.9 · e.g. `github_issues.png` @ x=81 y=558 w=6 h=42

### Dark Mode

- **Background** — `#0D1117` — 15 % of screen area · 1/4 screens · confidence 0.9 · e.g. `github_repo_dark.png` @ x=0 y=456 w=1170 h=2076
- **Surface** — `#010409` — 2.7 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=0 y=159 w=1170 h=294
- **Surface 2** — `#000000` — 1.4 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=168 y=0 w=666 h=156
- **Surface 3** — `#151B23` — 1.2 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=51 y=2334 w=1068 h=156
- **Accent** — `#4493F8` — 8 occurrences · 1/4 screens · confidence 0.5 · e.g. `github_repo_dark.png` @ x=120 y=1108 w=465 h=42
- **Separator** — `#3D444D` — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=51 y=2490 w=1068 h=3
- **Text primary** — `#F0F6FC` — 12 occurrences · 1/4 screens · confidence 0.5 · e.g. `github_repo_dark.png` @ x=48 y=930 w=971 h=47
- **Text secondary** — `#9198A1` — 12 occurrences · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=123 y=1495 w=386 h=32
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — *not measured* (no text found on the accent color)
- `#212830` (other) — 0.64 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=51 y=2190 w=312 h=90
- `#111D2E` (other) — 0.6 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=750 y=1191 w=336 h=78
- `#238636` (chromatic) — 0.16 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=732 y=2190 w=267 h=90
- `#2F363E` (other) — 0.08 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=840 y=621 w=123 h=54
- `#191F1B` (other) — 0.03 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=0 y=156 w=1167 h=3
- `#15191F` (other) — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=381 y=357 w=57 h=54
- `#FFFFFF` (other) — 0.01 % of screen area · 1/4 screens · confidence 0.7 · e.g. `github_repo_dark.png` @ x=50 y=46 w=68 h=64

## 3. Typography Rules

### Font Family

- **SF Pro** — status: assumed — font family cannot be identified reliably from pixels; platform default assumed

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| title_3 | 18 pt | 600 | 27 pt | not measured | `#0969DA` | 5 | headline (17) | Here's what's popular on GitHub today... |
| title_2 | 18 pt | 500 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 3 | body (17) | openai / plugins |
| title_4 | 16 pt | 400 | 24 pt | not measured | `#1F2328` | 5 | callout (16) | The Python micro framework for buildi... |
| title_5 | 16 pt | 600 | 24 pt | not measured | `#1F2328` | 4 | callout (16) | Add Cloudflare to Flask Hosting |
| body | 14 pt | 400 | 21 pt | not measured | `#59636E` | 43 | subheadline (15) | Discover how your favorite open sourc... |
| headline | 14 pt | 600 | *not measured* (no multi-line text block) | not measured | `#1F2328` | 13 | footnote (13) | flask.palletsprojects.com |
| caption | 12.5 pt | 400 | *not measured* (no multi-line text block) | not measured | `#59636E` | 12 | caption1 (12) | pallets/flask#6146 · [user] opened ... |
| caption_2 | 12.5 pt | 600 | *not measured* (no multi-line text block) | not measured | `#59636E` | 6 | caption1 (12) | Trending repository |
| caption_3 | 11.5 pt | 600 | *not measured* (no multi-line text block) | not measured | `#0969DA` | 17 | caption2 (11) | web-framework |
| caption_4 | 10.5 pt | 700 | *not measured* (no multi-line text block) | not measured | `#59636E` | 1 | caption2 (11) | OpenSourceFridays |

### Typography provenance

- `title_3` size — 5 occurrences · 3/4 screens · confidence 0.94 · e.g. `github_explore.png` @ x=52 y=521 w=977 h=53
- `title_2` size — 3 occurrences · 3/4 screens · confidence 0.93 · e.g. `github_repo.png` @ x=903 y=63 w=36 h=39
- `title_4` size — 5 occurrences · 3/4 screens · confidence 0.94 · e.g. `github_issues.png` @ x=392 y=1673 w=390 h=37
- `title_5` size — 4 occurrences · 3/4 screens · confidence 0.94 · e.g. `github_repo.png` @ x=48 y=822 w=134 h=36
- `body` size — 43 occurrences · 4/4 screens · confidence 0.94 · e.g. `github_repo.png` @ x=122 y=1582 w=306 h=32
- `headline` size — 13 occurrences · 4/4 screens · confidence 0.95 · e.g. `github_repo.png` @ x=73 y=370 w=97 h=32
- `caption` size — 12 occurrences · 2/4 screens · confidence 0.94 · e.g. `github_explore.png` @ x=408 y=288 w=172 h=27
- `caption_2` size — 6 occurrences · 4/4 screens · confidence 0.95 · e.g. `github_repo.png` @ x=304 y=534 w=96 h=27
- `caption_3` size — 17 occurrences · 3/4 screens · confidence 0.95 · e.g. `github_repo.png` @ x=88 y=1215 w=75 h=27
- `caption_4` size — 1 occurrence · 1/4 screens · confidence 0.94 · e.g. `github_explore.png` @ x=99 y=1293 w=392 h=41

## 4. Component Stylings

### Buttons

- Touch target: 32 pt — 5 occurrences · 3/4 screens · confidence 0.86 · e.g. `github_repo.png` @ x=728 y=2186 w=275 h=98 (meets minimum: no)
- Touch target: 28.5 pt — 4 occurrences · 2/4 screens · confidence 0.85 · e.g. `github_repo_dark.png` @ x=47 y=608 w=251 h=86 (meets minimum: no)
- Touch target: 52 pt — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. `github_repo.png` @ x=837 y=0 w=165 h=156 (meets minimum: yes)
- Touch target: 56 pt — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. `github_repo.png` @ x=47 y=2330 w=1076 h=169 (meets minimum: yes)
- Pill radius: 13 pt — 14 occurrences · 2/4 screens · confidence 0.86 · e.g. `github_repo.png` @ x=48 y=1293 w=243 h=75

<!-- agent: name the button styles you recognise in the screenshots and describe them using only the measured values above -->

### Cards & Containers

- Corner radius 6.5 pt (rounded) — 9 occurrences · 3/4 screens · confidence 0.84 · e.g. `github_repo.png` @ x=47 y=2186 w=320 h=101
- Corner radius 9.5 pt (rounded) — 1 occurrence · 1/4 screens · confidence 0.5 · e.g. `github_issues.png` @ x=996 y=671 w=103 h=98
- Corner radius 11.5 pt (rounded) — 6 occurrences · 4/4 screens · confidence 0.83 · e.g. `github_explore.png` @ x=46 y=1907 w=1078 h=388
- Corner radius 13 pt (pill) — 14 occurrences · 2/4 screens · confidence 0.86 · e.g. `github_repo.png` @ x=48 y=1293 w=243 h=75
- Corner radius 14.5 pt (rounded) — 2 occurrences · 2/4 screens · confidence 0.61 · e.g. `github_repo.png` @ x=47 y=2330 w=1076 h=169
- Corner radius 19 pt (rounded) — 1 occurrence · 1/4 screens · confidence 0.5 · e.g. `github_issues.png` @ x=71 y=815 w=1028 h=343
- Card padding: 16.5 pt — 6 occurrences · 2/4 screens · confidence 0.84 · e.g. `github_repo_dark.png` @ x=741 y=1191 w=345 h=78

<!-- agent: name the card and container components you recognise and describe them using only the measured values above -->

### Navigation

- Status bar height: *not measured* (no status bar in the capture (e.g. web page))
- Navigation bar height: 52 pt — 1 occurrence · 1/4 screens · confidence 0.6 · e.g. `github_repo_dark.png` @ x=0 y=0 w=1170 h=159
- Bottom bar height: *not measured* (not a tab bar: edge at 14 pt from the bottom is outside the plausible tab bar range 44-100 pt)

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: 1 pt — 23 occurrences · 4/4 screens · confidence 0.95 · e.g. `github_repo.png` @ x=195 y=453 w=975 h=3
- Separator color: `#D1D9E0`

### Distinctive Components

*not measured* — component names can be added by an agent, see SKILL.md.

<!-- agent: list the distinctive components seen in the screenshots here, naming them and citing the measured values above -->

## 5. Layout Principles

### Spacing System

- Base grid: *not measured*
- Card padding: 16.5 pt — 6 occurrences · 2/4 screens · confidence 0.84 · e.g. `github_repo_dark.png` @ x=741 y=1191 w=345 h=78
- Stack gap: 8 pt — 8 occurrences · 2/4 screens · confidence 0.87 · e.g. `github_repo.png` @ x=48 y=1191 w=243 h=177
- Gutter: 8 pt — 4 occurrences · 2/4 screens · confidence 0.95 · e.g. `github_repo.png` @ x=47 y=608 w=599 h=89

### Grid & Container

- Horizontal margin: 16 pt — 6 occurrences · 3/4 screens · confidence 0.88 · e.g. `github_explore.png` @ x=46 y=1907 w=1078 h=388
- Gutter: 8 pt — 4 occurrences · 2/4 screens · confidence 0.95 · e.g. `github_repo.png` @ x=47 y=608 w=599 h=89
- Stack gap: 8 pt — 8 occurrences · 2/4 screens · confidence 0.87 · e.g. `github_repo.png` @ x=48 y=1191 w=243 h=177

### Border Radius Scale

- 6.5 pt (rounded) — 9 occurrences · 3/4 screens · confidence 0.84 · e.g. `github_repo.png` @ x=47 y=2186 w=320 h=101
- 9.5 pt (rounded) — 1 occurrence · 1/4 screens · confidence 0.5 · e.g. `github_issues.png` @ x=996 y=671 w=103 h=98
- 11.5 pt (rounded) — 6 occurrences · 4/4 screens · confidence 0.83 · e.g. `github_explore.png` @ x=46 y=1907 w=1078 h=388
- 13 pt (pill) — 14 occurrences · 2/4 screens · confidence 0.86 · e.g. `github_repo.png` @ x=48 y=1293 w=243 h=75
- 14.5 pt (rounded) — 2 occurrences · 2/4 screens · confidence 0.61 · e.g. `github_repo.png` @ x=47 y=2330 w=1076 h=169
- 19 pt (rounded) — 1 occurrence · 1/4 screens · confidence 0.5 · e.g. `github_issues.png` @ x=71 y=815 w=1028 h=343

## 6. Depth & Elevation

- Shadows: *not measured* — v0.1 does not measure shadows or motion.
- Elevation: *not measured* — v0.1 does not measure shadows or motion.
- Motion: *not measured* — v0.1 does not measure shadows or motion.

## 7. Do's and Don'ts

### Do

- Do use `#0969DA` as the accent color (most repeated chromatic color, on 3/4 screens)
- Do use `#FFFFFF` as the screen background
- Do use `#1F2328` for primary text
- Do use `#59636E` for secondary text
- Do set body text at 14 pt, weight 400
- Do keep a horizontal margin of 16 pt
- Do use only the measured corner radii: 6.5, 9.5, 11.5, 13, 14.5, 19 pt

### Don't

- Don't introduce corner radii outside 6.5, 9.5, 11.5, 13, 14.5, 19 pt
- Don't add base colors beyond the role colors `#FFFFFF`, `#F6F8FA`, `#000000`, `#1F2328`, `#59636E`, `#0969DA`, `#D1D9E0`
- Don't use type sizes outside the measured scale: 18, 16, 14, 12.5, 11.5, 10.5 pt

## 8. Responsive Behavior

### Device Sizes

- `github_repo.png`: 1170 × 2532 px, @3x, 390 pt wide
- `github_issues.png`: 1170 × 2532 px, @3x, 390 pt wide
- `github_explore.png`: 1170 × 2532 px, @3x, 390 pt wide
- `github_repo_dark.png`: 1170 × 2532 px, @3x, 390 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 32 pt — meets minimum: no — 5 occurrences · 3/4 screens · confidence 0.86 · e.g. `github_repo.png` @ x=728 y=2186 w=275 h=98
- kind button: 28.5 pt — meets minimum: no — 4 occurrences · 2/4 screens · confidence 0.85 · e.g. `github_repo_dark.png` @ x=47 y=608 w=251 h=86
- kind button: 52 pt — meets minimum: yes — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. `github_repo.png` @ x=837 y=0 w=165 h=156
- kind button: 56 pt — meets minimum: yes — 2 occurrences · 2/4 screens · confidence 0.62 · e.g. `github_repo.png` @ x=47 y=2330 w=1076 h=169

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#FFFFFF`
- Surface: `#F6F8FA`
- Surface 2: `#000000`
- Accent: `#0969DA`
- Separator: `#D1D9E0`
- Text primary: `#1F2328`
- Text secondary: `#59636E`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: *not measured* (no text found on the accent color)

### Example Component Prompts

> Build a screen in the measured style of GitHub (iOS). Background `#FFFFFF`. Accent color `#0969DA`. Body text 14 pt, color `#1F2328`, weight 400. Horizontal margin 16 pt. Corner radii: 6.5, 9.5, 11.5, 13, 14.5, 19 pt. Card padding 16.5 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `github_repo.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_issues.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `github_repo_dark.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
