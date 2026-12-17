# Design System of Mastodon (mobile web) — measured

> **Source:** Mobile website (logged out) captured in iPhone emulation, not the native app

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Mastodon (mobile web) as measured on 3 screens (3 light).

The canvas color is `#FFFFFF`. The accent color is `#47309C` (on 3/3 screens). Body text is 16 px. The horizontal margin is 16.5 px.

### Key Characteristics

- Screens analyzed: 3 — 3 light
- Canvas: `#FFFFFF`
- Accent: `#47309C`
- Body text: 16 px, weight 400 (estimated), font SF Pro (assumed)
- Type scale: 6 sizes — 18, 16, 15.5, 14.5, 13, 12 px
- Horizontal margin: 16.5 px
- Corner radii: pill (capsule)
- Spacing grid: 8 px
- Palette: 25 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#47309C` — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=137 y=483 w=116 h=9

### Canvas, Surfaces & Dividers

- **Background** — `#FFFFFF` — 78 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=0 y=519 w=1170 h=1836
- **Surface** — *not measured* (no neutral surface color above 1% of the pixels)
- **Separator** — `#E2DFF7` — 0.69 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=0 y=1926 w=1170 h=3

### Text

- **Text primary** — `#21212C` — 36 occurrences · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=50 y=1142 w=950 h=43
- **Text secondary** — `#64646B` — 0.14 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=50 y=2469 w=424 h=34
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — *not measured* (no text found on the accent color)

### Other measured colors

- `#705DD6` (chromatic) — 1.6 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=49 y=2181 w=928 h=120
- `#FEF7FF` (other) — 0.43 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=440 y=389 w=289 h=127
- `#000000` (other) — 0.33 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_explore.png` @ x=195 y=1115 w=220 h=229
- `#5F57F0` (chromatic) — 0.28 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=156 w=405 h=56
- `#CDD7E1` (other) — 0.19 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=206 y=208 w=197 h=160
- `#F3EAE1` (other) — 0.18 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=440 y=197 w=38 h=127
- `#F6F6FA` (other) — 0.16 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=96 y=381 w=138 h=138
- `#3E7F63` (icon) — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=232 w=92 h=69
- `#788062` (icon) — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1046 y=364 w=85 h=72
- `#5D50E9` (icon) — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1066 y=255 w=104 h=80
- `#F4F2FC` (icon) — 0.11 % of screen area · 2/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=1029 y=1707 w=60 h=36
- `#6A6A6A` (other) — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_explore.png` @ x=215 y=1317 w=187 h=26
- `#5C905D` (icon) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=468 w=58 h=48
- `#7B574A` (icon) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1077 y=440 w=22 h=44
- `#4D4D56` (other) — 23 occurrences · 3/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=50 y=715 w=610 h=43
- `#434343` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=950 y=1379 w=122 h=36
- `#4C4C4C` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=369 y=1018 w=101 h=34
- `#333333` (other) — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=353 y=1057 w=138 h=46
- `#3C3C3C` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=970 y=941 w=92 h=44
- `#1B1B1B` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=690 y=1388 w=50 h=31

### Dark Mode

- *not measured* — no dark-mode screen was provided.

### Contrast (WCAG 2.x)

| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |
|---|---|---|---|---|---|---|---|
| `#21212C` | `#FFFFFF` | light | 15.93:1 | pass | pass | 14.5 px | 35 |
| `#4D4D56` | `#FFFFFF` | light | 8.36:1 | pass | pass | 13.2 px | 23 |
| `#47309C` | `#FFFFFF` | light | 9.67:1 | pass | pass | 13.9 px | 6 |
| `#64646B` | `#FFFFFF` | light | 5.87:1 | pass | fail | 12.3 px | 7 |
| `#FFFFFF` | `#705DD6` | light | 4.97:1 | pass | fail | 14.5 px | 4 |
| `#333333` | `#FFFFFF` | light | 12.63:1 | pass | pass | 10.5 px | 2 |
| `#434343` | `#FFFFFF` | light | 9.89:1 | pass | pass | 8 px | 1 |
| `#4C4C4C` | `#FFFFFF` | light | 8.59:1 | pass | pass | 7.5 px | 1 |
| `#3C3C3C` | `#FFFFFF` | light | 11.03:1 | pass | pass | 20.7 px | 1 |
| `#21212C` | `#F6F6F7` | light | 14.75:1 | pass | pass | 14.6 px | 1 |
| `#1B1B1B` | `#FFFFFF` | light | 17.22:1 | pass | pass | 12.2 px | 1 |

