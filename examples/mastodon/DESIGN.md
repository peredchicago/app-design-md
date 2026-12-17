# Design System of Mastodon (iOS) — measured

> **Source:** Mobile website (logged out), not the native iOS app

> Every value below was measured on the screenshots listed in Provenance. Roles (background, accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked *not measured* could not be measured.

## 1. Visual Theme & Atmosphere

This document describes Mastodon (iOS) as measured on 3 screens (3 light).

The canvas color is `#FFFFFF`. The accent color is `#47309C` (on 3/3 screens). Body text is 16 pt. The horizontal margin is 16.5 pt.

### Key Characteristics

- Screens analyzed: 3 — 3 light
- Canvas: `#FFFFFF`
- Accent: `#47309C`
- Body text: 16 pt, weight 400 (estimated), font SF Pro (assumed)
- Type scale: 7 sizes — 18.5, 16, 15.5, 14.5, 13.5, 12.5, 8 pt
- Horizontal margin: 16.5 pt
- Corner radii: 16, 20 pt
- Spacing grid: *not measured*
- Palette: 28 measured colors

## 2. Color Palette & Roles

### Primary

- **Accent** — `#47309C` — 0.01 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=137 y=483 w=116 h=9

### Canvas, Surfaces & Dividers

- **Background** — `#FFFFFF` — 79 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=0 y=519 w=1170 h=1836
- **Surface** — *not measured* (no neutral surface color above 1% of the pixels)
- **Separator** — `#E2DFF7` — 0.69 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=0 y=1926 w=1170 h=3

### Text

- **Text primary** — `#21212C` — 38 occurrences · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=50 y=1142 w=950 h=43
- **Text secondary** — `#64646B` — 0.14 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=50 y=2469 w=424 h=34
- **Text tertiary** — *not measured* (no text of this contrast found)
- **Text on accent** — *not measured* (no text found on the accent color)

### Other measured colors

- `#705DD6` (chromatic) — 1.6 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=49 y=2181 w=928 h=120
- `#FEF7FF` (other) — 0.43 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=440 y=389 w=289 h=127
- `#F6F6F7` (other) — 0.33 % of screen area · 3/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=1002 y=2181 w=120 h=120
- `#000000` (other) — 0.33 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_explore.png` @ x=195 y=1115 w=220 h=229
- `#5F57F0` (chromatic) — 0.28 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=156 w=405 h=56
- `#CDD7E1` (other) — 0.19 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=206 y=208 w=197 h=160
- `#F3EAE1` (other) — 0.18 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=440 y=197 w=38 h=127
- `#F6F6FA` (other) — 0.16 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=96 y=381 w=138 h=138
- `#3E7F63` (chromatic) — 0.13 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=232 w=92 h=69
- `#788062` (other) — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1046 y=364 w=85 h=72
- `#5D50E9` (chromatic) — 0.11 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1066 y=255 w=104 h=80
- `#F4F2FC` (other) — 0.11 % of screen area · 2/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=1029 y=1707 w=60 h=36
- `#5E54EE` (chromatic) — 0.09 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=198 w=230 h=69
- `#6A6A6A` (other) — 0.04 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_explore.png` @ x=215 y=1317 w=187 h=26
- `#FAFAFB` (other) — 0.03 % of screen area · 2/3 screens · confidence 0.9 · e.g. `mastodon_profile.png` @ x=759 y=156 w=13 h=360
- `#5C905D` (chromatic) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=0 y=468 w=58 h=48
- `#5C4DE6` (chromatic) — 0.02 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1094 y=323 w=46 h=47
- `#7B574A` (other) — 0.01 % of screen area · 1/3 screens · confidence 0.7 · e.g. `mastodon_profile.png` @ x=1077 y=440 w=22 h=44
- `#4D4D56` (other) — 2 occurrences · 3/3 screens · confidence 0.9 · e.g. `mastodon_explore.png` @ x=757 y=1997 w=11 h=12
- `#6F7073` (other) — 1 occurrence · 1/3 screens · confidence 0.7 · e.g. `mastodon_explore.png` @ x=631 y=1997 w=13 h=15
- `#434343` (other) — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=950 y=1379 w=122 h=36
- `#333333` (other) — 2 occurrences · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=369 y=1018 w=101 h=34
- `#3C3C3C` (other) — 1 occurrence · 1/3 screens · confidence 0.5 · e.g. `mastodon_explore.png` @ x=970 y=941 w=92 h=44

### Dark Mode

- *not measured* — no dark-mode screen was provided.

## 3. Typography Rules

### Font Family

- **SF Pro** — status: assumed — font family cannot be identified reliably from pixels; platform default assumed

### Hierarchy

| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | Color | Occurrences | Nearest platform style | Sample |
|---|---|---|---|---|---|---|---|---|
| title_3 | 18.5 pt | 600 | *not measured* (no multi-line text block) | not measured | `#21212C` | 6 | headline (17) | Mastodon.social |
| body | 16 pt | 400 | 20 pt | not measured | `#21212C` | 17 | callout (16) | This is the primary account for the M... |
| headline | 15.5 pt | 600 | *not measured* (no multi-line text block) | not measured | `#21212C` | 8 | callout (16) | [name hidden]|
| subheadline | 14.5 pt | 600 | *not measured* (no multi-line text block) | not measured | `#21212C` | 25 | subheadline (15) | joinmastodon.org/sponsors#dona... |
| footnote | 13.5 pt | 400 | *not measured* (no multi-line text block) | not measured | `#4D4D56` | 21 | footnote (13) | 181 people in the past 2 days |
| caption | 12.5 pt | 400 | *not measured* (no multi-line text block) | not measured | `#64646B` | 3 | caption1 (12) | powered by @ Mastodon |
| caption_2 | 8 pt | 600 | *not measured* (no multi-line text block) | not measured | `#333333` | 2 | caption2 (11) | HI!HI.A/S/L? |

### Typography provenance

- `title_3` size — 6 occurrences · 3/3 screens · confidence 0.95 · e.g. `mastodon_explore.png` @ x=491 y=63 w=191 h=51
- `body` size — 17 occurrences · 3/3 screens · confidence 0.93 · e.g. `mastodon_profile.png` @ x=50 y=974 w=924 h=44
- `headline` size — 8 occurrences · 3/3 screens · confidence 0.94 · e.g. `mastodon_tags.png` @ x=48 y=1582 w=386 h=41
- `subheadline` size — 25 occurrences · 3/3 screens · confidence 0.95 · e.g. `mastodon_profile.png` @ x=75 y=1710 w=329 h=38
- `footnote` size — 21 occurrences · 3/3 screens · confidence 0.95 · e.g. `mastodon_profile.png` @ x=51 y=821 w=171 h=28
- `caption` size — 3 occurrences · 3/3 screens · confidence 0.93 · e.g. `mastodon_explore.png` @ x=50 y=2469 w=424 h=34
- `caption_2` size — 2 occurrences · 1/3 screens · confidence 0.87 · e.g. `mastodon_explore.png` @ x=369 y=1018 w=101 h=34

## 4. Component Stylings

### Buttons

- Touch target: 40 pt — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=930 h=120 (meets minimum: no)
- Pill radius: 16 pt — 3 occurrences · 3/3 screens · confidence 0.79 · e.g. `mastodon_explore.png` @ x=777 y=2397 w=225 h=96
- Pill radius: 20 pt — 2 occurrences · 1/3 screens · confidence 0.66 · e.g. `mastodon_profile.png` @ x=1002 y=2181 w=120 h=120

<!-- agent: name the button styles you recognise in the screenshots and describe them using only the measured values above -->

### Cards & Containers

- Corner radius 16 pt (pill) — 3 occurrences · 3/3 screens · confidence 0.79 · e.g. `mastodon_explore.png` @ x=777 y=2397 w=225 h=96
- Corner radius 20 pt (pill) — 2 occurrences · 1/3 screens · confidence 0.66 · e.g. `mastodon_profile.png` @ x=1002 y=2181 w=120 h=120
- Card padding: *not measured* (no text inside a shape)

<!-- agent: name the card and container components you recognise and describe them using only the measured values above -->

### Navigation

- Status bar height: *not measured* (no status bar in the capture (e.g. web page))
- Navigation bar height: *not measured* (no full-width hairline or bar region in the top quarter)
- Bottom bar height: 59 pt (content height 25 pt) — 1 occurrence · 1/3 screens · confidence 0.8 · e.g. `mastodon_profile.png` @ x=0 y=2355 w=1170 h=177

### Lists

- Row height: 69 pt — 7 occurrences · 1/3 screens · confidence 0.89 · e.g. `mastodon_tags.png` @ x=0 y=696 w=1170 h=210
- Separator thickness: 1 pt — 24 occurrences · 3/3 screens · confidence 0.95 · e.g. `mastodon_explore.png` @ x=76 y=204 w=1018 h=3
- Separator color: `#E2DFF7`

### Distinctive Components

*not measured* — component names can be added by an agent, see SKILL.md.

<!-- agent: list the distinctive components seen in the screenshots here, naming them and citing the measured values above -->

## 5. Layout Principles

### Spacing System

- Base grid: *not measured*
- Card padding: *not measured* (no text inside a shape)
- Stack gap: 6.5 pt — 1 occurrence · 1/3 screens · confidence 0.57 · e.g. `mastodon_profile.png` @ x=1046 y=266 w=124 h=170
- Gutter: 8 pt — 1 occurrence · 1/3 screens · confidence 0.65 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=1074 h=120

### Grid & Container

- Horizontal margin: 16.5 pt — 34 occurrences · 3/3 screens · confidence 0.89 · e.g. `mastodon_profile.png` @ x=48 y=1028 w=595 h=44
- Gutter: 8 pt — 1 occurrence · 1/3 screens · confidence 0.65 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=1074 h=120
- Stack gap: 6.5 pt — 1 occurrence · 1/3 screens · confidence 0.57 · e.g. `mastodon_profile.png` @ x=1046 y=266 w=124 h=170

### Border Radius Scale

- 16 pt (pill) — 3 occurrences · 3/3 screens · confidence 0.79 · e.g. `mastodon_explore.png` @ x=777 y=2397 w=225 h=96
- 20 pt (pill) — 2 occurrences · 1/3 screens · confidence 0.66 · e.g. `mastodon_profile.png` @ x=1002 y=2181 w=120 h=120

## 6. Depth & Elevation

- Shadows: *not measured* — v0.1 does not measure shadows or motion.
- Elevation: *not measured* — v0.1 does not measure shadows or motion.
- Motion: *not measured* — v0.1 does not measure shadows or motion.

## 7. Do's and Don'ts

### Do

- Do use `#47309C` as the accent color (most repeated chromatic color, on 3/3 screens)
- Do use `#FFFFFF` as the screen background
- Do use `#21212C` for primary text
- Do use `#64646B` for secondary text
- Do set body text at 16 pt, weight 400
- Do keep a horizontal margin of 16.5 pt
- Do use only the measured corner radii: 16, 20 pt

### Don't

- Don't introduce corner radii outside 16, 20 pt
- Don't add base colors beyond the role colors `#FFFFFF`, `#21212C`, `#64646B`, `#47309C`, `#E2DFF7`
- Don't use type sizes outside the measured scale: 18.5, 16, 15.5, 14.5, 13.5, 12.5, 8 pt

## 8. Responsive Behavior

### Device Sizes

- `mastodon_explore.png`: 1170 × 2532 px, @3x, 390 pt wide
- `mastodon_profile.png`: 1170 × 2532 px, @3x, 390 pt wide
- `mastodon_tags.png`: 1170 × 2532 px, @3x, 390 pt wide

### Dynamic Type

*not measured* — v0.1 measures static screenshots only.

### Touch Targets

- kind button: 40 pt — meets minimum: no — 1 occurrence · 1/3 screens · confidence 0.51 · e.g. `mastodon_profile.png` @ x=48 y=2181 w=930 h=120
- kind list_row: 69 pt — meets minimum: yes — 7 occurrences · 1/3 screens · confidence 0.88 · e.g. `mastodon_tags.png` @ x=0 y=696 w=1170 h=210
- kind list_row: 49 pt — meets minimum: yes — 3 occurrences · 1/3 screens · confidence 0.73 · e.g. `mastodon_profile.png` @ x=65 y=1626 w=497 h=150
- kind list_row: 38 pt — meets minimum: no — 2 occurrences · 2/3 screens · confidence 0.62 · e.g. `mastodon_explore.png` @ x=76 y=204 w=1018 h=117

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

> Build a screen in the measured style of Mastodon (iOS). Background `#FFFFFF`. Accent color `#47309C`. Body text 16 pt, color `#21212C`, weight 400. Horizontal margin 16.5 pt. Corner radii: 16, 20 pt. Card padding not measured.

### Iteration Guide

- Re-run the analysis with more screenshots to measure values currently marked *not measured*.
- Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, component names, Dynamic Type behaviour.

## Provenance

| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |
|---|---|---|---|---|---|
| `mastodon_explore.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_profile.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
| `mastodon_tags.png` | 1170 × 2532 | @3x | 390 | light | 0.95 |
