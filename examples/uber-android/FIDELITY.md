# Fidelity: Uber

Fidelity score: **96.2 / 100** (colour 100.0, palette coverage 99.4, SSIM 0.998, geometry 85.7), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| uber_home.png | 99.6 | 100.0, 0.00 | 98.9 | 0.996 | 12/12 |
| uber_services.png | 92.8 | 100.0, 0.00 | 99.9 | 0.999 | 5/7 |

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
| uber_home.png | 482, 2329, 45, 28 | #1D211E | 1.68 |
| uber_home.png | 729, 2376, 54, 19 | #262626 | 0.87 |
| uber_home.png | 109, 390, 193, 7 | #EEEDED | 0.51 |
| uber_services.png | 399, 2388, 282, 10 | #EEEDED | 0.51 |
| uber_services.png | 555, 1305, 483, 270 | #262626 | 0.00 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| uber_services.png | 42, 1305, 482, 270 | corner | 0.84 | 24.0 |
| uber_services.png | 555, 1305, 483, 270 | corner | 0.852 | 25.5 |
