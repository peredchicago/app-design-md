"""Shadows: CSS-like drop shadows (box-shadow) around detected surfaces.

For each surface (a refined flat shape from `spacing`), the colour is profiled outward from every
straight side. A CSS shadow is the surface box grown by `spread`, shifted by (x, y) and blurred by a
Gaussian of sigma = blur / 2, composited in gamma-encoded sRGB, so along the normal of a side the
darkening of the background is  z(d) = A * Phi((e - d) / sigma)  with e = spread +- offset.
sigma and A are shared by all sides of a surface, e is per side: that gives blur, spread, the
offsets (needs two opposite free sides) and the opacity / colour. Surfaces that agree on all of
them form a shadow level (>= 2 members).

Weak evidence is not a shadow: surfaces on a sheet or any non-page background, hard edges (borders),
photo surroundings, textures, light halos and ramps that are not a clean Gaussian are rejected with a
reason (counted in `rejected`). Bars (full-width nav / tab bars) are not surfaces in `spacing`
(`_build_ctx` drops them), so their shadows are not measured here.

All lengths are in points (px / scale); `pipeline._px_units` relabels them for web captures.
"""
import math

import numpy as np

from .measure import measured, not_measured
from .spacing import _build_ctx, _conf

MAX_REACH_PT = 48.0         # how far from a side the profile is read
MIN_REACH_PT = 4.0          # a side with less free room is not usable
MIN_SEG_PX = 8              # samples along the edge
SIGMA_MIN_PT, SIGMA_MAX_PT = 0.5, 24.0
SIGMA_SHARP_PT = 1.0        # below: a border / hairline / hard edge
MIN_R2 = 0.95
E_MAX_PT = 24.0
SKIP_PX = 1.0               # skip the anti-alias ring
HAIR_EDGE_PX = 2.0          # a hairline closer than this to the edge is not an obstacle
MARGIN_SIGMAS = 2.5         # the straight segment must keep 2.5 sigma of shape beyond each end
Y_W = np.array([0.2126, 0.7152, 0.0722])

# agreement windows between surfaces of one level
TOL_BLUR, TOL_ALPHA, TOL_SPREAD, TOL_OFFSET = 2.0, 0.06, 1.5, 1.0

R_SHARP = "edge too sharp (border or hairline, not a shadow)"
R_WIDE = "falloff wider than measurable"
R_SMOOTH = "not a smooth falloff"
R_WEAK = "falloff too weak"
R_SMALL = "surface too small for its blur"
R_PAIR = "fewer than two opposite sides free"
R_NOFALL = "no falloff around surfaces"
R_BG = "background not uniform"
R_SIDES = "sides disagree"
R_SINGLE = "single surface, no agreement"


# ---------------------------------------------------------------- math

_P = 0.3275911
_A = (0.254829592, -0.284496736, 1.421413741, -1.453152027, 1.061405429)


def _phi(u):
    """Standard normal CDF (erf: Abramowitz-Stegun 7.1.26, |err| < 1.5e-7), vectorized."""
    x = np.abs(u) / math.sqrt(2.0)
    t = 1.0 / (1.0 + _P * x)
    poly = t * (_A[0] + t * (_A[1] + t * (_A[2] + t * (_A[3] + t * _A[4]))))
    erf = 1.0 - poly * np.exp(-x * x)
    return 0.5 * (1.0 + np.where(u < 0, -erf, erf))


def _lum(rgb):
    return np.asarray(rgb, np.float64) @ Y_W


def _fit_sigma(sides, sigma, estep):
    """Best shared amplitude and per-side edge position for one sigma.
    sides: list of (d_pt, z). Returns (rss, A, [e per side])."""
    e = np.arange(-3.0 * sigma, E_MAX_PT + 1e-9, estep)
    zm, mm, zz = [], [], []
    for d, z in sides:
        m = _phi((e[:, None] - d[None, :]) / sigma)
        zm.append(m @ z)
        mm.append((m * m).sum(axis=1))
        zz.append(float(z @ z))
    k0 = int(np.argmax(zz))
    ok = mm[k0] > 1e-9
    rss0 = np.where(ok, zz[k0] - zm[k0] ** 2 / np.maximum(mm[k0], 1e-9), np.inf)
    i0 = int(np.argmin(rss0))
    amp = float(zm[k0][i0] / mm[k0][i0]) if ok[i0] else 0.0
    idx = [0] * len(sides)
    for _ in range(40):     # coordinate descent (slow along the A / e valley on noisy data)
        prev = list(idx)
        for k in range(len(sides)):
            idx[k] = int(np.argmin(-2.0 * amp * zm[k] + amp * amp * mm[k]))
        if idx == prev:
            break
        num = sum(zm[k][idx[k]] for k in range(len(sides)))
        den = sum(mm[k][idx[k]] for k in range(len(sides)))
        amp = float(num / den) if den > 1e-9 else 0.0
    rss = sum(zz[k] - 2.0 * amp * zm[k][idx[k]] + amp * amp * mm[k][idx[k]] for k in range(len(sides)))
    return float(rss), amp, [float(e[i]) for i in idx]


