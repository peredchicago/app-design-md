# Design System of Uber (Android) — measured

> **Source:** Native Android app on a Pixel 10, captured with adb; personal data masked

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Uber (Android) as measured on 2 screens (2 dark).

The canvas color is `#1C1C1C`. The accent color is `#E42500` (on 2/2 screens). Body text is 18 pt. The horizontal margin is 16 pt.

### Key Characteristics

- Screens analyzed: 2 — 2 dark
- Canvas: `#1C1C1C`
- Accent: `#E42500`
- Body text: 18 pt, weight 500 (estimated), font Roboto (assumed)
- Type scale: 5 sizes — 18, 15, 14, 12, 10 pt
- Horizontal margin: 16 pt
- Corner radii: pill (capsule) — observations: 4, 21.5, 24, 25.5, 29.5, 32, 34.5, 37.5, 47.5 pt
- Spacing grid: 4 pt
- Palette: 24 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#E42500` — 0.96 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_home.png` @ x=63 y=2078 w=290 h=64

### Canvas, Surfaces & Dividers

- **Background** — `#1C1C1C` — 43 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_services.png` @ x=0 y=1128 w=1080 h=1296
- **Surface** — `#262626` — 20 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_services.png` @ x=555 y=1305 w=483 h=270
- **Separator** — `#3E3E3E` — 0.39 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_services.png` @ x=0 y=1118 w=1080 h=10

### Text

- **Text primary** — `#EEEDED` — 0.09 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_services.png` @ x=44 y=1182 w=880 h=50
- **Text secondary** — *not measured* (no text of this contrast found)
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — `#FCFCFC` — 6 occurrences · 2/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=79 y=2098 w=257 h=23

### Other measured colors

- `#06C167` (chromatic) — 3.9 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=44 y=1491 w=634 h=416
- `#131313` (other) — 0.35 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=727 y=470 w=279 h=96
- `#276EF1` (chromatic) — 0.3 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=1037 y=1491 w=43 h=416
- `#FFFFFF` (other) — 0.07 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_services.png` @ x=45 y=219 w=49 h=66
- `#031E09` (icon) — 0.05 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=730 y=2057 w=53 h=88
- `#1D211E` (icon) — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=342 y=2337 w=27 h=34
- `#282730` (icon) — 0.02 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=932 y=2057 w=25 h=20
- `#292E37` (icon) — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=77 y=738 w=26 h=20
- `#025BB6` (icon) — 0.01 % of screen area · 2/2 screens · confidence 0.9 · e.g. `uber_home.png` @ x=845 y=2199 w=19 h=19
- `#082F1D` (icon) — 0.01 % of screen area · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=42 y=2140 w=29 h=25
- `#25242A` (icon) — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=890 y=2057 w=33 h=11
- `#2D2B38` (icon) — 3 occurrences · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=962 y=2069 w=25 h=9
- `#251717` (icon) — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=581 y=2331 w=25 h=8
- `#022712` (icon) — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=53 y=2065 w=12 h=13
- `#2A1F1E` (icon) — 1 occurrence · 1/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=548 y=2366 w=14 h=9
- `#D5D5D5` (other) — 3 occurrences · 1/2 screens · confidence 0.5 · e.g. `uber_home.png` @ x=98 y=213 w=347 h=27
- `#ABABAB` (other) — 8 occurrences · 2/2 screens · confidence 0.7 · e.g. `uber_home.png` @ x=454 y=326 w=193 h=34
- `#C7C7C7` (other) — 1 occurrence · 1/2 screens · confidence 0.5 · e.g. `uber_home.png` @ x=826 y=504 w=146 h=27

### Dark Mode

The roles above were measured on dark screens.


### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#EDEDED` | `#1C1C1C` | dark | 14.56:1 | pass | pass | 13.9 pt | 10 |
| `#EDEDED` | `#262626` | dark | 12.93:1 | pass | pass | 10.2 pt | 15 |
| `#ABABAB` | `#1C1C1C` | dark | 7.42:1 | pass | pass | 9.9 pt | 8 |
| `#FCFCFC` | `#E42500` | dark | 4.49:1 | fail | fail | 11.5 pt | 6 |
| `#262626` | `#06C167` | dark | 6.36:1 | pass | fail | 19.8 pt | 2 |
| `#D5D5D5` | `#1C1C1C` | dark | 11.61:1 | pass | pass | 13.9 pt | 2 |
| `#D5D5D5` | `#262626` | dark | 10.31:1 | pass | pass | 18.2 pt | 1 |
| `#C7C7C7` | `#131313` | dark | 10.99:1 | pass | pass | 13.9 pt | 1 |
| `#FCFCFC` | `#1C1C1C` | dark | 16.61:1 | pass (large text) | pass (large text) | 35.4 pt | 1 |
| `#1B1B1B` | `#434343` | dark | 1.74:1 | fail | fail | 14.2 pt | 1 |

## 3. Typography Rules

### Font Family

- **Roboto** — status: assumed — platform default; the font family is not identified from pixels

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| large_title | 35 pt | 600 | *not measured* (no multi-line text block) | not measured | `#FFFFFF` | 1 | displaySmall (36) | Services |
| title_3 | 21 pt | 600 | *not measured* (no multi-line text block) | not measured | `#262626` | 1 | titleLarge (22) | avalanchedepromos |
| body | 18 pt | 500 | *not measured* (no multi-line text block) | not measured | `#D5D5D5` | 2 | titleMedium (16) | Ou allez-vous ? |
| subheadline | 15 pt | 600 | *not measured* (no multi-line text block) | not measured | `#EDEDED` | 2 | titleMedium (16) | Passez commande sur uber Eats |
| footnote | 14 pt | 600 (also 500) | *not measured* (no multi-line text block) | not measured | `#EDEDED` | 10 | bodyMedium (14) | Localisation actuelle |
| caption_1 | 12 pt | 600 (also 500) | *not measured* (no multi-line text block) | not measured | `#EDEDED` | 18 | bodySmall (12) | l acheté =l offert |
| caption_2 | 10 pt | 600 | *not measured* (no multi-line text block) | not measured | `#ABABAB` | 7 | labelSmall (11) | Activite |
| other size (no role) | 20 pt | 600 | *not measured* (no multi-line text block) | not measured | `#EDEDED` | 3 | titleLarge (22) | Faites-vous livrer ce que vous voulez |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `large_title` size — 1 occurrence · 1/2 screens · confidence 0.6 · e.g. `uber_services.png` @ x=44 y=217 w=362 h=69
- `title_3` size — 1 occurrence · 1/2 screens · confidence 0.6 · e.g. `uber_home.png` @ x=85 y=1637 w=520 h=49
- `body` size — 2 occurrences · 1/2 screens · confidence 0.6 · e.g. `uber_home.png` @ x=799 y=325 w=172 h=35
- `subheadline` size — 2 occurrences · 1/2 screens · confidence 0.57 · e.g. `uber_home.png` @ x=44 y=1054 w=194 h=30
- `footnote` size — 10 occurrences · 1/2 screens · confidence 0.59 · e.g. `uber_home.png` @ x=98 y=213 w=347 h=27
- `caption_1` size — 18 occurrences · 2/2 screens · confidence 0.59 · e.g. `uber_home.png` @ x=79 y=2098 w=257 h=23
- `caption_2` size — 7 occurrences · 2/2 screens · confidence 0.59 · e.g. `uber_home.png` @ x=784 y=2261 w=96 h=24

## 4. Component Stylings

### Buttons

- **tonal button** (inferred) — fill `#262626` · no border detected · radius pill · height 46 pt · padding 13.5 pt · label 10.5 pt / 600 `#EDEDED` (caption_2, color role text_primary) · 2 occurrences · 2/2 screens · e.g. `uber_home.png` @ x=165 y=2187 w=168 h=121 (observation, not confirmed)
- **tonal button** (inferred) — fill `#131313` · no border detected · radius pill · height 36.5 pt · padding 37.5 pt · label 14 pt / 600 `#C7C7C7` (footnote) · 1 occurrence · 1/2 screens · e.g. `uber_home.png` @ x=727 y=470 w=279 h=96 (observation, not confirmed)
- Touch target: 46 pt — 2 occurrences · 2/2 screens · confidence 0.66 · e.g. `uber_home.png` @ x=165 y=2187 w=168 h=121 (meets minimum: no)
- Touch target: 36 pt — 2 occurrences · 1/2 screens · confidence 0.66 · e.g. `uber_home.png` @ x=84 y=1773 w=287 h=94 (meets minimum: no)
- Touch target: 60.5 pt — 1 occurrence · 1/2 screens · confidence 0.53 · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160 (meets minimum: yes)
- Pill (capsule) shapes: 11 occurrences, half heights 18, 23, 30, 35, 37.5, 51.5, 53 pt — 2/2 screens · confidence 0.88 · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160