## 3. Typography Rules

### Font Family

- **SF Pro** — status: assumed — iOS Safari system font assumed

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| title_3 | 18 px | 600 | *not measured* (no multi-line text block) | not measured | `#21212C` | 6 | not measured | Mastodon.social |
| body | 16 px | 400 | 20 px | not measured | `#21212C` | 16 | not measured | This is the primary account for the M... |
| headline | 15.5 px | 600 | *not measured* (no multi-line text block) | not measured | `#21212C` | 6 | not measured | Internet Friends |
| callout | 14.5 px | 600 | *not measured* (no multi-line text block) | not measured | `#21212C` | 25 | not measured | joinmastodon.org/sponsors#dona... |
| subheadline | 13 px | 400 | *not measured* (no multi-line text block) | not measured | `#4D4D56` | 19 | not measured | 181 people in the past 2 days |
| footnote | 12 px | 400 | *not measured* (no multi-line text block) | not measured | `#64646B` | 4 | not measured | powered by @ Mastodon |
| other size (no role) | 8 px | 600 | *not measured* (no multi-line text block) | not measured | `#434343` | 2 | not measured | HI!HI.A/S/L? |

*role names are inferred: measured sizes mapped onto the iOS text-style ladder by their ratio to body size*

### Typography provenance

- `title_3` size — 6 occurrences · 3/3 screens · confidence 0.8 · e.g. `mastodon_explore.png` @ x=491 y=63 w=191 h=51
- `body` size — 16 occurrences · 3/3 screens · confidence 0.79 · e.g. `mastodon_profile.png` @ x=50 y=974 w=924 h=44
- `headline` size — 6 occurrences · 3/3 screens · confidence 0.8 · e.g. `mastodon_tags.png` @ x=48 y=1582 w=386 h=41
- `callout` size — 25 occurrences · 3/3 screens · confidence 0.8 · e.g. `mastodon_profile.png` @ x=75 y=1710 w=329 h=38
- `subheadline` size — 19 occurrences · 3/3 screens · confidence 0.8 · e.g. `mastodon_profile.png` @ x=51 y=821 w=171 h=28
- `footnote` size — 4 occurrences · 3/3 screens · confidence 0.74 · e.g. `mastodon_explore.png` @ x=690 y=1388 w=50 h=31

## 4. Component Stylings

### Buttons

- **filled button** (inferred) — fill `#705DD6` · no border detected · radius pill · height 40 px · padding 120 px · label 14.5 px / 600 `#FFFFFF` (callout, color role background) · 1 occurrence · 1/3 screens · e.g. `mastodon_profile.png` @ x=48 y=2181 w=930 h=120 (observation, not confirmed)
- Touch target: 40 px — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=930 h=120 (meets minimum: no)
- Pill (capsule) shapes: 5 occurrences, half heights 16, 20 px — 3/3 screens · confidence 0.95 · e.g. `mastodon_explore.png` @ x=777 y=2397 w=225 h=96

### Chips

- *not measured* — no chip detected

### Text fields

- *not measured* — no text field detected

### Cards

- *not measured* — no card detected
- Corner radii: *not measured* (no radius in tokens)
- Card padding: *not measured* (no text inside a shape)

### List rows

- **list row** (inferred) — height 69 px · separator `#E2DFF7` · label 14.5 px / 600 `#21212C` (callout, color role text_primary) · 7 occurrences · 1/3 screens · e.g. `mastodon_tags.png` @ x=0 y=696 w=1170 h=210
- **list row** (inferred) — height 49 px · separator `#E2DFF7` · label 13 px / 500 `#4D4D56` (subheadline) · 3 occurrences · 1/3 screens · e.g. `mastodon_profile.png` @ x=65 y=1626 w=497 h=150 (observation, not confirmed)
- **list row** (inferred) — height 38 px · separator `#E2DFF7` · label 16.5 px / 400 `#64646B` (body, color role text_secondary) · 2 occurrences · 2/3 screens · e.g. `mastodon_explore.png` @ x=76 y=204 w=1018 h=117 (observation, not confirmed)

### Navigation

- Status bar height: *not measured* (not applicable: web page capture (no system status bar))
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: 59 px — 1 occurrence · 1/3 screens · confidence 0.8 · e.g. `mastodon_profile.png` @ x=0 y=2355 w=1170 h=177

### Lists

