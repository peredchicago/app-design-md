"""Spacing: margins, paddings, gutters, radii, system bars, touch targets, grid.

Everything is derived from the shared segmentation (`regions.segment`): flat color
regions become "shapes" (cards, buttons...), hairlines become separators / bar edges.
Shape edges and corner radii are re-measured on an anti-aliased coverage map
(projection of each pixel on the neighbourhood-colour -> shape-colour axis), so they
are sub-pixel and survive JPEG compression.

All values are in points (px / scale), rounded to 0.5 (`raw` keeps the measure).
"""
import math
import re
from dataclasses import dataclass

import cv2
import numpy as np

from .colorutil import hex_to_rgb
from .measure import measured, not_measured, source
from .regions import segment, tolerances
from .typography import status_lines

# (width_pt, height_pt) -> status bar height (pt), iOS
STATUS_BAR_IOS = {
    (375, 667): 20, (414, 736): 20, (375, 812): 44, (414, 896): 48, (390, 844): 47,
    (428, 926): 47, (393, 852): 59, (430, 932): 59, (402, 874): 62, (440, 956): 62,
}
STATUS_BAR_ANDROID = 24
HOME_INDICATOR_PT = 34
MIN_TOUCH = {"ios": 44.0, "android": 48.0, "web": 44.0}
MIN_TOUCH_SOURCE = {"ios": "Apple HIG", "android": "Material", "web": "WCAG 2.5.5"}
CONFIRM_CONF = 0.8                  # radius confirmed: >= RADIUS_MIN_OCC occurrences and this confidence
CLUSTER_TOL = 0.75  # pt, half-window of a "mode"
TIME_RE = re.compile(r"^\d{1,2}:\d{2}$")
# Other short status bar texts (battery %, network). A generic "any short line in the top zone"
# rule was tried first: on real web captures it fires on page headers ("Explore", "Open App", ...).
NAV_RANGE_PT = (32.0, 120.0)        # plausible navigation bar heights
TAB_RANGE_PT = (44.0, 100.0)        # plausible tab bar heights (home indicator included)
TAB_FLAT_SHARE = 0.6                # share of the band in one flat colour
TAB_MIN_GROUPS = 2                  # ink / icon groups spread across the band...
TAB_MIN_SPAN = 0.4                  # ...covering more than this share of the width
RADIUS_MIN_SIDE_PT = 12.0           # smaller shapes (chips, badges) are not measured for radii
GRID_MIN_SHARE = 2 / 3.0            # occurrence share of spacing values on the step to call it a grid
RADIUS_MIN_OCC = 2                  # a radius group needs this many shapes (or 3+ measured corners)

# ---------------------------------------------------------------- helpers

def _r05(v):
    return math.floor(v * 2 + 0.5) / 2.0


def _clusters(items, tol):
    """items: list of (value, source, file). Greedy windows of +-tol, biggest first."""
    rem = sorted(items, key=lambda o: o[0])
    out = []
    while rem:
        best = None
        for c in rem:
            mem = [o for o in rem if abs(o[0] - c[0]) <= tol]
            sc = (len(mem), -sum(abs(o[0] - c[0]) for o in mem))
            if best is None or sc > best[0]:
                best = (sc, mem)
        mem = best[1]
        out.append(mem)
        ids = {id(o) for o in mem}
        rem = [o for o in rem if id(o) not in ids]
    return out


def _conf(n, total):
    share = n / max(1, total)
    return min(0.95, 0.4 + 0.4 * min(1.0, n / 4.0) + 0.15 * share)


def _meas(mem, total, unit="pt", conf=None, rnd=_r05, **extra):
    vals = [o[0] for o in mem]
    raw = float(np.median(vals))
    srcs = []
    for o in mem:
        if o[1] is not None and o[1] not in srcs:
            srcs.append(o[1])
    files = {o[2] for o in mem}
    return measured(rnd(raw), unit, srcs, len(mem), len(files),
                    _conf(len(mem), total) if conf is None else conf,
                    raw=round(raw, 3), **extra)


def _mode(items, tol=CLUSTER_TOL, min_occ=1, **extra):
    if not items:
        return None
    cl = _clusters(items, tol)[0]
    if len(cl) < min_occ:
        return None
    return _meas(cl, len(items), **extra)


