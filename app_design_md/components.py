"""Components: buttons, chips, text fields, cards and list rows, grouped into variants.

Built on the same per-screen context as spacing (`spacing._build_ctx`: refined shapes, UI text
lines, hairlines). Every kind and variant name is a generic *inference* (`"inferred": true`);
every number (fill, border, radius, height, padding, label) is measured and carries its sources.
Anything that cannot be measured is `not_measured(reason)`.

Not done here: navigation / bottom bars (already measured in `spacing`: nav_bar_height and
tab_bar_height are rendered in the Navigation subsection of DESIGN.md).
"""
import copy
import math
from collections import Counter

import numpy as np

from .colors import INK_MERGE, _chroma, _contrast
from .colorutil import hex_to_rgb, rgb_to_hex
from .measure import measured, not_measured, source
from .spacing import (CONFIRM_CONF, _build_ctx, _clusters, _conf, _container, _list_rows, _meas,
                      _r05)

KIND_ORDER = ["button", "chip", "text_field", "card", "list_row"]
FILL_TOL = 6            # max RGB channel difference: same fill
RADIUS_TOL_PT = 1.5     # same radius
HEIGHT_TOL_PT = 1.5     # same height
CONFIRM_OCC = 2
FILLED_CONTRAST = 3.0   # a neutral fill this far from the background is still a "filled" component
BORDER_SHARE = 0.6      # share of the band pixels that must differ from the fill on a side


def _num(m):
    v = m.get("value") if isinstance(m, dict) else m
    return None if isinstance(v, bool) or not isinstance(v, (int, float)) else float(v)


def _hex(rgb):
    return rgb_to_hex(tuple(int(round(v)) for v in rgb))


def _cdiff(a, b):
    return max(abs(float(x) - float(y)) for x, y in zip(a, b))


# ---------------------------------------------------------------- border

def _edge_samples(s, side, r):
    """(integer positions along the edge, inward offsets in px) on the straight part of the edge;
    on a pill's end caps, the central part with the circle's offset."""
    a, b = (s.x0, s.x1) if side in ("top", "bottom") else (s.y0, s.y1)
    r = float(r or 0.0)
    lo, hi = a + r, b - r
    if hi - lo >= 4:
        ps = np.arange(int(math.ceil(lo)), int(math.floor(hi)))
        return ps, np.zeros(len(ps))
    if r <= 0:
        return np.zeros(0, int), np.zeros(0)
    mid, half = (a + b) / 2.0, 0.5 * r
    ps = np.arange(int(math.ceil(mid - half)), int(math.floor(mid + half)))
    d = np.abs(ps + 0.5 - mid)
    return ps, r - np.sqrt(np.maximum(r * r - d * d, 0.0))


def _text_mask(c):
    m = getattr(c, "_text_mask", None)
    if m is None:
        m = np.zeros((c.H, c.W), bool)
        for l in c.lines_all:
            x, y, w, h = (int(v) for v in l.box)
            m[max(0, y - 2):y + h + 2, max(0, x - 2):x + w + 2] = True
        c._text_mask = m
    return m


def _layer_colors(c, s, side, depth):
    """Per layer (0 = first pixel fully inside the edge): (median rgb, pixel array) or None."""
    ps, offs = _edge_samples(s, side, s.r_px)
    if len(ps) == 0:
        return [None] * depth
    rgb, tm = c.screen.rgb, _text_mask(c)
    out = []
    for k in range(depth):
        if side == "top":
            rows, cols = np.ceil(s.y0 + offs).astype(int) + k, ps
        elif side == "bottom":
            rows, cols = np.floor(s.y1 - offs).astype(int) - 1 - k, ps
        elif side == "left":
            rows, cols = ps, np.ceil(s.x0 + offs).astype(int) + k
        else:
            rows, cols = ps, np.floor(s.x1 - offs).astype(int) - 1 - k
        ok = (rows >= 0) & (rows < c.H) & (cols >= 0) & (cols < c.W)
        rows, cols = rows[ok], cols[ok]
        keep = ~tm[rows, cols]
        pix = rgb[rows[keep], cols[keep]].astype(float)
        out.append((np.median(pix, axis=0), pix) if len(pix) >= 5 else None)
    return out


def _is_blend(col, fill, bg, tol):
    """The colour lies on the fill -> background segment: anti-aliasing, not a border."""
    v = bg - fill
    nv = float(v @ v)
    if nv < 1e-9:
        return False
    t = float((col - fill) @ v) / nv
    resid = float(np.max(np.abs(col - fill - t * v)))
    return -0.05 <= t <= 1.1 and resid <= tol + 1


