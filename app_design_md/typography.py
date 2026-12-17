"""Typography: OCR, sub-pixel glyph measurements, type scale.

Pipeline for one screen (`read_text`):
  1. RapidOCR finds text boxes (score >= 0.5).
  2. Per box: crop with margin, background = dominant colour of the crop border,
     ink colour = median of the strongest ink pixels, coverage alpha = projection
     of each pixel on the bg->fg axis (anti-aliased coverage, clipped to 0..1).
  3. Keep the single text line (continuous ink rows covering the box centre),
     split it into glyphs (connected components, i-dots/accents merged).
  4. Heights/baseline are measured from coverage profiles (integral of partial
     coverage at the edges), so they are sub-pixel (1 px = 0.47 pt at @3x).
  5. size_pt = cap height / CAP_RATIO (or x-height / X_RATIO when the line has
     no capital or digit); weight = stroke / em from a distance transform.
"""
import re
from collections import Counter
from dataclasses import dataclass

import cv2
import numpy as np

from .colorutil import rgb_to_hex
from .measure import measured, not_measured, source
from .regions import segment

# --------------------------------------------------------------------------
# Constants
# --------------------------------------------------------------------------

# Cap height / font size (em) of the *assumed* platform font: SF Pro 0.705,
# Roboto 0.711. Deliberately NOT tuned to the Segoe UI test font (0.700).
CAP_RATIO = {"ios": 0.705, "android": 0.711}
# x-height / em: SF Pro 0.526, Roboto 0.528. Measured on Segoe UI (test font,
# 14-34 pt): 0.516 +- 0.003 -> x-based sizes read ~2 % low (0.35 pt at 17 pt).
X_RATIO = {"ios": 0.526, "android": 0.528}
CAP_X_RANGE = (1.15, 1.6)
BG_TOL = 12          # max channel difference to count a pixel as background
MIN_BG_SHARE = 0.45  # UI text sits on a flat color covering at least this share of its box  # plausible cap-height / x-height ratio

MIN_OCR_SCORE = 0.5
MIN_UI_SCORE = 0.7     # ui_lines: lines below this OCR score are noise
PHOTO_RING_TEXTURE = 0.7 # ui_lines: ring share of non-flat pixels above which text is on a photo
MIN_UI_SIZE_PT = 7.0  # ui_lines: smaller lines are not UI text
MARGIN_V = 0.25   # crop margin, fraction of box height
MARGIN_H = 0.10   # crop margin, fraction of box width
MIN_INK_DIST = 24.0  # min RGB distance between ink and background to accept a line

# Weight classes from stroke/em (stroke = 2 x median distance-transform on the
# glyph ridge, em = measured size in px). Calibrated with this very pipeline on
# Segoe UI Light / Regular / Semibold / Bold, 14-34 pt, @2x and @3x, PNG and
# JPEG q80 (OCR found all 96 lines). Mean stroke/em (min..max):
#   300 Light    0.046 (0.044..0.053)
#   400 Regular  0.080 (0.075..0.084)
#   600 Semibold 0.112 (0.106..0.116)
#   700 Bold     0.153 (0.148..0.160)
# 500 is interpolated (Regular/Semibold midpoint), 800 extrapolated (Bold + one
# Semibold->Bold step). A class is the nearest centre, i.e. the boundaries are
# ~0.063, 0.088, 0.104, 0.133, 0.173. Below 12 pt the ratio drifts upward
# (thin strokes cannot be thinner than ~1 px): treat small-text weights as rough.
_RATIO_300 = 0.046
_RATIO_400 = 0.080
_RATIO_600 = 0.1124
_RATIO_700 = 0.153

# Reference text styles (name, size pt)
IOS_STYLES = [("largeTitle", 34), ("title1", 28), ("title2", 22), ("title3", 20),
              ("headline", 17), ("body", 17), ("callout", 16), ("subheadline", 15),
              ("footnote", 13), ("caption1", 12), ("caption2", 11)]
