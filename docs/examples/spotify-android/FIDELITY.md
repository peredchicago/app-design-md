# Fidelity: Spotify

Fidelity score: **84.3 / 100** (colour 100.0, palette coverage 95.7, SSIM 0.992, geometry 42.5), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| spotify_home.png | 94.2 | 100.0, 0.01 | 96.2 | 0.994 | 13/16 |
| spotify_playlist.png | 73.1 | 100.0, 0.06 | 93.8 | 0.986 | 0/1 |
| spotify_search.png | 85.7 | 100.0, 0.00 | 97.0 | 0.995 | 6/13 |

Each reconstruction is written to `fidelity/<screen>.png` next to its `fidelity/<screen>.html`.

## How it is measured

- Every flat region of the screenshot becomes an absolutely positioned box filled with its nearest token colour (CIEDE2000). A box that matches a component's measured box takes that component's radius, border and shadow tokens. Hairlines become 1 device pixel lines. Text, icons, photos and gradients are not drawn and are masked out of every metric.
- Colour: median colour of each region in the screenshot against the same region rendered by Chrome. The score is the share of area within dE 2.3.
- Coverage: share of the unmasked pixels whose nearest token colour is within dE 2.3.
- SSIM: structural similarity (Gaussian window, sigma 1.5) between the luminance of the screenshot and of the screenshot re-coloured with token colours only, averaged over the unmasked pixels.
- Geometry: for each measured component box, corner shape against its radius token, height token and horizontal padding token.

## What it proves / what it does not

- Proves: the tokens reproduce the colours of the flat surfaces through a browser; the token palette covers the pixels; component radius, height and padding re-render at their measured boxes.
- Does not prove: layout (the boxes are copied from the screenshot's own segmentation), text, icons or images.
- Colour and coverage are partly circular: the tokens were measured on these same pixels, so they measure quantisation and merging loss, not independent truth.
- SSIM on a palette-quantised image is weak (dominated by flat areas and its stabilising constants): it is reported, not trusted.

## Largest colour differences

| Screen | Box (x, y, w, h px) | Token | dE |
|---|---|---|---|
| spotify_playlist.png | 43, 1530, 116, 41 | #EBEBEB | 1.68 |
| spotify_playlist.png | 127, 1783, 42, 24 | #C0DCE6 | 1.09 |
| spotify_playlist.png | 141, 1445, 28, 87 | #EBEBEB | 0.85 |
| spotify_home.png | 106, 2149, 41, 42 | #C0DCE6 | 0.67 |
| spotify_search.png | 106, 2149, 41, 42 | #C0DCE6 | 0.67 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| spotify_home.png | 42, 1882, 432, 110 | corner | 0.745 | 10.0 |
| spotify_home.png | 516, 1882, 432, 106 | corner | 0.841 | 6.5 |
| spotify_home.png | 21, 2057, 1046, 156 | corner | 0.704 | 18.0 |
| spotify_playlist.png | 21, 2065, 1038, 148 | corner | 0.766 | 15.0 |
| spotify_search.png | 21, 2064, 1038, 149 | corner | 0.778 | 15.0 |
| spotify_search.png | 42, 531, 478, 179 | corner | 0.653 | 3.0 |
| spotify_search.png | 561, 531, 477, 179 | corner | 0.8 | 6.0 |
| spotify_search.png | 42, 752, 478, 179 | corner | 0.801 | 6.0 |
| spotify_search.png | 561, 752, 477, 179 | corner | 0.802 | 6.0 |
| spotify_search.png | 42, 973, 478, 179 | corner | 0.721 | 13.0 |
| spotify_search.png | 561, 973, 478, 179 | corner | 0.802 | 6.0 |
