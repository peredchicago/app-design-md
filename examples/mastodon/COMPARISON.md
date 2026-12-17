# Mastodon — reference vs measured

Reference: [`awesome-ios-design-md/design-md/social/mastodon/DESIGN.md`](https://github.com/Meliwat/awesome-ios-design-md/blob/main/design-md/social/mastodon/DESIGN.md)
(reverse-engineered reference file). Measured: [`DESIGN.md`](DESIGN.md) / [`tokens.json`](tokens.json) from the three
screenshots in [`SOURCES.md`](SOURCES.md) (mastodon.social web interface).

**Caveat:** we measured the mobile **website**; the reference describes the native iOS app. A gap means
the reference value is wrong *or* the web differs from the app. Every value in the "Measured" column was re-read on
the pixel with [`scripts/pixel_probe.py`](../../scripts/pixel_probe.py) (coordinates in px of the 1170×2532 capture).

| Token | Reference | Measured here | Pixel check | ΔE2000 |
|---|---|---|---|---|
| Primary button fill | `#6364FF` "Mastodon Purple" (l. 25) | `#705DD6` | "Sign up" `mastodon_explore.png` box 800,2400 180×20 = `#705DD6` (99 %); "Follow" `mastodon_profile.png` box 200,2235 = `#705DD6` | **6.3** |
| Active tab indicator | `#6364FF` (l. 25, "active tab") | `#47309C` | `mastodon_explore.png` box 137,483 116×9 = `#47309C` (98 %) | **20.4** |
| Text primary | `#000000` (l. 34) | `#21212C` | `mastodon_profile.png` ink @ 649,1142 = `#21212C` | **10.8** |
| Text secondary | `#606984` (l. 35) | `#64646B` | `mastodon_explore.png` "powered by Mastodon" ink @ 277,2469 = `#64646B` | **8.7** |
| Divider | `#C0CDD9` (l. 33) | `#E2DFF7` | `mastodon_explore.png` row y=1926, x 0–1169 = `#E2DFF7` (100 %) | **11.3** |
| Canvas | `#FFFFFF` (l. 30) | `#FFFFFF` | `mastodon_profile.png` box 555,1407 60×60 = `#FFFFFF` (100 %) | 0 |
| Body size | 16 pt "Toot Body" (l. 67) | 16 pt | `mastodon_profile.png` 50,974 | 0 |

Automated check of the same reference values: [AUDIT.md](AUDIT.md) (`app-design-md audit`).

Reading: the live web interface uses a violet family (`#705DD6` buttons, `#47309C` indicators, lavender
dividers `#E2DFF7`) and a blue-black text `#21212C`, not the pure black and blue-gray values of the reference.

No measured color is within ΔE 4 of `#6364FF`: the closest, `#5F57F0` (ΔE 4.6), comes from the
profile banner illustration (`mastodon_profile.png` box 0,156 405×56), not from a UI control.

Not compared: dark mode (not captured), tab bar (the web page shows a sign-up bar, not a tab bar).