ANDROID_STYLES = [("displaySmall", 36), ("headlineLarge", 32), ("headlineMedium", 28),
                  ("headlineSmall", 24), ("titleLarge", 22), ("titleMedium", 16),
                  ("bodyLarge", 16), ("bodyMedium", 14), ("bodySmall", 12),
                  ("labelLarge", 14), ("labelMedium", 12), ("labelSmall", 11)]

STATUS_ZONE_PT = 60.0  # a status-bar line lies entirely above this
STATUS_TEXT_RE = re.compile(r"^(\d{1,2}:\d{2}|\d{1,3}\s?%|LTE|[2-5]G\+?|5G\s?UW)$", re.I)


def is_status_line(line, scale):
    """Text of the system status bar (clock, battery %, network), entirely in the top zone."""
    if (line.box[1] + line.box[3]) / scale >= STATUS_ZONE_PT:
        return False
    return bool(STATUS_TEXT_RE.match((line.text or "").strip()))

_DESCENDING = set("gjpqyJQ,;()[]{}|/@$_")
_X_CHARS = set("acemnorsuvwxz")
_CAP_CHARS = set("ABCDEFGHIKLMNOPRSTUVWXYZ0123456789")  # no J, Q
# Round capitals/digits overshoot the cap line at both ends. Measured on Segoe
# UI "S": +3.7 % of height; 1.03 is used (conservative, typical of text fonts).
# Only applied when a line has no flat capital/digit to measure instead.
# Glyphs whose bottom is flat and sits exactly on the baseline (no overshoot).
_FLAT_BOTTOM = set("ABDEFHIKLMNPRTXYZ1247hiklmnrxz")
_ROUND_CHARS =set("COSG02356 89".replace(" ", ""))
ROUND_OVERSHOOT = 1.03

_OCR = None


@dataclass
class TextLine:
    file: str
    text: str
    box: tuple  # (x, y, w, h) px, tight ink box
    size_pt: float
    cap_px: float
    x_px: float
    weight: int
    fg: str
    bg: str
    baseline_y: float
    left_x: float
    score: float
    bg_share: float = 1.0  # share of the OCR box covered by the background color


# --------------------------------------------------------------------------
# Low-level helpers
# --------------------------------------------------------------------------

def _ocr():
    global _OCR
    if _OCR is None:
        from rapidocr_onnxruntime import RapidOCR
        _OCR = RapidOCR()
    return _OCR


def _dominant_color(pixels):
    """Mode of the quantised colours, refined by the mean of the winning bin."""
    q = (pixels // 8).astype(np.int32)
    key = q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2]
    vals, counts = np.unique(key, return_counts=True)
    best = vals[np.argmax(counts)]
    return pixels[key == best].astype(np.float64).mean(axis=0)


def _edges(p):
    """Sub-pixel (start, end) of the ink in a 1-D coverage profile.

    The partial-coverage pixels on each side of the plateau are *summed*
    (integral of coverage), which keeps the true edge position even when the
    anti-aliasing or JPEG blurs it symmetrically.
    """
    p = np.clip(np.asarray(p, dtype=np.float64), 0.0, 1.0)
    if p.size == 0 or p.max() < 0.5:
        return None
    idx = np.nonzero(p >= 0.9 * p.max())[0]
    f, l = int(idx[0]), int(idx[-1])
    lead = p[max(0, f - 3):f].sum()
    trail = p[l + 1:l + 4].sum()
    return f - lead, l + 1 + trail


