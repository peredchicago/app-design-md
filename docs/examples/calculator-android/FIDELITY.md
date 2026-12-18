# Fidelity: Calculator

Fidelity score: **99.0 / 100** (colour 100.0, palette coverage 99.5, SSIM 0.998, geometry 91.1), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| calculator_empty.png | 99.8 | 100.0, 0.00 | 99.6 | 0.998 | 0/0 |
| calculator_result.png | 99.7 | 100.0, 0.00 | 99.4 | 0.998 | 0/0 |
| calculator_scientific.png | 97.6 | 100.0, 0.00 | 99.5 | 0.999 | 41/45 |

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
| calculator_empty.png | 11, 1338, 257, 247 | #242625 | 0.00 |
| calculator_empty.png | 278, 1338, 257, 247 | #242625 | 0.00 |
| calculator_empty.png | 545, 1338, 257, 247 | #242625 | 0.00 |
| calculator_result.png | 11, 1338, 257, 247 | #242625 | 0.00 |
| calculator_result.png | 278, 1338, 257, 247 | #242625 | 0.00 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| calculator_scientific.png | 278, 1081, 257, 151 | padding | 40.76 | 33.0 |
| calculator_scientific.png | 11, 1242, 257, 151 | padding | 28.57 | 33.0 |
| calculator_scientific.png | 545, 1242, 257, 151 | padding | 29.71 | 33.0 |
| calculator_scientific.png | 812, 1242, 257, 151 | padding | 30.86 | 33.0 |
