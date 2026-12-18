# Design System of Calculator (Android) — measured

> **Source:** Native Android app on a Pixel 10, captured with adb

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Calculator (Android) as measured on 3 screens (3 dark).

The canvas color is `#0E0E0E`. The accent color is *not measured* (no chromatic color seen on 2 screens or as a sharp shape). Body text is 17.5 pt. The horizontal margin is *not measured* (no shapes or text lines to measure a horizontal margin).

### Key Characteristics

- Screens analyzed: 3 — 3 dark
- Canvas: `#0E0E0E`
- Accent: *not measured* (no chromatic color seen on 2 screens or as a sharp shape)
- Body text: 17.5 pt, weight 700 (estimated), font Roboto (assumed)
- Type scale: 4 sizes — 37, 31, 25, 17.5 pt
- Horizontal margin: *not measured* (no shapes or text lines to measure a horizontal margin)
- Corner radii: pill (capsule)
- Spacing grid: *not measured* (fewer than 3 distinct spacing values to detect a grid)
- Palette: 12 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — *not measured* (no chromatic color seen on 2 screens or as a sharp shape)

### Canvas, Surfaces & Dividers

- **Background** — `#0E0E0E` — 57 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=0 y=0 w=1080 h=2424
- **Surface** — `#242625` — 18 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=278 y=2109 w=257 h=247
- **Surface 2** — `#393C3A` — 14 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=812 y=1595 w=257 h=247
- **Surface 3** — `#3F4945` — 1.5 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=247
- **Separator** — *not measured* (no hairline found)

### Text

- **Text primary** — `#E5E6E3` — 0.56 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=646 y=1419 w=54 h=80
- **Text secondary** — *not measured* (no text of this contrast found)
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — *not measured* (no text found on the accent color)

### Other measured colors

- `#EFFFDB` (other) — 1.6 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=813 y=2109 w=255 h=247
- `#ECECEC` (other) — 0.06 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=399 y=2388 w=282 h=10
- `#BDC0BD` (other) — 0.04 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=910 y=1949 w=61 h=63
- `#C9D3CD` (other) — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=141 y=1165 w=62 h=75
- `#FFFFFF` (icon) — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=774 y=84 w=22 h=14
- `#BFC9C3` (other) — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. `calculator_result.png` @ x=1020 y=367 w=5 h=244
- `#546446` (icon) — 0.01 % of screen area · 2/3 screens · confidence 0.9 · e.g. `calculator_empty.png` @ x=910 y=2220 w=61 h=6

### Dark Mode

The roles above were measured on dark screens.


### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#E5E6E3` | `#242625` | dark | 12.15:1 | pass (large text) | pass (large text) | 24.8 pt | 24 |
| `#BDC0BD` | `#393C3A` | dark | 6.08:1 | pass | fail | 17.7 pt | 9 |
| `#EFFFDB` | `#0E0E0E` | dark | 18.38:1 | pass (large text) | pass (large text) | 37 pt | 2 |
| `#C9D3CD` | `#3F4945` | dark | 6.08:1 | pass (large text) | pass (large text) | 25.5 pt | 3 |

## 3. Typography Rules

### Font Family

- **Roboto** — status: assumed — platform default; the font family is not identified from pixels

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| large_title | 37 pt | 400 | *not measured* (no multi-line text block) | not measured | `#EFFFDB` | 2 | displaySmall (36) | 46 224 |
| title_1 | 31 pt | 500 | *not measured* (no multi-line text block) | not measured | `#BDC0BD` | 2 | headlineLarge (32) | X |
| title_2 | 25 pt | 500 (also 600) | *not measured* (no multi-line text block) | not measured | `#BDC0BD` | 13 | headlineSmall (24) | tan |
| body | 17.5 pt | 700 | *not measured* (no multi-line text block) | not measured | `#BDC0BD` | 2 | titleMedium (16) | COS |
| other size (no role) | 41 pt | 500 | *not measured* (no multi-line text block) | not measured | `#E5E6E3` | 19 | displaySmall (36) | AC |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `large_title` size — 2 occurrences · 2/3 screens · confidence 0.59 · e.g. `calculator_result.png` @ x=761 y=685 w=262 h=70
- `title_1` size — 2 occurrences · 2/3 screens · confidence 0.53 · e.g. `calculator_empty.png` @ x=911 y=1437 w=59 h=58
- `title_2` size — 13 occurrences · 1/3 screens · confidence 0.6 · e.g. `calculator_scientific.png` @ x=893 y=1297 w=92 h=43
- `body` size — 2 occurrences · 1/3 screens · confidence 0.47 · e.g. `calculator_scientific.png` @ x=385 y=1146 w=43 h=33

## 4. Component Stylings

### Buttons

