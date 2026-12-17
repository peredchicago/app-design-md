# Audit: reference-excerpt.md against Spotify

Every claim of `reference-excerpt.md` (4 distinct values) was compared with the values measured in `examples/spotify` (`tokens.json`). Each claim is matched to the **nearest measured value of the same kind, in any role and any mode**, so a match means the value exists among the measurements, not that the roles agree. Colours use CIEDE2000: match below 2, close from 2 to below 5, differs from 5. Sizes, radii and spacing are compared as plain numbers in the tokens' unit (px; claims in pt, dp, sp or px are not converted): match within 0.5, close within 2, differs beyond. A kind with no measured value is reported "not measured", never guessed. Claims of the same kind and value are merged into one row.

## Summary

| Verdict | Count |
|---|---|
| match | 2 |
| close | 1 |
| differs | 1 |
| not measured | 0 |

## Colours

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| `#1DB954` — Brand green | 7 | `#1ED760` accent (dark) | ΔE 7.7 | **differs** | 2 occ · 2 screens · spotify_home.png (97,666,442,96) |
| `#121212` — Canvas | 9 | `#121212` background (dark) | ΔE 0.0 | match | 31 occ · 3 screens · spotify_search.png (0,0,1170,2322) |
| `#B3B3B3` — Text secondary | 10 | `#B3B3B3` palette #B3B3B3 (other) | ΔE 0.0 | match | 15 occ · 3 screens · spotify_search.png (117,2383,60,47) |

## Type sizes

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| 15 pt — track-artist line size | 8 | 16 card (dark) label.size_pt | 1 px | close | 1 occ · 1 screens · spotify_search.png (75,672,125,37) |

Unclassified sizes (a number with a unit but no type, radius or spacing keyword on its line, not compared): 0.
