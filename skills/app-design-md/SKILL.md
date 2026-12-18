---
name: app-design-md
description: Measures a mobile app's design system from screenshots or a screen recording (PNG/JPEG/MP4/MOV) and writes tokens.json, DESIGN.md (with components and a WCAG contrast table), ready-to-paste theme code (SwiftUI, Jetpack Compose, React Native/Expo, CSS, Tailwind, DTCG), a specimen rebuilt from the tokens, PROMPT.md and preview.html. Colors are read on the pixels, text sizes from OCR glyph heights, margins/radii/bars from shape edges, each value with its source file and coordinates. Use when someone wants the real colors, type scale, spacing or radii of an existing iOS or Android app, wants to replicate or audit an app's UI, or needs a DESIGN.md that is measured rather than guessed. Runs locally, no network, no API key.
license: MIT
---

# app-design-md

Turn screenshots of an app into a measured design system. Every measured number in the output comes from
pixels and carries its provenance (file, pixel box, occurrences, confidence). Anything that could
not be measured is written `not measured` — never invented.

## When to use

- The user gives screenshots or a screen recording of a mobile app and asks for its design system,
  colors, typography, spacing, a DESIGN.md, or SwiftUI / Compose / Expo tokens.
- The user wants to check an existing DESIGN.md, theme or token file (for example one written by an AI)
  against the real app: `audit FILE --against DIR`.

Not for: identifying the font family (pixels cannot do that reliably), motion, or flows. Shadows are measured only when two or more surfaces show the same clean falloff.

## Setup (once)

This skill ships inside the app-design-md plugin; the Python package sits at the plugin root.
Install its command line once (Python 3.10 or later):

```bash
python -m pip install "${CLAUDE_PLUGIN_ROOT}"      # or: pipx install git+https://github.com/peredchicago/app-design-md
app-design-md --help                               # check
```

Then run the commands from the user's project folder, so paths and outputs stay there.
Video input uses `ffmpeg` when it is available (PATH or `APP_DESIGN_MD_FFMPEG`); without it,
OpenCV extracts the frames.

## Run

```bash
app-design-md analyze shots/*.png --name "Acme" --platform ios --out design/acme
app-design-md analyze recording.mov --name "Acme" --platform android --out design/acme
app-design-md preview design/acme          # rebuild preview.html only
```

Options: `--platform ios|android|web` (default ios; sets pt / dp / CSS px and the assumed font),
`--font NAME` or `--font-ratio R` when the rendered font is known, `--scale 3`
to force the pixel ratio when screenshots were resized, `--note "..."` to record where the
captures come from (shown under the DESIGN.md title). Prefer 3–8 uncropped full screens,
light and dark if both exist. The scale is detected from the capture width (1170 px → @3x, 390 pt).

Outputs in `--out`: `tokens.json` (single source of truth), `DESIGN.md` (same 9 sections as
awesome-ios-design-md), `theme/` (Theme.swift, Theme.kt, theme.ts, tokens.css, tailwind.preset.js,
tokens.dtcg.json), `DESIGN-swiftui.md`, `DESIGN-android.md`, `DESIGN-expo.md` (how to use each
theme file), `specimen.html`, `PROMPT.md`, `preview.html` (screenshots with clickable
measurements), `screens/`. Everything is generated from tokens.json by plain code, without AI.

```bash
app-design-md audit other/DESIGN.md --against design/acme   # writes design/acme/AUDIT.md
```

## Completing the document (agent step)

The generated files contain the measurements but not the names of the app's components. After
running the command you may:

1. Open `preview.html` or the screenshots and look at the components.
2. Fill only the places marked `<!-- agent: … -->`. Section 4 of DESIGN.md already lists the
   detected components with generic, inferred kinds ("filled button", "tonal chip"); you may give
   them app names ("Stay card", "Filter chip"), **citing values already present in the file** (hex,
   pt, radius).
3. Never change, round, add or "correct" a measured value. Never replace `not measured` with a
   number. If a value you need is not in tokens.json, write `not measured` and say what screenshot
   would allow measuring it.
4. Keep the provenance lines. If you rerun `analyze`, the files are regenerated: keep your
   additions in a separate note or re-apply them.

## Honest limits

- Font family is **assumed** (SF Pro on iOS, Roboto on Android). Sizes are converted from the measured
  cap height with that font's ratio, so a custom typeface with a different cap height shifts sizes
  by a few percent (about ±0.5 pt at body size).
- Weights are estimated classes from stroke thickness (reliable for regular vs bold, approximate between
  neighbors, weak under 12 pt).
- Colors with transparency (iOS secondary labels, materials) are reported as observed on their
  background. Gradients and photos are deliberately ignored.
- Status bar height is inferred from the device size when a status bar is visible; it is not measurable.
- Background blur, motion, haptics, letter spacing and states not visible on the screenshots are not measured.
- On synthetic ground truth the tool meets ΔE < 2, ±1 pt text, ±1 pt spacing, ±2 pt radii at @3x
  and @2x (PNG, JPEG q80, dark); see `${CLAUDE_PLUGIN_ROOT}/docs/ACCURACY.md` for the real report.
- Component kinds, colour roles and light/dark pairings are inferred from shape and use, and are
  labelled inferred.
