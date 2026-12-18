# Design System of Chess.com (Android) — measured

> **Source:** Native Android app on a Pixel 10, captured with adb; personal data masked

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Chess.com (Android) as measured on 3 screens (3 dark).

The canvas color is `#34312E`. The accent color is `#472A0F` (on 2/3 screens). Body text is 13 pt. The horizontal margin is 12.5 pt.

### Key Characteristics

- Screens analyzed: 3 — 3 dark
- Canvas: `#34312E`
- Accent: `#472A0F`
- Body text: 13 pt, weight 700 (estimated), font Roboto (assumed)
- Type scale: 6 sizes — 23, 22, 17, 15, 13, 12 pt
- Horizontal margin: 12.5 pt
- Corner radii: none confirmed — observations: 5.5, 14.5 pt, pill (capsule)
- Spacing grid: 4 pt
- Palette: 67 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#472A0F` — 0.59 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_puzzles.png` @ x=118 y=320 w=277 h=122

### Canvas, Surfaces & Dividers

- **Background** — `#34312E` — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=0 y=0 w=1 h=1
- **Surface** — `#2E2C2A` — 9.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=0 y=1835 w=1080 h=589
- **Surface 2** — `#23211F` — 9.4 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=0 y=0 w=1080 h=503
- **Surface 3** — `#292724` — 7.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=0 y=833 w=1080 h=807
- **Separator** — `#4C4A49` — 0.07 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_new_game.png` @ x=52 y=866 w=976 h=2

### Text

- **Text primary** — `#DFDFDF` — 6 occurrences · 2/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=335 y=1206 w=495 h=35
- **Text secondary** — `#9C9B9A` — 3 occurrences · 1/3 screens · confidence 0.5 · e.g. `chess_home.png` @ x=129 y=1732 w=90 h=29
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — `#FFFFFF` — 1.5 % of screen area · 3/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=240 y=557 w=601 h=58

### Other measured colors