def _merge_groups(comps):
    """Merge components stacked vertically (i/j dots, accents, : ; !)."""
    groups = [dict(ids=[c["id"]], x0=c["x0"], x1=c["x1"], y0=c["y0"], y1=c["y1"])
              for c in comps]
    changed = True
    while changed:
        changed = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                a, b = groups[i], groups[j]
                ox = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"])
                wmin = min(a["x1"] - a["x0"], b["x1"] - b["x0"])
                oy = min(a["y1"], b["y1"]) - max(a["y0"], b["y0"])
                hmin = min(a["y1"] - a["y0"], b["y1"] - b["y0"])
                if wmin > 0 and ox >= 0.6 * wmin and oy <= 0.2 * hmin:
                    a["ids"] += b["ids"]
                    a["x0"], a["x1"] = min(a["x0"], b["x0"]), max(a["x1"], b["x1"])
                    a["y0"], a["y1"] = min(a["y0"], b["y0"]), max(a["y1"], b["y1"])
                    del groups[j]
                    changed = True
                    break
            if changed:
                break
    groups.sort(key=lambda g: (g["x0"] + g["x1"]) / 2)
    return groups


def _stroke_px(alpha, keep):
    """Median stroke thickness in px: 2 x median distance-transform on the ridge."""
    a = alpha * keep
    up = cv2.resize(a.astype(np.float32), None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    mask = (up >= 0.5).astype(np.uint8)
    if mask.sum() == 0:
        return None
    dt = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    ridge = (dt > 0) & (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)) - 1e-6)
    vals = dt[ridge]
    vals = vals[vals >= 2.0]  # ignore 1-px upsampled specks
    if vals.size == 0:
        return None
    return 2.0 * float(np.median(vals)) / 4.0


def _weight_class(ratio):
    """Map stroke/em to a CSS weight class using the calibrated centres."""
    r3, r4, r6, r7 = _RATIO_300, _RATIO_400, _RATIO_600, _RATIO_700
    centers = [(300, r3), (400, r4), (500, (r4 + r6) / 2), (600, r6),
               (700, r7), (800, r7 + (r7 - r6))]
    best = min(centers, key=lambda c: abs(ratio - c[1]))
    return best[0]


# --------------------------------------------------------------------------
# One OCR box -> TextLine
# --------------------------------------------------------------------------