- **tonal button** (inferred) — fill `#393C3A` · no border detected · radius pill · height 57.5 pt · padding 33 pt · label 24.5 pt / 600 `#BDC0BD` (title_2) · 7 occurrences · 1/3 screens · e.g. `calculator_scientific.png` @ x=278 y=1081 w=257 h=151
- **tonal button** (inferred) — fill `#242625` · no border detected · radius pill · height 57 pt · padding 43 pt · label 25 pt / 500 `#E5E6E3` (title_2, color role text_primary) · 7 occurrences · 1/3 screens · e.g. `calculator_scientific.png` @ x=11 y=1725 w=257 h=150
- **tonal button** (inferred) — fill `#3F4945` · no border detected · radius pill · height 57 pt · padding 32.5 pt · label 25.5 pt / 500 `#C9D3CD` (title_2) · 1 occurrence · 1/3 screens · e.g. `calculator_scientific.png` @ x=11 y=1565 w=257 h=150 (observation, not confirmed)
- Touch target: 57.5 pt — 15 occurrences · 1/3 screens · confidence 0.95 · e.g. `calculator_scientific.png` @ x=11 y=1565 w=257 h=150 (meets minimum: yes)
- Pill (capsule) shapes: 72 occurrences, half heights 28.5, 47 pt — 3/3 screens · confidence 0.95 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=247

### Chips

- *not measured* — no chip detected

### Text fields

- *not measured* — no text field detected

### Cards

- *not measured* — no card detected
- Corner radii: *not measured* (no radius in tokens)
- Card padding: 23 pt — 2 occurrences · 2/3 screens · confidence 0.7 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=247

### List rows

- *not measured* — no list row detected

### Navigation

- Status bar height: *not measured* (Android status bar height depends on the device (display cutout) and cannot be read from an edge-to-edge capture: the status row reaches down to 40 pt, past the 24 pt default)
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: *not measured* (no full-width hairline or bar region in the bottom 20 %)

### Lists

- Row height: *not measured* (no stacked hairlines with equal spacing)
- Separator thickness: *not measured* (no hairline found)
- Separator color: *not measured* (no hairline found)

## 5. Layout Principles

### Spacing System

- Base grid: *not measured* (fewer than 3 distinct spacing values to detect a grid)
- Card padding: 23 pt — 2 occurrences · 2/3 screens · confidence 0.7 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=247
- Stack gap: 4 pt — 60 occurrences · 3/3 screens · confidence 0.95 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=504
- Gutter: 4 pt — 54 occurrences · 3/3 screens · confidence 0.95 · e.g. `calculator_scientific.png` @ x=545 y=2206 w=524 h=150

### Grid & Container

- Horizontal margin: *not measured* (no shapes or text lines to measure a horizontal margin)
- Gutter: 4 pt — 54 occurrences · 3/3 screens · confidence 0.95 · e.g. `calculator_scientific.png` @ x=545 y=2206 w=524 h=150
- Stack gap: 4 pt — 60 occurrences · 3/3 screens · confidence 0.95 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=504

### Border Radius Scale

- full (pill / capsule): half heights 28.5, 47 pt — 72 occurrences · 3/3 screens · confidence 0.95 · e.g. `calculator_empty.png` @ x=11 y=1081 w=257 h=247

## 6. Depth & Elevation

- Shadows: *not measured* — fewer than two opposite sides free (72 surfaces checked)
- Elevation: *not measured* — fewer than two opposite sides free
- Motion: *not measured* — this version does not measure motion.

## 7. Do's and Don'ts

### Do

- Do use `#0E0E0E` as the screen background
- Do use `#E5E6E3` for primary text
- Do set body text at 17.5 pt, weight 700
- Do use only the measured corner radii: pill (capsule)

### Don't

- Don't introduce corner radii outside pill (capsule)
- Don't add base colors beyond the role colors `#0E0E0E`, `#242625`, `#393C3A`, `#E5E6E3`
- Don't use type sizes outside the measured scale: 37, 31, 25, 17.5 pt

## 8. Responsive Behavior

### Device Sizes

- `calculator_empty.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `calculator_result.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide
- `calculator_scientific.png`: 1080 × 2424 px, @2.62x, 411.43 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 57.5 pt — meets minimum: yes — 15 occurrences · 1/3 screens · confidence 0.95 · e.g. `calculator_scientific.png` @ x=11 y=1565 w=257 h=150

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#0E0E0E`
- Surface: `#242625`
- Surface 2: `#393C3A`
- Surface 3: `#3F4945`
- Accent: *not measured* (no chromatic color seen on 2 screens or as a sharp shape)
- Separator: *not measured* (no hairline found)
- Text primary: `#E5E6E3`
- Text secondary: *not measured* (no text of this contrast found)
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: *not measured* (no text found on the accent color)

### Example Component Prompts

> Build a screen in the measured style of Calculator (Android). Background `#0E0E0E`. Accent color not measured. Body text 17.5 pt, color `#E5E6E3`, weight 700. Horizontal margin not measured. Corner radii: pill (capsule). Card padding 23 pt.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `calculator_empty.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `calculator_result.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
| `calculator_scientific.png` | 1080 × 2424 | @2.62x | 411.43 | dark | 0.6 |
