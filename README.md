<div align="center">

<a href="https://peredchicago.github.io/app-design-md/"><img src="https://raw.githubusercontent.com/peredchicago/app-design-md/master/docs/img/demo.gif" alt="Demo: a Spotify screenshot gets five measured boxes, each value is listed with its pixel source (surface #2A2A2A, accent #1ED760, text secondary #939393, title 1 20 pt bold, pill Capsule), then the matching Theme.swift lines appear" width="800"></a>

# app-design-md

**Copy a mobile app's design system from its screenshots.**<br>
Every colour, size, spacing and radius is measured on the pixels and keeps the box it came from.

<a href="https://peredchicago.github.io/app-design-md/"><img src="https://img.shields.io/badge/Open_the_site-B4532A?style=for-the-badge&logoColor=white" alt="Open the site"></a>
<a href="https://peredchicago.github.io/app-design-md/#examples"><img src="https://img.shields.io/badge/9_measured_apps-1E1A16?style=for-the-badge" alt="Examples"></a>
<a href="https://peredchicago.github.io/app-design-md/bench.html"><img src="https://img.shields.io/badge/vs_GitHub_Primer-16%2F17_pass-1E1A16?style=for-the-badge" alt="Bench against GitHub Primer"></a>

<a href="https://github.com/peredchicago/app-design-md/actions/workflows/ci.yml"><img src="https://github.com/peredchicago/app-design-md/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<img src="https://img.shields.io/badge/python-3.10%2B-3776AB" alt="Python 3.10+">
<img src="https://img.shields.io/badge/offline-no_AI%2C_no_API_key-555" alt="Offline, no AI">
<a href="https://github.com/peredchicago/app-design-md/blob/master/LICENSE"><img src="https://img.shields.io/badge/license-MIT-555" alt="MIT"></a>

</div>

Drop in screenshots or a screen recording of any mobile app. Get back ready-to-paste theme code for
SwiftUI, Jetpack Compose, React Native, CSS and Tailwind, component specs, a contrast table, and a
page that shows where each value was read. What the pixels cannot tell is written `not measured`,
never guessed.

## Quickstart

```bash
pipx install git+https://github.com/peredchicago/app-design-md
app-design-md analyze shots/*.png --name Acme --platform ios
open design-out/Acme/preview.html        # Windows: start, Linux: xdg-open
```

Python ≥ 3.10. Screen recordings work too (`.mov`, `.mp4`; ffmpeg is used when installed).

### In Claude Code

```text
/plugin marketplace add peredchicago/app-design-md
/plugin install app-design-md@app-design-md
```

The plugin adds the `app-design-md` skill: give Claude screenshots or a recording and ask for the
app's design system. The skill installs the command line from the plugin folder on first use.

## What you get

| File | What it is |
|---|---|
| `tokens.json` | Every measured value with its source box, occurrences and confidence |
| `theme/Theme.swift` | SwiftUI: adaptive colours, fonts, spacing, radii, shadows, button styles |
| `theme/Theme.kt` | Jetpack Compose: light/dark colour schemes, typography, shapes, shadows, components |
| `theme/theme.ts` | React Native / Expo: light + dark themes and `useTheme()` |
| `theme/tokens.css`, `tailwind.preset.js`, `tokens.dtcg.json` | Web: CSS variables (`prefers-color-scheme`), Tailwind / NativeWind preset, W3C design tokens |
| `DESIGN.md` | The spec in 9 sections, with a WCAG contrast table and component specs |
| `DESIGN-swiftui.md`, `-android.md`, `-expo.md` | How to drop the theme file into each stack |
| `specimen.html` | A screen rebuilt from `tokens.json` only, next to an original screenshot |
| `PROMPT.md` | The measured tokens as a prompt for an AI coding tool, unknowns marked |
| `preview.html` | Click a value, see where on which screenshot it was measured |
| `FIDELITY.md`, `fidelity/` | Each screenshot rebuilt from `tokens.json` only, scored (colour, coverage, SSIM, geometry) |