def _fit(sides):
    """Search sigma (coarse geometric grid, then refinement). Returns dict or None."""
    grid = np.geomspace(SIGMA_MIN_PT, SIGMA_MAX_PT, 30)
    res = [_fit_sigma(sides, s, 0.33) for s in grid]
    bi = int(np.argmin([r[0] for r in res]))
    lo, hi = grid[max(0, bi - 1)], grid[min(len(grid) - 1, bi + 1)]
    fine = np.geomspace(lo, hi, 15)
    fres = [_fit_sigma(sides, s, 0.17) for s in fine]
    fi = int(np.argmin([r[0] for r in fres]))
    rss, amp, es = fres[fi]
    return {"sigma": float(fine[fi]), "rss": rss, "A": amp, "e": es,
            "at_top": bi == len(grid) - 1}


# ---------------------------------------------------------------- sides

class _Side:
    pass


def _outward(arr, name, first, n, p0, p1):
    """arr[k, pos]: samples ordered outward (k = 0 nearest), pos along the edge p0..p1 inclusive."""
    k = np.arange(n)
    if name == "top":
        return arr[first - k][:, p0:p1 + 1]
    if name == "bottom":
        return arr[first + k][:, p0:p1 + 1]
    if name == "left":
        return np.swapaxes(arr[p0:p1 + 1][:, first - k], 0, 1)
    return np.swapaxes(arr[p0:p1 + 1][:, first + k], 0, 1)


def _side(c, s, name, obstacles):
    """Profile of one side of surface s, or None when the side is not usable."""
    sc = c.scale
    horiz = name in ("top", "bottom")
    a0, a1 = (s.x0, s.x1) if horiz else (s.y0, s.y1)
    edge = {"top": s.y0, "bottom": s.y1, "left": s.x0, "right": s.x1}[name]
    length = a1 - a0
    r = s.r_px or 0.0
    lo, hi = max(a0 + length / 4.0, a0 + r), min(a1 - length / 4.0, a1 - r)
    p0, p1 = int(math.ceil(lo - 0.5)), int(math.floor(hi - 0.5))
    lim = c.W if horiz else c.H            # along-edge extent
    p0, p1 = max(p0, 0), min(p1, lim - 1)
    if p1 - p0 + 1 < MIN_SEG_PX:
        return None
    # distance of the sample k: first sample is the first pixel centre >= SKIP_PX from the edge
    if name in ("top", "left"):
        first = int(math.floor(edge - 0.5 - SKIP_PX))
        dist0 = edge - (first + 0.5)
        room = first + 1                    # pixels available outward
    else:
        first = int(math.ceil(edge + SKIP_PX - 0.5))
        dist0 = first + 0.5 - edge
        room = (c.H if horiz else c.W) - first
    if room < 1:
        return None
    reach = MAX_REACH_PT * sc
    # obstacles: gap from the edge to their near side over the span
    for (ox0, oy0, ox1, oy1, share, hair) in obstacles:
        if horiz:
            if not (ox0 < p1 + 1 and ox1 > p0):
                continue
            near, far = (oy1, oy0) if name == "top" else (oy0, oy1)
            inside = (oy0 >= edge) if name == "top" else (oy1 <= edge)
            gap = (edge - near) if name == "top" else (near - edge)
        else:
            if not (oy0 < p1 + 1 and oy1 > p0):
                continue
            inside = (ox0 >= edge) if name == "left" else (ox1 <= edge)
            gap = (edge - ox1) if name == "left" else (ox0 - edge)
        if inside or (hair and gap < HAIR_EDGE_PX):
            continue    # (a hairline hugging the edge is the edge's own ringing / anti-alias line)
        reach = min(reach, max(0.0, gap) * share)
    n = int(math.floor((reach - dist0) / 1.0)) + 1 if reach >= dist0 else 0
    n = min(n, room)
    if n < 1:
        return None
    busy = _outward(c.seg.busy, name, first, n, p0, p1).any(axis=1)
    if busy.any():
        n = int(np.argmax(busy))
    if n < 1:
        return None
    d_px = dist0 + np.arange(n)
    if d_px[-1] < MIN_REACH_PT * sc:
        return None
    rgb = _outward(c.screen.rgb, name, first, n, p0, p1).astype(np.float64)   # (n, span, 3)
    sd = _Side()
    sd.name, sd.d = name, d_px / sc
    sd.prof = rgb.mean(axis=1)
    sd.lum = rgb @ Y_W                                                          # (n, span)
    sd.reach = float(d_px[-1] / sc)
    sd.length_pt = length / sc
    return sd


