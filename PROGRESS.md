# PROGRESS — app-design-md

Measures the design system of a mobile app from screenshots / screen recordings. Local, free, no AI, no network.

## v0.1 milestones (done)

- [x] J1 Package skeleton + CLI + known-truth tests
- [x] J2 Colors (palette, roles, provenance)
- [x] J3 Typography (OCR, sizes, scale, weight, line height)
- [x] J4 Spacing, radii, bars, grid
- [x] J5 Video + tokens.json + 4 DESIGN*.md templates
- [x] J6 preview.html + docs/index.html + docs/img/
- [x] J7 4 real apps in examples/ + hand-checked comparison
- [x] J8 SKILL.md, README, LICENSE, final review

## v0.2 lots (design copier)

- [x] L1 Reliability: audit findings 1-7 + 10, each with a known-truth test; examples regenerated and reproducible; docs/ACCURACY.md
- [x] L2 Real ground truth: scripts/bench_primer.py → docs/BENCH.md
- [x] L3 Copier output: theme/ (Theme.swift, Theme.kt, theme.ts, tokens.css, tailwind.preset.js, tokens.dtcg.json); findings 8 + 9
- [x] L4 Component specs + WCAG contrast table
- [x] L5 Copy proof: specimen.html (tokens only) + PROMPT.md
- [x] L6 Commands: audit, capture, packaging, 0.2.0, CHANGELOG
- [x] L7 Hygiene + CI
- [x] L8 Presentation: README, docs/ site, images

## v0.3 lots

- [x] A Shadows (elevation) measured from pixels, known-truth tests, every output
- [ ] B Fidelity score (`fidelity` command)

## Architecture contract

Package `app_design_md/`:

| Module | Role | Public API |
|---|---|---|
| `__main__.py` | `python -m app_design_md` → `cli.main()` | |
| `cli.py` | argparse: `analyze <inputs…> --name --platform ios\|android\|web --out [--scale] [--note] [--font] [--font-ratio]`, `preview <folder>` | `main(argv=None) -> int` |
| `measure.py` | common shape of a measurement | `measured(value, unit, sources, occurrences, screens, confidence, **extra)`, `not_measured(reason)`, `source(file, x, y, w, h)` |
| `screens.py` | image loading + pixel density | `Screen`, `detect_scale(width_px, platform)`, `load_screens(paths, platform, scale=None)` |
| `colorutil.py` | conversions | `hex_to_rgb`, `rgb_to_hex`, `rgb_to_lab` (sRGB D65), `delta_e` (CIEDE2000) |
| `regions.py` | shared segmentation (flat regions, hairlines, busy/soft zones) | `segment(screen)` |
| `colors.py` | palette + roles | `analyze_colors(screens, text_lines) -> dict` |
| `typography.py` | OCR + type scale | `read_text(screen)`, `ui_lines(screen, lines)`, `analyze_typography(screens, lines_by_screen)` |
| `spacing.py` | margins, radii, bars, grid | `analyze_spacing(screens, lines_by_screen) -> dict` |
| `video.py` | key frames | `extract_keyframes(video_path, out_dir)` |
| `pipeline.py` | orchestration | `analyze(inputs, name, platform, out_dir, scale=None, note=None, font=None, font_ratio=None) -> dict` |
| `render.py` | templates, no AI | `render_all(tokens) -> dict[filename, str]` |
| `preview.py` | HTML page | `write_preview(out_dir) -> Path` |

Measurement shape (tokens.json):
```json
{"value": 16, "unit": "pt", "occurrences": 12, "screens": 3, "confidence": 0.8,
 "sources": [{"file": "01.png", "box": [48, 360, 1074, 240]}]}
```
`box` = [x, y, w, h] in PIXELS of the source image. Not measured: `{"value": null, "status": "not measured", "reason": "…"}`.
Font: `{"value": "SF Pro", "status": "assumed", "reason": "…"}`.

## Decisions