def _src(file, x0, y0, x1, y1):
    x0, y0 = math.floor(x0), math.floor(y0)
    return source(file, x0, y0, max(1, math.ceil(x1) - x0), max(1, math.ceil(y1) - y0))


def _union_src(file, a, b):
    return _src(file, min(a.x0, b.x0), min(a.y0, b.y0), max(a.x1, b.x1), max(a.y1, b.y1))


# ---------------------------------------------------------------- shapes

@dataclass
class _Shape:
    file: str
    x0: float   # px, refined edges (x1/y1 exclusive)
    y0: float
    x1: float
    y1: float
    region: object
    r_px: float = None
    kind: str = None
    ncorners: int = 0
    refined: bool = False   # edges re-measured on the coverage map (sub-pixel)

    @property
    def w(self):
        return self.x1 - self.x0

    @property
    def h(self):
        return self.y1 - self.y0

    def src(self):
        return _src(self.file, self.x0, self.y0, self.x1, self.y1)


def _cross_first(p, lo, hi):
    """Sub-pixel position (pixel edges) where profile p first reaches 0.5 in [lo, hi)."""
    for i in range(max(lo, 0), hi):
        if p[i] >= 0.5:
            if i == lo or p[i - 1] >= 0.5:
                return float(i)
            return i - 0.5 + (0.5 - p[i - 1]) / (p[i] - p[i - 1])
    return None


def _cross_last(p, lo, hi):
    """Sub-pixel position where profile p last reaches 0.5 in [lo, hi), seen from inside."""
    for i in range(hi - 1, lo - 1, -1):
        if p[i] >= 0.5:
            if i == hi - 1 or p[i + 1] >= 0.5:
                return float(i + 1)
            return i + 0.5 + (p[i] - 0.5) / (p[i] - p[i + 1])
    return None


