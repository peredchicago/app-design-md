# Design System of Alibaba.com (Android) — measured

> **Source:** Native Android app on a Pixel 10, captured with adb

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Alibaba.com (Android) as measured on 3 screens (3 light).

The canvas color is `#FFFFFF`. The accent color is `#003399` (on 2/3 screens). Body text is 13 pt. The horizontal margin is 6 pt.

### Key Characteristics

- Screens analyzed: 3 — 3 light
- Canvas: `#FFFFFF`
- Accent: `#003399`
- Body text: 13 pt, weight 400 (estimated), font Roboto (assumed)
- Type scale: 6 sizes — 15, 14, 13, 12, 10.5, 9.5 pt
- Horizontal margin: 6 pt
- Corner radii: 4 pt — observations: 0, 7.5, 9 pt, pill (capsule)
- Spacing grid: *not measured*
- Palette: 34 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#003399` — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. `alibaba_listing.png` @ x=174 y=1055 w=12 h=21

### Canvas, Surfaces & Dividers

- **Background** — `#FFFFFF` — 35 % of screen area · 3/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=6 y=291 w=1074 h=2133
- **Surface** — `#F4F4F4` — 13 % of screen area · 3/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=0 y=409 w=270 h=2015
- **Separator** — `#F4F4F4` — 13 % of screen area · 3/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=0 y=409 w=270 h=2015

### Text

- **Text primary** — `#222222` — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. `alibaba_home.png` @ x=566 y=1487 w=464 h=30
- **Text secondary** — `#767676` — 7 occurrences · 1/3 screens · confidence 0.5 · e.g. `alibaba_listing.png` @ x=165 y=416 w=433 h=35
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — *not measured* (no text found on the accent color)

### Other measured colors

- `#FFD1D9` (other) — 1 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=35 y=230 w=1010 h=104
- `#F2F3F7` (other) — 0.81 % of screen area · 2/3 screens · confidence 0.9 · e.g. `alibaba_listing.png` @ x=0 y=2361 w=1080 h=63
- `#FDEFEF` (other) — 0.28 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=16 y=1425 w=516 h=64
- `#E7EDFF` (other) — 0.2 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=46 y=1918 w=209 h=43
- `#FFEFE9` (other) — 0.14 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=46 y=306 w=214 h=81
- `#D64000` (chromatic) — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=780 y=2095 w=170 h=75
- `#8F8E94` (other) — 0.08 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=81 y=658 w=122 h=175
- `#666666` (other) — 0.04 % of screen area · 2/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=399 y=2388 w=282 h=10
- `#96949C` (icon) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=212 y=657 w=58 h=51
- `#616163` (other) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=399 y=2388 w=282 h=10
- `#DDDDDD` (other) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_categories.png` @ x=302 y=2365 w=746 h=2
- `#998C7B` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=546 y=2188 w=47 h=44
- `#FF4D00` (chromatic) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=73 y=330 w=49 h=38
- `#858586` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=59 y=704 w=17 h=94
- `#B8A69B` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=820 y=2188 w=41 h=28
- `#B3A79F` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=899 y=2188 w=54 h=21
- `#000000` (other) — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=774 y=84 w=22 h=14
- `#F1F5F4` (icon) — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `alibaba_categories.png` @ x=988 y=1354 w=19 h=26
- `#9C9C9E` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=483 y=1191 w=18 h=36
- `#B8AB9F` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=835 y=2210 w=26 h=25
- `#B2A5A2` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=939 y=2188 w=28 h=15
- `#FA6400` (chromatic) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=65 y=1329 w=14 h=13
- `#0F0F0F` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=474 y=1201 w=6 h=19
- `#A6A3A7` (icon) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `alibaba_listing.png` @ x=358 y=861 w=33 h=5
- `#4B1D1F` (chromatic) — 5 occurrences · 1/3 screens · confidence 0.5 · e.g. `alibaba_home.png` @ x=129 y=2104 w=551 h=39
- `#00820D` (chromatic) — 4 occurrences · 1/3 screens · confidence 0.5 · e.g. `alibaba_listing.png` @ x=559 y=1218 w=276 h=30
- `#00346D` (chromatic) — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. `alibaba_home.png` @ x=564 y=1593 w=244 h=27
- `#444444` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `alibaba_home.png` @ x=567 y=1642 w=191 h=24
- `#FAFDF4` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `alibaba_categories.png` @ x=349 y=367 w=198 h=29

