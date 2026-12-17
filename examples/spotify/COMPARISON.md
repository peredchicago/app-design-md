# Spotify — reference vs measured

Reference: [`awesome-ios-design-md/design-md/music/spotify/DESIGN.md`](https://github.com/Meliwat/awesome-ios-design-md/blob/main/design-md/music/spotify/DESIGN.md)
(reverse-engineered reference file). Measured: [`DESIGN.md`](DESIGN.md) / [`tokens.json`](tokens.json) from the three
screenshots in [`SOURCES.md`](SOURCES.md) (open.spotify.com, logged out).

**Caveat:** we measured the mobile **website**; the reference describes the native iOS app. A gap means
the reference value is wrong *or* the web differs from the app. Every value in the "Measured" column was re-read on
the pixel with [`scripts/pixel_probe.py`](../../scripts/pixel_probe.py) (coordinates in px of the 1170×2532 capture).

| Token | Reference | Measured here | Pixel check | ΔE2000 / gap |
|---|---|---|---|---|
| Brand green (CTA fill) | `#1DB954` (l. 24) | `#1ED760` | "Try 3 months for €0" `spotify_home.png` box 97,666 442×96 = `#1ED760` (84 %) | **7.7** |
| Track-artist line size | 15 pt "Body" (l. 73) | ≈ 13 pt | `spotify_playlist.png` capital "J" of "Justice…": ink rows 866–893 = 28 px = 9.3 pt cap height → 13.2 pt at SF Pro's 0.705 cap ratio (12.4–13.3 pt for any cap ratio 0.70–0.75) | **≈ −2 pt** |
| Canvas | `#121212` (l. 29) | `#121212` | `spotify_search.png` box 555,1131 60×60 = `#121212` | 0 |
| Text secondary | `#B3B3B3` (l. 36) | `#B3B3B3` on track rows | `spotify_playlist.png` ink @ 50,866 = `#B3B3B3` | 0 |

Note: the analyzer's `text_secondary` role picked `#939393` (fine print in the Premium card,
`spotify_home.png` @ 121,840) because it carries more characters on these screens; `#B3B3B3` is measured
too (track rows). Both are real colors of the page.

Automated check of the same reference values: [AUDIT.md](AUDIT.md) (`app-design-md audit`).

Reading: the CTA green on the live site is `#1ED760` (Spotify's current brand green), not the older
`#1DB954`.

Not compared: font family (Spotify Mix — not identifiable from pixels), tab bar height (translucent over
artwork on the web page, rejected by the analyzer as a busy zone).
