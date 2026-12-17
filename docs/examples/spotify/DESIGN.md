# Design System of Spotify (mobile web) — measured

> **Source:** Mobile website (logged out) captured in iPhone emulation, not the native app

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Spotify (mobile web) as measured on 3 screens (3 dark).

The canvas color is `#121212`. The accent color is `#1ED760` (on 2/3 screens). Body text is 13 px. The horizontal margin is 16 px.

### Key Characteristics

- Screens analyzed: 3 — 3 dark
- Canvas: `#121212`
- Accent: `#1ED760`
- Body text: 13 px, weight 500 (estimated), font SF Pro (assumed)
- Type scale: 6 sizes — 24, 20, 18, 16.5, 13, 11 px
- Horizontal margin: 16 px
- Corner radii: 6 px and pill (capsule) — observations: 1, 4, 8.5, 14.5, 19 px
- Spacing grid: *not measured* (fewer than 3 distinct spacing values to detect a grid)
- Palette: 36 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#1ED760` — 0.55 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=97 y=666 w=442 h=96

### Canvas, Surfaces & Dividers

- **Background** — `#121212` — 21 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=0 y=0 w=1170 h=2322
- **Surface** — `#2A2A2A` — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=48 y=216 w=1074 h=798
- **Surface 2** — `#1F1F1F` — 3.4 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=48 y=1281 w=513 h=276
- **Surface 3** — `#FFFFFF` — 1.9 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132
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
- `#DEDEDE` (other) — 0.7 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=658 y=216 w=161 h=283
- `#148A08` (chromatic) — 0.34 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=48 y=2253 w=513 h=69
- `#0D73EC` (chromatic) — 0.29 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=609 y=2253 w=513 h=69
- `#31333B` (other) — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=356 y=2147 w=148 h=175
- `#EFEFEF` (icon) — 0.1 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=48 y=1359 w=116 h=124
- `#0C0D11` (other) — 0.07 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=48 y=2405 w=144 h=63
- `#C1DCE6` (icon) — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=135 y=1848 w=57 h=75
- `#050505` (icon) — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=1008 y=2322 w=48 h=51
- `#B3B3B3` (other) — 0.02 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=117 y=2383 w=60 h=47
- `#707070` (icon) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=661 y=623 w=102 h=61
- `#031601` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=123 y=2383 w=48 h=20
- `#031201` (icon) — 4 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=123 y=2399 w=14 h=19
- `#414145` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=1018 y=2327 w=50 h=15
- `#040106` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=48 y=1657 w=36 h=12
- `#343434` (icon) — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=449 y=876 w=14 h=14
- `#0F0907` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=490 y=1642 w=14 h=23
- `#171821` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=48 y=2355 w=20 h=20
- `#010C18` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=708 y=2420 w=12 h=11
- `#C5D6DE` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=80 y=2311 w=38 h=11
- `#020F20` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=744 y=2399 w=12 h=17
- `#656565` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=804 y=671 w=15 h=13

### Dark Mode

The roles above were measured on dark screens.


### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#939393` | `#2A2A2A` | dark | 4.67:1 | pass | fail | 11.3 px | 4 |
| `#B3B3B3` | `#121212` | dark | 8.93:1 | pass | pass | 11.3 px | 10 |
| `#FFFFFF` | `#121212` | dark | 18.73:1 | pass | pass | 11.3 px | 14 |
| `#FFFFFF` | `#2A2A2A` | dark | 14.35:1 | pass | pass | 13.2 px | 5 |
| `#000000` | `#FFFFFF` | dark | 21:1 | pass | pass | 13.2 px | 3 |
| `#FFFFFF` | `#1F1F1F` | dark | 16.48:1 | pass | pass | 16.1 px | 5 |
| `#B3B3B3` | `#343434` | dark | 5.94:1 | pass | fail | 13.2 px | 1 |
| `#B3B3B3` | `#0A0A0A` | dark | 9.44:1 | pass | pass | 11.3 px | 4 |
| `#FFFFFF` | `#3C3C3C` | dark | 11.03:1 | pass | pass | 18.1 px | 2 |
| `#B3B3B3` | `#0A0F14` | dark | 9.18:1 | pass | pass | 11.4 px | 2 |
| `#000000` | `#1ED760` | dark | 10.94:1 | pass | pass | 13.2 px | 1 |
| `#FFFFFF` | `#0D73EC` | dark | 4.49:1 | fail | fail | 13.2 px | 1 |

10 more pairs in tokens.json

## 3. Typography Rules

### Font Family