### v0.1
- Demo apps: public mobile websites (logged out) captured in CDP iPhone emulation (390×844 @3); cookie banners refused by click; noted in each SOURCES.md. Bluesky / Apple Music dropped (empty page / country picker that cannot be closed).
- `--window-size` alone is not enough (headless Chrome enforces a minimum width): CDP via `websocket-client` (demo scripts only).
- ffmpeg: the one on PATH (WindowsApps) cannot be launched; `video.find_ffmpeg()` tries env var, PATH, WinGet package, then an OpenCV fallback.
- Only ΔE2000 ≥ 2 gaps are reported as gaps in the comparisons.
- Subagent scratch files (`_calib_tmp.py`, `tests/_dbg*.py`…) could not be deleted (security) → ignored via .gitignore.
- Generated outputs are in English; "not measured" is written `not measured`.
- Plan kept here (PROGRESS.md) rather than tasks/plan.md: one tracking file.
- Color: CIE Lab + ΔE2000 implemented in numpy (no colormath/skimage).
- Text size = measured cap height / cap-height ratio of the assumed font; x-height if the line has no capital or digit.
- Scale: iOS → @3x then @2x giving a known pt width; Android → density giving the dp width closest to 411. `--scale` forces it.
- Known-truth tests: Windows Segoe UI font (cap height 0.700 ≈ SF 0.705).
- Line ink = dominant (mode) color of the strong-ink pixels, not the median.
- Gradients: groups of touching regions whose color span exceeds 4 × tolerance.
- Video: ffmpeg scene threshold 0.08 (white UI cuts only score 0.11-0.15).
- `--note` free text copied into tokens.json and the DESIGN.md header.
- The full-width bottom bar is labelled "Bottom bar height" (nothing proves it holds tabs); the key stays `tab_bar_height`.
- LICENSE: MIT for code and docs; `examples/*/screens/` and `docs/img/` excluded (third-party content).

### v0.2