def _border(c, s):
    """None, or (hex, thickness_pt): colour just inside the edge on >= 3 sides differs from the fill."""
    sc = c.scale
    fill = np.array(s.region.rgb, float)
    bg = np.array(c.bg, float)
    tol = c.merge
    band = max(1, int(round(sc)))
    depth = band + int(math.ceil(3 * sc))
    sides = []
    for side in ("top", "bottom", "left", "right"):
        layers = _layer_colors(c, s, side, depth)
        best = None
        for k in range(min(band, depth)):
            L = layers[k]
            if L is None:
                continue
            col, pix = L
            d = _cdiff(col, fill)
            share = float(np.mean(np.max(np.abs(pix - fill), axis=1) > tol))
            if d > tol and share >= BORDER_SHARE and not _is_blend(col, fill, bg, tol):
                if best is None or d > best[0]:
                    best = (d, col, k)
        if best is None:
            continue
        col = best[1]
        v = col - fill
        nv = float(v @ v)
        thick = 0.0
        for L in layers:
            if L is None:
                break
            cov = float(np.clip(((L[0] - fill) @ v) / nv, 0.0, 1.0))
            if cov < 0.25:
                break
            thick += cov
        sides.append((col, thick))
    if len(sides) < 3:
        return None
    col = np.median(np.array([x[0] for x in sides]), axis=0)
    px = float(np.median([x[1] for x in sides]))
    return _hex(col), max(0.5, _r05(px / sc))


# ---------------------------------------------------------------- per-shape records

class _Rec:
    pass


def _rows(lines):
    """Group text lines into visual rows (similar vertical centres)."""
    rows = []
    for l in sorted(lines, key=lambda l: l.box[1] + l.box[3] / 2.0):
        cy = l.box[1] + l.box[3] / 2.0
        if rows:
            r0 = rows[-1][0]
            c0 = r0.box[1] + r0.box[3] / 2.0
            if abs(cy - c0) <= 0.6 * max(l.box[3], r0.box[3]):
                rows[-1].append(l)
                continue
        rows.append([l])
    return rows


def _roles_for(colors, mode):
    colors = colors or {}
    return colors.get("roles_" + mode) or colors.get("roles") or {}


def _role_hex(roles, name):
    m = roles.get(name)
    v = m.get("value") if isinstance(m, dict) else None
    return v if isinstance(v, str) and v.startswith("#") and len(v) == 7 else None


def _classify(c, s, rec, roles):
    sc = c.scale
    hpt, wpt, Wpt = s.h / sc, s.w / sc, c.W / sc
    lines = rec.direct
    rows = _rows(lines)
    one_row = len(rows) == 1
    rec.rows = rows
    label = None
    if one_row:
        label = max(rows[0], key=lambda l: len(l.text.strip()))
    rec.label = label
    edge = 1.5 * sc
    if s.x0 <= edge or s.y0 <= edge or s.x1 >= c.W - edge or s.y1 >= c.H - edge:
        return None  # cut by the screenshot edge (bars, header blocks): not a whole component
    if s.kind == "pill" and hpt < 36 and one_row and wpt < 0.5 * Wpt:
        return "chip"
    if 32 <= hpt <= 60 and wpt >= 0.6 * Wpt and one_row and len(rows[0]) == 1:
        tp = _role_hex(roles, "text_primary")
        left_gap = label.box[0] - s.x0
        if tp and left_gap <= 0.25 * s.w:
            fill = hex_to_rgb(rec.hex)
            if _contrast(hex_to_rgb(label.fg), fill) <= 0.8 * _contrast(hex_to_rgb(tp), fill):
                return "text_field"
    if one_row and 28 <= hpt <= 60 and wpt < 0.95 * Wpt:
        return "button"
    if hpt >= 56 and wpt >= 0.4 * Wpt:
        return "card"
    return None


def _padding(c, s, rec):
    """(pt, None) measured, or (None, reason)."""
    sc = c.scale
    if rec.kind == "card":
        if not rec.direct:
            return None, "no text inside"
        left = min(l.box[0] for l in rec.direct)
        return (left - s.x0) / sc, None
    if rec.label is None:
        return None, "no single label line"
    row = rec.rows[0]
    left = min(l.box[0] for l in row)
    right = max(l.box[0] + l.box[2] for l in row)
    gl, gr = (left - s.x0) / sc, (s.x1 - right) / sc
    if abs(gl - gr) <= 2.0 and s.w / sc >= 0.8 * c.W / sc:
        return None, "full-width: label centred"
    return gl, None


