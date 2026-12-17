# Fidelity: Spotify

Fidelity score: **94.7 / 100** (colour 100.0, palette coverage 97.3, SSIM 0.996, geometry 81.9), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| spotify_home.png | 95.8 | 100.0, 0.01 | 97.8 | 0.996 | 6/7 |
| spotify_search.png | 89.8 | 100.0, 0.00 | 99.5 | 0.999 | 12/20 |
| spotify_playlist.png | 98.5 | 100.0, 0.02 | 94.7 | 0.994 | 3/3 |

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
| spotify_home.png | 447, 2058, 57, 116 | #31333B | 1.93 |
| spotify_home.png | 351, 2334, 153, 55 | #050505 | 1.25 |
| spotify_home.png | 338, 2322, 166, 23 | #0C0D11 | 1.07 |
| spotify_playlist.png | 48, 1463, 135, 40 | #EFEFEF | 0.83 |
| spotify_playlist.png | 137, 1812, 55, 59 | #C1DCE6 | 0.81 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| spotify_home.png | 48, 216, 1074, 798 | corner | 0.493 | 6.5 |
| spotify_search.png | 48, 1281, 514, 276 | corner | 0.825 | 6.0 |
| spotify_search.png | 48, 633, 512, 276 | corner | 0.777 | 8.0 |
| spotify_search.png | 609, 633, 513, 276 | corner | 0.771 | 8.5 |
| spotify_search.png | 48, 957, 513, 276 | corner | 0.804 | 6.0 |
| spotify_search.png | 609, 957, 513, 276 | corner | 0.669 | 19.0 |
| spotify_search.png | 609, 1605, 514, 276 | corner | 0.704 | 14.5 |
| spotify_search.png | 48, 1929, 513, 276 | corner | 0.804 | 6.0 |
| spotify_search.png | 609, 1929, 508, 276 | corner | 0.79 | 6.0 |