def _measure_box(screen, box_pts, text, score, with_debug=False):
    rgb = screen.rgb
    H, W = rgb.shape[:2]
    xs = [p[0] for p in box_pts]
    ys = [p[1] for p in box_pts]
    bx0, bx1 = max(0, int(np.floor(min(xs)))), min(W, int(np.ceil(max(xs))))
    by0, by1 = max(0, int(np.floor(min(ys)))), min(H, int(np.ceil(max(ys))))
    bw, bh = bx1 - bx0, by1 - by0
    if bw < 4 or bh < 4:
        return None
    mv = int(round(MARGIN_V * bh))
    mh = int(round(MARGIN_H * bw))
    cx0, cx1 = max(0, bx0 - mh), min(W, bx1 + mh)
    cy0, cy1 = max(0, by0 - mv), min(H, by1 + mv)
    crop = rgb[cy0:cy1, cx0:cx1].astype(np.float64)
    ch, cw = crop.shape[:2]

    # background = dominant color INSIDE the OCR box: for a label in a filled button the padded
    # crop border lies outside the button, which would turn the whole button into "ink"
    inner = rgb[by0:by1, bx0:bx1].reshape(-1, 3)
    bg = _dominant_color(inner)
    bg_share = float((np.abs(inner.astype(np.float64) - bg).max(axis=1) <= BG_TOL).mean())
    d = np.linalg.norm(crop - bg, axis=2)
    p99 = np.percentile(d, 99)
    if p99 < MIN_INK_DIST:
        return None
    # ink = the most frequent color among the strong-ink pixels: stroke cores share the exact ink
    # color, while resampling / JPEG overshoot pixels (farther from the background) are scattered
    sel = d >= 0.8 * p99
    fg = _dominant_color(crop[sel].astype(np.uint8))
    axis = fg - bg
    dist = float(np.linalg.norm(axis))
    if dist < MIN_INK_DIST:
        return None
    alpha = np.clip(((crop - bg) @ axis) / (dist * dist), 0.0, 1.0)

    # ---- isolate the line: continuous band of ink rows covering the centre
    ink_rows = (alpha >= 0.5).sum(axis=1) > 0
    cyc = int(round((by0 + by1) / 2.0)) - cy0
    cyc = min(max(cyc, 0), ch - 1)
    if not ink_rows[cyc]:
        near = [r for r in range(max(0, by0 - cy0), min(ch, by1 - cy0)) if ink_rows[r]]
        if not near:
            return None
        cyc = min(near, key=lambda r: abs(r - cyc))
    tol = max(1, int(round(0.12 * bh)))
    top = cyc
    gap = 0
    r = cyc - 1
    while r >= 0:
        if ink_rows[r]:
            top = r
            gap = 0
        else:
            gap += 1
            if gap > tol:
                break
        r -= 1
    bot = cyc
    gap = 0
    r = cyc + 1
    while r < ch:
        if ink_rows[r]:
            bot = r
            gap = 0
        else:
            gap += 1
            if gap > tol:
                break
        r += 1
    band = np.zeros(ch, dtype=bool)
    band[top:bot + 1] = True
    A = alpha * band[:, None]

    # ---- glyphs
    binm = (A >= 0.5).astype(np.uint8)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(binm, connectivity=8)
    comps = []
    lo_x, hi_x = bx0 - cx0 - 0.1 * bh, bx1 - cx0 + 0.1 * bh
    for i in range(1, n):
        x, y, w, h, area = stats[i]
        if area < 3:
            continue
        cxm = x + w / 2.0
        if cxm < lo_x or cxm > hi_x:
            continue
        comps.append(dict(id=i, x0=int(x), x1=int(x + w), y0=int(y), y1=int(y + h)))
    if not comps:
        return None
    groups = _merge_groups(comps)

    # sub-pixel metrics per group
    metrics = []
    for g in groups:
        member = np.isin(labels, g["ids"])
        others = (labels > 0) & ~member
        wx0, wx1 = max(0, g["x0"] - 3), min(cw, g["x1"] + 3)
        wy0, wy1 = max(0, g["y0"] - 3), min(ch, g["y1"] + 3)
        win = (A * ~others)[wy0:wy1, wx0:wx1]
        er = _edges(win.max(axis=1))
        ec = _edges(win.max(axis=0))
        if er is None or ec is None:
            metrics.append(None)
            continue
        metrics.append(dict(top=wy0 + er[0], bottom=wy0 + er[1],
                            left=wx0 + ec[0], right=wx0 + ec[1]))
    valid = [(g, m) for g, m in zip(groups, metrics) if m is not None]
    if not valid:
        return None
    groups = [v[0] for v in valid]
    metrics = [v[1] for v in valid]
    heights = np.array([m["bottom"] - m["top"] for m in metrics])

    chars = [c for c in text if not c.isspace()]
    associated = len(chars) == len(groups)

    if associated:
        base_idx = [i for i, c in enumerate(chars) if c in _FLAT_BOTTOM]
        if not base_idx:  # only round-bottomed letters: they overshoot a little
            base_idx = [i for i, c in enumerate(chars) if c.isalnum() and c.isascii()
                        and c not in _DESCENDING]
        if base_idx:
            baseline = float(np.median([metrics[i]["bottom"] for i in base_idx]))
        else:
            baseline = None
        cap_idx = [i for i, c in enumerate(chars) if c in _CAP_CHARS]
        x_idx = [i for i, c in enumerate(chars) if c in _X_CHARS]
        flat_idx = [i for i in cap_idx if chars[i] not in _ROUND_CHARS]
        if flat_idx:  # flat caps/digits sit exactly on cap height
            cap_px = float(np.median(heights[flat_idx]))
        elif cap_idx:  # only round ones (C G S 0 2 3 5 6 8 9): remove the overshoot
            cap_px = float(np.median(heights[cap_idx])) / ROUND_OVERSHOOT
        else:
            cap_px = None
        x_px = float(np.median(heights[x_idx])) if x_idx else None
        if baseline is None:
            baseline = float(np.median([m["bottom"] for m in metrics]))
    else:
        # Fallback (glyph count != character count: merged/split glyphs, OCR error).
        # Baseline: lowest cluster of bottoms among glyphs that are not tiny;
        # tall class = glyphs on the baseline whose top is near the highest top.
        elig = [i for i in range(len(groups)) if heights[i] >= 0.45 * heights.max()]
        bmin = min(metrics[i]["bottom"] for i in elig)
        tmin = min(metrics[i]["top"] for i in elig)
        Hh = max(bmin - tmin, 1.0)
        near = [metrics[i]["bottom"] for i in elig if metrics[i]["bottom"] <= bmin + 0.08 * Hh]
        baseline = float(np.median(near))
        Hh = max(baseline - tmin, 1.0)
        on_base = [i for i in elig if metrics[i]["bottom"] <= baseline + 0.08 * Hh]
        tall = [i for i in on_base if metrics[i]["top"] <= tmin + 0.1 * Hh]
        small = [i for i in on_base if metrics[i]["top"] > tmin + 0.35 * Hh]
        has_cap = any(c in _CAP_CHARS for c in chars)
        cap_px = float(np.percentile(heights[tall], 25)) if (tall and has_cap) else None
        x_px = float(np.median(heights[small])) if small else None

    plat = screen.platform
    # cross-check: cap/x ratio of text faces is ~1.2-1.55 (SF 1.34). Outside that range the
    # cap height caught something else (merged line, icon): trust the x-height instead.
    if cap_px and x_px and not (CAP_X_RANGE[0] <= cap_px / x_px <= CAP_X_RANGE[1]):
        cap_px = None
    if cap_px is not None and cap_px > 0:
        size = cap_px / screen.scale / CAP_RATIO[plat]
    elif x_px is not None and x_px > 0:
        size = x_px / screen.scale / X_RATIO[plat]
    else:
        return None

    # weight
    keep = np.zeros((ch, cw), dtype=np.float32)
    for g in groups:
        keep[max(0, g["y0"] - 2):g["y1"] + 2, max(0, g["x0"] - 2):g["x1"] + 2] = 1.0
    stroke = _stroke_px(A, keep)
    em_px = size * screen.scale
    ratio = (stroke / em_px) if stroke else 0.0
    weight = _weight_class(ratio)

    left = min(m["left"] for m in metrics)
    right = max(m["right"] for m in metrics)
    topy = min(m["top"] for m in metrics)
    boty = max(m["bottom"] for m in metrics)
    x = int(np.floor(cx0 + left))
    y = int(np.floor(cy0 + topy))
    w = int(np.ceil(cx0 + right)) - x
    h = int(np.ceil(cy0 + boty)) - y

    line = TextLine(
        file=screen.file, text=text, box=(x, y, max(w, 1), max(h, 1)),
        size_pt=round(float(size), 1),
        cap_px=None if cap_px is None else round(cap_px, 2),
        x_px=None if x_px is None else round(x_px, 2),
        weight=int(weight), fg=rgb_to_hex(fg), bg=rgb_to_hex(bg),
        baseline_y=float(cy0 + baseline), left_x=float(cx0 + left), score=float(score),
        bg_share=round(bg_share, 3))
    if with_debug:
        return line, dict(stroke=stroke, ratio=ratio, associated=associated,
                          n_groups=len(groups), n_chars=len(chars))
    return line