### Chips

- **tonal chip** (inferred) — fill `#262626` · no border detected · radius pill · height 36 pt · padding 12 pt · label 14 pt / 600 `#EDEDED` (footnote, color role text_primary) · 1 occurrence · 1/2 screens · e.g. `uber_home.png` @ x=84 y=1773 w=287 h=94 (observation, not confirmed)

### Text fields

- *not measured* — no text field detected

### Cards

- **card** (inferred) — fill `#262626` · border `#3A3A3A` 1 pt · radius pill · height not measured (content-driven) · padding 61 pt · label 18 pt / 500 `#D5D5D5` (body) · 1 occurrence · 1/2 screens · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160 (observation, not confirmed)
- **card** (inferred) — fill `#06C167` · border `#329967` 0.5 pt · radius 21.5 pt (rounded) · height not measured (content-driven) · padding 16.5 pt · label not measured (card holds several text rows) · 1 occurrence · 1/2 screens · e.g. `uber_home.png` @ x=42 y=1489 w=644 h=420 (observation, not confirmed)
- **card** (inferred) — fill `#262626` · no border detected · radius 24 pt (rounded) · height not measured (content-driven) · padding 12.5 pt · label 12.5 pt / 600 `#EDEDED` (caption_1, color role text_primary) · 1 occurrence · 1/2 screens · e.g. `uber_services.png` @ x=42 y=1305 w=482 h=270 (observation, not confirmed)
- **card** (inferred) — fill `#262626` · no border detected · radius 25.5 pt (rounded) · height not measured (content-driven) · padding 12 pt · label 12 pt / 600 `#EDEDED` (caption_1, color role text_primary) · 1 occurrence · 1/2 screens · e.g. `uber_services.png` @ x=555 y=1305 w=483 h=270 (observation, not confirmed)
- Corner radius 4 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_home.png` @ x=63 y=2078 w=291 h=64 (observation, not confirmed)
- Corner radius 21.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_home.png` @ x=42 y=1489 w=644 h=420 (observation, not confirmed)
- Corner radius 24 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=42 y=1305 w=482 h=270 (observation, not confirmed)
- Corner radius 25.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=555 y=1305 w=483 h=270 (observation, not confirmed)
- Corner radius 29.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=298 y=816 w=226 h=250 (observation, not confirmed)
- Corner radius 32 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=812 y=816 w=226 h=250 (observation, not confirmed)
- Corner radius 34.5 pt (rounded) — 2 occurrences · 1/2 screens · confidence 0.61 · e.g. `uber_services.png` @ x=555 y=816 w=226 h=250 (observation, not confirmed)
- Corner radius 37.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=42 y=808 w=225 h=258 (observation, not confirmed)
- Corner radius 47.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=726 y=496 w=312 h=279 (observation, not confirmed)
- Card padding: 12.5 pt — 4 occurrences · 2/2 screens · confidence 0.84 · e.g. `uber_services.png` @ x=555 y=1305 w=483 h=270

### List rows

- *not measured* — no list row detected

### Navigation

- Status bar height: *not measured* (Android status bar height depends on the device (display cutout) and cannot be read from an edge-to-edge capture: the status row reaches down to 40 pt, past the 24 pt default)
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: *not measured* (no full-width hairline or bar region in the bottom 20 %)

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: 1 pt — 6 occurrences · 2/2 screens · confidence 0.91 · e.g. `uber_home.png` @ x=304 y=394 w=776 h=3
- Separator color: `#3E3E3E`

## 5. Layout Principles

### Spacing System

