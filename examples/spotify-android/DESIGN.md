# Design System of Spotify (Android) — measured

> **Source:** Native Android app on a Pixel 10, captured with adb; personal data masked

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Spotify (Android) as measured on 3 screens (3 dark).

The canvas color is `#121212`. The accent color is `#1ED760` (on 2/3 screens). Body text is 13 pt. The horizontal margin is 16 pt.

### Key Characteristics

- Screens analyzed: 3 — 3 dark
- Canvas: `#121212`
- Accent: `#1ED760`
- Body text: 13 pt, weight 500 (estimated), font Roboto (assumed)
- Type scale: 5 sizes — 20, 16, 13, 11, 10 pt
- Horizontal margin: 16 pt
- Corner radii: 6 pt and pill (capsule) — observations: 3.5, 10, 13, 15, 18 pt
- Spacing grid: *not measured* (fewer than 3 distinct spacing values to detect a grid)
- Palette: 43 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#1ED760` — 0.24 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=903 y=1256 w=124 h=124

### Canvas, Surfaces & Dividers

- **Background** — `#121212` — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=288 y=1637 w=18 h=16
- **Surface** — `#606C70` — 4.2 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=21 y=2065 w=1038 h=147
- **Surface 2** — `#FFFFFF` — 2.4 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=42 y=362 w=996 h=126
- **Separator** — `#707B7F` — 0.07 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=561 y=2208 w=476 h=3

### Text

- **Text primary** — `#FFFFFF` — 2.4 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=204 y=1632 w=669 h=37
- **Text secondary** — `#606C70` — 4.2 % of screen area · 1/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=200 y=2038 w=178 h=24
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — `#000000` — 0.25 % of screen area · 1/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=202 y=225 w=65 h=24

### Other measured colors

- `#E8115B` (chromatic) — 0.74 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=42 y=531 w=477 h=179
- `#006450` (chromatic) — 0.74 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=561 y=531 w=477 h=179
- `#1E3264` (chromatic) — 0.72 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=42 y=752 w=477 h=179
- `#8400E7` (chromatic) — 0.69 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=561 y=752 w=477 h=179
- `#8D67AB` (chromatic) — 0.67 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=561 y=973 w=477 h=179
- `#2D46B9` (chromatic) — 0.67 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=42 y=973 w=477 h=179
- `#333333` (other) — 0.53 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=820 y=194 w=260 h=84
- `#F89BD2` (chromatic) — 0.38 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=42 y=1882 w=432 h=102
- `#8ABCF9` (chromatic) — 0.37 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=516 y=1882 w=432 h=98
- `#9B9B9B` (icon) — 0.18 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=932 y=194 w=105 h=105
- `#C0DCE6` (icon) — 0.12 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=110 y=1848 w=59 h=61
- `#FF9E95` (chromatic) — 0.09 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=215 y=1513 w=259 h=42
- `#C3DDE6` (icon) — 0.09 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=115 y=1801 w=54 h=64
- `#D8A3FF` (icon) — 0.07 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=990 y=1882 w=90 h=98
- `#EBEBEB` (other) — 0.06 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_playlist.png` @ x=399 y=2388 w=282 h=10
- `#1A1A1A` (other) — 0.05 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=48 y=2057 w=465 h=8
- `#040404` (icon) — 0.04 % of screen area · 2/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=948 y=2212 w=42 h=61
- `#B3B3B3` (other) — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. `spotify_home.png` @ x=201 y=752 w=33 h=33
- `#2D1C26` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=302 y=2254 w=37 h=34
- `#200913` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=300 y=1838 w=50 h=30
- `#090A0E` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=118 y=2363 w=51 h=20
- `#1A1519` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=188 y=1841 w=59 h=27
- `#222222` (icon) — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=287 y=1030 w=17 h=14
- `#97807A` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=392 y=1392 w=15 h=29
- `#CDCDCD` (icon) — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=41 y=1278 w=5 h=79
- `#F5D29D` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=908 y=1466 w=17 h=19
- `#A8A8A8` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=119 y=1277 w=10 h=47
- `#F5E4A5` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=957 y=1359 w=19 h=14
- `#1B2234` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=459 y=2233 w=17 h=12
- `#F8DEA7` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=998 y=1320 w=13 h=12
- `#2B2B2B` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=201 y=2212 w=11 h=10
- `#3E2F49` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_home.png` @ x=1059 y=2189 w=21 h=8
- `#868686` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_playlist.png` @ x=940 y=904 w=13 h=15
- `#907D7F` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=148 y=1320 w=15 h=17
- `#151011` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `spotify_search.png` @ x=369 y=1848 w=13 h=20
- `#535353` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `spotify_search.png` @ x=148 y=409 w=567 h=37
- `#0B010A` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `spotify_home.png` @ x=357 y=1905 w=101 h=20