def read_text(screen) -> list:
    """OCR one screen and measure every text line (see module docstring)."""
    bgr = cv2.cvtColor(np.ascontiguousarray(screen.rgb), cv2.COLOR_RGB2BGR)
    result, _ = _ocr()(bgr)
    lines = []
    for box, text, score in (result or []):
        score = float(score)
        text = str(text).strip()
        if score < MIN_OCR_SCORE or not text:
            continue
        ln = _measure_box(screen, box, text, score)
        if ln is not None:
            lines.append(ln)
    lines.sort(key=lambda l: (l.baseline_y, l.left_x))
    return lines


# --------------------------------------------------------------------------
# Scale analysis
# --------------------------------------------------------------------------

BOLD_FROM = 600          # weight classes >= this are the "bold" family, the others "regular"
MIN_ENTRY_OCCURRENCES = 2
MIN_ENTRY_CHARS = 12
HEADING_PT = 24.0        # a single short line this big is a heading, not noise: kept


def _family(weight):
    return "bold" if weight >= BOLD_FROM else "regular"


def _weighted_median_weight(items):
    """Median weight class of the entry, each line counting for its characters."""
    pairs = sorted((x["line"].weight, max(1, len(re.sub(r"\s", "", x["line"].text)))) for x in items)
    half = sum(c for _, c in pairs) / 2.0
    acc = 0
    for w, c in pairs:
        acc += c
        if acc >= half:
            return int(w)
    return int(pairs[-1][0])