def _records(ctxs, colors):
    recs = []
    for c in ctxs:
        roles = _roles_for(colors, c.seg.mode)
        sc = c.scale
        for s in c.shapes:
            rec = _Rec()
            rec.c, rec.s, rec.file = c, s, c.file
            rec.hex = s.region.hex
            rec.rgb = tuple(int(v) for v in s.region.rgb)
            rec.direct = [l for l in c.lines if _container(l, c.shapes) is s]
            rec.kind = _classify(c, s, rec, roles)
            if rec.kind is None:
                continue
            rec.h_pt, rec.w_pt = s.h / sc, s.w / sc
            rec.rkind = s.kind
            rec.r_pt = None if s.r_px is None else s.r_px / sc
            rec.border = _border(c, s)
            rec.pad, rec.pad_reason = _padding(c, s, rec)
            rec.src = s.src()
            recs.append(rec)
    return recs


def _similar(a, b):
    if _cdiff(a.rgb, b.rgb) > FILL_TOL or a.rkind != b.rkind:
        return False
    if a.rkind not in (None, "pill") and abs(a.r_pt - b.r_pt) > RADIUS_TOL_PT:
        return False
    if a.kind != "card" and abs(a.h_pt - b.h_pt) > HEIGHT_TOL_PT:
        return False
    return True


# ---------------------------------------------------------------- variants

def _mode_of(values):
    return Counter(values).most_common(1)[0][0]


def _uniq(srcs, n=8):
    out = []
    for x in srcs:
        if x is not None and x not in out:
            out.append(x)
    return out[:n]


def _text_style(typography, size, weight):
    best = None
    for st in (typography or {}).get("scale") or []:
        sz = _num(st.get("size_pt"))
        if sz is None or abs(sz - size) > 0.75:
            continue
        w = _num(st.get("weight"))
        if w is not None and weight is not None and abs(w - weight) > 100:
            continue
        if best is None or abs(sz - size) < best[0]:
            best = (abs(sz - size), st.get("role"))
    return best[1] if best else None


def _color_role(colors, hx, mode):
    roles = _roles_for(colors, mode)
    for name, m in roles.items():
        rh = _role_hex(roles, name)
        if rh and _cdiff(hex_to_rgb(rh), hex_to_rgb(hx)) <= INK_MERGE:
            return name
    return None


def _label(lines, total, conf, typography, colors, mode):
    """lines: [(TextLine)] one per member. Measured size / weight / colour of the label."""
    if not lines:
        return not_measured("no single label line")
    srcs = [source(l.file, *l.box) for l in lines]
    files = {l.file for l in lines}
    size = _meas([(float(l.size_pt), source(l.file, *l.box), l.file) for l in lines], total, conf=conf)
    w = int(_mode_of([int(l.weight) for l in lines]))
    hx = _mode_of([l.fg.upper() for l in lines])
    return {
        "size_pt": size,
        "weight": measured(w, "weight", srcs[:8], len(lines), len(files), conf, status="estimated"),
        "color": measured(hx, "hex", srcs[:8], len(lines), len(files), conf),
        "text_style": _text_style(typography, size["value"], w),
        "color_role": _color_role(colors, hx, mode),
    }


def _variant_name(kind, rec, border, colors):
    if kind == "card":
        return "card"
    roles = _roles_for(colors, rec.c.seg.mode)
    fam = [rec.c.seg.background] + [h for h in (_role_hex(roles, n) for n in ("background", "surface"))
                                     if h]
    fill = rec.rgb
    if border and any(_cdiff(fill, hex_to_rgb(h)) <= FILL_TOL for h in fam):
        return "outlined"
    if _chroma(fill) > 20 or _contrast(fill, rec.c.bg) >= FILLED_CONTRAST:
        return "filled"
    return "tonal"


