# Accuracy report (known ground truth)

Variants: LIGHT PNG, LIGHT JPEG q80, DARK PNG, LIGHT @2x.

### Colors (DeltaE 2000, 6 roles)

| Variant | max | mean | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 1.74 | 0.29 | dE < 2 | PASS |
| LIGHT JPEG q80 | 1.77 | 0.72 | dE < 2 | PASS |
| DARK PNG | 0.34 | 0.06 | dE < 2 | PASS |
| LIGHT @2x | 0.00 | 0.00 | dE < 2 | PASS |

### Text size error (pt, truth texts >= 12 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.40 | 0.09 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.10 | 0.06 | +-1 pt | PASS |
| DARK PNG | 0.40 | 0.10 | +-1 pt | PASS |
| LIGHT @2x | 0.30 | 0.14 | +-1 pt | PASS |

### Text lines found

| Variant | found / expected | verdict |
|---|---|---|
| LIGHT PNG | 13 / 13 | PASS |
| LIGHT JPEG q80 | 13 / 13 | PASS |
| DARK PNG | 13 / 13 | PASS |
| LIGHT @2x | 13 / 13 | PASS |

### Paragraph line height (truth 22 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-1 pt | PASS |

### Horizontal margin (truth 16 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-1 pt | PASS |

### Gutter (truth 12 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-1 pt | PASS |

### List row height (truth 44 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-1 pt | PASS |

### Nav bar height (truth 44 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-1 pt | PASS |

### Tab bar height (truth 83 pt)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-1 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-1 pt | PASS |

### Corner radii (truth 12 / 20 / 25 pt, nearest measured radius)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| LIGHT PNG | 0.00 | 0.00 | +-2 pt | PASS |
| LIGHT JPEG q80 | 0.50 | 0.33 | +-2 pt | PASS |
| DARK PNG | 0.00 | 0.00 | +-2 pt | PASS |
| LIGHT @2x | 0.00 | 0.00 | +-2 pt | PASS |

### Shadow blur (CSS blur = 2 sigma)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| light a PNG | 0.20 | 0.20 | +-2 pt | PASS |
| light a JPEG q80 | 0.10 | 0.10 | +-2 pt | PASS |
| light b PNG | 0.10 | 0.10 | +-2 pt | PASS |
| light b JPEG q80 | 0.10 | 0.10 | +-2 pt | PASS |
| light c PNG | 0.30 | 0.30 | +-2 pt | PASS |
| light c JPEG q80 | 1.60 | 1.60 | +-2 pt | PASS |
| dark PNG | 0.40 | 0.40 | +-2 pt | PASS |
| dark JPEG q80 | 0.10 | 0.10 | +-2 pt | PASS |
| two levels PNG | 0.20 | 0.15 | +-2 pt | PASS |
| two levels JPEG q80 | 1.30 | 0.85 | +-2 pt | PASS |

### Shadow offset x/y (max of both errors when measured)

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| light a PNG | 0.00 | 0.00 | +-1 pt | PASS |
| light a JPEG q80 | 0.00 | 0.00 | +-1 pt | PASS |
| light b PNG | 0.00 | 0.00 | +-1 pt | PASS |
| light b JPEG q80 | 0.10 | 0.10 | +-1 pt | PASS |
| light c PNG | 0.10 | 0.10 | +-1 pt | PASS |
| light c JPEG q80 | 0.10 | 0.10 | +-1 pt | PASS |
| dark PNG | 0.00 | 0.00 | +-1 pt | PASS |
| dark JPEG q80 | 0.30 | 0.30 | +-1 pt | PASS |
| two levels PNG | 0.00 | 0.00 | +-1 pt | PASS |
| two levels JPEG q80 | 0.10 | 0.05 | +-1 pt | PASS |

### Shadow spread

| Variant | max (pt) | mean (pt) | tolerance | verdict |
|---|---|---|---|---|
| light a PNG | 0.20 | 0.20 | +-1.5 pt | PASS |
| light a JPEG q80 | 0.00 | 0.00 | +-1.5 pt | PASS |
| light b PNG | 0.20 | 0.20 | +-1.5 pt | PASS |
| light b JPEG q80 | 0.00 | 0.00 | +-1.5 pt | PASS |
| light c PNG | 0.20 | 0.20 | +-1.5 pt | PASS |
| light c JPEG q80 | 1.50 | 1.50 | +-1.5 pt | PASS |
| dark PNG | 0.30 | 0.30 | +-1.5 pt | PASS |
| dark JPEG q80 | 0.10 | 0.10 | +-1.5 pt | PASS |
| two levels PNG | 0.20 | 0.20 | +-1.5 pt | PASS |
| two levels JPEG q80 | 0.80 | 0.55 | +-1.5 pt | PASS |

### Shadow opacity

| Variant | max | mean | tolerance | verdict |
|---|---|---|---|---|
| light a PNG | 0.01 | 0.01 | +-0.05 | PASS |
| light a JPEG q80 | 0.01 | 0.01 | +-0.05 | PASS |
| light b PNG | 0.01 | 0.01 | +-0.05 | PASS |
| light b JPEG q80 | 0.01 | 0.01 | +-0.05 | PASS |
| light c PNG | 0.00 | 0.00 | +-0.05 | PASS |
| light c JPEG q80 | 0.01 | 0.01 | +-0.05 | PASS |
| dark PNG | 0.01 | 0.01 | +-0.05 | PASS |
| dark JPEG q80 | 0.01 | 0.01 | +-0.05 | PASS |
| two levels PNG | 0.01 | 0.01 | +-0.05 | PASS |
| two levels JPEG q80 | 0.03 | 0.02 | +-0.05 | PASS |

### Shadow false positives (measured levels on screens without a shadow)

| Variant | max | mean | tolerance | verdict |
|---|---|---|---|---|
| none plain PNG | 0.00 | 0.00 | 0 levels | PASS |
| none plain JPEG q80 | 0.00 | 0.00 | 0 levels | PASS |
| none border PNG | 0.00 | 0.00 | 0 levels | PASS |
| none border JPEG q80 | 0.00 | 0.00 | 0 levels | PASS |
| none gradient PNG | 0.00 | 0.00 | 0 levels | PASS |
| none gradient JPEG q80 | 0.00 | 0.00 | 0 levels | PASS |
| LIGHT PNG | 0.00 | 0.00 | 0 levels | PASS |
| LIGHT JPEG q80 | 0.00 | 0.00 | 0 levels | PASS |
| DARK PNG | 0.00 | 0.00 | 0 levels | PASS |
| LIGHT @2x | 0.00 | 0.00 | 0 levels | PASS |

Generated by scripts/accuracy.py on Python 3.12.10
