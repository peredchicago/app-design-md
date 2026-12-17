"""Shared segmentation of a screen into flat color regions and hairlines.

Everything is done in RGB (max per-channel difference), not in DeltaE: white vs
#F7F7F7 is only DeltaE2000 ~1.6 but 8 levels apart in RGB.
"""
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np

from .colorutil import rgb_to_hex, rgb_to_lab


@dataclass
class Region:
    screen: str
    rgb: tuple
    hex: str
    box: tuple          # (x, y, w, h) px, real extent (flat bbox grown by half the flatness window)
    area: int           # number of flat pixels
    fill: float         # area / area of the un-grown bbox
    gradient: bool
    busy: bool
    cluster: int        # color id within the screen


@dataclass
class Hairline:
    screen: str
    y: int
    x0: int
    x1: int             # exclusive
    thickness: int
    hex: str


@dataclass
class Segmentation:
    screen: str
    background: str
    mode: str
    regions: list = field(default_factory=list)
    hairlines: list = field(default_factory=list)
    labels: np.ndarray = None
    busy: np.ndarray = None   # bool HxW, True inside photo-like (textured) zones
    flat: np.ndarray = None   # bool HxW, True where the local colour range is within tolerance


_CACHE = {}
_CACHE_MAX = 64


def is_jpeg(screen):
    return Path(screen.path).suffix.lower() in (".jpg", ".jpeg")


def tolerances(screen):
    """(flatness tol, color merge tol), max per-channel RGB difference."""
    return (6, 5) if is_jpeg(screen) else (3, 2)


def segment(screen):
    key = (id(screen), screen.path, screen.rgb.shape)
    hit = _CACHE.get(key)
    if hit is not None and hit[0] is screen:
        return hit[1]
    seg = _segment(screen)
    if len(_CACHE) >= _CACHE_MAX:
        _CACHE.pop(next(iter(_CACHE)))
    _CACHE[key] = (screen, seg)
    return seg


# ---------------------------------------------------------------- flatness

def _window(scale):
    k = int(round(1.5 * scale))
    if k % 2 == 0:
        k += 1
    return max(3, k)


def _range_map(rgb, k):
    """Per-pixel colour range (max channel) over the k x k window."""
    kern = np.ones((k, k), np.uint8)
    ext = cv2.dilate(rgb, kern).astype(np.int16) - cv2.erode(rgb, kern).astype(np.int16)
    return ext.max(axis=2)


def _flat_mask(rgb, k, tol):
    return _range_map(rgb, k) <= tol


SOFT_STEP_RATIO = 0.45  # a blur ramp: no single pixel step explains more than this share of the range
SOFT_STEP_SLACK = 1      # levels: 8-bit quantisation noise on the step of a shallow ramp
SOFT_RING_SHARE = 0.5   # share of non-flat ring pixels that are smooth for the region to be soft
SOFT_RING_MIN = 10


def _smooth_mask(rgb, rng, k, tol):
    """Pixels whose colour changes over the window without any sharp step (blur ramp, soft gradient)."""
    c = rgb.astype(np.int16)
    step = np.zeros(rng.shape, np.int16)
    step[:, :-1] = np.abs(c[:, 1:] - c[:, :-1]).max(axis=2)
    step[:-1, :] = np.maximum(step[:-1, :], np.abs(c[1:] - c[:-1]).max(axis=2))
    maxstep = cv2.dilate(step, np.ones((k, k), np.uint8))
    return (rng > tol) & (maxstep <= SOFT_STEP_RATIO * rng + SOFT_STEP_SLACK)


def _mark_soft(regions, labels, rng, smooth, k, tol):
    """A region ringed by smooth (blurred) pixels is a blurred zone: flag it as a soft gradient
    (every consumer skips gradient regions). A card with a drop shadow has a sharp edge inside the
    ring, so it is not flagged."""
    H, W = labels.shape
    m = k // 2 + 1
    kern = np.ones((2 * m + 1, 2 * m + 1), np.uint8)
    nonflat = rng > tol
    for i, r in enumerate(regions):
        if r.gradient or r.busy:
            continue
        x, y, w, h = r.box
        x0, y0 = max(0, int(x) - m), max(0, int(y) - m)
        x1, y1 = min(W, int(x + w) + m), min(H, int(y + h) + m)
        inside = labels[y0:y1, x0:x1] == i
        if not inside.any():
            continue
        ring = cv2.dilate(inside.astype(np.uint8), kern).astype(bool) & ~inside
        ring &= nonflat[y0:y1, x0:x1]
        n = int(ring.sum())
        if n >= SOFT_RING_MIN and smooth[y0:y1, x0:x1][ring].sum() >= SOFT_RING_SHARE * n:
            r.gradient = True