def _obstacles(c, s):
    out = []
    for l in c.lines_all:
        x, y, w, h = l.box
        out.append((x - 2, y - 2, x + w + 2, y + h + 2, 1.0, False))
    for h in c.hairlines:
        out.append((h.x0, h.y, h.x1, h.y + h.thickness, 1.0, True))
    for o in c.shapes:
        if o is not s:
            out.append((o.x0, o.y0, o.x1, o.y1, 0.5, False))   # it may cast its own shadow: half the gap
    return out


# ---------------------------------------------------------------- one surface

def _analyze_surface(c, s):
    """(params dict, None) or (None, reason)."""
    sc, merge = c.scale, c.merge
    obstacles = _obstacles(c, s)
    sides = {}
    for name in ("top", "bottom", "left", "right"):
        sd = _side(c, s, name, obstacles)
        if sd is not None:
            sides[name] = sd

    def pairs(ss):
        return ("left" in ss and "right" in ss) or ("top" in ss and "bottom" in ss)

    if not pairs(sides):
        return None, R_PAIR
    b = np.array(c.bg, np.float64)
    yb = float(_lum(b))
    if not any(yb - float(_lum(sd.prof[0])) >= merge for sd in sides.values()):
        return None, R_NOFALL
    # shortcut: surfaces sitting on a sheet / any colour other than the page background are not
    # measured: the far end of the profile must be the page background, uniform along the edge.
    far = max(sides.values(), key=lambda sd: sd.reach)
    kf = far.d > far.reach - 2.0
    fprof = far.prof[kf].mean(axis=0)
    if np.abs(fprof - b).max() > merge or float(far.lum[kf].mean(axis=0).std()) > merge:
        return None, R_BG

    use = dict(sides)
    for _ in range(4):
        data = [(sd.d, yb - sd.prof @ Y_W) for sd in use.values()]
        fit = _fit(data)
        sigma = fit["sigma"]
        if sigma < SIGMA_SHARP_PT:
            return None, R_SHARP
        if fit["at_top"] or sigma >= SIGMA_MAX_PT * 0.97:
            return None, R_WIDE
        small = [k for k, sd in use.items() if sd.length_pt / 4.0 < MARGIN_SIGMAS * sigma]
        if not small:
            break
        for k in small:
            del use[k]
        if not pairs(use):
            return None, R_SMALL
    else:
        return None, R_SMALL
    names = list(use)
    n = sum(len(sd.d) for sd in use.values())
    resid = np.concatenate([z - fit["A"] * _phi((e - d) / sigma)
                            for (d, z), e in zip(data, fit["e"])])
    zall = np.concatenate([z for _, z in data])
    tss = float(((zall - zall.mean()) ** 2).sum())
    r2 = 1.0 - fit["rss"] / tss if tss > 0 else 0.0
    if r2 < MIN_R2:
        return None, R_SMOOTH
    rms = math.sqrt(fit["rss"] / n)
    peak = max(fit["A"] * float(_phi(e / sigma)) for e in fit["e"])
    if peak < max(merge, 4.0 * rms):
        return None, R_WEAK
    if float(zall.min()) < -max(merge, 3.0 * float(resid.std())):
        return None, R_SMOOTH

    e = dict(zip(names, fit["e"]))
    lr = "left" in e and "right" in e
    tb = "top" in e and "bottom" in e
    s_lr = (e["left"] + e["right"]) / 2.0 if lr else None
    s_tb = (e["top"] + e["bottom"]) / 2.0 if tb else None
    if lr and tb and abs(s_lr - s_tb) > max(1.0, 0.5 * sigma):
        return None, R_SIDES
    spread = float(np.mean([v for v in (s_lr, s_tb) if v is not None]))
    ox = (e["right"] - e["left"]) / 2.0 if lr else None
    oy = (e["bottom"] - e["top"]) / 2.0 if tb else None

    # per-channel amplitude on the fitted basis
    num = np.zeros(3)
    den = 0.0
    for k in names:
        m = _phi((e[k] - use[k].d) / sigma)
        num += m @ (b - use[k].prof)
        den += float(m @ m)
    v = num / den                                  # darkening per channel (8-bit levels)
    bb = float((b * b).sum())
    if bb <= 0:
        return None, R_SMOOTH
    a = float((v * b).sum() / bb)
    color = (0, 0, 0)
    if np.abs(v - a * b).max() > merge:
        # chromatic shadow: the least opaque colour that reproduces the darkening
        cand = [(v[i] / b[i]) if v[i] > 0 else (-v[i] / (255.0 - b[i])) if b[i] < 255 else 0.0
                for i in range(3) if 0 < b[i] < 255]
        a = max(cand) if cand else 0.0
        if a > 0:
            color = tuple(int(round(min(255.0, max(0.0, b[i] - v[i] / a)))) for i in range(3))
    if not (0.0 < a <= 1.0):
        return None, R_SMOOTH
    return {"blur": 2.0 * sigma, "spread": spread, "ox": ox, "oy": oy, "alpha": a,
            "color": color, "r2": r2, "shape": s}, None