def _unique_roles(bases):
    """Unique role names, in order. The first entry of a role keeps its name, the next ones
    get the next free number of the role stem: title, title_2, title_3...; a duplicate of
    title_3 becomes title_4 (never title_3_2). Names that are the base role of another entry
    are skipped, so a role is never renamed because of the order of its duplicates."""
    reserved = set(bases)
    used = set()
    out = []
    for base in bases:
        if base not in used:
            name = base
        else:
            stem, n = re.sub(r"_\d+$", "", base), 2
            while "%s_%d" % (stem, n) in reserved or "%s_%d" % (stem, n) in used:
                n += 1
            name = "%s_%d" % (stem, n)
        used.add(name)
        reserved.add(name)
        out.append(name)
    return out

def _nearest_style(platform, size, weight):
    styles = IOS_STYLES if platform == "ios" else ANDROID_STYLES
    best = None
    for name, s in styles:
        dist = abs(s - size)
        if platform == "ios" and name == "headline" and weight < 600:
            dist += 0.01  # prefer body at equal size unless semibold
        elif platform == "ios" and name == "body" and weight >= 600:
            dist += 0.01
        if best is None or dist < best[0] - 1e-9:
            best = (dist, name, s)
    return "{} ({})".format(best[1], best[2])


def _role(size, body_size, weight, body_weight):
    if abs(size - body_size) <= 0.75:
        return "headline" if (weight >= 600 and body_weight < 600) else "body"
    if size > body_size:
        if size >= 30:
            return "large_title"
        if size >= 24:
            return "title"
        if size >= 19.5:
            return "title_2"
        return "title_3"
    if size >= 14.5:
        return "subheadline"
    if size >= 12.5:
        return "footnote"
    return "caption"


def _union_box(lines):
    x0 = min(l.box[0] for l in lines)
    y0 = min(l.box[1] for l in lines)
    x1 = max(l.box[0] + l.box[2] for l in lines)
    y1 = max(l.box[1] + l.box[3] for l in lines)
    return x0, y0, x1 - x0, y1 - y0


def _rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float64)


