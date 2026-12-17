# GitHub — reference vs measured

Reference: [`awesome-ios-design-md/design-md/misc/github/DESIGN.md`](https://github.com/Meliwat/awesome-ios-design-md/blob/main/design-md/misc/github/DESIGN.md)
(reverse-engineered reference file). Measured: [`DESIGN.md`](DESIGN.md) / [`tokens.json`](tokens.json) from the four
screenshots in [`SOURCES.md`](SOURCES.md).

**Caveat:** we measured the mobile **website**; the reference describes the native iOS app. A gap means
the reference value is wrong *or* the web differs from the app. Every value in the "Measured" column was re-read on
the pixel with [`scripts/pixel_probe.py`](../../scripts/pixel_probe.py), independently of the analyzer
(coordinates in px of the 1170×2532 capture).

| Token | Reference | Measured here | Pixel check | ΔE2000 |
|---|---|---|---|---|
| Text secondary (light) | `#656D76` (l. 50) | `#59636E` | `github_explore.png` ink @ 231,1651 = `#59636E` | **4.0** |
| Text primary (dark) | `#E6EDF3` (l. 49) | `#F0F6FC` | `github_repo_dark.png` ink @ 78,930 = `#F0F6FC` | **2.0** |
| Text secondary (dark) | `#7D8590` (l. 50) | `#9198A1` | `github_repo_dark.png` ink @ 282,1495 = `#9198A1` | **6.6** |
| Accent / links (dark) | `#2F81F7` (l. 29) | `#4493F8` | `github_repo_dark.png` ink @ 131,1108 = `#4493F8` | **5.8** |
| Border (dark) | `#30363D` (l. 39) | `#3D444D` | `github_repo_dark.png` row y=2490, x 51–1118 = `#3D444D` (100 %) | **4.7** |
| Border (light) | `#D0D7DE` (l. 45) | `#D1D9E0` | `github_repo.png` row y=2490, x 51–1118 = `#D1D9E0` (100 %) | 0.6 |
| Canvas subtle (dark) | `#161B22` (l. 36) | `#151B23` | `github_repo_dark.png` box 51,2334 1068×156 = `#151B23` (94 %) | 0.7 |
| Text primary (light) | `#1F2328` (l. 49) | `#1F2328` | `github_repo.png` ink @ 78,930 = `#1F2328` | 0 |
| Accent / links (light) | `#0969DA` (l. 29) | `#0969DA` | `github_repo.png` ink @ 131,1108 = `#0969DA` | 0 |
| Canvas subtle (light) | `#F6F8FA` (l. 44) | `#F6F8FA` | `github_repo.png` box 0,159 1170×294 = `#F6F8FA` (97 %) | 0 |
| Canvas (dark) | `#0D1117` (l. 35) | `#0D1117` | `github_repo_dark.png` box 555,1464 60×60 = `#0D1117` (100 %) | 0 |
| Body size | 14 pt (l. 93) | 14 pt | 40 text lines, e.g. `github_repo.png` 122,1582 | 0 |
| Screen margin | 16 pt (l. 241) | 16 pt | shape edges, e.g. `github_explore.png` box 46,1907 | 0 |

Automated check of the same reference values: [AUDIT.md](AUDIT.md) (`app-design-md audit`).

Reading: the reference matches GitHub's *older* Primer palette (pre-2024). The live site now uses the
updated Primer tokens measured above (muted text `#59636E`, dark links `#4493F8`, dark borders `#3D444D`).
Gaps below ΔE 2 are within measurement noise and are not claimed as errors.

Not compared (cannot be checked on these pixels): font family (reference says Mona Sans; pixels cannot
identify a typeface), tab bar and navigation bar heights (the website has no native tab bar).