- `#2B2927` (other) — 6.5 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=0 y=1337 w=1080 h=480
- `#393735` (other) — 4.9 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=0 y=1640 w=1080 h=154
- `#7A4414` (chromatic) — 3.7 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=260 y=1337 w=276 h=236
- `#585552` (other) — 3.4 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=0 y=1993 w=1080 h=431
- `#353431` (other) — 3 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=32 y=772 w=1016 h=58
- `#262422` (other) — 2.7 % of screen area · 3/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=0 y=499 w=1080 h=654
- `#3D3B39` (other) — 1.7 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_new_game.png` @ x=33 y=1163 w=1014 h=27
- `#B4B4B0` (other) — 1.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=0 y=1337 w=253 h=236
- `#A2A19D` (other) — 0.94 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=118 y=1457 w=277 h=237
- `#362C1F` (other) — 0.42 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=30 y=835 w=340 h=108
- `#55300E` (icon) — 0.21 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=0 y=400 w=101 h=96
- `#693A11` (chromatic) — 0.16 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=579 y=1160 w=148 h=152
- `#E3AA24` (chromatic) — 0.13 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_puzzles.png` @ x=622 y=853 w=195 h=305
- `#81B64C` (icon) — 0.12 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_puzzles.png` @ x=784 y=1505 w=88 h=64
- `#5D9948` (icon) — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=79 y=410 w=106 h=103
- `#E7E5E3` (icon) — 0.08 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_puzzles.png` @ x=783 y=1294 w=80 h=80
- `#FAD541` (chromatic) — 0.07 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_puzzles.png` @ x=33 y=1912 w=97 h=42
- `#3E5058` (other) — 0.07 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=36 y=521 w=190 h=51
- `#676662` (other) — 0.07 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=32 y=2038 w=147 h=44
- `#1D1005` (other) — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=82 y=957 w=132 h=42
- `#656260` (other) — 0.05 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=32 y=2080 w=147 h=42
- `#EFEFEF` (other) — 0.04 % of screen area · 3/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=399 y=2388 w=282 h=10
- `#072F51` (icon) — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=997 y=370 w=51 h=103
- `#BEBDB9` (other) — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=865 y=484 w=137 h=43
- `#FA412D` (icon) — 0.02 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=967 y=2217 w=40 h=40
- `#181107` (icon) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=307 y=957 w=61 h=42
- `#34281E` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=119 y=933 w=81 h=24
- `#613914` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=686 y=611 w=44 h=20
- `#959390` (icon) — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_puzzles.png` @ x=218 y=1900 w=77 h=10
- `#2E1A08` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=496 y=965 w=63 h=34
- `#F7C631` (icon) — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=455 y=1550 w=51 h=51
- `#123336` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=55 y=421 w=43 h=51
- `#1C1406` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=278 y=957 w=32 h=42
- `#917530` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=330 y=659 w=36 h=28
- `#42413E` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=134 y=1871 w=40 h=29
- `#322C20` (icon) — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=283 y=942 w=29 h=15
- `#0B1F2B` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=668 y=458 w=31 h=23
- `#CCDBD3` (icon) — 3 occurrences · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=700 y=382 w=19 h=29
- `#8B7C6E` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=799 y=1912 w=47 h=13
- `#959E87` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=302 y=1935 w=28 h=19
- `#0D2C35` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=35 y=467 w=16 h=32
- `#474241` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=672 y=2020 w=26 h=12
- `#404145` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=602 y=2020 w=29 h=15
- `#B9B7B6` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=362 y=1920 w=47 h=10
- `#C89522` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=846 y=577 w=33 h=12
- `#AE7014` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=751 y=629 w=33 h=13
- `#B0ABAC` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=303 y=572 w=25 h=12
- `#DDE7E3` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=675 y=443 w=16 h=15
- `#BFD1C5` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=737 y=404 w=13 h=27
- `#8B8987` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=1034 y=327 w=30 h=30
- `#1E2122` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=123 y=542 w=28 h=9
- `#112A2E` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=723 y=429 w=14 h=16
- `#0C222C` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_home.png` @ x=688 y=461 w=14 h=17
- `#908B8B` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `chess_puzzles.png` @ x=290 y=625 w=13 h=8
- `#C2C2C1` (other) — 7 occurrences · 1/3 screens · confidence 0.5 · e.g. `chess_home.png` @ x=841 y=1440 w=209 h=29
- `#081B2C` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `chess_home.png` @ x=226 y=427 w=562 h=85
- `#CCCBCA` (other) — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. `chess_puzzles.png` @ x=469 y=2315 w=146 h=32
- `#99580E` (chromatic) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `chess_puzzles.png` @ x=383 y=924 w=36 h=60

### Dark Mode

The roles above were measured on dark screens.


### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#E0DFDF` | `#363532` | dark | 9.22:1 | pass | pass | 13.7 pt | 6 |
| `#312E2B` | `#FFFFFF` | dark | 13.49:1 | pass | pass | 14.8 pt | 2 |
| `#FFFFFF` | `#2A2926` | dark | 14.55:1 | pass | pass | 13.4 pt | 3 |
| `#C2C2C1` | `#363532` | dark | 6.88:1 | pass | fail | 12.3 pt | 4 |
| `#CCCBCA` | `#585552` | dark | 4.57:1 | pass | fail | 12.2 pt | 4 |
| `#C2C2C1` | `#2A2926` | dark | 8.16:1 | pass | pass | 13.1 pt | 2 |
| `#FFFFFF` | `#23211F` | dark | 16.05:1 | pass | pass | 16.8 pt | 2 |
| `#FFFFFF` | `#74AB4B` | dark | 2.74:1 | fail (large text) | fail (large text) | 21.9 pt | 2 |
| `#9C9B9A` | `#363532` | dark | 4.42:1 | fail | fail | 11.5 pt | 3 |
| `#FFFFFF` | `#081B2B` | dark | 17.47:1 | pass (large text) | pass (large text) | 23 pt | 1 |
| `#CCCBCA` | `#363532` | dark | 7.57:1 | pass | pass | 11.5 pt | 1 |
| `#081B2C` | `#FFFFFF` | dark | 17.45:1 | pass (large text) | pass (large text) | 45.5 pt | 1 |