def analyze_typography(screens, lines_by_screen) -> dict:
    platform = screens[0].platform if screens else "ios"
    by_file = {s.file: s for s in screens}

    items = []  # dict(line, screen)
    for s in screens:
        for ln in lines_by_screen.get(s.file, []):
            if is_status_line(ln, s.scale):  # system UI, not the app's type
                continue
            items.append(dict(line=ln, screen=s))
    items.sort(key=lambda it: it["line"].size_pt)

    # ---- group into entries: same size (+-0.75 pt) and same weight family
    entries = []
    for it in items:
        ln = it["line"]
        fam = _family(ln.weight)
        best = None
        for e in entries:
            if e["family"] != fam:
                continue
            mean = float(np.mean([x["line"].size_pt for x in e["items"]]))
            if abs(ln.size_pt - mean) <= 0.75 and (best is None or abs(ln.size_pt - mean) < best[0]):
                best = (abs(ln.size_pt - mean), e)
        if best is None:
            e = dict(family=fam, items=[])
            entries.append(e)
        else:
            e = best[1]
        e["items"].append(it)
        it["entry"] = e

    font = {"value": "SF Pro" if platform == "ios" else "Roboto", "status": "assumed",
            "reason": "font family cannot be identified reliably from pixels; "
                      "platform default assumed"}
    if not entries:
        return {"font_family": font, "scale": []}

    for e in entries:
        sizes = [x["line"].size_pt for x in e["items"]]
        e["size"] = round(float(np.median(sizes)) * 2) / 2.0
        e["median_size"] = float(np.median(sizes))
        e["chars"] = sum(len(re.sub(r"\s", "", x["line"].text)) for x in e["items"])
        e["weight"] = _weighted_median_weight(e["items"])

    # ---- publish only entries seen twice, or long enough, or heading-sized
    solid = [e for e in entries if len(e["items"]) >= MIN_ENTRY_OCCURRENCES
             or e["chars"] >= MIN_ENTRY_CHARS or e["size"] >= HEADING_PT]
    if solid:
        entries = solid
        items = [it for it in items if it["entry"] in entries]

    # ---- body
    cand = [e for e in entries if 13 <= e["size"] <= 20 and e["weight"] <= 500] or \
        [e for e in entries if 13 <= e["size"] <= 20]
    pool = cand if cand else entries
    if cand:
        body = max(cand, key=lambda e: e["chars"])
    else:
        body = max(entries, key=lambda e: len(e["items"]))
    body_size, body_weight = body["median_size"], body["weight"]

    # ---- line height: link consecutive lines of the same style per screen
    gaps = {id(e): [] for e in entries}
    blocks = {id(e): [] for e in entries}
    for s in screens:
        its = sorted([it for it in items if it["screen"] is s],
                     key=lambda it: it["line"].baseline_y)
        succ = {}
        taken = set()
        for i, a in enumerate(its):
            la = a["line"]
            size_px = la.size_pt * s.scale
            best = None
            for j in range(i + 1, len(its)):
                b = its[j]
                lb = b["line"]
                gap = lb.baseline_y - la.baseline_y
                if gap > 2.0 * size_px:
                    break
                if gap < 1.0 * size_px or j in taken:
                    continue
                if b["entry"] is not a["entry"]:
                    continue
                if abs(lb.left_x - la.left_x) > 2.0 * s.scale:
                    continue
                if np.linalg.norm(_rgb(la.fg) - _rgb(lb.fg)) > 48:
                    continue
                if best is None or gap < best[0]:
                    best = (gap, j)
            if best:
                succ[i] = best[1]
                taken.add(best[1])
        starts = [i for i in range(len(its)) if i in succ and i not in taken]
        for i in starts:
            chain = [i]
            while chain[-1] in succ:
                chain.append(succ[chain[-1]])
            blk = [its[k]["line"] for k in chain]
            g = [(blk[k + 1].baseline_y - blk[k].baseline_y) / s.scale for k in range(len(blk) - 1)]
            ent = its[i]["entry"]
            gaps[id(ent)].append(float(np.median(g)))
            blocks[id(ent)].append(blk)

    # ---- build scale entries
    entries.sort(key=lambda e: (-e["size"], -e["chars"]))
    bases = [("body" if e is body else _role(e["median_size"], body_size, e["weight"], body_weight))
             for e in entries]
    names = _unique_roles(bases)
    out = []
    for e, role in zip(entries, names):
        lines = [x["line"] for x in e["items"]]
        files = {l.file for l in lines}
        conf = float(np.mean([l.score for l in lines])) * float(
            np.mean([by_file[f].scale_confidence for f in files]))
        srcs = [source(l.file, *l.box) for l in lines]
        if gaps[id(e)]:
            bl = blocks[id(e)]
            lh = measured(round(float(np.median(gaps[id(e)])), 1), "pt",
                          [source(b[0].file, *_union_box(b)) for b in bl],
                          len(bl), len({b[0].file for b in bl}), conf)
        else:
            lh = not_measured("no multi-line text block")
        colors = Counter(l.fg for l in lines)
        sample = max(lines, key=lambda l: len(l.text)).text
        out.append({
            "role": role,
            "size_pt": measured(e["size"], "pt", srcs, len(lines), len(files), conf),
            "weight": measured(e["weight"], "weight", srcs, len(lines), len(files),
                               conf * 0.8, status="estimated"),
            "line_height_pt": lh,
            "chars": e["chars"],
            "color": colors.most_common(1)[0][0],
            "sample": sample,
            "nearest_platform_style": _nearest_style(platform, e["median_size"], e["weight"]),
        })
    return {"font_family": font, "scale": out}


