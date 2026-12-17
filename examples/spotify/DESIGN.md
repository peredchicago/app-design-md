# Design System of Spotify (iOS) — measured

> Every value below was measured on the screenshots listed in Provenance; nothing is guessed. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Spotify (iOS) as measured on 3 screens (3 dark).

The canvas color is `#121212`. The accent color is `#1ED760` (on 2/3 screens). Body text is 13 pt. The horizontal margin is 16 pt.

### Key Characteristics

- Screens analyzed: 3 — 3 dark
- Canvas: `#121212`
- Accent: `#1ED760`
- Body text: 13 pt, weight 500 (estimated), font SF Pro (assumed)
- Type scale: 6 sizes — 24, 20, 18, 16.5, 13, 11.5 pt
- Horizontal margin: 16 pt
- Corner radii: 4, 6, 8.5, 14.5, 16, 19, 28 pt
- Spacing grid: 4 pt
- Palette: 41 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#1ED760` — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=97 y=666 w=442 h=96

### Canvas, Surfaces & Dividers

- **Background** — `#121212` — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=0 y=0 w=1170 h=2322
- **Surface** — `#2A2A2A` — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=48 y=216 w=1074 h=798
- **Surface 2** — `#FFFFFF` — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132
- **Surface 3** — `#000000` — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=0 y=0 w=1170 h=168
- **Separator** — *not measured* (no hairline found)

### Text

- **Text primary** — `#FFFFFF` — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=232 y=1565 w=734 h=43
- **Text secondary** — `#939393` — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. `spotify_home.png` @ x=97 y=840 w=905 h=30
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — `#000000` — 1.8 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=193 y=328 w=653 h=44

### Other measured colors

- `#3B3B3B` (other) — 1.8 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=0 y=0 w=1170 h=168
- `#E8115B` (chromatic) — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=48 y=633 w=513 h=276
- `#777777` (other) — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=609 y=1929 w=513 h=276
- `#006450` (chromatic) — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=609 y=633 w=513 h=276
- `#8400E7` (chromatic) — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=609 y=957 w=513 h=276
- `#1E3264` (chromatic) — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=48 y=957 w=513 h=276
- `#608108` (chromatic) — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=609 y=1605 w=513 h=276
- `#8C1932` (chromatic) — 1.1 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=48 y=1929 w=513 h=276
- `#148A08` (chromatic) — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=48 y=2253 w=513 h=69
- `#0D73EC` (chromatic) — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=609 y=2253 w=513 h=69
- `#050505` (other) — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=1008 y=2322 w=48 h=51
- `#B3B3B3` (other) — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=117 y=2383 w=60 h=47
- `#131515` (other) — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=362 y=2420 w=20 h=12
- `#2D2D2D` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=118 y=970 w=31 h=16
- `#100F0E` (other) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=169 y=2481 w=23 h=18
- `#272727` (other) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=64 y=1048 w=20 h=19
- `#26090B` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=643 y=1369 w=23 h=16
- `#0F0907` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=490 y=1642 w=14 h=23
- `#010C18` (other) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=708 y=2420 w=12 h=11
- `#C5D6DE` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=80 y=2311 w=38 h=11
- `#212325` (other) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=376 y=2391 w=16 h=8
- `#1F1619` (other) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=1100 y=2079 w=15 h=13
- `#1C1618` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=1158 y=2092 w=12 h=14
- `#2D3033` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=256 y=2356 w=16 h=12
- `#0E1013` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=910 y=2497 w=10 h=17
- `#141519` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=490 y=2403 w=14 h=15
- `#343434` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=285 y=876 w=12 h=14
- `#29090C` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=661 y=1368 w=12 h=14
- `#191923` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=89 y=2355 w=17 h=16
- `#F0F4FE` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=126 y=2090 w=15 h=15
- `#232627` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=355 y=2383 w=15 h=10
- `#140C0A` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=474 y=1658 w=12 h=12
- `#CBDCE3` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=100 y=2301 w=17 h=10
- `#656565` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=804 y=671 w=15 h=13
- `#F1F1F1` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `spotify_playlist.png` @ x=244 y=1454 w=670 h=36

### Dark Mode

The roles above were measured on dark screens.


