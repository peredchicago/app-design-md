# Audit: reference-excerpt.md against Airbnb

Every claim of `reference-excerpt.md` (6 distinct values) was compared with the values measured in `examples/airbnb` (`tokens.json`). Each claim is matched to the **nearest measured value of the same kind, in any role and any mode**, so a match means the value exists among the measurements, not that the roles agree. Colours use CIEDE2000: match below 2, close from 2 to below 5, differs from 5. Sizes, radii and spacing are compared as plain numbers in the tokens' unit (px; claims in pt, dp, sp or px are not converted): match within 0.5, close within 2, differs beyond. A kind with no measured value is reported "not measured", never guessed. Claims of the same kind and value are merged into one row.

## Summary

| Verdict | Count |
|---|---|
| match | 3 |
| close | 3 |
| differs | 0 |
| not measured | 0 |

## Colours

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| `#484848` — Text primary | 8 | `#4D484C` palette #4D484C (icon) | ΔE 4.3 | close | 1 occ · 1 screens · airbnb_home.png (72,2070,21,17) |
| `#767676` — Text secondary | 9 | `#6C6C6C` text_secondary (light) | ΔE 3.9 | close | 14 occ · 2 screens · airbnb_search.png (129,1475,591,35) |
| `#EBEBEB` — Divider | 10 | `#E6E5E2` palette #E6E5E2 (icon) | ΔE 2.0 | close | 2 occ · 1 screens · airbnb_home.png (202,828,21,31) |
| `#FF385C` — Brand / active tab | 7 | `#FF385C` palette #FF385C (chromatic) | ΔE 0.0 | match | 1 occ · 1 screens · airbnb_home.png (84,48,120,120) |
| `#FFFFFF` — Canvas | 11 | `#FFFFFF` background (light) | ΔE 0.0 | match | 48 occ · 2 screens · airbnb_search.png (72,594,1026,1209) |

## Type sizes

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| 14 pt — body size (small) | 12 | 14 body size | 0 px | match | 5 occ · 1 screens · airbnb_home.png (918,93,176,30) |

Unclassified sizes (a number with a unit but no type, radius or spacing keyword on its line, not compared): 0.