5 more pairs in tokens.json

## 3. Typography Rules

### Font Family

- **Roboto** — status: assumed — platform default; the font family is not identified from pixels

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| large_title | 23 pt | 800 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 2 | headlineSmall (24) | VOTRE ANNEE |
| title_1 | 22 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 3 | titleLarge (22) | Commencer la partie |
| title_2 | 17 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 4 | titleMedium (16) | Nouvelle partie |
| title_3 | 15 pt | 600 | 20.2 pt | not measured | `#312E2B` | 3 | bodyMedium (14) | Envie d'accelerer le rythme ? Relevez le |
| body | 13 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 9 | bodyMedium (14) | Match recommande |
| callout | 12 pt | 700 | *not measured* (no multi-line text block) | not measured | `#9C9B9A` | 9 | bodySmall (12) | Problemes |
| other size (no role) | 45 pt | 500 | *not measured* (no multi-line text block) | not measured | `#081B2C` | 1 | displaySmall (36) | AUXECHECS |
| other size (no role) | 32 pt | 600 | *not measured* (no multi-line text block) | not measured | `#99580E` | 1 | headlineLarge (32) | 6 |
| other size (no role) | 18 pt | 700 | *not measured* (no multi-line text block) | not measured | `#E0DFDF` | 3 | titleMedium (16) | Jouer avec I'entraineur |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `large_title` size — 2 occurrences · 1/3 screens · confidence 0.58 · e.g. `chess_home.png` @ x=238 y=363 w=535 h=94
- `title_1` size — 3 occurrences · 2/3 screens · confidence 0.59 · e.g. `chess_home.png` @ x=183 y=672 w=298 h=45
- `title_2` size — 4 occurrences · 2/3 screens · confidence 0.59 · e.g. `chess_new_game.png` @ x=491 y=407 w=119 h=36
- `title_3` size — 3 occurrences · 2/3 screens · confidence 0.58 · e.g. `chess_home.png` @ x=841 y=1440 w=209 h=29
- `body` size — 9 occurrences · 2/3 screens · confidence 0.59 · e.g. `chess_home.png` @ x=687 y=2315 w=125 h=25
- `callout` size — 9 occurrences · 2/3 screens · confidence 0.59 · e.g. `chess_home.png` @ x=129 y=1732 w=90 h=29

## 4. Component Stylings

### Buttons

- *not measured* — no button detected
- Pill (capsule) shapes: 2 occurrences, half heights 17.5, 33 pt — 2/3 screens · confidence 0.66 · e.g. `chess_home.png` @ x=32 y=1510 w=283 h=92 (observation, not confirmed)
- Button touch target: *not measured* (no button-sized target in tokens)

### Chips

- *not measured* — no chip detected

### Text fields

- *not measured* — no text field detected

### Cards

- **card** (inferred) — fill `#FFFFFF` · no border detected · radius pill · height not measured (content-driven) · padding 28 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `chess_puzzles.png` @ x=201 y=408 w=847 h=172 (observation, not confirmed)
- Corner radius 5.5 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `chess_puzzles.png` @ x=32 y=2110 w=147 h=72 (observation, not confirmed)
- Corner radius 14.5 pt (rounded) — 2 occurrences · 1/3 screens · confidence 0.66 · e.g. `chess_home.png` @ x=662 y=1510 w=283 h=92 (observation, not confirmed)
- Card padding: 28.5 pt — 2 occurrences · 1/3 screens · confidence 0.75 · e.g. `chess_puzzles.png` @ x=201 y=408 w=847 h=172

### List rows

- **list row** (inferred) — height 56 pt · separator `#4C4A49` · label 17.5 pt / 700 `#DFDFDF` (title_2, color role text_primary) · 3 occurrences · 1/3 screens · e.g. `chess_new_game.png` @ x=52 y=719 w=976 h=149

### Navigation

- Status bar height: *not measured* (Android status bar height depends on the device (display cutout) and cannot be read from an edge-to-edge capture: the status row reaches down to 39 pt, past the 24 pt default)
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: *not measured* (not a tab bar: edge at 164 pt from the bottom is outside the plausible tab bar range 44-100 pt)