L1 (reliability), reviewed by an advisor before building:
- Blurred zones (privacy blur of avatars/names): pixel-level "smooth" mask (colour range over the flatness window > tol but no single sharp step explains it: max step ≤ 0.45 × range, +1 level for 8-bit quantisation). A region whose inner ring (k//2+1 px) is ≥ 50 % smooth is marked `gradient` (a blur is a soft gradient; every consumer already skips gradients). The inner ring keeps drop-shadowed cards (sharp card edge) out of it. Explicit `--redact` zones were considered and not built: the committed screens carry no record of where the blur was applied.
- Palette: edge strips (touching the image edge, thinner than 2 pt) dropped; groups seen only as small shapes (≤ 44 pt, no text, no hairline) are flagged `small_shapes_only`, may not be background/surface and are listed with role `icon`; non-solid groups (no role, < 1 % area, sharp shapes on < 2 screens) merge into the nearest stronger group under ΔE2000 2 with `merged: [...]`. A blanket ΔE < 2 merge was rejected: GitHub's #FFFFFF vs #F6F8FA is ΔE 1.91 and both are Primer tokens.
- Radii: a pill is one entry `{"value": "full", "unit": "capsule", "half_height_pt": [...]}`; every radius has `confirmed` = ≥ 2 occurrences and confidence ≥ 0.8 (owner's rule). Only confirmed radii feed Do/Don't and code scales; others are listed as observations. With the current confidence formula 2 shapes give < 0.8, so a radius needs ~4 shapes to be confirmed.
- Grid: spacing values only (shape heights are content-driven), each weighted by its occurrences, ≥ 3 distinct values, ±0.5 pt, threshold 2/3 of the occurrences (0.75 failed the synthetic truth because card padding is measured on ink, 1.5 pt after the text origin).
- Type roles: one ladder (large_title, title_1, title_2, title_3, headline, body, callout, subheadline, footnote, caption_1, caption_2), levels assigned by a monotonic DP on log(size/body) against iOS ratios, max distance 0.15; unassigned levels → `other_sizes`; one slot per size level with `weights` variants; colour = character-weighted mode per screen mode (`color`, `color_dark`). Role names are labelled inferred (`roles_note`).
- Fonts: `--font` table (SF Pro, Roboto from published metrics; Segoe UI, Arial, Inter measured from the font files at 1000 px) and `--font-ratio`. Mona Sans is not installed here, so it is not in the table (use `--font-ratio`). The GitHub captures render Segoe UI (checked by overlaying Segoe UI on a crop): it is the font as rendered in the capture, not GitHub's design font.
- Size snapping: true size ∈ [raw − 1 px, raw + 0.5 px] / (scale × cap ratio) (hinting draws cap heights up to +1 px); exactly one integer inside → snap (`snapped: true`), else 0.5. Example: 12 px text at @3x has a 26 px cap height → 12.29 → 12.
- `--platform web`: CSS px units (only `unit` values change; `*_pt` key names then hold px), status bar `not applicable`, touch minimum 44 (WCAG 2.5.5), label "mobile web". Examples are regenerated as web.
- Ink at @2x: colour read on the eroded stroke core (≥ 15 px, else previous rule): LIGHT @2x ΔE max 3.18 → 0.00.
- (L2) Bench vs Primer uses only bench/primer: colours (6 roles × 2 modes, ΔE2000 < 2), spacing values against the --base-size scale (±1 px), border width (±0.5 px). Font sizes and radii are "not benchmarked": the --base-text-size-* primitives and radius tokens are not in the local files, and no value is taken from memory. Result: colours 11/12, spacing 5/5. The one FAIL (dark bgColor-muted) is a role-assignment miss: the measured dark surface #010409 is Primer --bgColor-inset, and #151B23 was measured as surface_3.
- (L3) Code generation lives in `app_design_md/codegen/`: `model.py` turns tokens.json into one neutral model (the only place with rules), `swift.py`, `kotlin.py`, `web.py` (theme.ts, tokens.css, tailwind.preset.js, tokens.dtcg.json) only format it. `render_all` returns DESIGN.md, the three platform guides and `theme/*`; the guides embed the generated file verbatim (test checks it), so they cannot drift. The old markdown-only SwiftUI/Compose/Expo templates were deleted.
- (L3) Model rules: a role is one token with light + dark values paired by role name (finding 9); single-mode values say "light only"/"dark only"; extra colours and type styles enter code only when seen ≥ 2 times; radii only when confirmed; extra colours are named by CIE Lab hue family + lightness step (gray50…gray950, blue600), collisions get `_2` (finding 8).
- (L3) Compose: M3 slots filled only from measured roles (primary←accent, background/surface←background, surfaceVariant←surface, onSurfaceVariant←text_secondary, outline←separator, …); type roles → M3 slots by a fixed table stated in the file as a naming convention. Package line = `<app>.theme`.
- (L3) Fonts are not embedded: system font in code, the measured/assumed family stated in the header (and `--font-family` in CSS when given).
- (L3) Syntax checks available here: Node 24 (`node --check` for the Tailwind preset; theme.ts checked by `module.stripTypeScriptTypes` then `node --check`, because `--check` does not strip types), JSON parse, CSS brace/semicolon checks. No swiftc/kotlinc on this machine: Swift/Kotlin are covered by golden tests and bracket-balance checks only (compile tests run when the compilers are on PATH).
- (L4) `components.py` reuses the spacing shapes (regions + hairlines). A shape is a component only if it is whole (not cut by the screenshot edge: bars and header blocks are excluded). Kinds are inferred from geometry + text, and always labelled "(inferred)": chip = pill < 36 pt high, one text row, < half the width; text field = 32-60 pt, ≥ 60 % width, one left-aligned line whose contrast is ≤ 0.8 x that of text_primary on the same fill (placeholder); button = one text row, 28-60 pt, < 95 % width; card = ≥ 56 pt and ≥ 40 % width; list rows from text rows between separators. Variants (filled/tonal/outlined…) group look-alikes by fill, border, radius, height. Border = a colour just inside the edge on ≥ 3 sides that is not on the fill→background anti-aliasing segment.
- (L4) Code export: only variants seen ≥ 2 times with a measured fill reach theme code (Swift `ButtonStyle`/`ViewModifier`, Kotlin `AppComponents` + `ButtonDefaults.buttonColors` helper, theme.ts `components`, CSS variables + a class, DTCG `component` group); single observations stay comments. The other mode's values come from the look-alike on the other mode's screens (same kind, pill-ness, radius ±1.5, height ±1.5, text style, chromatic or not), said "inferred" in the code. Pressed states are never measured (static screenshots) and are said so.
- (L4) Contrast: every (text colour, background) pair on UI text lines, clustered per mode, WCAG 2.x ratio with AA/AAA verdicts; "large text" = ≥ 24 px or ≥ 18.67 px bold (WCAG's 18 pt / 14 pt bold in CSS px). Table in DESIGN.md §2 and `contrast` in tokens.json.
- (L5) `specimen.html` and `PROMPT.md` are rendered from `codegen.model.build(tokens)` only, like the theme code, so they cannot show a value that is not in tokens.json (test: every hex of the specimen's `<style id="tokens">` block and of PROMPT.md exists in tokens.json). The layout (nav bar, large title, search field, cards, list rows, buttons, chips, tab bar) is a fixed composition with neutral copy; an element whose token is missing is drawn hatched with "· not measured"; cards without a card component are "composed from tokens (inferred)". The reference screenshot next to it is the first screen of the selected mode. preview.html links to it (a link rather than an embedded tab: smallest change, same page chrome).
- (L6) `audit FILE --against DIR` extracts claims from any text/code/JSON file (hex colours incl. Kotlin `0xFF…`; sizes with a unit, classified as type/radius/spacing by keywords on the line or JSON key; unclassified sizes are counted, not compared) and matches each to the nearest measured value of the same kind, in any role and mode (the report says so): ΔE2000 < 2 match, < 5 close, else differs; sizes ≤ 0.5 match, ≤ 2 close; no measured value of the kind → "not measured". Claims in pt/dp/sp are compared as plain numbers with the tokens' unit (no conversion). A bare `roles` block is the primary mode.
- (L6) The reference DESIGN.md files of the examples are not available offline, so each example has `reference-excerpt.md` (only the reference values already quoted in its table) and `AUDIT.md` generated from it; COMPARISON.md (renamed from COMPARAISON.md) keeps the hand-made table with the independent pixel-probe column and links AUDIT.md. Re-checked: no measured value in the tables changed after the L1-L4 regenerations.
- (L6) `capture` lives in `app_design_md/capture.py` (scripts/capture_web.py is a wrapper); `websocket-client` is the `[capture]` extra, imported lazily; Chrome is found via `CHROME` or the usual install paths, else a clear error (exit 2). All heavy imports in cli.py are lazy, so `--help` works without the dependencies.
- (L6) Packaging checked offline: `uv build --wheel --offline` → app_design_md-0.2.0 wheel with both packages and the `app-design-md` entry point; installed with `--no-deps` in a scratch venv, `app-design-md --help` lists analyze/preview/audit/capture. A real `pipx install git+…` (network) was not run.
- (L7) CI (.github/workflows/ci.yml): ubuntu-latest + windows-latest x Python 3.10 / 3.12, `pip install -e ".[dev]"`, pytest, then on Windows `scripts/accuracy.py` failing on any FAIL row. The synthetic known-truth screens are drawn in Segoe UI, so their tests skip where the Windows fonts are missing (Linux runs the examples, codegen, audit, CLI and render tests); the fresh-OCR stability check skips on CI (engine-version dependent) while reproduction from ocr.json runs everywhere. Not run on GitHub from here (no push); Python 3.10 only checked by compiling every module.
- (L8) The docs site was built by a second, concurrent session (commit bc1fa21): `scripts/build_docs.py` copies the four examples into `docs/examples/` (Pages serves /docs only), converts BENCH.md / ACCURACY.md to HTML and writes the landing; every figure on the pages is read from tokens.json, BENCH.md and ACCURACY.md at build time (tests/test_docs.py). The README hero (`docs/img/hero.png`) is a screenshot of the landing's first viewport. `preview.write_index` was removed (replaced by the site builder).
- (L8, review) Component values for the other mode come from a look-alike only if it is seen ≥ 2 times, each look-alike is used once, and its provenance is appended to the component note; PROMPT.md marks those values inferred. On GitHub this removes the dark values of `filledButton` (its dark look-alike was seen once).
- (L8, review) CI: synthetic known-truth tests skip only off Windows (on Windows a missing Segoe UI font fails), skips listed with `-rs`. Linux CI therefore covers replay from ocr.json, codegen, audit, CLI, render and docs, not measurement accuracy.
- Reproducibility: OCR is the only stage that can drift by OS/engine version, so each example commits `ocr.json`; tests/test_examples.py re-runs the pipeline from it on every OS and checks tokens.json is identical (except `generator`), and on Windows checks fresh OCR == ocr.json. `scripts/regen_examples.py` holds the recipe of each example.

### v0.3
- (A) Shadow model = CSS `box-shadow` composited in 8-bit sRGB: outside a straight edge the darkening is `A·Φ((e − d)/σ)`, σ = blur / 2, with e = spread ± offset per side. σ and A are shared by the four sides, e is fitted per side (grid search + coordinate descent, numpy only, Φ from Abramowitz–Stegun 7.1.26). Spread/x come from left+right, spread/y from top+bottom; a missing pair makes that offset *not measured*, never 0. With both pairs, the two spreads must agree.
- (A) Only refined surfaces from `spacing._build_ctx` are checked (fill ≠ page background, not cut by the screen edge). The profile skips the 1 px anti-alias ring and stops at text, hairlines, photos, the screen edge, or half-way to another surface (it may cast its own shadow). Other segmentation regions are not obstacles: a soft shadow ring is segmented into rings.
- (A) Rejection gates, each counted in `shadows.rejected`: σ < 1 pt (border, hairline), σ at the grid top, R² < 0.95, peak darkening < max(merge tolerance, 4 × residual), negative darkening beyond noise (ringing, halo), sides disagree, < 2 opposite sides free, side shorter than 2.5 σ beyond each sample end, far background ≠ page background. A level needs ≥ 2 agreeing surfaces (blur ±2 pt, opacity ±0.06, spread ±1.5 pt, offsets ±1 pt).
- (A) Colour vs opacity: only their product is visible. Black with the least-squares opacity is reported; a chromatic darkening reports the least-opaque colour that reproduces it.
- (A) Synthetic truths draw shadows with `cv2.GaussianBlur` (true Gaussian): Pillow's GaussianBlur is a box approximation about 3 % wider with light tails, which biased opacity by 10 %.
- (A) Unmeasured or incomplete levels (e.g. x offset not measured) are comments in every theme file. SwiftUI radius = blur / 2, RN `shadowRadius` = blur / 2; Compose `Modifier.shadow(elevation)` is Material's light model and is not emitted as an equivalent.
- (A) Weakest row: spread on `light c` JPEG q80 (spread −4, blur 24) is 1.5 pt off for a ±1.5 pt tolerance — blur, spread and opacity trade off along one valley under JPEG noise.

### Pixel 10 native examples (unreleased)
- Input: 14 adb screenshots of 5 native Android apps (Pixel 10, 1080×2424 px, 420 dpi), status bar in demo mode, Gmail + VPN notification icons visible, personal data masked beforehand. No new capture was made.
- Density: `detect_scale(1080, "android")` gives 2.625 (411.43 dp wide, confidence 0.6), the true value: no `--scale` needed.
- Status bar (bug, fixed): the OCR merges the clock with the notification icon ("09:41 M") and reads the battery row as "100D ' 0" or "100" (its box includes the icon outline, 1.9× the clock height). Nothing matched the status regex, so the 14 screens had "no status bar", the clock and battery went into the type scale, colours and contrast (Spotify playlist: a false 1.35:1 failure, white status text over a light cover), and the signal bars into margin_horizontal / grid. `typography.status_lines` now takes a clock followed by up to 3 short icon tokens, plus every line on the clock's row (centre inside the clock's band, height ≤ 2× the clock); typography, spacing, colours and contrast skip them.
- Status bar height: the status row reaches 39-40 dp (text y 65-112 px); app content starts at ≥ 116 px (44 dp). The 24 dp Android default cut the row in two. These captures are edge-to-edge (the status bar is drawn over the app), so its height is not in the pixels: when the row reaches more than 2 pt below the inferred height (24 dp Android, iOS table), `status_bar_height` is `not measured` with the reason, and the exclusion zone is extended to the row. The nav bar measure is then skipped, as for unknown iOS sizes.
- Gesture navigation handle (282×10 px at y 2388): not a tab bar (edge 6 pt from the bottom, outside 44-100 pt), not a shape (< 24 pt); it remains only as a palette colour of role `other`, like the status icons (palette regions are not filtered by zone). Alibaba's tab bar (69.5 pt) includes the gesture area, as an iOS tab bar includes the home indicator.
- Blurred zones: no typography, spacing or component source inside them; one palette colour comes from the blurred Chess.com card (#6D5E4D, role icon, 1 occurrence).
- Light theme: the 3 Alibaba screens are classified light, the 11 others dark.
- Fidelity: Calculator 99.0, Spotify 84.3, Chess.com 90.5, Uber 96.2, Alibaba.com 97.0. Spotify and Chess.com are pulled down by corner checks on artwork tiles and a mini player (one failed check out of one on `spotify_playlist` and `chess_puzzles`), a radius limit already seen on the web examples, not specific to Android.
- No shadow measured on any of the 5 apps (checked 72, 18, 6, 21, 9 surfaces).

## Log

- Pixel 10: 5 native Android examples (calculator, spotify, chess, uber, alibaba), status bar row fix with tests; 275 tests green, 11 skipped.

- A: shadows measured (app_design_md/shadows.py), outputs in tokens.json, DESIGN.md §6, 6 theme files, preview, specimen; accuracy 90/90 PASS; the 4 examples: no measurable shadow (github 33 surfaces checked, spotify 17, airbnb 7, mastodon 5).

- L8: README + SKILL rewritten (a5ca783), docs site (bc1fa21), review fixes (68de685); 205 tests green, 6 skipped.

- L7: CI workflow, tests/_gen_check.py removed, COMPARISON.md links fixed, .gitignore covers build artefacts; 195 tests green, 6 skipped; accuracy 40/40 PASS.

- L6: audit + capture commands, version 0.2.0, extras [dev]/[capture], CHANGELOG.md; 195 tests green, 6 skipped.

- L5: specimen.html + PROMPT.md for every analysis; light/dark toggle; side by side with a screenshot of the same mode.

- L4: components + contrast in tokens.json, DESIGN.md §4 and theme code; 162 tests green, 6 skipped.

- L3: theme/ written for every analysis (6 files); 143 tests green, 6 skipped (no swiftc).

- L2: docs/BENCH.md — colours 11/12 PASS, spacing 5/5 PASS, 5 not benchmarked.

- L1: 119 tests green (2 skipped); docs/ACCURACY.md all PASS (LIGHT @2x colour fixed); 4 examples regenerated as `--platform web`, reproducible from ocr.json.

- J1-J5: 82 known-truth tests green (PNG + JPEG q80 + dark + photo/gradient).
- J7: GitHub (4 screens incl. dark), Airbnb (2), Mastodon (3), Spotify (3), mobile web captures via CDP.
- J8: SKILL.md, README, LICENSE, accuracy report; examples regenerated.