def _busy_mask(flat, scale):
    nonflat = (~flat).astype(np.float32)
    win = max(3, int(round(16 * scale)))
    dens = cv2.blur(nonflat, (win, win))
    busy = (dens > 0.6).astype(np.uint8)
    r = max(1, int(round(4 * scale)))
    busy = cv2.dilate(busy, np.ones((2 * r + 1, 2 * r + 1), np.uint8))
    return busy.astype(bool)


# ---------------------------------------------------------------- colors

def _group_colors(cols, counts, merge, max_colors=30000):
    """Greedy grouping by decreasing count. Returns group id per color (-1 = ignored)."""
    gid = np.full(len(cols), -1, np.int64)
    order = np.argsort(-counts, kind="stable")
    order = order[counts[order] >= 20][:max_colors]
    seeds = np.zeros((len(order), 3), np.int16)
    g = 0
    cols16 = cols.astype(np.int16)
    for u in order:
        c = cols16[u]
        if g:
            hit = np.flatnonzero(np.abs(seeds[:g] - c).max(axis=1) <= merge)
            if hit.size:
                gid[u] = hit[0]
                continue
        seeds[g] = c
        gid[u] = g
        g += 1
    return gid


def _lower_median(a):
    n = a.shape[0]
    return np.partition(a, n // 2, axis=0)[n // 2]


# ---------------------------------------------------------------- main

def _segment(screen):
    rgb = screen.rgb
    H, W = rgb.shape[:2]
    scale = float(screen.scale)
    tol, merge = tolerances(screen)
    k = _window(scale)

    rng = _range_map(rgb, k)
    flat = rng <= tol
    busy = _busy_mask(flat, scale)

    regions, labels = _regions(screen, rgb, flat, busy, k, scale, tol, merge)
    _mark_gradients(regions, labels, tol)
    _mark_soft(regions, labels, rng, _smooth_mask(rgb, rng, k, tol), k, tol)
    background = _background(rgb, scale, merge)
    L = float(rgb_to_lab(np.array(background[1], np.float64))[0])
    mode = "dark" if L < 50 else "light"
    hairlines = _hairlines(screen, rgb, scale, tol)
    return Segmentation(screen=screen.file, background=rgb_to_hex(background[1]), mode=mode,
                        regions=regions, hairlines=hairlines, labels=labels, busy=busy, flat=flat)


def _regions(screen, rgb, flat, busy, k, scale, tol, merge):
    H, W = flat.shape
    labels = np.full((H, W), -1, np.int32)
    fy, fx = np.nonzero(flat)
    if fy.size == 0:
        return [], labels
    px = rgb[fy, fx]
    packed = (px[:, 0].astype(np.uint32) << 16) | (px[:, 1].astype(np.uint32) << 8) | px[:, 2]
    uniq, inv, counts = np.unique(packed, return_inverse=True, return_counts=True)
    cols = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], axis=1).astype(np.uint8)
    gid_u = _group_colors(cols, counts, merge)
    gpix = gid_u[inv]
    ok = gpix >= 0
    fy, fx, px, gpix = fy[ok], fx[ok], px[ok], gpix[ok]
    if gpix.size == 0:
        return [], labels
    order = np.argsort(gpix, kind="stable")
    fy, fx, px, gpix = fy[order], fx[order], px[order], gpix[order]
    bounds = np.flatnonzero(np.diff(gpix)) + 1
    starts = np.concatenate([[0], bounds])
    ends = np.concatenate([bounds, [gpix.size]])

    min_area = max(4, int((2 * scale) ** 2))
    half = k // 2
    regions = []
    group_of = []
    for s, e in zip(starts, ends):
        ys, xs, pp = fy[s:e], fx[s:e], px[s:e]
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        mask = np.zeros((y1 - y0, x1 - x0), np.uint8)
        mask[ys - y0, xs - x0] = 1
        n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
        if n <= 1:
            continue
        areas = stats[:, cv2.CC_STAT_AREA]
        keep = np.flatnonzero(areas[1:] >= min_area) + 1
        if keep.size == 0:
            continue
        lut = np.full(n, -1, np.int32)
        vals = lab[ys - y0, xs - x0]
        o = np.argsort(vals, kind="stable")
        sv = vals[o]
        spp = pp[o]
        lo = np.searchsorted(sv, keep, side="left")
        hi = np.searchsorted(sv, keep, side="right")
        for c, a, b in zip(keep, lo, hi):
            med = _lower_median(spp[a:b])
            bx = int(stats[c, cv2.CC_STAT_LEFT]) + x0
            by = int(stats[c, cv2.CC_STAT_TOP]) + y0
            bw = int(stats[c, cv2.CC_STAT_WIDTH])
            bh = int(stats[c, cv2.CC_STAT_HEIGHT])
            gx0, gy0 = max(0, bx - half), max(0, by - half)
            gx1, gy1 = min(W, bx + bw + half), min(H, by + bh + half)
            rgbt = (int(med[0]), int(med[1]), int(med[2]))
            lut[c] = len(regions)
            regions.append(Region(screen=screen.file, rgb=rgbt, hex=rgb_to_hex(rgbt),
                                  box=(gx0, gy0, gx1 - gx0, gy1 - gy0),
                                  area=int(areas[c]), fill=float(areas[c]) / float(bw * bh),
                                  gradient=False, busy=False, cluster=0))
            group_of.append(int(gpix[s]))
        idx = lut[lab]
        sub = labels[y0:y1, x0:x1]
        m = idx >= 0
        sub[m] = idx[m]

    # busy: majority of the region's pixels inside a busy zone
    if regions:
        lv = labels[labels >= 0]
        bsum = np.bincount(lv, weights=busy[labels >= 0].astype(np.float64), minlength=len(regions))
        tot = np.bincount(lv, minlength=len(regions))
        for i, r in enumerate(regions):
            r.busy = bool(bsum[i] > 0.5 * max(1, tot[i]))
        # compact cluster ids by area
        carea = {}
        for r, g in zip(regions, group_of):
            carea[g] = carea.get(g, 0) + r.area
        remap = {g: i for i, g in enumerate(sorted(carea, key=lambda g: -carea[g]))}
        for r, g in zip(regions, group_of):
            r.cluster = remap[g]
    return regions, labels


