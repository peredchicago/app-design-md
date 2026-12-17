# Fidelity: Airbnb

Fidelity score: **97.4 / 100** (colour 100.0, palette coverage 92.5, SSIM 0.986, geometry 100.0), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| airbnb_home.png | 97.3 | 100.0, 0.04 | 90.7 | 0.986 | 3/3 |
| airbnb_search.png | 97.6 | 100.0, 0.00 | 94.3 | 0.986 | 0/0 |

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
| airbnb_home.png | 1014, 657, 84, 84 | #FCFAFA | 1.99 |
| airbnb_home.png | 1014, 1560, 84, 84 | #FCFAFA | 1.99 |
| airbnb_home.png | 130, 2271, 155, 17 | #FFFFFF | 0.80 |
| airbnb_search.png | 1038, 2156, 36, 56 | #353631 | 0.32 |
| airbnb_search.png | 114, 1683, 315, 60 | #ECF8EE | 0.00 |