- **SF Pro** — status: assumed — iOS Safari system font assumed

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| large_title | 24 px | 700 | *not measured* (no multi-line text block) | not measured | `#FEFEFE` | 2 | not measured | Today's Top Hits |
| title_1 | 20 px | 700 | 24 px | not measured | `#FFFFFF` | 4 | not measured | Listen without limits. Try 3 months |
| title_2 | 18 px | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 2 | not measured | Spotify |
| title_3 | 16.5 px | 500 (also 700) | 22 px | not measured | `#FFFFFF` | 21 | not measured | Flower In A Hurricane (feat. Tame... |
| body | 13 px | 500 | 17.8 px | not measured | `#B3B3B3` | 10 | not measured | Justice, Tame Impala, SZA, Grand Thef... |
| headline | 13 px | 700 | *not measured* (no multi-line text block) | not measured | `#000000` | 7 | not measured | Try 3months for 0 |
| subheadline | 11 px | 500 | 15.2 px | not measured | `#939393` | 15 | not measured | after. Offer only available if you ha... |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `large_title` size — 2 occurrences · 2/3 screens · confidence 0.79 · e.g. `spotify_playlist.png` @ x=49 y=749 w=504 h=66
- `title_1` size — 4 occurrences · 1/3 screens · confidence 0.78 · e.g. `spotify_home.png` @ x=48 y=1099 w=405 h=57
- `title_2` size — 2 occurrences · 2/3 screens · confidence 0.8 · e.g. `spotify_home.png` @ x=135 y=63 w=176 h=48
- `title_3` size — 21 occurrences · 3/3 screens · confidence 0.79 · e.g. `spotify_search.png` @ x=75 y=672 w=125 h=37
- `body` size — 10 occurrences · 2/3 screens · confidence 0.79 · e.g. `spotify_playlist.png` @ x=49 y=866 w=589 h=29
- `headline` size — 7 occurrences · 3/3 screens · confidence 0.77 · e.g. `spotify_home.png` @ x=166 y=277 w=156 h=32
- `subheadline` size — 15 occurrences · 3/3 screens · confidence 0.8 · e.g. `spotify_home.png` @ x=98 y=795 w=946 h=30

## 4. Component Stylings

### Buttons

- **filled button** (inferred) — fill `#FFFFFF` · no border detected · radius 4 px (rounded) · height 44 px · padding 48.5 px · label 16.5 px / 400 `#000000` (title_3, color role on_accent) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132 (observation, not confirmed)
- Touch target: 32 px — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96 (meets minimum: no)
- Touch target: 44 px — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132 (meets minimum: yes)
- Pill (capsule) shapes: 4 occurrences, half heights 16, 28 px — 2/3 screens · confidence 0.84 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96

### Chips

- **filled chip** (inferred) — fill `#FFFFFF` · no border detected · radius pill · height 32 px · padding 16.5 px · label 13 px / 700 `#000000` (headline, color role on_accent) · 2 occurrences · 2/3 screens · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96 (observation, not confirmed)
- **filled chip** (inferred) — fill `#1ED760` · no border detected · radius pill · height 32 px · padding 16.5 px · label 13 px / 700 `#000000` (headline, color role on_accent) · 1 occurrence · 1/3 screens · e.g. `spotify_home.png` @ x=96 y=666 w=444 h=96 (observation, not confirmed)

### Text fields

- *not measured* — no text field detected

### Cards

- **card** (inferred) — fill `#1F1F1F` · no border detected · radius 6 px (rounded) · height not measured (content-driven) · padding 8.5 px · label not measured (card holds several text rows) · 3 occurrences · 1/3 screens · e.g. `spotify_search.png` @ x=48 y=1281 w=514 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#2A2A2A` · no border detected · radius 6.5 px (rounded) · height not measured (content-driven) · padding 16.5 px · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `spotify_home.png` @ x=48 y=216 w=1074 h=798 (observation, not confirmed)
- **card** (inferred) — fill `#E8115B` · no border detected · radius 8 px (rounded) · height not measured (content-driven) · padding 9 px · label 16 px / 700 `#FFFFFF` (color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=48 y=633 w=512 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#006450` · no border detected · radius 8.5 px (rounded) · height not measured (content-driven) · padding 9 px · label 16.5 px / 600 `#FFFFFF` (title_3, color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=609 y=633 w=513 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#1E3264` · no border detected · radius 6 px (rounded) · height not measured (content-driven) · padding 8 px · label 16.5 px / 700 `#FFFFFF` (color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=48 y=957 w=513 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#8400E7` · no border detected · radius 19 px (rounded) · height not measured (content-driven) · padding 9 px · label 16.5 px / 600 `#FFFFFF` (title_3, color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=609 y=957 w=513 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#608108` · no border detected · radius 14.5 px (rounded) · height not measured (content-driven) · padding 9 px · label 16.5 px / 600 `#FFFFFF` (title_3, color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#8C1932` · no border detected · radius 6 px (rounded) · height not measured (content-driven) · padding 9 px · label 16 px / 700 `#FFFFFF` (color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=48 y=1929 w=513 h=276 (observation, not confirmed)
- **card** (inferred) — fill `#777777` · no border detected · radius 6 px (rounded) · height not measured (content-driven) · padding 9 px · label 23 px / 500 `#FFFFFF` (color role surface_3) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=609 y=1929 w=508 h=276 (observation, not confirmed)
- Corner radius 1 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_playlist.png` @ x=649 y=216 w=170 h=292 (observation, not confirmed)
- Corner radius 4 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132 (observation, not confirmed)
- Corner radius 6 px (rounded) — 7 occurrences · 2/3 screens · confidence 0.86 · e.g. `spotify_search.png` @ x=48 y=1281 w=514 h=276
- Corner radius 8.5 px (rounded) — 2 occurrences · 1/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=48 y=633 w=512 h=276 (observation, not confirmed)
- Corner radius 14.5 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276 (observation, not confirmed)
- Corner radius 19 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=957 w=513 h=276 (observation, not confirmed)
- Card padding: 9 px — 12 occurrences · 1/3 screens · confidence 0.88 · e.g. `spotify_search.png` @ x=48 y=1605 w=514 h=276

### List rows

- *not measured* — no list row detected

### Navigation

- Status bar height: *not measured* (not applicable: web page capture (no system status bar))
- Navigation bar height: 56 px — 2 occurrences · 2/3 screens · confidence 0.5 · e.g. `spotify_home.png` @ x=0 y=0 w=1170 h=168
- Bottom bar height: *not measured* (no full-width hairline or bar region in the bottom 20 %)

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: *not measured* (no hairline found)
- Separator color: *not measured* (no hairline found)

## 5. Layout Principles

### Spacing System

- Base grid: *not measured* (fewer than 3 distinct spacing values to detect a grid)
- Card padding: 9 px — 12 occurrences · 1/3 screens · confidence 0.88 · e.g. `spotify_search.png` @ x=48 y=1605 w=514 h=276
- Stack gap: 16 px — 8 occurrences · 1/3 screens · confidence 0.92 · e.g. `spotify_search.png` @ x=48 y=633 w=513 h=600
- Gutter: 16 px — 5 occurrences · 1/3 screens · confidence 0.95 · e.g. `spotify_search.png` @ x=48 y=1281 w=1075 h=276

### Grid & Container

- Horizontal margin: 16 px — 13 occurrences · 2/3 screens · confidence 0.93 · e.g. `spotify_search.png` @ x=609 y=1281 w=514 h=276
- Gutter: 16 px — 5 occurrences · 1/3 screens · confidence 0.95 · e.g. `spotify_search.png` @ x=48 y=1281 w=1075 h=276
- Stack gap: 16 px — 8 occurrences · 1/3 screens · confidence 0.92 · e.g. `spotify_search.png` @ x=48 y=633 w=513 h=600

### Border Radius Scale

- 6 px (rounded) — 7 occurrences · 2/3 screens · confidence 0.86 · e.g. `spotify_search.png` @ x=48 y=1281 w=514 h=276
- full (pill / capsule): half heights 16, 28 px — 4 occurrences · 2/3 screens · confidence 0.84 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96

Observations (not rules: fewer than 2 shapes or confidence below 0.8):

  - 1 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_playlist.png` @ x=649 y=216 w=170 h=292
  - 4 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132
  - 8.5 px (rounded) — 2 occurrences · 1/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=48 y=633 w=512 h=276
  - 14.5 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=1605 w=514 h=276
  - 19 px (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=609 y=957 w=513 h=276

## 6. Depth & Elevation

- Shadows: *not measured* — v0.1 does not measure shadows or motion.
- Elevation: *not measured* — v0.1 does not measure shadows or motion.
- Motion: *not measured* — v0.1 does not measure shadows or motion.

## 7. Do's and Don'ts

### Do

- Do use `#1ED760` as the accent color (most repeated chromatic color, on 2/3 screens)
- Do use `#121212` as the screen background
- Do use `#FFFFFF` for primary text
- Do use `#939393` for secondary text
- Do set body text at 13 px, weight 500
- Do keep a horizontal margin of 16 px
- Do use only the measured corner radii: 6 px and pill (capsule)

### Don't

- Don't introduce corner radii outside 6 px and pill (capsule)
- Don't add base colors beyond the role colors `#121212`, `#2A2A2A`, `#1F1F1F`, `#FFFFFF`, `#939393`, `#1ED760`
- Don't use type sizes outside the measured scale: 24, 20, 18, 16.5, 13, 11 px

## 8. Responsive Behavior

### Device Sizes

- `spotify_home.png`: 1170 × 2532 px, @3x, 390 px wide
- `spotify_search.png`: 1170 × 2532 px, @3x, 390 px wide
- `spotify_playlist.png`: 1170 × 2532 px, @3x, 390 px wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 32 px — meets minimum: no — 3 occurrences · 2/3 screens · confidence 0.81 · e.g. `spotify_home.png` @ x=651 y=36 w=279 h=96
- kind button: 44 px — meets minimum: yes — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. `spotify_search.png` @ x=48 y=279 w=1074 h=132

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#121212`
- Surface: `#2A2A2A`
- Surface 2: `#1F1F1F`
- Surface 3: `#FFFFFF`
- Accent: `#1ED760`
- Separator: *not measured* (no hairline found)
- Text primary: `#FFFFFF`
- Text secondary: `#939393`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: `#000000`

### Example Component Prompts

> Build a screen in the measured style of Spotify (mobile web). Background `#121212`. Accent color `#1ED760`. Body text 13 px, color `#FFFFFF`, weight 500. Horizontal margin 16 px. Corner radii: 6 px and pill (capsule). Card padding 9 px.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_search.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
| `spotify_playlist.png` | 1170 × 2532 | @3x | 390 | dark | 0.8 |
