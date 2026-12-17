# Fidelity: GitHub

Fidelity score: **94.8 / 100** (colour 100.0, palette coverage 99.5, SSIM 0.998, geometry 79.8), measured by re-rendering every screenshot from tokens.json alone with headless Chrome.

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| github_repo.png | 95.7 | 100.0, 0.00 | 99.6 | 0.999 | 30/36 |
| github_issues.png | 87.4 | 100.0, 0.00 | 99.7 | 0.999 | 2/4 |
| github_explore.png | 99.7 | 100.0, 0.00 | 99.1 | 0.998 | 1/1 |
| github_repo_dark.png | 96.4 | 100.0, 0.00 | 99.6 | 0.998 | 31/36 |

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
| github_repo_dark.png | 381, 357, 57, 54 | #151B23 | 1.42 |
| github_repo.png | 381, 357, 57, 54 | #E6EAEF | 1.01 |
| github_issues.png | 252, 858, 96, 60 | #E6EAEF | 1.01 |
| github_issues.png | 531, 858, 96, 60 | #E6EAEF | 1.01 |
| github_issues.png | 381, 357, 57, 54 | #E6EAEF | 1.01 |

## Geometry checks that failed

| Screen | Box | Check | Measured | Token |
|---|---|---|---|---|
| github_repo.png | 728, 2186, 275, 98 | padding | 21.67 | 17.5 |
| github_repo.png | 48, 1191, 162, 78 | padding | 13.33 | 16.5 |
| github_repo.png | 198, 1191, 165, 78 | corner | 0.815 | full |
| github_repo.png | 351, 1191, 201, 78 | corner | 0.815 | full |
| github_repo.png | 540, 1191, 213, 78 | corner | 0.815 | full |
| github_repo.png | 48, 1293, 243, 75 | padding | 13.0 | 16.5 |
| github_issues.png | 827, 527, 272, 98 | padding | 14.33 | 17.5 |
| github_issues.png | 71, 815, 1028, 343 | corner | 0.866 | 19.0 |
| github_repo_dark.png | 48, 1191, 162, 78 | padding | 13.0 | 16.0 |
| github_repo_dark.png | 198, 1191, 165, 78 | corner | 0.821 | full |
| github_repo_dark.png | 351, 1191, 201, 78 | corner | 0.821 | full |
| github_repo_dark.png | 540, 1191, 213, 78 | corner | 0.82 | full |
