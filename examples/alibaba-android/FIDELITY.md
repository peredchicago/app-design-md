# Fidelity: Alibaba.com

Fidelity score: **97.0 / 100** (colour 99.9, palette coverage 96.4, SSIM 0.994, geometry 88.9), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| alibaba_categories.png | 98.9 | 100.0, 0.00 | 97.2 | 0.996 | 0/0 |
| alibaba_home.png | 93.0 | 100.0, 0.02 | 95.1 | 0.990 | 7/9 |
| alibaba_listing.png | 99.0 | 99.7, 0.02 | 96.9 | 0.995 | 3/3 |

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
| alibaba_listing.png | 727, 1010, 317, 13 | #DDDDDD | 2.43 |
| alibaba_categories.png | 1014, 1461, 28, 52 | #F1F5F4 | 1.28 |
| alibaba_home.png | 199, 250, 162, 8 | #FA6400 | 1.02 |
| alibaba_home.png | 188, 2233, 69, 42 | #F4F4F4 | 0.84 |
| alibaba_listing.png | 212, 657, 58, 51 | #96949C | 0.82 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| alibaba_home.png | 547, 1425, 518, 275 | corner | 0.556 | 0.5 |
| alibaba_home.png | 16, 1482, 516, 271 | corner | 0.745 | 3.0 |
