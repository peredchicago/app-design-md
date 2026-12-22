# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.4.1]

### Added
- Five native Android examples captured on a Pixel 10 with adb (1080×2424 px, density 2.625):
  `examples/calculator-android`, `spotify-android`, `chess-android`, `uber-android`,
  `alibaba-android`, each with a `SOURCES.md` (capture time, method, masked zones). Nine measured
  apps in total.

### Fixed
- Android status bar: a clock read together with notification icons ("09:41 M") and the battery
  level on the same row are now recognised as the status bar. They were measured as app text
  (type scale, colours, a false 1.35:1 contrast failure on Spotify) and status icons as shapes.
- The status bar zone always contains the whole status row. When the row reaches below the height
  inferred for the device (24 dp on Android; on a Pixel 10 it reaches about 40 dp),
  `status_bar_height` is `not measured` with the reason, instead of a wrong value.
- `analyze shots/*.png` works in cmd.exe and PowerShell, which do not expand the pattern.
- An app name such as `Uber: Rides` or `AC/DC` gives one valid folder under `design-out/`.
- Video without ffmpeg no longer fails on Windows when the output path has an accent.
- `preview`, `fidelity`, `audit` and `analyze` report a missing or unwritable file in one line
  instead of a traceback.
- Paths outside the Windows code page no longer crash a finished run when the output is piped.
- `capture` fails on an unreachable page instead of saving Chrome's error page.

## [0.4.0]

### Added
- Claude Code plugin: `/plugin marketplace add peredchicago/app-design-md`, then
  `/plugin install app-design-md@app-design-md`. The repository root is the plugin; its skill
  (`skills/app-design-md/`) installs the command line from the plugin folder.
- `analyze` warns when a recording stores colour chroma-subsampled (4:2:0 H.264), and when
  ffprobe or ffmpeg is missing so the colour range cannot be checked.
- Demo GIF at the top of the README, rendered from the Spotify example by `scripts/build_readme_demo.py`.

### Changed
- Video key frames are converted to RGB with the colour range and matrix read by ffprobe
  (limited 16-235 to full 0-255) instead of ffmpeg's implicit defaults. An untagged range is
  assumed limited and said so.
- Packaging ready for PyPI: SPDX license, classifiers, project URLs; README links are absolute so
  they render on the PyPI page.
- CI uses actions/checkout v7 and actions/setup-python v7 (Node 24).

## [0.3.0]

### Added
- Estimate recurring drop shadows on flat backgrounds, with source boxes and uncertainty. Weak evidence stays `not measured`.
- `app-design-md fidelity DIR` checks how well the measured palette and component dimensions reproduce supported regions. Reports are available in the preview and on the example site. It does not score a full app reconstruction.
- `analyze --no-fidelity` skips the optional Chrome render.

## [0.2.0]

### Added
- `theme/` code files written for every analysis: `Theme.swift`, `Theme.kt`, `theme.ts`,
  `tokens.css`, `tailwind.preset.js`, `tokens.dtcg.json`. Light and dark values are paired by role.
- Component specs (buttons, chips, text fields, cards, list rows) inferred from geometry and text,
  exported to the theme code when a variant is seen at least twice.
- WCAG 2.x contrast table (AA/AAA verdicts) in DESIGN.md and `contrast` in tokens.json.
- `specimen.html` (a page built from tokens only, to prove the tokens are enough to copy the look)
  and `PROMPT.md` (a ready-to-paste prompt for an AI coding tool).
- `app-design-md audit` command.
- `app-design-md capture` command: headless Chrome with iPhone emulation (390x844 @3x), `--dark`,
  `--click`, `--scroll`, `--wait-ms`, `--batch`, metadata JSON next to each PNG.
  `scripts/capture_web.py` stays as a thin wrapper.
- `analyze --platform web` (CSS px units, WCAG 44 px touch minimum), `--font` (SF Pro, Roboto,
  Segoe UI, Arial, Inter) and `--font-ratio` for a font not in the table.
- `docs/BENCH.md`: the GitHub example benchmarked against Primer's official tokens
  (colours 11/12, spacing 5/5; font sizes and radii not benchmarked).
- Reproducible examples: each example commits `ocr.json`, and the tests rebuild `tokens.json`
  from it identically on every OS.
- Packaging extras: `pip install 'app-design-md[capture]'` (websocket-client) and `[dev]` (pytest).
- `docs/` GitHub Pages site (landing with the copy loop, the four examples with their theme files,
  bench and accuracy pages), built by `scripts/build_docs.py`.
- CI workflow: pytest on Ubuntu and Windows with Python 3.10 and 3.12, accuracy report on Windows.
- Other-mode component values come from a look-alike seen at least twice, used once, with its
  source cited; PROMPT.md and the theme code say they are inferred.

### Changed
- The SwiftUI, Compose and Expo guides embed the generated theme file verbatim instead of
  markdown-only templates.
- Type scale uses one ladder of roles (large title to caption 2) assigned by a monotonic fit;
  unmatched sizes go to `other_sizes`.
- Font sizes snap to the integer size that explains the measured cap height.
- Spacing grid is weighted by occurrences (at least 3 distinct values, +/-0.5 pt).
- Pill shapes are a single `full` capsule radius; a radius is only used in code when confirmed.
- Text ink colour is read on the eroded stroke core (fixes @2x colour error).
- Version 0.2.0.

### Fixed
- Blurred areas (privacy blur on avatars and names) are detected as gradients and no longer
  pollute the palette.
- Palette: edge strips dropped, small icon-only colours listed as `icon`, near-duplicate
  non-solid colours merged (`merged: [...]`).
- Extra colours get unique, readable names (hue family + lightness step).

## [0.1.0] - First release

### Added
- Measure a mobile app's design system from screenshots or a screen recording: colours,
  typography, spacing, radii, bars and grid, with provenance for each value.
- `tokens.json`, `DESIGN.md` and SwiftUI, Compose and Expo guides.
- `preview.html` page and `app-design-md analyze` / `preview` commands.
- Four measured examples (GitHub, Airbnb, Mastodon, Spotify) with comparisons.