def _variant(kind, members, total, typography, colors):
    n = len(members)
    files = {m.file for m in members}
    conf = _conf(n, total)
    nf = len(files)
    srcs = _uniq([m.src for m in members])
    rec0 = members[0]
    fill = measured(_mode_of([m.hex for m in members]), "hex", srcs, n, nf, conf)

    bm = [m for m in members if m.border]
    if len(bm) * 2 > n:
        bsrcs = _uniq([m.src for m in bm])
        thick = _meas([(m.border[1], m.src, m.file) for m in bm], n, conf=_conf(len(bm), n))
        border = measured(_mode_of([m.border[0] for m in bm]), "hex", bsrcs, len(bm),
                          len({m.file for m in bm}), _conf(len(bm), n), thickness=thick)
    else:
        border = not_measured("no border detected")

    if rec0.rkind is None:
        radius = not_measured("corner radius not measured (no clean corner)")
    elif rec0.rkind == "pill":
        radius = measured("full", "capsule", srcs, n, nf, conf, kind="pill")
    else:
        radius = _meas([(m.r_pt, m.src, m.file) for m in members], total, conf=conf, kind=rec0.rkind)

    if kind == "card":
        height = not_measured("content-driven")
    else:
        height = _meas([(m.h_pt, m.src, m.file) for m in members], total, conf=conf)

    pads = [m for m in members if m.pad is not None]
    if pads:
        padding = _meas([(m.pad, m.src, m.file) for m in pads], total, conf=conf)
    else:
        padding = not_measured(members[0].pad_reason or "no label inside")

    labels = [m.label for m in members]
    if kind == "card":
        lab = _label(labels, total, conf, typography, colors, rec0.c.seg.mode) \
            if all(l is not None for l in labels) else not_measured("card holds several text rows")
    else:
        lab = _label([l for l in labels if l is not None], total, conf, typography, colors,
                     rec0.c.seg.mode)

    return {
        "kind": kind,
        "variant": _variant_name(kind, rec0, bool(bm) and len(bm) * 2 > n, colors),
        "mode": _mode_of([m.c.seg.mode for m in members]),
        "inferred": True,
        "fill": fill, "border": border, "radius": radius, "height": height,
        "padding_horizontal": padding, "label": lab,
        "occurrences": n, "screens": nf,
        "confidence": round(conf, 2),
        "confirmed": bool(n >= CONFIRM_OCC and conf >= CONFIRM_CONF),
        "sources": srcs,
    }


def _shape_variants(recs, typography, colors):
    out = []
    for kind in ("button", "chip", "text_field", "card"):
        items = [r for r in recs if r.kind == kind]
        groups = []
        for r in items:
            for g in groups:
                if _similar(g[0], r):
                    g.append(r)
                    break
            else:
                groups.append([r])
        for g in groups:
            out.append(_variant(kind, g, len(items), typography, colors))
    return out


# ---------------------------------------------------------------- list rows

def _row_label(c, box):
    x, y, w, h = box
    cands = [l for l in c.lines
             if y <= l.box[1] + l.box[3] / 2.0 < y + h and x <= l.box[0] + l.box[2] / 2.0 <= x + w]
    if not cands:
        return None
    return sorted(cands, key=lambda l: (l.box[1], l.box[0]))[0]


def _list_row_variants(ctxs, typography, colors):
    items = _list_rows(ctxs)
    by_file = {c.file: c for c in ctxs}
    out = []
    for cl in _clusters(items, 1.0):
        if len(cl) < 2:
            continue
        n, nf = len(cl), len({o[2] for o in cl})
        conf = _conf(n, len(items))
        height = _meas(cl, len(items), conf=conf)
        mode = by_file[cl[0][2]].seg.mode
        roles = _roles_for(colors, mode)
        sep = copy.deepcopy(roles["separator"]) if _role_hex(roles, "separator") else \
            not_measured("no separator colour measured")
        labs = [l for l in (_row_label(by_file[o[2]], o[1]["box"]) for o in cl) if l is not None]
        out.append({
            "kind": "list_row", "variant": "row", "mode": mode, "inferred": True,
            "fill": not_measured("rows share their container's fill"),
            "border": not_measured("not applicable: rows are separated by hairlines"),
            "radius": not_measured("not applicable: rows are not shapes"),
            "height": height,
            "padding_horizontal": not_measured("rows have no own edge: delimited by hairlines only"),
            "separator": sep,
            "label": _label(labs, len(cl), conf, typography, colors, mode) if labs
            else not_measured("no text between the hairlines"),
            "occurrences": n, "screens": nf, "confidence": round(conf, 2),
            "confirmed": bool(n >= CONFIRM_OCC and conf >= CONFIRM_CONF),
            "sources": _uniq([o[1] for o in cl]),
        })
    return out


# ---------------------------------------------------------------- entry point

def analyze_components(screens, lines_by_screen, typography, colors) -> list:
    ctxs = [_build_ctx(s, (lines_by_screen or {}).get(s.file, [])) for s in screens]
    if not ctxs:
        return []
    recs = _records(ctxs, colors)
    comps = _shape_variants(recs, typography, colors) + _list_row_variants(ctxs, typography, colors)
    comps.sort(key=lambda m: (KIND_ORDER.index(m["kind"]), -m["occurrences"]))
    return comps