def _ring_texture(ln, seg, boxes, scale):
    """Share of non-flat pixels (0..1) on a ring 3-6 pt around the line, None if unknown.

    The segmentation's `busy` mask also lights up on paragraphs (text strokes are
    non-flat too), so the centre test is confirmed on a ring 3-6 pt around the line,
    ignoring the other text lines: on a flat background that ring is flat, on a photo it
    is textured.
    """
    busy, flat = seg.busy, seg.flat
    H, W = busy.shape
    x, y, w, h = ln.box
    cx, cy = int(x + w / 2.0), int(y + h / 2.0)
    if not (0 <= cy < H and 0 <= cx < W and busy[cy, cx]):
        return 0.0
    if flat is None:
        return None
    near, far = max(2, int(round(3 * scale))), max(4, int(round(6 * scale)))
    x0, y0 = max(0, int(x) - far), max(0, int(y) - far)
    x1, y1 = min(W, int(x + w) + far), min(H, int(y + h) + far)
    ring = np.ones((y1 - y0, x1 - x0), dtype=bool)
    ix0, iy0 = max(0, int(x) - near - x0), max(0, int(y) - near - y0)
    ix1, iy1 = min(x1 - x0, int(x + w) + near - x0), min(y1 - y0, int(y + h) + near - y0)
    ring[iy0:iy1, ix0:ix1] = False
    for (bx, by, bw, bh) in boxes:  # other text lines are not texture
        ring[max(0, int(by) - near - y0):max(0, int(by + bh) + near - y0),
             max(0, int(bx) - near - x0):max(0, int(bx + bw) + near - x0)] = False
    if ring.sum() < 20:
        return None
    return float((~flat[y0:y1, x0:x1])[ring].mean())


def _on_photo(ln, seg, boxes, scale):
    tex = _ring_texture(ln, seg, boxes, scale)
    if tex is None:
        return True
    return tex > PHOTO_RING_TEXTURE


def ui_lines(screen, lines) -> list:
    """Keep only the lines that are UI text (to run BEFORE colors / typography / spacing).

    Drops the lines whose centre lies in a busy zone (photo, texture: text drawn on a
    picture is content, not design), the lines with an OCR score below MIN_UI_SCORE and
    those smaller than MIN_UI_SIZE_PT (OCR noise, legal fine print, icon glyphs).
    """
    seg = segment(screen)
    lines = list(lines)
    out = []
    for ln in lines:
        if ln.score < MIN_UI_SCORE or ln.size_pt < MIN_UI_SIZE_PT:
            continue
        if ln.bg_share < MIN_BG_SHARE:  # not sitting on a flat color: artwork / photo text
            continue
        if seg.busy is not None:
            others = [o.box for o in lines if o is not ln]
            if _on_photo(ln, seg, others, float(screen.scale)):
                continue
        out.append(ln)
    return out