### Dark Mode

- *not measured* — no dark-mode screen was provided.

### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#222222` | `#FFFFFF` | light | 15.91:1 | pass | pass | 9.4 pt | 47 |
| `#222222` | `#F4F4F4` | light | 14.47:1 | pass | pass | 9.6 pt | 27 |
| `#00820D` | `#FFFFFF` | light | 5:1 | pass | fail | 11.8 pt | 4 |
| `#4B1D1F` | `#FFE3D1` | light | 11.48:1 | pass | pass | 10.7 pt | 3 |
| `#666666` | `#FFFFFF` | light | 5.74:1 | pass | fail | 12.9 pt | 2 |
| `#767676` | `#FFFFFF` | light | 4.54:1 | pass | fail | 7.6 pt | 3 |
| `#767676` | `#F4F4F4` | light | 4.13:1 | fail | fail | 11.4 pt | 4 |
| `#000000` | `#FDEFEF` | light | 18.77:1 | pass | pass | 12.9 pt | 4 |
| `#4B1D1F` | `#FFFFFF` | light | 14.05:1 | pass | pass | 13 pt | 1 |
| `#003399` | `#FFFFFF` | light | 10.86:1 | pass | pass | 13.9 pt | 1 |
| `#666666` | `#FFE3D1` | light | 4.69:1 | pass | fail | 10.1 pt | 1 |
| `#4B1D1F` | `#FFDBD1` | light | 10.91:1 | pass | pass | 10.7 pt | 1 |

16 more pairs in tokens.json

## 3. Typography Rules

### Font Family

- **Roboto** — status: assumed — platform default; the font family is not identified from pixels

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| title_1 | 19 pt | 700 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 1 | titleLarge (22) | Stock local de I'UE |
| title_2 | 15 pt | 700 | *not measured* (no multi-line text block) | not measured | `#222222` | 3 | titleMedium (16) | Recommandations |
| title_3 | 14 pt | 400 (also 600) | *not measured* (no multi-line text block) | not measured | `#222222` | 9 | bodyMedium (14) | Pieces & Accessoires po... |
| body | 13 pt | 400 | 17.5 pt | not measured | `#666666` | 8 | bodySmall (12) | . Livraison au plus vite en 5 jou... |
| headline | 13 pt | 700 | *not measured* (no multi-line text block) | not measured | `#000000` | 6 | bodySmall (12) | Stocklocal deI'UE |
| callout | 12 pt | 600 (also 400) | *not measured* (no multi-line text block) | not measured | `#222222` | 12 | bodySmall (12) | Pergolabioclimatiquemotorise... |
| subheadline | 10.5 pt | 400 (also 700) | 13 pt | not measured | `#222222` | 63 | labelSmall (11) | Livraison GRATUITE pour votre premiere |
| footnote | 9.5 pt | 600 | *not measured* (no multi-line text block) | not measured | `#222222` | 8 | labelSmall (11) | EMCE certifie |
| other size (no role) | 45 pt | 600 | *not measured* (no multi-line text block) | not measured | `#F4F5F4` | 1 | displaySmall (36) | HOT |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `title_1` size — 1 occurrence · 1/3 screens · confidence 0.59 · e.g. `alibaba_listing.png` @ x=314 y=130 w=451 h=38
- `title_2` size — 3 occurrences · 2/3 screens · confidence 0.59 · e.g. `alibaba_categories.png` @ x=349 y=367 w=198 h=29
- `title_3` size — 9 occurrences · 1/3 screens · confidence 0.59 · e.g. `alibaba_listing.png` @ x=82 y=267 w=397 h=35
- `body` size — 8 occurrences · 1/3 screens · confidence 0.59 · e.g. `alibaba_home.png` @ x=564 y=1593 w=244 h=27
- `headline` size — 6 occurrences · 2/3 screens · confidence 0.59 · e.g. `alibaba_home.png` @ x=21 y=204 w=132 h=24
- `callout` size — 12 occurrences · 2/3 screens · confidence 0.58 · e.g. `alibaba_listing.png` @ x=58 y=2156 w=136 h=25
- `subheadline` size — 63 occurrences · 3/3 screens · confidence 0.59 · e.g. `alibaba_home.png` @ x=133 y=650 w=348 h=26
- `footnote` size — 8 occurrences · 1/3 screens · confidence 0.59 · e.g. `alibaba_home.png` @ x=278 y=2295 w=127 h=18