# ---------------------------------------------------------------- grouping

def _agree(p, q):
    if abs(p["blur"] - q["blur"]) > TOL_BLUR or abs(p["alpha"] - q["alpha"]) > TOL_ALPHA:
        return False
    if abs(p["spread"] - q["spread"]) > TOL_SPREAD:
        return False
    for k in ("ox", "oy"):
        if p[k] is not None and q[k] is not None and abs(p[k] - q[k]) > TOL_OFFSET:
            return False
    return True


def _groups(items):
    rem = list(items)
    out = []
    while rem:
        best = None
        for c in rem:
            mem = [o for o in rem if o is c or _agree(c, o)]
            sc = (len(mem), -sum(abs(o["blur"] - c["blur"]) for o in mem))
            if best is None or sc > best[0]:
                best = (sc, mem)
        mem = best[1]
        out.append(mem)
        ids = {id(o) for o in mem}
        rem = [o for o in rem if id(o) not in ids]
    return out


def _hex(rgb):
    return "#%02X%02X%02X" % tuple(int(v) for v in rgb)


def _level(mem, checked):
    files = {m["shape"].file for m in mem}
    srcs = []
    for m in mem:
        sr = m["shape"].src()
        if sr not in srcs:
            srcs.append(sr)
    n = len(mem)
    conf = round(_conf(n, checked) * float(np.median([m["r2"] for m in mem])), 2)

    def stat(key, nd, unit):
        vals = [m[key] for m in mem if m[key] is not None]
        med = float(np.median(vals))
        return measured(round(med, nd), unit, srcs, n, len(files), conf,
                        uncertainty=round(float(np.std(vals)), 2), raw=round(med, 3))

    def offset(key, need):
        if all(m[key] is None for m in mem):
            return not_measured("needs both %s sides free" % need)
        return stat(key, 1, "pt")

    cols = np.array([m["color"] for m in mem], np.float64)
    med = np.median(cols, axis=0)
    color = measured(_hex(np.round(med)), "hex", srcs, n, len(files), conf,
                     uncertainty=round(float(cols.std(axis=0).max()), 1), raw=_hex(np.round(med)))
    return {
        "blur": stat("blur", 1, "pt"),
        "spread": stat("spread", 1, "pt"),
        "offset_x": offset("ox", "left and right"),
        "offset_y": offset("oy", "top and bottom"),
        "opacity": stat("alpha", 2, "alpha"),
        "color": color,
        "fit_r2": round(min(m["r2"] for m in mem), 3),
        "occurrences": n,
        "screens": len(files),
        "confidence": conf,
        "sources": srcs[:8],
        "model": "css box-shadow (Gaussian, sigma = blur / 2)",
    }


def analyze_shadows(screens, lines_by_screen) -> dict:
    checked = 0
    rejected = {}
    accepted = []
    for sc in screens:
        c = _build_ctx(sc, lines_by_screen.get(sc.file, []))
        edge = 1.5 * c.scale
        for s in c.shapes:
            if not s.refined:
                continue
            if s.x0 <= edge or s.y0 <= edge or s.x1 >= c.W - edge or s.y1 >= c.H - edge:
                continue
            checked += 1
            p, why = _analyze_surface(c, s)
            if p is None:
                rejected[why] = rejected.get(why, 0) + 1
            else:
                accepted.append(p)
    levels = []
    for mem in _groups(accepted):
        if len(mem) < 2:
            rejected[R_SINGLE] = rejected.get(R_SINGLE, 0) + len(mem)
            continue
        levels.append(mem)
    if not levels:
        reason = max(rejected, key=rejected.get) if rejected else "no surfaces to check"
        return {"value": None, "status": "not measured", "reason": reason,
                "checked": checked, "rejected": rejected}
    levels.sort(key=lambda mem: float(np.median([m["blur"] for m in mem])))
    out = []
    for i, mem in enumerate(levels, 1):
        lv = _level(mem, checked)
        lv["name"] = "level%d" % i
        out.append({"name": lv.pop("name"), **lv})
    return {"levels": out, "checked": checked, "rejected": rejected}