### Dark Mode

The roles above were measured on dark screens.


### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#B3B3B3` | `#121212` | dark | 8.93:1 | pass | pass | 12.3 pt | 13 |
| `#FFFFFF` | `#121212` | dark | 18.73:1 | pass | pass | 11.3 pt | 12 |
| `#B3B3B3` | `#030303` | dark | 9.84:1 | pass | pass | 10.9 pt | 11 |
| `#D0D3D4` | `#606C70` | dark | 3.6:1 | fail | fail | 12.9 pt | 3 |
| `#B3B3B3` | `#222222` | dark | 7.59:1 | pass | pass | 12.9 pt | 1 |
| `#EEEEEE` | `#121212` | dark | 16.15:1 | pass | pass | 16.1 pt | 1 |
| `#B3B3B3` | `#1B1B1B` | dark | 8.21:1 | pass | pass | 12.9 pt | 1 |
| `#FFFFFF` | `#333333` | dark | 12.63:1 | pass | pass | 12.9 pt | 3 |
| `#535353` | `#FFFFFF` | dark | 7.69:1 | pass | pass | 16.6 pt | 1 |
| `#FFFFFF` | `#030303` | dark | 20.62:1 | pass | pass | 11.3 pt | 3 |
| `#FFFFFF` | `#8D67AB` | dark | 4.51:1 | pass | fail | 16.6 pt | 2 |
| `#FFFFFF` | `#606C70` | dark | 5.42:1 | pass | fail | 12.9 pt | 3 |

11 more pairs in tokens.json

## 3. Typography Rules

### Font Family