GRADIENT_MIN_SPAN = 4  # x tol: color span of a group of touching regions to call it a gradient


def _mark_gradients(regions, labels, tol):
    n = len(regions)
    if n < 2:
        return
    a1, b1 = labels[:, :-1], labels[:, 1:]
    a2, b2 = labels[:-1, :], labels[1:, :]
    keys = []
    for a, b in ((a1, b1), (a2, b2)):
        m = (a >= 0) & (b >= 0) & (a != b)
        if m.any():
            keys.append(np.unique(a[m].astype(np.int64) * n + b[m]))
    if not keys:
        return
    keys = np.unique(np.concatenate(keys))
    ia, ib = keys // n, keys % n
    rgbs = np.array([r.rgb for r in regions], np.int16)
    clus = np.array([r.cluster for r in regions])
    close = np.abs(rgbs[ia] - rgbs[ib]).max(axis=1) <= 3 * tol
    sel = close & (clus[ia] != clus[ib])
    # Group the touching near-color regions; a group is a gradient only when its colors span a
    # wide range. A resampling fringe (a 1-2 px near-white strip along a white card edge, frequent
    # at @2x where the flatness window is small) only spans a few levels and must not erase the card.
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, j in zip(ia[sel], ib[sel]):
        parent[find(int(i))] = find(int(j))
    groups = {}
    for i in np.unique(np.concatenate([ia[sel], ib[sel]])):
        groups.setdefault(find(int(i)), []).append(int(i))
    for members in groups.values():
        cols = rgbs[members]
        if (cols.max(axis=0) - cols.min(axis=0)).max() > GRADIENT_MIN_SPAN * tol:
            for i in members:
                regions[i].gradient = True


def _background(rgb, scale, merge):
    H, W = rgb.shape[:2]
    m = max(1, int(round(4 * scale)))
    y0 = min(H - 1, int(round(50 * scale)))
    strips = np.concatenate([rgb[y0:, :m].reshape(-1, 3), rgb[y0:, W - m:].reshape(-1, 3)])
    if strips.shape[0] == 0:
        strips = rgb.reshape(-1, 3)
    packed = (strips[:, 0].astype(np.uint32) << 16) | (strips[:, 1].astype(np.uint32) << 8) | strips[:, 2]
    uniq, counts = np.unique(packed, return_counts=True)
    top = uniq[np.argmax(counts)]
    c = np.array([(top >> 16) & 255, (top >> 8) & 255, top & 255], np.int16)
    near = np.abs(strips.astype(np.int16) - c).max(axis=1) <= merge
    med = _lower_median(strips[near])
    return rgb_to_hex(med), (int(med[0]), int(med[1]), int(med[2]))