Unmeasured values stay comments in the code, never numbers. Component kinds (filled button, tonal
chip…) and colour roles are inferred from shape and use, and are labelled so.

## The site

<a href="https://peredchicago.github.io/app-design-md/"><img src="https://raw.githubusercontent.com/peredchicago/app-design-md/master/docs/img/hero.png" alt="The app-design-md site: a screenshot with numbered measurement boxes, the measured values, and the screen rebuilt from tokens.json" width="100%"></a>

<p align="center"><a href="https://peredchicago.github.io/app-design-md/"><b>peredchicago.github.io/app-design-md</b></a> · the nine examples with their previews, specimens and theme files to download</p>

## Checked against GitHub's own tokens

The GitHub example (public mobile website, 4 screenshots) compared with
[Primer](https://primer.style) v11.10.1, the tokens GitHub publishes ([full bench](https://github.com/peredchicago/app-design-md/blob/master/docs/BENCH.md)):

| Colours within ΔE2000 2 | Spacing within 1 px | Not benchmarked |
|---|---|---|
| 11 / 12 | 5 / 5 | 5 |

The miss is dark `bgColor-muted` (`#151B23`): the measured dark *surface* role is `#010409`, Primer's
`bgColor-inset`; `#151B23` itself was measured, as a third surface.

## Rebuilt from tokens: fidelity

Every screenshot is rebuilt in headless Chrome from `tokens.json` alone (flat regions in their nearest token colour, components with their radius, border and shadow tokens) and compared with the original ([method and per-screen tables](https://github.com/peredchicago/app-design-md/blob/master/docs/FIDELITY.md)).

The first four are mobile websites, the last five native Android apps.

| Example | Screens | Score | Colour | Coverage | SSIM | Geometry |
|---|---|---|---|---|---|---|
| [GitHub](https://github.com/peredchicago/app-design-md/blob/master/examples/github/FIDELITY.md) | 4 | 94.8 | 100.0 | 99.5 | 0.998 | 79.8 |
| [Airbnb](https://github.com/peredchicago/app-design-md/blob/master/examples/airbnb/FIDELITY.md) | 2 | 97.4 | 100.0 | 92.5 | 0.986 | 100.0 |
| [Mastodon](https://github.com/peredchicago/app-design-md/blob/master/examples/mastodon/FIDELITY.md) | 3 | 99.5 | 100.0 | 98.7 | 0.996 | 100.0 |
| [Spotify](https://github.com/peredchicago/app-design-md/blob/master/examples/spotify/FIDELITY.md) | 3 | 94.7 | 100.0 | 97.3 | 0.996 | 81.9 |
| [Calculator, Android](https://github.com/peredchicago/app-design-md/blob/master/examples/calculator-android/FIDELITY.md) | 3 | 99.0 | 100.0 | 99.5 | 0.998 | 91.1 |
| [Spotify, Android](https://github.com/peredchicago/app-design-md/blob/master/examples/spotify-android/FIDELITY.md) | 3 | 84.3 | 100.0 | 95.7 | 0.992 | 42.5 |
| [Chess.com, Android](https://github.com/peredchicago/app-design-md/blob/master/examples/chess-android/FIDELITY.md) | 3 | 90.5 | 99.6 | 97.4 | 0.989 | 0.0 |
| [Uber, Android](https://github.com/peredchicago/app-design-md/blob/master/examples/uber-android/FIDELITY.md) | 2 | 96.2 | 100.0 | 99.4 | 0.998 | 85.7 |
| [Alibaba.com, Android](https://github.com/peredchicago/app-design-md/blob/master/examples/alibaba-android/FIDELITY.md) | 3 | 97.0 | 99.9 | 96.4 | 0.994 | 88.9 |

Colour and coverage are near 100 by construction: the tokens were measured on the same pixels, so they show nothing was lost when merging, not independent truth. SSIM barely moves even with wrong colours, so it is weak. Geometry (radius, height and padding of each component box) is the informative part.

## Reference vs measured

Hand-written design files give values without saying where they were read. Four files of
[awesome-ios-design-md](https://github.com/Meliwat/awesome-ios-design-md) next to the pixels
(each measured value re-read by hand with `scripts/pixel_probe.py` at the cited coordinates;
ΔE2000 ≥ 2 shown):

| App | Token | awesome-ios-design-md | Measured | Where (px, 1170×2532) | ΔE2000 |
|---|---|---|---|---|---|
| GitHub | Muted text | `#656D76` | `#59636E` | `github_explore.png` 231,1651 | 4.0 |
| GitHub | Link, dark mode | `#2F81F7` | `#4493F8` | `github_repo_dark.png` 131,1108 | 5.8 |
| GitHub | Muted text, dark mode | `#7D8590` | `#9198A1` | `github_repo_dark.png` 282,1495 | 6.6 |
| Airbnb | Brand / active tab | `#FF385C` | `#DA1249` | `airbnb_home.png` 351,2470 | 10.2 |
| Airbnb | Body text | `#484848` | `#222222` | `airbnb_home.png` 197,677 | 12.3 |
| Mastodon | Primary button | `#6364FF` | `#705DD6` | `mastodon_explore.png` 800,2400 | 6.3 |
| Mastodon | Text | `#000000` | `#21212C` | `mastodon_profile.png` 649,1142 | 10.8 |
| Mastodon | Divider | `#C0CDD9` | `#E2DFF7` | `mastodon_explore.png` y=1926 | 11.3 |
| Spotify | Brand green | `#1DB954` | `#1ED760` | `spotify_home.png` 97,666 | 7.7 |
| Spotify | Track-artist text | 15 pt | 12.4–13.3 pt (28 px cap height, any cap ratio 0.70–0.75) | `spotify_playlist.png` 49,866 | — |

These are the mobile websites; the reference files describe the native apps, so a gap means the
reference is wrong *or* the web differs from the app. Full tables:
[GitHub](https://github.com/peredchicago/app-design-md/blob/master/examples/github/COMPARISON.md) · [Airbnb](https://github.com/peredchicago/app-design-md/blob/master/examples/airbnb/COMPARISON.md) ·
[Mastodon](https://github.com/peredchicago/app-design-md/blob/master/examples/mastodon/COMPARISON.md) · [Spotify](https://github.com/peredchicago/app-design-md/blob/master/examples/spotify/COMPARISON.md).
Check any design file the same way:

```bash
app-design-md audit their-DESIGN.md --against design-out/Acme     # writes AUDIT.md
```

## Commands

| Command | Does |
|---|---|
| `analyze INPUTS --name N [--platform ios\|android\|web] [--font F] [--scale S] [--note T] [--no-fidelity]` | Measure screenshots / recordings into an output folder |
| `fidelity DIR` | Rebuild each screenshot from tokens.json only in headless Chrome and score it: colour ΔE2000, palette coverage, SSIM, component geometry; writes FIDELITY.md |
| `preview DIR` | Rewrite `preview.html` for an output folder |
| `audit FILE --against DIR` | Compare a DESIGN.md, theme or token file with the measurements (nearest value, gap, verdict, provenance) |
| `capture URL [--dark] [--click TEXT]` | Screenshot a web page as an iPhone (headless Chrome; `pipx inject app-design-md websocket-client`) |

`--font` names the font the capture renders (SF Pro, Roboto, Segoe UI, Arial, Inter) or
`--font-ratio` gives its cap-height ratio; without it the platform font is assumed and said so.

## How it measures

- **Colours**: flat regions from a local-range filter, grouped by exact RGB; gradients, blurs and
  photos are discarded. Roles come from position and use; text colours from the stroke core of
  OCR'd glyphs.
- **Type**: RapidOCR finds the lines; cap height or x-height is measured with sub-pixel edges and
  divided by the font's ratio; sizes snap to whole points only when the measurement allows it.
  Weight from stroke thickness, line height from baseline pitch, roles from a monotonic ladder.
- **Spacing and shapes**: margins, gutters and paddings from shape edges; radii from the missing
  area of anti-aliased corners; rows from stacked hairlines; bars from full-width bands; the grid
  only when most measured values sit on it.
- **Components**: whole shapes with one text row become buttons, chips or fields; fill, border,
  radius, height, padding and label are measured; the dark twin is matched on the dark screens.
- **Shadows**: the falloff just outside each surface edge is fitted with a CSS `box-shadow` model
  (Gaussian, σ = blur / 2) to get blur, spread, x/y offset and opacity, with the fit residual and
  the boxes used. A level is reported only when two or more surfaces agree; hairlines, gradients,
  photo edges and JPEG ringing are rejected with a reason.

On synthetic screens drawn from known tokens (PNG, JPEG q80, dark, @2x) all 90 checks pass:
colours under ΔE2000 2, sizes within 1 pt, radii within 2 pt, shadow blur within 2 pt, offsets
within 1 pt, opacity within 0.05, and no shadow found on screens without one
([report](https://github.com/peredchicago/app-design-md/blob/master/docs/ACCURACY.md)).

## Limits

- The font family cannot be read from pixels. Sizes depend on the font's cap-height ratio: pass
  `--font` when you know it. The Airbnb, Mastodon and Spotify web examples assume SF Pro, the five
  Android examples Roboto: the apps' own typefaces are not in the font table.
- Weight is an estimate: regular vs bold is reliable, neighbours less, below 12 pt weak.
- Roles, component kinds and dark-mode pairings are inferred, not measured, and labelled so.
- Translucent bars over photos are rejected with the photo (Spotify's web tab bar is not measured).
- Shadows are measured only around surfaces whose fill differs from the page background, on the
  page background itself, with two opposite sides free; bars (nav, tab) are not checked. Opacity
  and colour cannot be separated from pixels: the colour is reported black with the opacity that
  reproduces the darkening. None of the nine examples shows a measurable shadow.
- Background blur, motion, letter spacing and pressed states are not measured.
- Video is lossy: on an H.264 recording the accent moved by ΔE 1.5 and hairlines by 3.9. Prefer
  screenshots for exact colours.
  The colour range and matrix are read with ffprobe and converted explicitly (limited 16-235 to
  full 0-255), and `analyze` warns when the recording stores colour subsampled (4:2:0 H.264).
- `Theme.swift` and `Theme.kt` are covered by golden and bracket-balance tests; Swift is parsed by
  `swiftc` only where it is installed, Kotlin is not compiled. `theme.ts` and the Tailwind preset
  are syntax-checked with Node.
- Four examples are public mobile websites captured in iPhone emulation, not the native apps; five
  are native Android apps captured on a Pixel 10 with adb, personal data masked with opaque boxes.
- The status bar row (clock, notification icons, battery) is recognised and left out of every
  measurement. When the row reaches below the height assumed for the device (24 dp on Android), the
  height is `not measured`: on Android it depends on the display cutout and cannot be read from an
  edge-to-edge screenshot (the row reaches about 40 dp on a Pixel 10).

## Repository

`app_design_md/` the package (`codegen/` writes the theme files) · `tests/` known-truth and
golden tests · `examples/` nine measured apps (four mobile websites, five native Android apps) · `bench/primer/` Primer's tokens · `scripts/`
accuracy report, Primer bench, docs builder, example regeneration · `docs/` the GitHub Pages site
(`python scripts/build_docs.py`). Changes: [CHANGELOG.md](https://github.com/peredchicago/app-design-md/blob/master/CHANGELOG.md). Agent use:
[SKILL.md](https://github.com/peredchicago/app-design-md/blob/master/SKILL.md); Claude Code plugin: `.claude-plugin/` and `skills/app-design-md/`.

## License

MIT for the code and documents, see [LICENSE](https://github.com/peredchicago/app-design-md/blob/master/LICENSE). The screenshots in `examples/*/screens/`,
`docs/examples/` and `docs/img/` are excluded: app names, logos, pages and user content belong to
their owners and are shown only to document the measurements. Not affiliated with GitHub, Airbnb,
Mastodon, Spotify, Google, Chess.com, Uber, Alibaba.com or awesome-ios-design-md.