### Lists

- Row height: 56 pt — 3 occurrences · 1/3 screens · confidence 0.85 · e.g. `chess_new_game.png` @ x=52 y=719 w=976 h=149
- Separator thickness: 1 pt — 5 occurrences · 1/3 screens · confidence 0.95 · e.g. `chess_new_game.png` @ x=51 y=362 w=978 h=2
- Separator color: `#4C4A49`

## 5. Layout Principles

### Spacing System

- Base grid: 4 pt — 9 occurrences · 3/3 screens · confidence 0.9 · e.g. `chess_home.png` @ x=32 y=1875 w=129 h=25
- Card padding: 28.5 pt — 2 occurrences · 1/3 screens · confidence 0.75 · e.g. `chess_puzzles.png` @ x=201 y=408 w=847 h=172
- Stack gap: *not measured* (no stacked shapes)
- Gutter: 12.5 pt — 3 occurrences · 1/3 screens · confidence 0.85 · e.g. `chess_home.png` @ x=347 y=1510 w=598 h=92

### Grid & Container

- Horizontal margin: 12.5 pt — 1 occurrence · 1/3 screens · confidence 0.54 · e.g. `chess_home.png` @ x=32 y=1875 w=129 h=25
- Gutter: 12.5 pt — 3 occurrences · 1/3 screens · confidence 0.85 · e.g. `chess_home.png` @ x=347 y=1510 w=598 h=92
- Stack gap: *not measured* (no stacked shapes)

### Border Radius Scale

- *not measured* (no confirmed radius in tokens (seen >= 2 times with confidence >= 0.8))

Observations (not rules: fewer than 2 shapes or confidence below 0.8):

  - 5.5 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `chess_puzzles.png` @ x=32 y=2110 w=147 h=72
  - 14.5 pt (rounded) — 2 occurrences · 1/3 screens · confidence 0.66 · e.g. `chess_home.png` @ x=662 y=1510 w=283 h=92
  - full (pill / capsule) — 2 occurrences · 2/3 screens · confidence 0.66 · e.g. `chess_home.png` @ x=32 y=1510 w=283 h=92

## 6. Depth & Elevation

- Shadows: *not measured* — fewer than two opposite sides free (5 surfaces checked)
- Elevation: *not measured* — fewer than two opposite sides free
- Motion: *not measured* — this version does not measure motion.

## 7. Do's and Don'ts

### Do

- Do use `#472A0F` as the accent color (most repeated chromatic color, on 2/3 screens)
- Do use `#34312E` as the screen background
- Do use `#DFDFDF` for primary text
- Do use `#9C9B9A` for secondary text
- Do set body text at 13 pt, weight 700
- Do keep a horizontal margin of 12.5 pt
- Do align spacing to the 4 pt grid

### Don't

- Don't add base colors beyond the role colors `#34312E`, `#2E2C2A`, `#23211F`, `#DFDFDF`, `#9C9B9A`, `#472A0F`, `#4C4A49`
- Don't use type sizes outside the measured scale: 23, 22, 17, 15, 13, 12 pt
- Don't use spacing values off the 4 pt grid

## 8. Responsive Behavior

### Device Sizes

- `chess_home.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `chess_new_game.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `chess_puzzles.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind list_row: 56 pt — meets minimum: yes — 3 occurrences · 1/3 screens · confidence 0.85 · e.g. `chess_new_game.png` @ x=52 y=719 w=976 h=149

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#34312E`
- Surface: `#2E2C2A`
- Surface 2: `#23211F`
- Surface 3: `#292724`
- Accent: `#472A0F`
- Separator: `#4C4A49`
- Text primary: `#DFDFDF`
- Text secondary: `#9C9B9A`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: `#FFFFFF`

### Example Component Prompts

> Build a screen in the measured style of Chess.com (Android). Background `#34312E`. Accent color `#472A0F`. Body text 13 pt, color `#DFDFDF`, weight 700. Horizontal margin 12.5 pt. Corner radii: not measured. Card padding 28.5 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `chess_home.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `chess_new_game.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `chess_puzzles.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