## 4. Component Stylings

### Buttons

- **tonal button** (inferred) — fill `#FFEFE9` · border `#FFD0BE` 0.5 pt · radius 9 pt (rounded) · height 31.5 pt · padding 37 pt · label 13 pt / 700 `#FF4D00` (headline) · 1 occurrence · 1/3 screens · e.g. `alibaba_home.png` @ x=44 y=304 w=218 h=85 (observation, not confirmed)
- **tonal button** (inferred) — fill `#FDEFEF` · no border detected · radius 7.5 pt (rounded) · height 30.5 pt · padding 31.5 pt · label 13 pt / 600 `#222222` (headline, color role text_primary) · 1 occurrence · 1/3 screens · e.g. `alibaba_home.png` @ x=8 y=1417 w=532 h=80 (observation, not confirmed)
- **tonal button** (inferred) — fill `#FFD1D9` · no border detected · radius 4.5 pt (rounded) · height 39.5 pt · padding 18 pt · label 14 pt / 700 `#222222` (color role text_primary) · 1 occurrence · 1/3 screens · e.g. `alibaba_listing.png` @ x=35 y=230 w=1010 h=104 (observation, not confirmed)
- Touch target: 48 pt — 3 occurrences · 1/3 screens · confidence 0.78 · e.g. `alibaba_home.png` @ x=32 y=435 w=357 h=126 (meets minimum: yes)
- Touch target: 30.5 pt — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `alibaba_home.png` @ x=8 y=1417 w=532 h=80 (meets minimum: no)
- Touch target: 31.5 pt — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `alibaba_home.png` @ x=44 y=304 w=218 h=85 (meets minimum: no)
- Touch target: 39.5 pt — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `alibaba_listing.png` @ x=35 y=230 w=1010 h=104 (meets minimum: no)
- Pill (capsule) shapes: 1 occurrence, half heights 14.5 pt — 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=779 y=2094 w=161 h=77 (observation, not confirmed)

### Chips

- *not measured* — no chip detected

### Text fields

- *not measured* — no text field detected

### Cards

- **card** (inferred) — fill `#FFFFFF` · no border detected · radius 0.5 pt (square) · height not measured (content-driven) · padding 6 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `alibaba_home.png` @ x=547 y=1425 w=518 h=275 (observation, not confirmed)
- **card** (inferred) — fill `#FFFFFF` · no border detected · radius 3 pt (rounded) · height not measured (content-driven) · padding 6.5 pt · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `alibaba_home.png` @ x=16 y=1482 w=516 h=271 (observation, not confirmed)
- **card** (inferred) — fill `#FFFFFF` · no border detected · radius 4.5 pt (rounded) · height not measured (content-driven) · padding not measured (no text inside) · label not measured (card holds several text rows) · 1 occurrence · 1/3 screens · e.g. `alibaba_home.png` @ x=548 y=1725 w=516 h=345 (observation, not confirmed)
- Corner radius 0 pt (square) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=547 y=1425 w=518 h=275 (observation, not confirmed)
- Corner radius 4 pt (rounded) — 5 occurrences · 2/3 screens · confidence 0.88 · e.g. `alibaba_home.png` @ x=16 y=1482 w=516 h=271
- Corner radius 7.5 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=8 y=1417 w=532 h=80 (observation, not confirmed)
- Corner radius 9 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=44 y=304 w=218 h=85 (observation, not confirmed)
- Card padding: 13 pt — 24 occurrences · 1/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=0 y=409 w=270 h=2015

### List rows

- *not measured* — no list row detected

### Navigation

- Status bar height: *not measured* (Android status bar height depends on the device (display cutout) and cannot be read from an edge-to-edge capture: the status row reaches down to 44 pt, past the 24 pt default)
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: 69.5 pt — 1 occurrence · 1/3 screens · confidence 0.65 · e.g. `alibaba_home.png` @ x=0 y=2241 w=1080 h=183

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: 0.5 pt — 4 occurrences · 2/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=6 y=289 w=1074 h=1
- Separator color: `#F4F4F4`

