# app-design-md

**Measured on the screen, not invented.**

`app-design-md` reads screenshots or a screen recording of a mobile app and **measures** its design
system: colors from the pixels, text sizes from glyph heights, margins, radii and bar heights from
shape edges. It writes a `DESIGN.md` (same sections as
[awesome-ios-design-md](https://github.com/Meliwat/awesome-ios-design-md), so it can replace one),
SwiftUI / Jetpack Compose / Expo token files, a `tokens.json`, and a `preview.html` that shows where
each value was measured. Every value carries its source file, pixel box, occurrence count and
confidence. What cannot be measured is written `not measured`.

It is a Python CLI and an [Agent Skill](SKILL.md). Local, free, no network, no API key.

## Reference vs measured

Hand-written design files give values without saying where they were read. Here is what four
files of awesome-ios-design-md say, next to what the pixels say
(mobile websites, captured logged-out; every "measured" value re-read on the pixel at the cited
coordinates, ΔE2000 ≥ 2 only):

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
| Spotify | Track-artist text | 15 pt | ≈ 13 pt (28 px cap height) | `spotify_playlist.png` 49,866 | — |

Matches are reported too (GitHub `#0969DA`, `#F6F8FA`, `#1F2328`, 14 pt body, 16 pt margin;
Spotify `#121212`, `#B3B3B3`…). Caveat: these are the **mobile websites**, the reference files
describe the native apps; a gap means the reference value is wrong *or* the web differs from the app.
Full tables: [GitHub](examples/github/COMPARAISON.md) · [Airbnb](examples/airbnb/COMPARAISON.md) ·
[Mastodon](examples/mastodon/COMPARAISON.md) · [Spotify](examples/spotify/COMPARAISON.md).

![Preview of the measured GitHub design system: the screenshot with the accent color's source box highlighted, next to the list of measured colors](docs/img/preview-github.png)

![Preview of Spotify: the measured accent green highlighted on the Premium button](docs/img/preview-spotify.png)

Browse the examples: [`docs/index.html`](docs/index.html) (GitHub Pages: serve the repository root,
then open `/docs/`).

## Install

From a clone of this repository, at its root:

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt   # Windows: .venv\Scripts\pip
```

Python ≥ 3.10. Dependencies: Pillow, NumPy, OpenCV (headless), RapidOCR (ONNX, runs offline).
Video input also uses `ffmpeg` if available (PATH or `APP_DESIGN_MD_FFMPEG`), otherwise OpenCV.

## Use

```bash
python -m app_design_md analyze shots/*.png --name "Acme" --platform ios --out design/acme
python -m app_design_md analyze screen-recording.mov --name "Acme" --platform android --out design/acme
python -m app_design_md preview design/acme
```

- `--platform ios|android`: units (pt / dp) and the assumed system font (SF Pro / Roboto).
- `--note "Mobile website, logged out"`: free text recorded in `tokens.json` and shown under the
  DESIGN.md title (where the captures come from).
- `--scale 3`: force the pixel ratio if screenshots were resized. Otherwise it is detected from the
  width (1170 px → @3x = 390 pt; 1080 px Android → 2.625 = 411 dp).
- Videos: key frames are taken at scene changes (ffmpeg `scene` filter, frame picked once the screen
  settles) and de-duplicated with a perceptual hash.

Output folder:

| File | Content |
|---|---|
| `tokens.json` | Single source of truth: palette with roles, type scale, spacing, radii, bars, each with provenance |
| `DESIGN.md` | Framework-neutral spec, the 9 sections of awesome-ios-design-md |
| `DESIGN-swiftui.md` | `Color` / `Font` / spacing / radius tokens for SwiftUI |
| `DESIGN-android.md` | Jetpack Compose `Color`, `Typography`, `Dp` tokens |
| `DESIGN-expo.md` | `theme.ts` tokens + `StyleSheet.create` |
| `preview.html` | Screenshots beside the measurements; selecting a value outlines where it was measured |

The four documents are generated from `tokens.json` by plain templates, without AI. An agent may
then name components in the marked places, without touching measured values ([SKILL.md](SKILL.md)).

## How it measures

- **Colors**: flat regions are found with a local-range filter, grouped by exact RGB, split into
  connected components; gradients (touching near-identical bands) and photo zones (dense texture)
  are discarded. Roles come from position and use: background from the screen edges, surfaces,
  accent (chromatic, repeated or sharp-shaped), separators from hairlines, text colors from the
  ink of OCR'd lines sitting on neutral backgrounds.
- **Typography**: RapidOCR finds lines; the ink is segmented on its own background; cap height
  (capitals and digits only) or x-height is measured with sub-pixel edges and converted with the
  assumed font's ratio. Weight comes from stroke thickness. Line height is the baseline pitch of
  multi-line blocks. Sizes are clustered into a scale with roles (large title, title, body…).
- **Spacing**: margins and gutters from shape edges, corner radii from the missing area of each
  anti-aliased corner, list rows from stacked hairlines, nav / tab bars from full-width bands, grid
  (4 / 8 pt) from the share of measured values on the grid.

## Accuracy

On synthetic screens drawn with Pillow from known tokens (Windows Segoe UI text, rounded cards,
hairlines, a photo and a gradient, JPEG and dark variants), `scripts/accuracy.py` reports
([full output](docs/ACCURACY.md)):

| Quantity | Target | @3x PNG | @3x JPEG q80 | @3x dark | @2x PNG |
|---|---|---|---|---|---|
| Color, 6 roles (max ΔE2000) | < 2 | 1.74 | 1.77 | 0.34 | **3.18** (fail) |
| Text size (max error) | ±1 pt | 0.40 | 0.10 | 0.40 | 0.30 |
| Line height | ±1 pt | 0.00 | 0.00 | 0.00 | 0.00 |
| Margin, gutter, list row, nav & tab bar | ±1 pt | 0.00 | 0.00 | 0.00 | 0.00 |
| Corner radius (12 / 20 / 25 pt) | ±2 pt | 0.00 | 0.50 | 0.00 | 0.00 |

The @2x failure is the secondary gray of 12–13 pt text: its 2 px strokes hold almost no pixel of the
true color in the synthetic renderer (resampling darkens the stroke cores), so the measured ink is
darker (`#85858A` for `#8E8E93`).

Test suite (`python -m pytest -q`), last run:

```
86 passed, 2 skipped in 46.79s
```

## Limits

- The font family cannot be identified from pixels: it is written as *assumed*. Sizes rely on the
  assumed font's cap-height ratio; a custom typeface shifts them by a few percent.
- Weight is an estimate; it separates regular from bold well, neighbors less, and is weak below 12 pt.
- Text drawn inside illustrations or comics can still slip into the type scale when it sits on a
  flat background.
- Translucent bars over photos are rejected as photo zones (Spotify's web tab bar is not measured).
- Status bar height is inferred from the device size, never measured; shadows, blur, motion, letter
  spacing and interaction states are not measured.
- Video is lossy: on a screen recording rebuilt from the GitHub screenshots (H.264, 4:2:0) the accent
  moved by ΔE 1.5, body text by 2.3 and 1 px hairlines by 3.9. Use screenshots for exact colors.
- The text-edge fallback for margins includes the first glyph's side bearing (≈ 1–2 pt).
- The demo captures are public mobile websites, not the native apps.
- Roles (accent, text, surface…) and the Do's and Don'ts are inferred from position and repetition,
  not measured. On Mastodon the accent role went to the link and tab color `#47309C`; the button
  fill `#705DD6` is listed in the palette as *Other*.

## Repository

`app_design_md/` the package · `tests/` known-truth tests (`tests/synth.py` draws the screens) ·
`examples/` four measured apps with `SOURCES.md` and `COMPARAISON.md` · `scripts/` capture
(`capture_web.py`, Chrome DevTools protocol), pixel probe, accuracy report, docs builder · `docs/`.

## License

MIT for the code and documents, see [LICENSE](LICENSE). The screenshots in `examples/*/screens/`
and the images in `docs/img/` are excluded: app names, logos, pages and user content in them belong
to their respective owners and are included only to document the measurements. This project is not
affiliated with any of them or with awesome-ios-design-md.
