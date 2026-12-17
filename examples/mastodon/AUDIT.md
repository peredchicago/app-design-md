# Audit: reference-excerpt.md against Mastodon

Every claim of `reference-excerpt.md` (6 distinct values) was compared with the values measured in `examples/mastodon` (`tokens.json`). Each claim is matched to the **nearest measured value of the same kind, in any role and any mode**, so a match means the value exists among the measurements, not that the roles agree. Colours use CIEDE2000: match below 2, close from 2 to below 5, differs from 5. Sizes, radii and spacing are compared as plain numbers in the tokens' unit (px; claims in pt, dp, sp or px are not converted): match within 0.5, close within 2, differs beyond. A kind with no measured value is reported "not measured", never guessed. Claims of the same kind and value are merged into one row.

## Summary

| Verdict | Count |
|---|---|
| match | 3 |
| close | 2 |
| differs | 1 |
| not measured | 0 |

## Colours

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| `#606984` — Text secondary | 10 | `#64646B` text_secondary (light) | ΔE 8.7 | **differs** | 7 occ · 3 screens · mastodon_explore.png (50,2469,424,34) |
| `#6364FF` — Primary button fill; Active tab indicator | 7, 8 | `#5F57F0` palette #5F57F0 (chromatic) | ΔE 4.6 | close | 3 occ · 1 screens · mastodon_profile.png (0,156,405,56) |
| `#C0CDD9` — Divider | 11 | `#CDD7E1` palette #CDD7E1 (other) | ΔE 2.8 | close | 2 occ · 1 screens · mastodon_profile.png (206,208,197,160) |
| `#000000` — Text primary | 9 | `#000000` palette #000000 (other) | ΔE 0.0 | match | 2 occ · 1 screens · mastodon_explore.png (195,1115,220,229) |
| `#FFFFFF` — Canvas | 12 | `#FFFFFF` background (light) | ΔE 0.0 | match | 223 occ · 3 screens · mastodon_profile.png (0,519,1170,1836) |

## Type sizes

| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |
|---|---|---|---|---|---|
| 16 pt — body size | 13 | 16 body size | 0 px | match | 16 occ · 3 screens · mastodon_profile.png (50,974,924,44) |

Unclassified sizes (a number with a unit but no type, radius or spacing keyword on its line, not compared): 0.