- Base grid: 4 pt — 22 occurrences · 2/2 screens · confidence 0.9 · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160
- Card padding: 12.5 pt — 4 occurrences · 2/2 screens · confidence 0.84 · e.g. `uber_services.png` @ x=555 y=1305 w=483 h=270
- Stack gap: 15.5 pt — 5 occurrences · 1/2 screens · confidence 0.88 · e.g. `uber_services.png` @ x=298 y=496 w=397 h=570
- Gutter: 12 pt — 8 occurrences · 1/2 screens · confidence 0.95 · e.g. `uber_services.png` @ x=42 y=496 w=653 h=279

### Grid & Container

- Horizontal margin: 16 pt — 5 occurrences · 2/2 screens · confidence 0.95 · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160
- Gutter: 12 pt — 8 occurrences · 1/2 screens · confidence 0.95 · e.g. `uber_services.png` @ x=42 y=496 w=653 h=279
- Stack gap: 15.5 pt — 5 occurrences · 1/2 screens · confidence 0.88 · e.g. `uber_services.png` @ x=298 y=496 w=397 h=570

### Border Radius Scale

- full (pill / capsule): half heights 18, 23, 30, 35, 37.5, 51.5, 53 pt — 11 occurrences · 2/2 screens · confidence 0.88 · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160

Observations (not rules: fewer than 2 shapes or confidence below 0.8):

  - 4 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_home.png` @ x=63 y=2078 w=291 h=64
  - 21.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_home.png` @ x=42 y=1489 w=644 h=420
  - 24 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=42 y=1305 w=482 h=270
  - 25.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=555 y=1305 w=483 h=270
  - 29.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=298 y=816 w=226 h=250
  - 32 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=812 y=816 w=226 h=250
  - 34.5 pt (rounded) — 2 occurrences · 1/2 screens · confidence 0.61 · e.g. `uber_services.png` @ x=555 y=816 w=226 h=250
  - 37.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=42 y=808 w=225 h=258
  - 47.5 pt (rounded) — 1 occurrence · 1/2 screens · confidence 0.51 · e.g. `uber_services.png` @ x=726 y=496 w=312 h=279

## 6. Depth & Elevation

- Shadows: *not measured* — no falloff around surfaces (21 surfaces checked)
- Elevation: *not measured* — no falloff around surfaces
- Motion: *not measured* — this version does not measure motion.

## 7. Do's and Don'ts

### Do

- Do use `#E42500` as the accent color (most repeated chromatic color, on 2/2 screens)
- Do use `#1C1C1C` as the screen background
- Do use `#EEEDED` for primary text
- Do set body text at 18 pt, weight 500
- Do keep a horizontal margin of 16 pt
- Do align spacing to the 4 pt grid
- Do use only the measured corner radii: pill (capsule)

### Don't

- Don't introduce corner radii outside pill (capsule)
- Don't add base colors beyond the role colors `#1C1C1C`, `#262626`, `#EEEDED`, `#E42500`, `#3E3E3E`
- Don't use type sizes outside the measured scale: 18, 15, 14, 12, 10 pt
- Don't use spacing values off the 4 pt grid

## 8. Responsive Behavior

### Device Sizes

- `uber_home.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `uber_services.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 46 pt — meets minimum: no — 2 occurrences · 2/2 screens · confidence 0.66 · e.g. `uber_home.png` @ x=165 y=2187 w=168 h=121
- kind button: 36 pt — meets minimum: no — 2 occurrences · 1/2 screens · confidence 0.66 · e.g. `uber_home.png` @ x=84 y=1773 w=287 h=94
- kind button: 60.5 pt — meets minimum: yes — 1 occurrence · 1/2 screens · confidence 0.53 · e.g. `uber_home.png` @ x=41 y=438 w=998 h=160

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#1C1C1C`
- Surface: `#262626`
- Accent: `#E42500`
- Separator: `#3E3E3E`
- Text primary: `#EEEDED`
- Text secondary: *not measured* (no text of this contrast found)
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: `#FCFCFC`

### Example Component Prompts

> Build a screen in the measured style of Uber (Android). Background `#1C1C1C`. Accent color `#E42500`. Body text 18 pt, color `#EEEDED`, weight 500. Horizontal margin 16 pt. Corner radii: pill (capsule). Card padding 12.5 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `uber_home.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `uber_services.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
