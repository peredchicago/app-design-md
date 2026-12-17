# Fidelity: Mastodon

Fidelity score: **99.5 / 100** (colour 100.0, palette coverage 98.7, SSIM 0.996, geometry 100.0), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| mastodon_explore.png | 99.6 | 100.0, 0.00 | 99.0 | 0.997 | 0/0 |
| mastodon_profile.png | 99.1 | 100.0, 0.01 | 97.2 | 0.993 | 3/3 |
| mastodon_tags.png | 99.9 | 100.0, 0.00 | 99.8 | 0.999 | 0/0 |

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
| mastodon_profile.png | 1002, 2181, 120, 120 | #F6F6FA | 1.55 |
| mastodon_profile.png | 1118, 199, 52, 68 | #5F57F0 | 0.92 |
| mastodon_explore.png | 778, 2397, 223, 96 | #705DD6 | 0.00 |
| mastodon_explore.png | 215, 1317, 187, 26 | #6A6A6A | 0.00 |
| mastodon_explore.png | 0, 0, 1170, 2532 | #FFFFFF | 0.00 |