## 3. Typography Rules

### Font Family

- **SF Pro** — status: assumed — font family cannot be identified reliably from pixels; platform default assumed

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| title | 24 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FEFEFE` | 2 | title2 (22) | Today's Top Hits |
| title_2 | 20 pt | 700 | 24 pt | not measured | `#FFFFFF` | 4 | title3 (20) | Listen without limits. Try 3 months |
| title_3 | 18 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 2 | headline (17) | Spotify |
| title_4 | 16.5 pt | 500 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 9 | body (17) | Flower In A Hurricane (feat. Tame... |
| title_5 | 16.5 pt | 700 | 22 pt | not measured | `#FFFFFF` | 12 | callout (16) | Happy Holidays |
| body | 13 pt | 500 | 17.8 pt | not measured | `#B3B3B3` | 10 | footnote (13) | Justice, Tame Impala, SZA, Grand Thef... |
| headline | 13 pt | 700 | *not measured* (no multi-line text block) | not measured | `#000000` | 7 | footnote (13) | Try 3months for 0 |
| caption | 11.5 pt | 500 | 15.2 pt | not measured | `#B3B3B3` | 15 | caption2 (11) | after. Offer only available if you ha... |

### Typography provenance

- `title` size — 2 occurrences · 2/3 screens · confidence 0.94 · e.g. `spotify_playlist.png` @ x=49 y=749 w=504 h=66
- `title_2` size — 4 occurrences · 1/3 screens · confidence 0.93 · e.g. `spotify_home.png` @ x=48 y=1099 w=405 h=57
- `title_3` size — 2 occurrences · 2/3 screens · confidence 0.95 · e.g. `spotify_home.png` @ x=135 y=63 w=176 h=48
- `title_4` size — 9 occurrences · 3/3 screens · confidence 0.93 · e.g. `spotify_home.png` @ x=50 y=1713 w=358 h=37
- `title_5` size — 12 occurrences · 1/3 screens · confidence 0.94 · e.g. `spotify_search.png` @ x=75 y=672 w=125 h=37
- `body` size — 10 occurrences · 2/3 screens · confidence 0.94 · e.g. `spotify_playlist.png` @ x=49 y=866 w=589 h=29
- `headline` size — 7 occurrences · 3/3 screens · confidence 0.92 · e.g. `spotify_home.png` @ x=166 y=277 w=156 h=32
- `caption` size — 15 occurrences · 3/3 screens · confidence 0.94 · e.g. `spotify_home.png` @ x=98 y=795 w=946 h=30

## 4. Component Stylings

### Buttons

- Touch target: 32 pt — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96 (meets minimum: no)
- Touch target: 44 pt — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132 (meets minimum: yes)
- Pill radius: 16 pt — 3 occurrences · 2/3 screens · confidence 0.73 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96
- Pill radius: 28 pt — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_playlist.png` @ x=954 y=1119 w=168 h=168

<!-- agent: name the button styles you recognise in the screenshots and describe them using only the measured values above -->

### Cards & Containers

- Corner radius 4 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132
- Corner radius 6 pt (rounded) — 4 occurrences · 2/3 screens · confidence 0.85 · e.g. `spotify_search.png` @ x=48 y=1929 w=513 h=276
- Corner radius 8.5 pt (rounded) — 2 occurrences · 1/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=48 y=633 w=512 h=276
- Corner radius 14.5 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276
- Corner radius 16 pt (pill) — 3 occurrences · 2/3 screens · confidence 0.73 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96
- Corner radius 19 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=957 w=513 h=276
- Corner radius 28 pt (pill) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_playlist.png` @ x=954 y=1119 w=168 h=168
- Card padding: 16.5 pt — 9 occurrences · 2/3 screens · confidence 0.88 · e.g. `spotify_home.png` @ x=96 y=666 w=444 h=96

<!-- agent: name the card and container components you recognise and describe them using only the measured values above -->

### Navigation

- Status bar height: *not measured* (no status bar in the capture (e.g. web page))
- Navigation bar height: 56 pt — 2 occurrences · 2/3 screens · confidence 0.5 · e.g. `spotify_home.png` @ x=0 y=0 w=1170 h=168
- Tab bar height: *not measured* (no full-width hairline or bar region in the bottom 20 %)

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: *not measured* (no hairline found)
- Separator color: *not measured* (no hairline found)

### Distinctive Components

*not measured* — component names can be added by an agent, see SKILL.md.

<!-- agent: list the distinctive components seen in the screenshots here, naming them and citing the measured values above -->

## 5. Layout Principles

### Spacing System

- Base grid: 4 pt — 9 occurrences · 3/3 screens · confidence 0.84 · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276
- Card padding: 16.5 pt — 9 occurrences · 2/3 screens · confidence 0.88 · e.g. `spotify_home.png` @ x=96 y=666 w=444 h=96
- Stack gap: 16 pt — 3 occurrences · 1/3 screens · confidence 0.81 · e.g. `spotify_search.png` @ x=48 y=633 w=513 h=600
- Gutter: 16 pt — 3 occurrences · 1/3 screens · confidence 0.85 · e.g. `spotify_search.png` @ x=48 y=957 w=1074 h=276

### Grid & Container

- Horizontal margin: 16 pt — 10 occurrences · 2/3 screens · confidence 0.93 · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276
- Gutter: 16 pt — 3 occurrences · 1/3 screens · confidence 0.85 · e.g. `spotify_search.png` @ x=48 y=957 w=1074 h=276
- Stack gap: 16 pt — 3 occurrences · 1/3 screens · confidence 0.81 · e.g. `spotify_search.png` @ x=48 y=633 w=513 h=600

### Border Radius Scale

- 4 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132
- 6 pt (rounded) — 4 occurrences · 2/3 screens · confidence 0.85 · e.g. `spotify_search.png` @ x=48 y=1929 w=513 h=276
- 8.5 pt (rounded) — 2 occurrences · 1/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=48 y=633 w=512 h=276
- 14.5 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276
- 16 pt (pill) — 3 occurrences · 2/3 screens · confidence 0.73 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96
- 19 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=957 w=513 h=276
- 28 pt (pill) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_playlist.png` @ x=954 y=1119 w=168 h=168

## 6. Depth & Elevation

- Shadows: *not measured* — v0.1 does not measure shadows or motion.
- Elevation: *not measured* — v0.1 does not measure shadows or motion.
- Motion: *not measured* — v0.1 does not measure shadows or motion.

## 7. Do's and Don'ts

### Do

- Do use `#1ED760` for primary actions (accent on 2/3 screens)
- Do use `#121212` as the screen background
- Do use `#FFFFFF` for primary text
- Do use `#939393` for secondary text
- Do set body text at 13 pt, weight 500
- Do keep a horizontal margin of 16 pt
- Do align spacing to the 4 pt grid
- Do use only the measured corner radii: 4, 6, 8.5, 14.5, 16, 19, 28 pt

### Don't

- Don't introduce corner radii outside 4, 6, 8.5, 14.5, 16, 19, 28 pt
- Don't use colors outside the 41 measured palette entries
- Don't use type sizes outside the measured scale: 24, 20, 18, 16.5, 13, 11.5 pt
- Don't use spacing values off the 4 pt grid

## 8. Responsive Behavior

### Device Sizes

- `spotify_home.png`: 1170 × 2532 px, @3x, 390 pt wide
- `spotify_search.png`: 1170 × 2532 px, @3x, 390 pt wide
- `spotify_playlist.png`: 1170 × 2532 px, @3x, 390 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 32 pt — meets minimum: no — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96
- kind button: 44 pt — meets minimum: yes — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#121212`
- Surface: `#2A2A2A`
- Surface 2: `#FFFFFF`
- Surface 3: `#000000`
- Accent: `#1ED760`
- Separator: *not measured* (no hairline found)
- Text primary: `#FFFFFF`
- Text secondary: `#939393`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: `#000000`

### Example Component Prompts

> Build a screen in the measured style of Spotify (iOS). Background `#121212`. Primary actions use `#1ED760`. Body text 13 pt, color `#FFFFFF`, weight 500. Horizontal margin 16 pt. Corner radii: 4, 6, 8.5, 14.5, 16, 19, 28 pt. Card padding 16.5 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.95 |
