# Fidelity: rebuilt from tokens

Each screenshot is rebuilt from tokens.json alone in headless Chrome and compared with the original. Run it with `app-design-md fidelity DIR`; every example folder carries its own FIDELITY.md.

## Summary

| Example | Screens | Score | Colour | Coverage | SSIM | Geometry |
|---|---|---|---|---|---|---|
| [Airbnb](examples/airbnb/FIDELITY.md) | 2 | 97.4 | 100.0 | 92.5 | 0.986 | 100.0 |
| [Alibaba.com](examples/alibaba-android/FIDELITY.md) | 3 | 97.0 | 99.9 | 96.4 | 0.994 | 88.9 |
| [Calculator](examples/calculator-android/FIDELITY.md) | 3 | 99.0 | 100.0 | 99.5 | 0.998 | 91.1 |
| [Chess.com](examples/chess-android/FIDELITY.md) | 3 | 90.5 | 99.6 | 97.4 | 0.989 | 0.0 |
| [GitHub](examples/github/FIDELITY.md) | 4 | 94.8 | 100.0 | 99.5 | 0.998 | 79.8 |
| [Mastodon](examples/mastodon/FIDELITY.md) | 3 | 99.5 | 100.0 | 98.7 | 0.996 | 100.0 |
| [Spotify](examples/spotify/FIDELITY.md) | 3 | 94.7 | 100.0 | 97.3 | 0.996 | 81.9 |
| [Spotify](examples/spotify-android/FIDELITY.md) | 3 | 84.3 | 100.0 | 95.7 | 0.992 | 42.5 |
| [Uber](examples/uber-android/FIDELITY.md) | 2 | 96.2 | 100.0 | 99.4 | 0.998 | 85.7 |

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

## Airbnb

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| airbnb_home.png | 97.3 | 100.0, 0.04 | 90.7 | 0.986 | 3/3 |
| airbnb_search.png | 97.6 | 100.0, 0.00 | 94.3 | 0.986 | 0/0 |

## Alibaba.com

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| alibaba_categories.png | 98.9 | 100.0, 0.00 | 97.2 | 0.996 | 0/0 |
| alibaba_home.png | 93.0 | 100.0, 0.02 | 95.1 | 0.990 | 7/9 |
| alibaba_listing.png | 99.0 | 99.7, 0.02 | 96.9 | 0.995 | 3/3 |

## Calculator

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| calculator_empty.png | 99.8 | 100.0, 0.00 | 99.6 | 0.998 | 0/0 |
| calculator_result.png | 99.7 | 100.0, 0.00 | 99.4 | 0.998 | 0/0 |
| calculator_scientific.png | 97.6 | 100.0, 0.00 | 99.5 | 0.999 | 41/45 |

## Chess.com

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| chess_home.png | 98.3 | 98.7, 0.11 | 97.4 | 0.987 | 0/0 |
| chess_new_game.png | 99.5 | 100.0, 0.35 | 99.6 | 0.988 | 0/0 |
| chess_puzzles.png | 73.6 | 100.0, 0.97 | 95.2 | 0.991 | 0/1 |

## GitHub

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| github_repo.png | 95.7 | 100.0, 0.00 | 99.6 | 0.999 | 30/36 |
| github_issues.png | 87.4 | 100.0, 0.00 | 99.7 | 0.999 | 2/4 |
| github_explore.png | 99.7 | 100.0, 0.00 | 99.1 | 0.998 | 1/1 |
| github_repo_dark.png | 96.4 | 100.0, 0.00 | 99.6 | 0.998 | 31/36 |

## Mastodon

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| mastodon_explore.png | 99.6 | 100.0, 0.00 | 99.0 | 0.997 | 0/0 |
| mastodon_profile.png | 99.1 | 100.0, 0.01 | 97.2 | 0.993 | 3/3 |
| mastodon_tags.png | 99.9 | 100.0, 0.00 | 99.8 | 0.999 | 0/0 |

## Spotify

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| spotify_home.png | 95.8 | 100.0, 0.01 | 97.8 | 0.996 | 6/7 |
| spotify_search.png | 89.8 | 100.0, 0.00 | 99.5 | 0.999 | 12/20 |
| spotify_playlist.png | 98.5 | 100.0, 0.02 | 94.7 | 0.994 | 3/3 |

## Spotify

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| spotify_home.png | 94.2 | 100.0, 0.01 | 96.2 | 0.994 | 13/16 |
| spotify_playlist.png | 73.1 | 100.0, 0.06 | 93.8 | 0.986 | 0/1 |
| spotify_search.png | 85.7 | 100.0, 0.00 | 97.0 | 0.995 | 6/13 |

## Uber

| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |
|---|---|---|---|---|---|
| uber_home.png | 99.6 | 100.0, 0.00 | 98.9 | 0.996 | 12/12 |
| uber_services.png | 92.8 | 100.0, 0.00 | 99.9 | 0.999 | 5/7 |