- **Roboto** — status: assumed — platform default; the font family is not identified from pixels

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| large_title | 24 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 1 | headlineSmall (24) | Rechercher |
| title_1 | 20 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 5 | titleLarge (22) | Decouvrez de nouveaux horizons |
| title_2 | 16 pt | 500 (also 700) | 22.1 pt | not measured | `#FFFFFF` | 16 | titleMedium (16) | Flower In A Hurricane (feat. Tame I... |
| body | 13 pt | 500 | 17.5 pt | not measured | `#B3B3B3` | 23 | bodySmall (12) | Justice, Tame Impala, SZA, Grand Thef... |
| headline | 13 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 4 | bodySmall (12) | #avoidant |
| subheadline | 11 pt | 400 | *not measured* (no multi-line text block) | not measured | `#B3B3B3` | 14 | labelSmall (11) | St RechercheYVecbilioctheque |
| footnote | 10 pt | 700 | *not measured* (no multi-line text block) | not measured | `#0B010A` | 2 | labelSmall (11) | RADIO |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `large_title` size — 1 occurrence · 1/3 screens · confidence 0.6 · e.g. `spotify_search.png` @ x=172 y=214 w=314 h=46
- `title_1` size — 5 occurrences · 2/3 screens · confidence 0.59 · e.g. `spotify_home.png` @ x=45 y=1087 w=387 h=38
- `title_2` size — 16 occurrences · 3/3 screens · confidence 0.59 · e.g. `spotify_search.png` @ x=584 y=844 w=65 h=32
- `body` size — 23 occurrences · 3/3 screens · confidence 0.59 · e.g. `spotify_playlist.png` @ x=201 y=1526 w=596 h=36
- `headline` size — 4 occurrences · 3/3 screens · confidence 0.54 · e.g. `spotify_search.png` @ x=496 y=1811 w=164 h=25
- `subheadline` size — 14 occurrences · 3/3 screens · confidence 0.59 · e.g. `spotify_home.png` @ x=938 y=2327 w=70 h=21
- `footnote` size — 2 occurrences · 1/3 screens · confidence 0.6 · e.g. `spotify_home.png` @ x=357 y=1905 w=101 h=20

## 4. Component Stylings

### Buttons

- **filled button** (inferred) — fill `#F89BD2` · no border detected · radius 10 pt (rounded) · height 42 pt · padding 120 pt · label 10 pt / 700 `#0B010A` (footnote) · 1 occurrence · 1/3 screens · e.g. `spotify_home.png` @ x=42 y=1882 w=432 h=110 (observation, not confirmed)
- **filled button** (inferred) — fill `#8ABCF9` · no border detected · radius 6.5 pt (rounded) · height 40.5 pt · padding 120 pt · label 10 pt / 700 `#01030B` (footnote) · 1 occurrence · 1/3 screens · e.g. `spotify_home.png` @ x=516 y=1882 w=432 h=106 (observation, not confirmed)
- **filled button** (inferred) — fill `#FFFFFF` · no border detected · radius 4 pt (rounded) · height 48 pt · padding 40.5 pt · label 16.5 pt / 600 `#535353` (title_2) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=42 y=362 w=996 h=126 (observation, not confirmed)
- Touch target: 32 pt — 4 occurrences · 1/3 screens · confidence 0.86 · e.g. `spotify_home.png` @ x=158 y=194 w=154 h=84 (meets minimum: no)
- Touch target: 56 pt — 2 occurrences · 2/3 screens · confidence 0.63 · e.g. `spotify_playlist.png` @ x=21 y=2065 w=1038 h=148 (meets minimum: yes)
- Touch target: 40.5 pt — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_home.png` @ x=516 y=1882 w=432 h=106 (meets minimum: no)
- Touch target: 42 pt — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_home.png` @ x=42 y=1882 w=432 h=110 (meets minimum: no)
- Touch target: 48 pt — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_search.png` @ x=42 y=362 w=996 h=126 (meets minimum: yes)
- Touch target: 59 pt — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_home.png` @ x=21 y=2057 w=1046 h=156 (meets minimum: yes)
- Pill (capsule) shapes: 6 occurrences, half heights 16, 20, 24 pt — 2/3 screens · confidence 0.85 · e.g. `spotify_home.png` @ x=158 y=194 w=154 h=84

### Chips

- **tonal chip** (inferred) — fill `#333333` · no border detected · radius pill · height 32 pt · padding 17.5 pt · label 13 pt / 500 `#FFFFFF` (body, color role surface_2) · 2 occurrences · 1/3 screens · e.g. `spotify_home.png` @ x=333 y=194 w=219 h=84 (observation, not confirmed)
- **filled chip** (inferred) — fill `#1ED760` · no border detected · radius pill · height 32 pt · padding 16.5 pt · label 13 pt / 500 `#000000` (body, color role on_accent) · 1 occurrence · 1/3 screens · e.g. `spotify_home.png` @ x=158 y=194 w=154 h=84 (observation, not confirmed)

### Text fields

- *not measured* — no text field detected

### Cards

- **card** (inferred) — fill `#606C70` · no border detected · radius 15 pt (rounded) · height not measured (content-driven) · padding 61 pt · label not measured (card holds several text rows) · 2 occurrences · 2/3 screens · e.g. `spotify_playlist.png` @ x=21 y=2065 w=1038 h=148 (observation, not confirmed)
- **card** (inferred) — fill `#606C70` · border `#707B7C` 3 pt · radius 18 pt (rounded) · height not measured (content-driven) · padding 61 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `spotify_home.png` @ x=21 y=2057 w=1046 h=156 (observation, not confirmed)
- **card** (inferred) — fill `#E8115B` · no border detected · radius 3 pt (rounded) · height not measured (content-driven) · padding 9 pt · label 16 pt / 700 `#FFFFFF` (color role surface_2) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=42 y=531 w=478 h=179 (observation, not confirmed)
- **card** (inferred) — fill `#006450` · no border detected · radius 6 pt (rounded) · height not measured (content-driven) · padding 9 pt · label 16 pt / 700 `#FFFFFF` (color role surface_2) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=561 y=531 w=477 h=179 (observation, not confirmed)
- **card** (inferred) — fill `#1E3264` · no border detected · radius 6 pt (rounded) · height not measured (content-driven) · padding 9 pt · label 16 pt / 700 `#FFFFFF` (color role surface_2) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=42 y=752 w=478 h=179 (observation, not confirmed)
- **card** (inferred) — fill `#8400E7` · no border detected · radius 6 pt (rounded) · height not measured (content-driven) · padding 9 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=561 y=752 w=477 h=179 (observation, not confirmed)
- **card** (inferred) — fill `#2D46B9` · no border detected · radius 13 pt (rounded) · height not measured (content-driven) · padding 8.5 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=42 y=973 w=478 h=179 (observation, not confirmed)
- **card** (inferred) — fill `#8D67AB` · no border detected · radius 6 pt (rounded) · height not measured (content-driven) · padding 8.5 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `spotify_search.png` @ x=561 y=973 w=478 h=179 (observation, not confirmed)
- Corner radius 3.5 pt (rounded) — 2 occurrences · 1/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=42 y=531 w=478 h=179 (observation, not confirmed)
- Corner radius 6 pt (rounded) — 5 occurrences · 2/3 screens · confidence 0.84 · e.g. `spotify_search.png` @ x=561 y=531 w=477 h=179
- Corner radius 10 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_home.png` @ x=42 y=1882 w=432 h=110 (observation, not confirmed)
- Corner radius 13 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=42 y=973 w=478 h=179 (observation, not confirmed)
- Corner radius 15 pt (rounded) — 2 occurrences · 2/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=21 y=2064 w=1038 h=149 (observation, not confirmed)
- Corner radius 18 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_home.png` @ x=21 y=2057 w=1046 h=156 (observation, not confirmed)
- Card padding: 9 pt — 9 occurrences · 1/3 screens · confidence 0.87 · e.g. `spotify_search.png` @ x=42 y=973 w=478 h=179

### List rows

- *not measured* — no list row detected

### Navigation

- Status bar height: *not measured* (Android status bar height depends on the device (display cutout) and cannot be read from an edge-to-edge capture: the status row reaches down to 40 pt, past the 24 pt default)
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: *not measured* (not a tab bar: edge at 6 pt from the bottom is outside the plausible tab bar range 44-100 pt)

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: 1 pt — 2 occurrences · 2/3 screens · confidence 0.75 · e.g. `spotify_home.png` @ x=516 y=2208 w=432 h=3
- Separator color: `#707B7F`

## 5. Layout Principles

### Spacing System

- Base grid: *not measured* (fewer than 3 distinct spacing values to detect a grid)
- Card padding: 9 pt — 9 occurrences · 1/3 screens · confidence 0.87 · e.g. `spotify_search.png` @ x=42 y=973 w=478 h=179
- Stack gap: 16 pt — 6 occurrences · 1/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=42 y=531 w=478 h=400
- Gutter: 16 pt — 5 occurrences · 2/3 screens · confidence 0.89 · e.g. `spotify_search.png` @ x=42 y=973 w=997 h=179

### Grid & Container

- Horizontal margin: 16 pt — 9 occurrences · 2/3 screens · confidence 0.88 · e.g. `spotify_search.png` @ x=561 y=973 w=478 h=179
- Gutter: 16 pt — 5 occurrences · 2/3 screens · confidence 0.89 · e.g. `spotify_search.png` @ x=42 y=973 w=997 h=179
- Stack gap: 16 pt — 6 occurrences · 1/3 screens · confidence 0.9 · e.g. `spotify_search.png` @ x=42 y=531 w=478 h=400

### Border Radius Scale

- 6 pt (rounded) — 5 occurrences · 2/3 screens · confidence 0.84 · e.g. `spotify_search.png` @ x=561 y=531 w=477 h=179
- full (pill / capsule): half heights 16, 20, 24 pt — 6 occurrences · 2/3 screens · confidence 0.85 · e.g. `spotify_home.png` @ x=158 y=194 w=154 h=84

Observations (not rules: fewer than 2 shapes or confidence below 0.8):

  - 3.5 pt (rounded) — 2 occurrences · 1/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=42 y=531 w=478 h=179
  - 10 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_home.png` @ x=42 y=1882 w=432 h=110
  - 13 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_search.png` @ x=42 y=973 w=478 h=179
  - 15 pt (rounded) — 2 occurrences · 2/3 screens · confidence 0.62 · e.g. `spotify_search.png` @ x=21 y=2064 w=1038 h=149
  - 18 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `spotify_home.png` @ x=21 y=2057 w=1046 h=156

## 6. Depth & Elevation

- Shadows: *not measured* — fewer than two opposite sides free (18 surfaces checked)
- Elevation: *not measured* — fewer than two opposite sides free
- Motion: *not measured* — this version does not measure motion.

## 7. Do's and Don'ts

### Do

- Do use `#1ED760` as the accent color (most repeated chromatic color, on 2/3 screens)
- Do use `#121212` as the screen background
- Do use `#FFFFFF` for primary text
- Do use `#606C70` for secondary text
- Do set body text at 13 pt, weight 500
- Do keep a horizontal margin of 16 pt
- Do use only the measured corner radii: 6 pt and pill (capsule)

### Don't

- Don't introduce corner radii outside 6 pt and pill (capsule)
- Don't add base colors beyond the role colors `#121212`, `#606C70`, `#FFFFFF`, `#1ED760`, `#707B7F`
- Don't use type sizes outside the measured scale: 20, 16, 13, 11, 10 pt

## 8. Responsive Behavior

### Device Sizes

- `spotify_home.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `spotify_playlist.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `spotify_search.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 32 pt — meets minimum: no — 4 occurrences · 1/3 screens · confidence 0.86 · e.g. `spotify_home.png` @ x=158 y=194 w=154 h=84
- kind button: 56 pt — meets minimum: yes — 2 occurrences · 2/3 screens · confidence 0.63 · e.g. `spotify_playlist.png` @ x=21 y=2065 w=1038 h=148
- kind button: 40.5 pt — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_home.png` @ x=516 y=1882 w=432 h=106
- kind button: 42 pt — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_home.png` @ x=42 y=1882 w=432 h=110
- kind button: 48 pt — meets minimum: yes — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_search.png` @ x=42 y=362 w=996 h=126
- kind button: 59 pt — meets minimum: yes — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `spotify_home.png` @ x=21 y=2057 w=1046 h=156

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#121212`
- Surface: `#606C70`
- Surface 2: `#FFFFFF`
- Accent: `#1ED760`
- Separator: `#707B7F`
- Text primary: `#FFFFFF`
- Text secondary: `#606C70`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: `#000000`

### Example Component Prompts

> Build a screen in the measured style of Spotify (Android). Background `#121212`. Accent color `#1ED760`. Body text 13 pt, color `#FFFFFF`, weight 500. Horizontal margin 16 pt. Corner radii: 6 pt and pill (capsule). Card padding 9 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `spotify_home.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `spotify_playlist.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `spotify_search.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