# ---------------------------------------------------------------- hairlines

def _runs(idx, gap):
    """Split sorted indices into runs allowing gaps <= gap. Returns list of (first, last)."""
    if idx.size == 0:
        return []
    cut = np.flatnonzero(np.diff(idx) > gap + 1)
    s = np.concatenate([[0], cut + 1])
    e = np.concatenate([cut, [idx.size - 1]])
    return [(int(idx[a]), int(idx[b])) for a, b in zip(s, e)]


def _cmax(a):
    return np.maximum(np.maximum(a[..., 0], a[..., 1]), a[..., 2])


def _hairlines(screen, rgb, scale, tol):
    H, W = rgb.shape[:2]
    tmax = max(2, int(round(scale)))
    R = rgb.astype(np.int16)
    cands = []  # (y, t, x0, x1, color)
    # cheap prefilter: rows contrasting with the row 2 px above over >= 30 % of the width
    d = cv2.absdiff(rgb[2:], rgb[:-2])
    d = np.maximum(np.maximum(d[..., 0], d[..., 1]), d[..., 2])
    upcnt = np.zeros(H, np.int64)
    upcnt[2:] = (d > 6).sum(axis=1)
    pre = np.flatnonzero(upcnt >= 0.3 * W)
    for t in range(1, tmax + 1):
        ys = pre[(pre >= 2) & (pre <= H - t - 2)]
        if ys.size == 0:
            continue
        L = R[ys]
        up = R[ys - 2]
        dn = R[ys + t + 1]
        ok = _cmax(np.abs(L - up)) > 6
        ok &= _cmax(np.abs(L - dn)) > 6
        for j in range(1, t):
            ok &= _cmax(np.abs(R[ys + j] - L)) <= tol
        lo = np.minimum(up, dn)
        hi = np.maximum(up, dn)
        step = _cmax(hi - lo)
        exc = _cmax(np.maximum(lo - L, L - hi))
        ok &= exc > np.maximum(3.0, 0.15 * step)
        rows = np.flatnonzero(ok.sum(axis=1) >= 0.3 * W)
        for r in rows:
            idx = np.flatnonzero(ok[r])
            segs = _runs(idx, 4)
            if not segs:
                continue
            a, b = max(segs, key=lambda s: s[1] - s[0])
            pix = L[r, a:b + 1][ok[r, a:b + 1]]
            med = np.median(pix, axis=0)
            dev = np.abs(L[r].astype(np.float64) - med).max(axis=1) <= 2 * tol
            idx2 = np.flatnonzero(ok[r] & dev)
            segs = _runs(idx2, 4)
            if not segs:
                continue
            a, b = max(segs, key=lambda s: s[1] - s[0])
            if b - a + 1 < 0.4 * W:
                continue
            pix = L[r, a:b + 1][ok[r, a:b + 1]]
            med = _lower_median(pix.astype(np.int16))
            cands.append((int(ys[r]), t, a, b + 1, tuple(int(v) for v in med)))
    cands.sort()
    groups = []
    for c in cands:
        y, t, x0, x1, col = c
        placed = False
        for g in groups:
            gy0, gy1 = g["y0"], g["y1"]
            if y <= gy1 + 1 and y + t - 1 >= gy0 - 1:
                ov = min(x1, g["x1"]) - max(x0, g["x0"])
                if ov >= 0.5 * min(x1 - x0, g["x1"] - g["x0"]) and \
                        max(abs(a - b) for a, b in zip(col, g["col"])) <= 2 * tol:
                    g["y0"], g["y1"] = min(gy0, y), max(gy1, y + t - 1)
                    if x1 - x0 > g["x1"] - g["x0"]:
                        g["x0"], g["x1"], g["col"] = x0, x1, col
                    placed = True
                    break
        if not placed:
            groups.append({"y0": y, "y1": y + t - 1, "x0": x0, "x1": x1, "col": col})
    out = []
    for g in groups:
        th = g["y1"] - g["y0"] + 1
        if th > tmax:
            continue
        out.append(Hairline(screen=screen.file, y=int(g["y0"]), x0=int(g["x0"]), x1=int(g["x1"]),
                            thickness=int(th), hex=rgb_to_hex(g["col"])))
    out.sort(key=lambda h: h.y)
    return out