def _analyze_shape(rgb, reg, scale, text_boxes=()):
    """Sub-pixel edges + corner radius of one flat region. Returns dict or None."""
    H, W = rgb.shape[:2]
    bx, by, bw, bh = (int(v) for v in reg.box)
    pad = max(4, int(round(3 * scale)))
    ring = max(2, int(round(scale)))
    m = pad + ring
    cx0, cy0 = max(0, bx - m), max(0, by - m)
    cx1, cy1 = min(W, bx + bw + m), min(H, by + bh + m)
    crop = rgb[cy0:cy1, cx0:cx1].astype(np.float64)
    ch, cw = crop.shape[:2]
    ys, xs = np.mgrid[cy0:cy1, cx0:cx1]
    dx = np.maximum(bx - xs, xs - (bx + bw - 1))
    dy = np.maximum(by - ys, ys - (by + bh - 1))
    dist = np.maximum(dx, dy)
    ringm = (dist >= pad) & (dist < pad + ring)
    if ringm.sum() < 20:
        return None
    nb = np.median(crop[ringm], axis=0)
    fc = np.array(reg.rgb, np.float64)
    dv = fc - nb
    dd = float(dv @ dv)
    if np.abs(dv).max() < 6:
        return None
    alpha = np.clip(((crop - nb) @ dv) / dd, -0.3, 1.3)

    b = (alpha >= 0.5).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(b, connectivity=8)
    if n <= 1:
        return None
    main = lab == (1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA])))
    # orthogonal hull: fills text holes and hairlines that reach the edge, keeps rounded corners
    # (computed on an opened mask: 1-2 px JPEG ringing specks must not drive the fill)
    mo = cv2.morphologyEx(main.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    Lm = np.logical_or.accumulate(mo, axis=1)
    Rm = np.logical_or.accumulate(mo[:, ::-1], axis=1)[:, ::-1]
    Um = np.logical_or.accumulate(mo, axis=0)
    Dm = np.logical_or.accumulate(mo[::-1], axis=0)[::-1]
    hull = mo | (Lm & Rm) | (Um & Dm)
    # holes: not-shape pixels inside the hull, text boxes, and outliers (hairlines, icons, text fringe)
    core = cv2.erode(hull.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    holes = (hull & ~main) | (core & (np.abs(alpha - 1.0) > 0.35))
    tm = int(round(2 * scale))
    for (tx, ty, tw, th) in text_boxes:
        a, z = max(0, int(tx) - tm - cx0), min(cw, int(tx + tw) + tm - cx0)
        u, d = max(0, int(ty) - tm - cy0), min(ch, int(ty + th) + tm - cy0)
        if z > a and d > u:
            holes[u:d, a:z] = True
    it = max(1, int(round(0.7 * scale)))
    hd = cv2.dilate(holes.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=it).astype(bool)
    af = alpha.copy()
    af[hull & (hd | holes)] = 1.0

    # --- sub-pixel edges: half-coverage crossing of the central row / column profiles
    ry = by + bh / 2.0 - cy0
    hb = max(1, int(0.05 * bh))
    r0, r1 = int(max(0, ry - hb)), int(min(ch, ry + hb + 1))
    px_ = np.median(af[r0:r1, :], axis=0)
    cxm = bx + bw / 2.0 - cx0
    wb = max(1, int(0.05 * bw))
    c0, c1 = int(max(0, cxm - wb)), int(min(cw, cxm + wb + 1))
    py_ = np.median(af[:, c0:c1], axis=1)
    ic, ir = int(cxm), int(ry)
    lo_x = max(0, bx - pad - cx0)
    hi_x = min(cw, bx + bw + pad - cx0)
    lo_y = max(0, by - pad - cy0)
    hi_y = min(ch, by + bh + pad - cy0)
    e_l = _cross_first(px_, lo_x, ic)
    e_r = _cross_last(px_, ic, hi_x)
    e_t = _cross_first(py_, lo_y, ir)
    e_b = _cross_last(py_, ir, hi_y)
    if None in (e_l, e_r, e_t, e_b):
        return None
    xl, xr, yt, yb = cx0 + e_l, cx0 + e_r, cy0 + e_t, cy0 + e_b
    if xr - xl < 4 or yb - yt < 4:
        return None

    # --- corner radii: missing area in the corner square beyond what the straight
    # edges explain (coverage model p_x * q_y), so edge blur / JPEG offsets cancel.
    w, h = xr - xl, yb - yt
    c = int(min(w, h) / 2)
    radii = []
    if c >= 3:
        mg = 3
        n = c + mg
        l0 = int(math.floor(e_l)) - mg
        r0_ = int(math.ceil(e_r)) + mg - n
        t0 = int(math.floor(e_t)) - mg
        b0 = int(math.ceil(e_b)) + mg - n
        raw = alpha
        for (sx, sy, left, top) in ((l0, t0, True, True), (r0_, t0, False, True),
                                    (l0, b0, True, False), (r0_, b0, False, False)):
            if sx < 0 or sy < 0 or sx + n > cw or sy + n > ch:
                continue
            D = float(np.sum(1 - af[sy:sy + n, sx:sx + n]))
            Dstraight = n * n - float(np.sum(px_[sx:sx + n])) * float(np.sum(py_[sy:sy + n]))
            A = D - Dstraight
            # pollution: strips just outside the two straight edges must have ~0 coverage
            strips = []
            if left:
                a, z = sx - pad, sx
            else:
                a, z = sx + n, sx + n + pad
            if z > a and a >= 0 and z <= cw:
                strips.append(raw[sy:sy + n, a:z])
            if top:
                a, z = sy - pad, sy
            else:
                a, z = sy + n, sy + n + pad
            if z > a and a >= 0 and z <= ch:
                strips.append(raw[a:z, sx:sx + n])
            polluted = False
            for st in strips:
                if st.size and float(np.mean(np.abs(st) > 0.4)) > 0.04:
                    polluted = True
            if polluted:
                continue
            radii.append(math.sqrt(max(A, 0.0) / (1 - math.pi / 4)))
    return {"x0": xl, "y0": yt, "x1": xr, "y1": yb,
            "r": float(np.median(radii)) if radii else None, "n": len(radii)}


# ---------------------------------------------------------------- per screen context

def _status_pt(screen, height_pt):
    if screen.platform == "android":
        return float(STATUS_BAR_ANDROID)
    for (w, h), v in STATUS_BAR_IOS.items():
        if abs(screen.width_pt - w) <= 1 and abs(height_pt - h) <= 1:
            return float(v)
    return None


class _Ctx:
    pass


def _build_ctx(screen, lines):
    seg = segment(screen)
    c = _Ctx()
    c.screen, c.seg, c.file = screen, seg, screen.file
    c.scale = float(screen.scale)
    c.H, c.W = screen.rgb.shape[:2]
    c.height_pt = c.H / c.scale
    c.lines_all = list(lines or [])
    # a web page capture has no system status bar: never infer one from text near the top
    st = status_lines(c.lines_all, c.scale)
    c.has_status = screen.platform != "web" and bool(st)
    row_bottom_pt = max((l.box[1] + l.box[3]) for l in st) / c.scale if st else 0.0
    h = _status_pt(screen, c.height_pt) if c.has_status else None
    c.status_row_pt = c.status_inferred_pt = None
    if h is not None and row_bottom_pt > h + 2.0:
        # the pixels contradict the height inferred from the device: do not report it
        c.status_pt, c.status_row_pt, c.status_inferred_pt = None, row_bottom_pt, h
    else:
        c.status_pt = h
    default_status = c.status_pt if c.status_pt is not None else (24.0 if screen.platform == "android" else 44.0)
    # without a status bar (web page capture) everything is measured from y = 0;
    # otherwise the exclusion zone always contains the whole status row
    c.top_pt = max(default_status, row_bottom_pt) if c.has_status else 0.0
    c.status_px = c.top_pt * c.scale
    c.bg = hex_to_rgb(seg.background)
    c.merge = tolerances(screen)[1]
    c.status_lines = [l for l in c.lines_all if l.box[1] + l.box[3] / 2.0 < c.status_px]
    c.lines = [l for l in c.lines_all if l.box[1] + l.box[3] / 2.0 >= c.status_px]
    c.hairlines = [h for h in seg.hairlines if h.y >= c.status_px - 2 * c.scale]

    sc = c.scale
    shapes = []
    edge = 2 * sc
    for r in seg.regions:
        if r.busy or r.gradient:
            continue
        x, y, w, h = r.box
        if max(abs(a - b) for a, b in zip(r.rgb, c.bg)) <= c.merge:
            continue
        if r.fill < 0.6 or min(w, h) < 24 * sc:
            continue
        if x <= edge and x + w >= c.W - edge:
            continue  # bar
        if y + h <= c.status_px:
            continue
        info = _analyze_shape(screen.rgb, r, sc, [l.box for l in c.lines_all])
        if info is None:
            s = _Shape(c.file, float(x), float(y), float(x + w), float(y + h), r)
        else:
            s = _Shape(c.file, info["x0"], info["y0"], info["x1"], info["y1"], r)
            s.refined = True
            if info["r"] is not None:
                s.r_px, s.ncorners = info["r"], info["n"]
        if s.x0 <= edge and s.x1 >= c.W - edge:
            continue
        if min(s.w, s.h) < 24 * sc:
            continue
        if s.r_px is not None:
            half = min(s.w, s.h) / 2.0
            if s.r_px >= 0.9 * half:
                s.kind, s.r_px = "pill", half
            elif s.r_px / sc < 1.0:
                s.kind = "square"
            else:
                s.kind = "rounded"
        shapes.append(s)
    # drop duplicate shapes (same box twice)
    uniq = []
    for s in sorted(shapes, key=lambda s: -s.region.area):
        if any(abs(s.x0 - u.x0) < 3 and abs(s.x1 - u.x1) < 3 and abs(s.y0 - u.y0) < 3 and abs(s.y1 - u.y1) < 3
               for u in uniq):
            continue
        uniq.append(s)
    c.shapes = sorted(uniq, key=lambda s: (s.y0, s.x0))
    return c


def _inside(line, s, tol=2):
    x, y, w, h = line.box
    return x >= s.x0 - tol and x + w <= s.x1 + tol and y >= s.y0 - tol and y + h <= s.y1 + tol


def _container(line, shapes):
    cands = [s for s in shapes if _inside(line, s)]
    return min(cands, key=lambda s: s.w * s.h) if cands else None


# ---------------------------------------------------------------- measures

def _margin(ctxs):
    items, tot = [], 0
    for c in ctxs:
        sc = c.scale
        for s in c.shapes:
            if s.w < 0.3 * c.W:
                continue
            for g in (s.x0 / sc, (c.W - s.x1) / sc):
                if 0 <= g <= c.W / sc / 4.0:
                    items.append((g, s.src(), c.file))
    m = _mode(items, min_occ=2)
    if m is not None:
        return m
    items = []
    for c in ctxs:
        for l in c.lines:
            if _container(l, c.shapes) is not None:
                continue
            try:
                bgc = hex_to_rgb(l.bg)
            except Exception:
                continue
            if max(abs(a - b) for a, b in zip(bgc, c.bg)) > 8:
                continue
            if l.left_x > 0.25 * c.W:  # centered or right-aligned text is not a margin
                continue
            items.append((l.left_x / c.scale, source(c.file, *[int(v) for v in l.box]), c.file))
    m = _mode(items)
    if m is None:
        return not_measured("no shapes or text lines to measure a horizontal margin")
    m["method"] = "text left edges on background"
    return m


def _card_padding(ctxs):
    items = []
    for c in ctxs:
        for l in c.lines:
            s = _container(l, c.shapes)
            if s is None:
                continue
            gap = l.left_x - s.x0
            if gap < 0 or gap > 0.3 * s.w:
                continue  # centred / far text is not padding
            items.append((gap / c.scale, s.src(), c.file))
    m = _mode(items)
    return m if m is not None else not_measured("no text inside a shape")


def _pairs(ctxs, horizontal):
    items = []
    for c in ctxs:
        sc = c.scale
        sh = c.shapes
        for i, a in enumerate(sh):
            for b in sh[i + 1:]:
                if horizontal:
                    ov = min(a.y1, b.y1) - max(a.y0, b.y0)
                    if ov < 0.5 * min(a.h, b.h):
                        continue
                    g = (max(a.x0, b.x0) - min(a.x1, b.x1)) / sc
                    lim = 40
                else:
                    ov = min(a.x1, b.x1) - max(a.x0, b.x0)
                    if ov < 0.5 * min(a.w, b.w):
                        continue
                    g = (max(a.y0, b.y0) - min(a.y1, b.y1)) / sc
                    lim = 64
                if 0 < g < lim:
                    items.append((g, _union_src(c.file, a, b), c.file))
    return items


def _radii(ctxs):
    by_kind = {"pill": [], "rounded": [], "square": []}
    total = 0
    for c in ctxs:
        edge = 1.5 * c.scale
        for s in c.shapes:
            if s.kind is None:
                continue
            if s.x0 <= edge or s.y0 <= edge or s.x1 >= c.W - edge or s.y1 >= c.H - edge:
                continue  # a shape touching the image edge has no corner there
            if min(s.w, s.h) / c.scale < RADIUS_MIN_SIDE_PT:
                continue
            total += 1
            by_kind[s.kind].append((s.r_px / c.scale if s.kind != "square" else 0.0, s.src(), c.file,
                                    s.ncorners))
    out = []
    for kind in ("rounded", "square"):
        for cl in _clusters(by_kind[kind], 1.5):
            # one lone shape is only trusted when most of its corners agree
            if len(cl) < RADIUS_MIN_OCC and sum(o[3] for o in cl) < 3:
                continue
            out.append(_meas(cl, total, kind=kind))
    out.sort(key=lambda m: (-m["occurrences"], m["value"]))
    # pill shapes (radius = half height) are one capsule shape, not numeric radii
    pills = by_kind["pill"]
    if pills and not (len(pills) < RADIUS_MIN_OCC and sum(o[3] for o in pills) < 3):
        halves = sorted({_meas(cl, len(pills))["value"] for cl in _clusters(pills, 1.5)})
        srcs = []
        for o in pills:
            if o[1] is not None and o[1] not in srcs:
                srcs.append(o[1])
        out.append(measured("full", "capsule", srcs, len(pills), len({o[2] for o in pills}),
                            _conf(len(pills), total), kind="pill", half_height_pt=halves))
    for m in out:
        # a value becomes a rule / exported token only when seen >= 2 times with confidence >= 0.8
        m["confirmed"] = bool(m["occurrences"] >= RADIUS_MIN_OCC and m["confidence"] >= CONFIRM_CONF)
    return out


def _list_rows(ctxs):
    """Consecutive gaps (pt) between stacked hairlines sharing x0/x1, with sources."""
    items = []
    for c in ctxs:
        sc = c.scale
        hs = c.hairlines
        used = set()
        for i, h in enumerate(hs):
            if i in used:
                continue
            grp = [j for j, g in enumerate(hs)
                   if abs(g.x0 - h.x0) <= 2 * sc and abs(g.x1 - h.x1) <= 2 * sc]
            used.update(grp)
            grp.sort(key=lambda j: hs[j].y)
            for a, b in zip(grp, grp[1:]):
                g = (hs[b].y - hs[a].y) / sc
                if 20 <= g <= 120:
                    x0, x1 = min(hs[a].x0, hs[b].x0), max(hs[a].x1, hs[b].x1)
                    items.append((g, _src(c.file, x0, hs[a].y, x1, hs[b].y + hs[b].thickness), c.file))
    return items


def _separator(ctxs):
    items = []
    for c in ctxs:
        for h in c.hairlines:
            items.append((h.thickness / c.scale, source(c.file, h.x0, h.y, h.x1 - h.x0, h.thickness), c.file))
    if not items:
        return not_measured("no hairline found")
    scale = ctxs[0].scale
    cl = _clusters(items, 0.5 / scale)[0]
    m = _meas(cl, len(items))
    m["px"] = round(float(np.median([o[0] * ctxs[0].scale for o in cl])), 2)
    return m


def _status_bar(ctxs):
    obs = []
    if ctxs and all(c.screen.platform == "web" for c in ctxs):
        return not_measured("not applicable: web page capture (no system status bar)")
    if not any(c.has_status for c in ctxs):
        return not_measured("no status bar in the capture")
    for c in ctxs:
        if c.status_pt is None:
            continue
        if c.status_lines:
            l = min(c.status_lines, key=lambda l: l.box[1])
            src = source(c.file, *[int(v) for v in l.box])
        else:
            src = source(c.file, 0, 0, c.W, int(c.status_pt * c.scale))
        obs.append((c.status_pt, src, c.file))
    if not obs:
        rows = [c.status_row_pt for c in ctxs if c.status_row_pt is not None]
        if rows:
            if any(c.screen.platform == "android" for c in ctxs if c.status_row_pt is not None):
                return not_measured(
                    "Android status bar height depends on the device (display cutout) and cannot "
                    "be read from an edge-to-edge capture: the status row reaches down to %.0f pt, "
                    "past the %d pt default" % (max(rows), STATUS_BAR_ANDROID))
            return not_measured(
                "unknown status bar height: the status row reaches down to %.0f pt, past the %d pt "
                "expected for this device size" % (max(rows), max(
                    c.status_inferred_pt for c in ctxs if c.status_row_pt is not None)))
        return not_measured("unknown device size, status bar height cannot be inferred")
    cl = _clusters(obs, 0.01)[0]
    m = _meas(cl, len(obs), conf=0.6)
    m["status"] = "inferred from device size"
    return m


def _nav_bar(ctxs):
    obs = []
    rejected = []
    lo, hi = NAV_RANGE_PT
    for c in ctxs:
        if c.has_status and c.status_pt is None:
            continue
        sc, W = c.scale, c.W
        cands = []  # by priority: (height pt, source, confidence)
        for h in sorted([h for h in c.hairlines if (h.x1 - h.x0) >= 0.9 * W and h.y < c.H / 4.0],
                        key=lambda h: h.y)[:1]:
            cands.append((h.y / sc - c.top_pt, _src(c.file, 0, 0, W, h.y + h.thickness), 0.6))
        regs = [r for r in c.seg.regions
                if not r.busy and r.box[0] <= 2 * sc and r.box[0] + r.box[2] >= W - 2 * sc
                and r.box[1] <= 2 * sc and r.box[3] <= 0.3 * c.H
                and max(abs(a - b) for a, b in zip(r.rgb, c.bg)) > c.merge]
        if regs:
            r = max(regs, key=lambda r: r.box[3])
            x, y, w, h = r.box
            cands.append(((y + h) / sc - c.top_pt, source(c.file, x, y, w, h), 0.5))
        for v, src, cf in cands:
            if lo <= v <= hi:
                obs.append((v, src, c.file, cf))
                break
            rejected.append(v)
    if not obs:
        if rejected:
            return not_measured("full-width edge found but its height (%s pt) is outside the plausible "
                                "navigation bar range %d-%d pt" % (
                                    ", ".join("%.0f" % v for v in rejected[:3]), lo, hi))
        return not_measured("no full-width hairline or bar region in the top quarter")
    cl = _clusters([o[:3] for o in obs], 0.75)[0]
    conf = min(o[3] for o in obs)
    return _meas(cl, len(obs), conf=conf)


def _tab_band_reason(c, y0):
    """None when the band under the bar edge looks like a tab bar, else why it does not."""
    rgb = c.screen.rgb
    y0 = int(min(max(y0, 0), c.H - 1))
    band = rgb[y0:].reshape(-1, 3)
    if band.shape[0] < 20:
        return "band under the edge is empty"
    packed = (band[:, 0].astype(np.uint32) << 16) | (band[:, 1].astype(np.uint32) << 8) | band[:, 2]
    uniq, counts = np.unique(packed, return_counts=True)
    top = uniq[np.argmax(counts)]
    dom = np.array([(top >> 16) & 255, (top >> 8) & 255, top & 255], np.int16)
    diff = np.abs(rgb[y0:].astype(np.int16) - dom).max(axis=2)
    flat_share = float((diff <= c.merge).mean())
    if flat_share < TAB_FLAT_SHARE:
        return "band under the edge is not a flat colour (%.0f %% in one colour)" % (100 * flat_share)
    ink = diff > 30
    cols = ink.sum(axis=0) >= 2
    idx = np.flatnonzero(cols)
    if idx.size == 0:
        return "no icon or label in the band under the edge"
    gap = int(round(12 * c.scale))
    cut = np.flatnonzero(np.diff(idx) > gap)
    starts = np.concatenate([[idx[0]], idx[cut + 1]])
    ends = np.concatenate([idx[cut], [idx[-1]]])
    span = (ends[-1] - starts[0]) / float(c.W)
    if len(starts) < TAB_MIN_GROUPS or span <= TAB_MIN_SPAN:
        return "band under the edge has %d ink group(s) spanning %.0f %% of the width " \
               "(a tab bar has >= %d across more than %.0f %%)" % (
                   len(starts), 100 * span, TAB_MIN_GROUPS, 100 * TAB_MIN_SPAN)
    return None


def _tab_bar(ctxs):
    obs = []
    reasons = []
    lo, hi = TAB_RANGE_PT
    for c in ctxs:
        sc, W, H = c.scale, c.W, c.H
        cand = [h for h in c.hairlines if (h.x1 - h.x0) >= 0.9 * W and h.y >= 0.8 * H]
        y = None
        if cand:
            h = max(cand, key=lambda h: h.y)
            y, src, cf, below = h.y, _src(c.file, 0, h.y, W, H), 0.8, h.y + h.thickness
        else:
            regs = [r for r in c.seg.regions
                    if not r.busy and r.box[0] <= 2 * sc and r.box[0] + r.box[2] >= W - 2 * sc
                    and r.box[1] + r.box[3] >= H - 2 * sc and r.box[3] <= 0.3 * H
                    and max(abs(a - b) for a, b in zip(r.rgb, c.bg)) > c.merge]
            if regs:
                r = max(regs, key=lambda r: r.box[3])
                y = r.box[1]
                src, cf, below = source(c.file, *r.box), 0.65, r.box[1]
        if y is None:
            continue
        height = (H - y) / sc
        if not (lo <= height <= hi):
            reasons.append("edge at %.0f pt from the bottom is outside the plausible tab bar range "
                           "%d-%d pt" % (height, lo, hi))
            continue
        why = _tab_band_reason(c, below)
        if why:
            reasons.append(why)
            continue
        obs.append((height, src, c.file, cf, c))
    if not obs:
        if reasons:
            return not_measured("not a tab bar: " + reasons[0])
        return not_measured("no full-width hairline or bar region in the bottom 20 %")
    cl = _clusters([o[:3] for o in obs], 0.75)[0]
    total = float(np.median([o[0] for o in cl]))
    c0 = obs[0][4]
    extra = {}
    if c0.screen.platform == "ios" and c0.height_pt >= 812:
        extra = {"includes_home_indicator": True, "content_height": _r05(total - HOME_INDICATOR_PT)}
    return _meas(cl, len(obs), conf=min(o[3] for o in obs), **extra)


def _touch_targets(ctxs, list_items):
    plat = ctxs[0].screen.platform if ctxs[0].screen.platform in MIN_TOUCH else "ios"
    minimum = MIN_TOUCH[plat]
    btn = []
    for c in ctxs:
        for s in c.shapes:
            hpt = s.h / c.scale
            if 28 <= hpt <= 64 and any(_inside(l, s) for l in c.lines):
                btn.append((hpt, s.src(), c.file))
    out = []
    total = len(btn) + len(list_items)
    for kind, items in (("button", btn), ("list_row", list_items)):
        for cl in _clusters(items, 1.0):
            if kind == "list_row" and len(cl) < 2:
                continue
            m = _meas(cl, total, kind=kind)
            m["meets_minimum"] = bool(m["value"] >= minimum)
            m["minimum"] = minimum
            m["minimum_source"] = MIN_TOUCH_SOURCE[plat]
            out.append(m)
    out.sort(key=lambda m: (m["kind"], -m["occurrences"]))
    return out


def _grid(ctxs, parts):
    # spacing values only (shape heights are content-driven); each weighs its occurrences
    vals, wts, srcs = [], [], []
    for m in parts:
        if m is not None and m.get("value") is not None:
            vals.append(m["value"])
            wts.append(max(1, int(m.get("occurrences") or 1)))
            srcs.extend(m["sources"][:1])
    if len(set(vals)) < 3:
        return not_measured("fewer than 3 distinct spacing values to detect a grid")
    pos = [(v, w) for v, w in zip(vals, wts) if v > 0]
    vals = [v for v, _ in pos]
    total = float(sum(w for _, w in pos))

    def share(step):
        return sum(w for v, w in pos if abs(v - step * round(v / step)) <= 0.5) / total

    s4, s8 = share(4), share(8)
    files = {c.file for c in ctxs}
    for step, s in ((8, s8), (4, s4)):
        if s >= GRID_MIN_SHARE:
            return measured(step, "pt", srcs, int(total), len(files), min(0.95, 0.4 + 0.5 * s),
                            share_on_grid=round(s, 2), values=[round(v, 2) for v in vals])
    return {"value": None, "status": "no grid detected", "share_on_4": round(s4, 2),
            "share_on_8": round(s8, 2), "values": [round(v, 2) for v in vals]}


# ---------------------------------------------------------------- entry point

def analyze_spacing(screens, lines_by_screen) -> dict:
    ctxs = [_build_ctx(s, (lines_by_screen or {}).get(s.file, [])) for s in screens]
    if not ctxs:
        nm = not_measured("no screens")
        return {k: (list(()) if k in ("radii", "touch_targets") else dict(nm))
                for k in ("margin_horizontal", "card_padding", "gutter", "stack_gap", "radii",
                          "list_row_height", "separator_thickness", "status_bar_height",
                          "nav_bar_height", "tab_bar_height", "touch_targets", "grid")}

    margin = _margin(ctxs)
    padding = _card_padding(ctxs)
    g = _mode(_pairs(ctxs, True))
    gutter = g if g is not None else not_measured("no side-by-side shapes")
    s = _mode(_pairs(ctxs, False))
    stack = s if s is not None else not_measured("no stacked shapes")
    radii = _radii(ctxs)

    list_items = _list_rows(ctxs)
    cls = [cl for cl in _clusters(list_items, 1.0) if len(cl) >= 2]
    row = _meas(cls[0], len(list_items)) if cls else not_measured("no stacked hairlines with equal spacing")
    sep = _separator(ctxs)
    status, nav, tab = _status_bar(ctxs), _nav_bar(ctxs), _tab_bar(ctxs)
    touch = _touch_targets(ctxs, [o for cl in cls for o in cl])
    grid = _grid(ctxs, [margin, padding, gutter, stack, row])
    return {
        "margin_horizontal": margin,
        "card_padding": padding,
        "gutter": gutter,
        "stack_gap": stack,
        "radii": radii,
        "list_row_height": row,
        "separator_thickness": sep,
        "status_bar_height": status,
        "nav_bar_height": nav,
        "tab_bar_height": tab,
        "touch_targets": touch,
        "grid": grid,
    }
