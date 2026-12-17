# Airbnb — reference vs measured

Reference: [`awesome-ios-design-md/design-md/travel/airbnb/DESIGN.md`](https://github.com/Meliwat/awesome-ios-design-md/blob/main/design-md/travel/airbnb/DESIGN.md)
(reverse-engineered reference file). Measured: [`DESIGN.md`](DESIGN.md) / [`tokens.json`](tokens.json) from the two
screenshots in [`SOURCES.md`](SOURCES.md).

**Caveat:** we measured the mobile **website**; the reference describes the native iOS app. A gap means
the reference value is wrong *or* the web differs from the app. Every value in the "Measured" column was re-read on
the pixel with [`scripts/pixel_probe.py`](../../scripts/pixel_probe.py) (coordinates in px of the 1170×2532 capture).

| Token | Reference | Measured here | Pixel check | ΔE2000 |
|---|---|---|---|---|
| Brand / active tab | `#FF385C` "Primary Coral" (l. 26) | `#DA1249` | `airbnb_home.png` active "Explore" icon @ 336,2380 and label @ 351,2470 = `#DA1249` | **10.2** |
| Text primary | `#484848` "Hof" (l. 43) | `#222222` | `airbnb_home.png` "Weekend getaways near you" ink @ 197,677 = `#222222` | **12.3** |
| Text secondary | `#767676` "Foggy" (l. 44) | `#6C6C6C` | `airbnb_home.png` stay-card date line, ink @ 397,1347 = `#6C6C6C` | **3.9** |
| Divider | `#EBEBEB` (l. 39) | `#DCDCDC` | `airbnb_home.png` row y=216, x 0–1169 = `#DCDCDC` (76 %) | **3.3** |
| Canvas | `#FFFFFF` (l. 36) | `#FFFFFF` | background of both screens | 0 |
| Body (small) | 14 pt "Body Small" (l. 82) | 14 pt | e.g. `airbnb_home.png` 918,93 | 0 |

Automated check of the same reference values: [AUDIT.md](AUDIT.md) (`app-design-md audit`).

Reading: the reference uses Airbnb's historical "Hof" gray `#484848` for body text; the live site sets
text in `#222222`. The coral `#FF385C` does not appear on the measured screens' active tab, which uses
`#DA1249`.

Not compared: font family (Airbnb Cereal — not identifiable from pixels), corner radii of stay cards
(the cards are photos, which the analyzer deliberately ignores), screen margin (no flat shape to measure
on these screens; the text-edge fallback gives 28.5 pt, not precise enough to publish a gap).
