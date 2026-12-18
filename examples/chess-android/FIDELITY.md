# Fidelity: Chess.com

Fidelity score: **90.5 / 100** (colour 99.6, palette coverage 97.4, SSIM 0.989, geometry 0.0), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| chess_home.png | 98.3 | 98.7, 0.11 | 97.4 | 0.987 | 0/0 |
| chess_new_game.png | 99.5 | 100.0, 0.35 | 99.6 | 0.988 | 0/0 |
| chess_puzzles.png | 73.6 | 100.0, 0.97 | 95.2 | 0.991 | 0/1 |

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
| chess_home.png | 873, 916, 207, 81 | #34312E | 3.50 |
| chess_puzzles.png | 558, 1912, 246, 14 | #A2A19D | 1.97 |
| chess_puzzles.png | 124, 1912, 114, 14 | #A2A19D | 1.97 |
| chess_puzzles.png | 0, 1793, 400, 109 | #A2A19D | 1.84 |
| chess_new_game.png | 32, 1084, 235, 6 | #353431 | 1.65 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| chess_puzzles.png | 201, 408, 847, 172 | corner | 0.866 | full |
