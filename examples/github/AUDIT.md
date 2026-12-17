# Audit: reference-excerpt.md against GitHub

Every claim of `reference-excerpt.md` (13 distinct values) was compared with the values measured in `examples/github` (`tokens.json`). Each claim is matched to the **nearest measured value of the same kind, in any role and any mode**, so a match means the value exists among the measurements, not that the roles agree. Colours use CIEDE2000: match below 2, close from 2 to below 5, differs from 5. Sizes, radii and spacing are compared as plain numbers in the tokens' unit (px; claims in pt, dp, sp or px are not converted): match within 0.5, close within 2, differs beyond. A kind with no measured value is reported "not measured", never guessed. Claims of the same kind and value are merged into one row.

## Summary

| Verdict | Count |
|---|---|
| match | 10 |
| close | 1 |
| differs | 2 |
| not measured | 0 |

## Colours

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| `#7D8590` — Text secondary (dark) | 9 | `#9198A1` text_secondary (dark) | ΔE 6.6 | **differs** | 13 occ · 1 screens · github_repo_dark.png (123,1495,386,32) |
| `#2F81F7` — Accent / links (dark) | 10 | `#4493F8` accent (dark) | ΔE 5.8 | **differs** | 8 occ · 1 screens · github_repo_dark.png (120,1108,465,42) |
| `#656D76` — Text secondary (light) | 7 | `#59636E` text_secondary (light) | ΔE 4.0 | close | 37 occ · 3 screens · github_explore.png (100,1651,950,42) |
| `#E6EDF3` — Text primary (dark) | 8 | `#E6EAEF` palette #E6EAEF (icon) | ΔE 1.4 | match | 7 occ · 2 screens · github_issues.png (204,1032,99,90) |
| `#30363D` — Border (dark) | 11 | `#2F363E` palette #2F363E (other) | ΔE 0.6 | match | 3 occ · 1 screens · github_repo_dark.png (840,621,123,54) |
| `#D0D7DE` — Border (light) | 12 | `#D1D9E0` separator (light) | ΔE 0.6 | match | 11 occ · 3 screens · github_repo.png (51,2490,1068,3) |
| `#161B22` — Canvas subtle (dark) | 13 | `#151B23` surface_3 (dark) | ΔE 0.7 | match | 5 occ · 1 screens · github_repo_dark.png (51,2334,1068,156) |
| `#1F2328` — Text primary (light) | 14 | `#1F2328` text_primary (light) | ΔE 0.0 | match | 18 occ · 3 screens · github_repo.png (49,930,970,47) |
| `#0969DA` — Accent / links (light) | 15 | `#0969DA` accent (light) | ΔE 0.0 | match | 5 occ · 3 screens · github_issues.png (75,1152,9,331) |
| `#F6F8FA` — Canvas subtle (light) | 16 | `#F6F8FA` surface (light) | ΔE 0.0 | match | 40 occ · 3 screens · github_repo.png (0,159,1170,294) |
| `#0D1117` — Canvas (dark) | 17 | `#0D1117` background (dark) | ΔE 0.0 | match | 55 occ · 1 screens · github_repo_dark.png (0,456,1170,2076) |

## Type sizes

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| 14 pt — body size | 18 | 14 body size | 0 px | match | 44 occ · 4 screens · github_repo.png (122,1582,306,32) |

## Spacing and sizes

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| 16 pt — screen margin | 19 | 16 margin horizontal | 0 px | match | 6 occ · 3 screens · github_explore.png (46,1907,1078,388) |

Unclassified sizes (a number with a unit but no type, radius or spacing keyword on its line, not compared): 0.