- Row height: 69 px — 7 occurrences · 1/3 screens · confidence 0.89 · e.g. `mastodon_tags.png` @ x=0 y=696 w=1170 h=210
- Separator thickness: 1 px — 24 occurrences · 3/3 screens · confidence 0.95 · e.g. `mastodon_explore.png` @ x=76 y=204 w=1018 h=3
- Separator color: `#E2DFF7`

## 5. Layout Principles

### Spacing System

- Base grid: 8 px — 43 occurrences · 3/3 screens · confidence 0.81 · e.g. `mastodon_profile.png` @ x=48 y=1028 w=595 h=44
- Card padding: *not measured* (no text inside a shape)
- Stack gap: 6.5 px — 1 occurrence · 1/3 screens · confidence 0.57 · e.g. `mastodon_profile.png` @ x=1046 y=266 w=124 h=170
- Gutter: 8 px — 1 occurrence · 1/3 screens · confidence 0.65 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=1074 h=120

### Grid & Container

- Horizontal margin: 16.5 px — 34 occurrences · 3/3 screens · confidence 0.89 · e.g. `mastodon_profile.png` @ x=48 y=1028 w=595 h=44
- Gutter: 8 px — 1 occurrence · 1/3 screens · confidence 0.65 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=1074 h=120
- Stack gap: 6.5 px — 1 occurrence · 1/3 screens · confidence 0.57 · e.g. `mastodon_profile.png` @ x=1046 y=266 w=124 h=170

### Border Radius Scale

- full (pill / capsule): half heights 16, 20 px — 5 occurrences · 3/3 screens · confidence 0.95 · e.g. `mastodon_explore.png` @ x=777 y=2397 w=225 h=96

## 6. Depth & Elevation

- Shadows: *not measured* — fewer than two opposite sides free (5 surfaces checked)
- Elevation: *not measured* — fewer than two opposite sides free
- Motion: *not measured* — this version does not measure motion.

## 7. Do's and Don'ts

### Do

- Do use `#47309C` as the accent color (most repeated chromatic color, on 3/3 screens)
- Do use `#FFFFFF` as the screen background
- Do use `#21212C` for primary text
- Do use `#64646B` for secondary text
- Do set body text at 16 px, weight 400
- Do keep a horizontal margin of 16.5 px
- Do align spacing to the 8 px grid
- Do use only the measured corner radii: pill (capsule)

### Don't

- Don't introduce corner radii outside pill (capsule)
- Don't add base colors beyond the role colors `#FFFFFF`, `#21212C`, `#64646B`, `#47309C`, `#E2DFF7`
- Don't use type sizes outside the measured scale: 18, 16, 15.5, 14.5, 13, 12 px
- Don't use spacing values off the 8 px grid

## 8. Responsive Behavior

### Device Sizes

- `mastodon_explore.png`: 1170 × 2532 px, @3x, 390 px wide
- `mastodon_profile.png`: 1170 × 2532 px, @3x, 390 px wide
- `mastodon_tags.png`: 1170 × 2532 px, @3x, 390 px wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 40 px — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=930 h=120
- kind list_row: 69 px — meets minimum: yes — 7 occurrences · 1/3 screens · confidence 0.88 · e.g. `mastodon_tags.png` @ x=0 y=696 w=1170 h=210
- kind list_row: 49 px — meets minimum: yes — 3 occurrences · 1/3 screens · confidence 0.73 · e.g. `mastodon_profile.png` @ x=65 y=1626 w=497 h=150
- kind list_row: 38 px — meets minimum: no — 2 occurrences · 2/3 screens · confidence 0.62 · e.g. `mastodon_explore.png` @ x=76 y=204 w=1018 h=117

## 9. Agent Prompt Guide

### Quick Color Reference

- Background: `#FFFFFF`
- Surface: *not measured* (no neutral surface color above 1% of the pixels)
- Accent: `#47309C`
- Separator: `#E2DFF7`
- Text primary: `#21212C`
- Text secondary: `#64646B`
- Text tertiary: *not measured* (no text of this contrast found)
- Text on accent: *not measured* (no text found on the accent color)

### Example Component Prompts

> Build a screen in the measured style of Mastodon (mobile web). Background `#FFFFFF`. Accent color `#47309C`. Body text 16 px, color `#21212C`, weight 400. Horizontal margin 16.5 px. Corner radii: pill (capsule). Card padding not measured.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (px) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `mastodon_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `mastodon_profile.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
| `mastodon_tags.png` | 1170 × 2532 | @3x | 390 | light | 0.8 |