## 5. Layout Principles

### Spacing System

- Base grid: *not measured*
- Card padding: 13 pt — 24 occurrences · 1/3 screens · confidence 0.9 · e.g. `alibaba_categories.png` @ x=0 y=409 w=270 h=2015
- Stack gap: 9.5 pt — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=547 y=1425 w=518 h=645
- Gutter: 4 pt — 2 occurrences · 1/3 screens · confidence 0.68 · e.g. `alibaba_home.png` @ x=32 y=435 w=725 h=126

### Grid & Container

- Horizontal margin: 6 pt — 3 occurrences · 1/3 screens · confidence 0.76 · e.g. `alibaba_home.png` @ x=547 y=1425 w=518 h=275
- Gutter: 4 pt — 2 occurrences · 1/3 screens · confidence 0.68 · e.g. `alibaba_home.png` @ x=32 y=435 w=725 h=126
- Stack gap: 9.5 pt — 2 occurrences · 1/3 screens · confidence 0.7 · e.g. `alibaba_home.png` @ x=547 y=1425 w=518 h=645

### Border Radius Scale

- 4 pt (rounded) — 5 occurrences · 2/3 screens · confidence 0.88 · e.g. `alibaba_home.png` @ x=16 y=1482 w=516 h=271

Observations (not rules: fewer than 2 shapes or confidence below 0.8):

  - 0 pt (square) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=547 y=1425 w=518 h=275
  - 7.5 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=8 y=1417 w=532 h=80
  - 9 pt (rounded) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=44 y=304 w=218 h=85
  - full (pill / capsule) — 1 occurrence · 1/3 screens · confidence 0.52 · e.g. `alibaba_home.png` @ x=779 y=2094 w=161 h=77

## 6. Depth & Elevation

- Shadows: *not measured* — fewer than two opposite sides free (9 surfaces checked)
- Elevation: *not measured* — fewer than two opposite sides free
- Motion: *not measured* — this version does not measure motion.

## 7. Do's and Don'ts

### Do

- Do use `#003399` as the accent color (most repeated chromatic color, on 2/3 screens)
- Do use `#FFFFFF` as the screen background
- Do use `#222222` for primary text
- Do use `#767676` for secondary text
- Do set body text at 13 pt, weight 400
- Do keep a horizontal margin of 6 pt
- Do use only the measured corner radii: 4 pt

### Don't

- Don't introduce corner radii outside 4 pt
- Don't add base colors beyond the role colors `#FFFFFF`, `#F4F4F4`, `#222222`, `#767676`, `#003399`
- Don't use type sizes outside the measured scale: 15, 14, 13, 12, 10.5, 9.5 pt

## 8. Responsive Behavior

### Device Sizes

- `alibaba_categories.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `alibaba_home.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `alibaba_listing.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 48 pt — meets minimum: yes — 3 occurrences · 1/3 screens · confidence 0.78 · e.g. `alibaba_home.png` @ x=32 y=435 w=357 h=126
- kind button: 30.5 pt — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `alibaba_home.png` @ x=8 y=1417 w=532 h=80
- kind button: 31.5 pt — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `alibaba_home.png` @ x=44 y=304 w=218 h=85
- kind button: 39.5 pt — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.53 · e.g. `alibaba_listing.png` @ x=35 y=230 w=1010 h=104

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#FFFFFF`
- Surface: `#F4F4F4`
- Accent: `#003399`
- Separator: `#F4F4F4`
- Text primary: `#222222`
- Text secondary: `#767676`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: *not measured* (no text found on the accent color)

### Example Component Prompts

> Build a screen in the measured style of Alibaba.com (Android). Background `#FFFFFF`. Accent color `#003399`. Body text 13 pt, color `#222222`, weight 400. Horizontal margin 6 pt. Corner radii: 4 pt. Card padding 13 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `alibaba_categories.png` | 1080 × 2424 | @2.62x | 411.43 | light | 0.6 |
| `alibaba_home.png` | 1080 × 2424 | @2.62x | 411.43 | light | 0.6 |
| `alibaba_listing.png` | 1080 × 2424 | @2.62x | 411.43 | light | 0.6 |
