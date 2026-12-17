"""Fidelity score: how well tokens.json reproduces the screenshots.

Every screen is rebuilt from the tokens only (flat regions filled with their nearest token colour,
component boxes with their radius / border / shadow tokens), rendered by headless Chrome and compared
with the original on the flat surfaces. See FIDELITY.md (written next to tokens.json) for what the
numbers prove and what they do not.
"""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from . import render
from .capture import CHROME_HINT, find_chrome
from .colorutil import delta_e, hex_to_rgb, rgb_to_lab
from .regions import segment, tolerances
from .screens import load_screens
from .typography import font_metrics, read_text

DE_OK = 2.3            # CIEDE2000 under which two colours are "the same" (just noticeable difference)
MIN_FILL = 0.6         # a region drawn as a box must fill this share of its bounding box
MIN_SIDE_PT = 12       # ... and be at least 12 pt x 12 pt in area
TEXT_GROW = 2          # px, text boxes are grown by this much before masking
IOU_MATCH = 0.8
CORNER_PASS = 0.9
HEIGHT_TOL = 1.5
PADDING_TOL = 2.0
MAX_FAILURES = 8
KINDS = ("button", "chip", "text_field", "card")
CHROME_TIMEOUT = 90
NO_CHROME = CHROME_HINT + ", or pass --no-fidelity"


class FidelityError(Exception):
    """Chrome missing or the render failed."""


# ---------------------------------------------------------------- small helpers

def _val(m):
    return m.get("value") if isinstance(m, dict) else m


def _num(m):
    v = _val(m)
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _hexval(m):
    v = _val(m)
    return v.upper() if isinstance(v, str) and len(v) == 7 and v.startswith("#") else None


def _iou(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    iw = min(ax + aw, bx + bw) - max(ax, bx)
    ih = min(ay + ah, by + bh) - max(ay, by)
    if iw <= 0 or ih <= 0:
        return 0.0
    inter = iw * ih
    return inter / float(aw * ah + bw * bh - inter)


def _mean(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None


def _r(v, nd=1):
    return None if v is None else round(float(v), nd)


def _mode_key(tokens_colors, mode):
    k = "roles_" + mode
    return k if k in tokens_colors else "roles"


def token_colors(tokens, mode):
    """Unique hexes (role values, palette, component fill / border) of a colour mode."""
    cols = tokens.get("colors") or {}
    out = []

    def add(h):
        if h and h not in out:
            out.append(h)

    for m in (cols.get(_mode_key(cols, mode)) or {}).values():
        add(_hexval(m))
    for p in cols.get("palette") or []:
        if p.get("mode") in (None, mode):
            add(_hexval(p.get("hex")))
    for c in tokens.get("components") or []:
        if c.get("mode") in (None, mode):
            add(_hexval(c.get("fill")))
            add(_hexval(c.get("border")))
    return out


def _nearest(colors_u8, tok_lab):
    """Index of the nearest token (CIEDE2000) and the distance, for each row of colors_u8 (N, 3)."""
    n, t = len(colors_u8), len(tok_lab)
    lab = rgb_to_lab(colors_u8.astype(np.float64))
    idx = np.empty(n, np.int64)
    dist = np.empty(n, np.float64)
    step = max(1, 300000 // t)
    for s in range(0, n, step):
        d = delta_e(lab[s:s + step, None, :], tok_lab[None, :, :])
        j = d.argmin(axis=1)
        idx[s:s + step] = j
        dist[s:s + step] = d[np.arange(len(j)), j]
    return idx, dist


def _pack(rgb):
    p = rgb.reshape(-1, 3).astype(np.uint32)
    return (p[:, 0] << 16) | (p[:, 1] << 8) | p[:, 2]


def _unpack(u):
    return np.stack([(u >> 16) & 255, (u >> 8) & 255, u & 255], axis=1).astype(np.uint8)


def ssim_map(a, b):
    """SSIM map (Wang et al. 2004: Gaussian window, sigma 1.5, K1 0.01, K2 0.03) of two gray images."""
    a = np.asarray(a, np.float64)
    b = np.asarray(b, np.float64)
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2

    def g(x):
        return cv2.GaussianBlur(x, (0, 0), 1.5)

    mu_a, mu_b = g(a), g(b)
    saa = g(a * a) - mu_a * mu_a
    sbb = g(b * b) - mu_b * mu_b
    sab = g(a * b) - mu_a * mu_b
    return ((2 * mu_a * mu_b + c1) * (2 * sab + c2)) / ((mu_a ** 2 + mu_b ** 2 + c1) * (saa + sbb + c2))


def _gray(rgb):
    f = rgb.astype(np.float64)
    return 0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]


# ---------------------------------------------------------------- reconstruction

def _num_css(v):
    return ("%.4f" % v).rstrip("0").rstrip(".") or "0"


def _box_css(box, scale):
    return "left:%spx;top:%spx;width:%spx;height:%spx" % tuple(_num_css(v / scale) for v in box)


def _shadow_css(level):
    parts = [_num(level.get(k)) for k in ("offset_x", "offset_y", "blur", "spread", "opacity")]
    col = _hexval(level.get("color"))
    if col is None or any(p is None for p in parts):
        return None
    r, g, b = hex_to_rgb(col)
    return "%spx %spx %spx %spx rgba(%d,%d,%d,%s)" % (
        _num_css(parts[0]), _num_css(parts[1]), _num_css(parts[2]), _num_css(parts[3]), r, g, b, _num_css(parts[4]))


def _file_sources(m, file):
    return [tuple(int(v) for v in s["box"]) for s in (m or {}).get("sources") or []
            if isinstance(s, dict) and s.get("file") == file and s.get("box")]


def _component_boxes(tokens, file):
    """[(box px, component)] for the component source boxes on this file."""
    out = []
    for c in tokens.get("components") or []:
        if c.get("kind") not in KINDS:
            continue
        for b in _file_sources(c, file):
            out.append((b, c))
    return out


def _shadow_levels(tokens, file):
    out = []
    sh = tokens.get("shadows") or {}
    for lv in sh.get("levels") or []:
        css = _shadow_css(lv)
        if css:
            for b in _file_sources(lv, file):
                out.append((b, css))
    return out


def build_html(tokens, sc, seg, tok_hex, tok_lab):
    """HTML page of a screen rebuilt from the tokens. Returns (html, drawn region indices)."""
    scale = float(sc.scale)
    H, W = sc.rgb.shape[:2]
    merge = tolerances(sc)[1]

    def nearest_hex(rgb):
        i, _ = _nearest(np.array([rgb], np.uint8), tok_lab)
        return tok_hex[int(i[0])]

    bg_rgb = hex_to_rgb(seg.background)
    bg = nearest_hex(bg_rgb)
    comps = _component_boxes(tokens, sc.file)
    shadows = _shadow_levels(tokens, sc.file)
    min_area = (MIN_SIDE_PT * scale) ** 2

    drawn = []
    for i, r in enumerate(seg.regions):
        if r.busy or r.gradient or r.fill < MIN_FILL or r.box[2] * r.box[3] < min_area:
            continue
        if max(abs(a - b) for a, b in zip(r.rgb, bg_rgb)) <= merge:
            continue
        drawn.append(i)
    drawn.sort(key=lambda i: -(seg.regions[i].box[2] * seg.regions[i].box[3]))
    if drawn:
        near, _ = _nearest(np.array([seg.regions[i].rgb for i in drawn], np.uint8), tok_lab)
        near_hex = {i: tok_hex[int(j)] for i, j in zip(drawn, near)}
    else:
        near_hex = {}

    divs = []
    for i in drawn:
        r = seg.regions[i]
        box, color, style = r.box, near_hex[i], ""
        best = None
        for cb, c in comps:
            q = _iou(cb, r.box)
            if q > IOU_MATCH and (best is None or q > best[0]):
                best = (q, cb, c)
        if best:
            _, box, c = best
            color = _hexval(c.get("fill")) or color
            rad = c.get("radius") or {}
            if rad.get("kind") == "pill" or _val(rad) == "full":
                style += ";border-radius:9999px"
            elif _num(rad) is not None:
                style += ";border-radius:%spx" % _num_css(_num(rad))
            bd = c.get("border") or {}
            bcol, bth = _hexval(bd), _num(bd.get("thickness"))
            if bcol and bth:
                style += ";border:%spx solid %s" % (_num_css(bth), bcol)
            for sb, css in shadows:
                if _iou(sb, box) > IOU_MATCH:
                    style += ";box-shadow:" + css
                    break
        divs.append('<div style="%s;background:%s%s"></div>' % (_box_css(box, scale), color, style))
    for h in seg.hairlines:
        col = nearest_hex(hex_to_rgb(h.hex))
        divs.append('<div style="left:%spx;top:%spx;width:%spx;height:%spx;background:%s"></div>' % (
            _num_css(h.x0 / scale), _num_css(h.y / scale), _num_css((h.x1 - h.x0) / scale),
            _num_css(1.0 / scale), col))

    cw, ch = W / scale, H / scale
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>'
            'html,body{margin:0;padding:0;overflow:hidden;background:%s}'
            'body{position:relative;width:%spx;height:%spx}'
            'div{position:absolute;box-sizing:border-box}'
            '</style></head><body>\n%s\n</body></html>\n') % (
        bg, _num_css(cw), _num_css(ch), "\n".join(divs))
    return html, drawn, bg


def _render_png(html_path, png_path, sc, chrome):
    H, W = sc.rgb.shape[:2]
    scale = float(sc.scale)
    cw, ch = int(np.ceil(W / scale - 1e-6)), int(np.ceil(H / scale - 1e-6))
    prof = tempfile.mkdtemp(prefix="app-design-md-fidelity-")
    if png_path.exists():
        png_path.unlink()
    cmd = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-color-profile=srgb",
           "--no-first-run", "--disable-background-networking", "--disable-component-update",
           "--disable-sync", "--user-data-dir=" + prof, "--window-size=%d,%d" % (cw, ch),
           "--force-device-scale-factor=%s" % _num_css(scale), "--screenshot=" + str(png_path.resolve()),
           Path(html_path).resolve().as_uri()]
    try:
        p = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, timeout=CHROME_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise FidelityError("Chrome timed out after %d s rendering %s" % (CHROME_TIMEOUT, Path(html_path).name))
    except OSError as e:
        raise FidelityError("cannot start Chrome: %s" % e)
    finally:
        shutil.rmtree(prof, ignore_errors=True)
    if p.returncode != 0 or not png_path.exists():
        tail = (p.stderr or b"").decode("utf-8", "replace").strip().splitlines()[-1:] or [""]
        raise FidelityError("Chrome failed (exit %s) rendering %s %s" % (p.returncode, Path(html_path).name, tail[0]))
    with Image.open(png_path) as im:
        rgb = np.array(im.convert("RGB"), np.uint8)
    # crop / pad to the original pixel size (a pixel of rounding is normal on fractional scales)
    out = np.empty((H, W, 3), np.uint8)
    out[:] = rgb[0, 0] if rgb.size else 0
    h, w = min(H, rgb.shape[0]), min(W, rgb.shape[1])
    out[:h, :w] = rgb[:h, :w]
    if out.shape != rgb.shape:
        Image.fromarray(out).save(png_path)
    return out


# ---------------------------------------------------------------- metrics

def _text_mask(lines, shape):
    H, W = shape
    m = np.zeros((H, W), bool)
    for ln in lines or []:
        x, y, w, h = (int(round(v)) for v in ln.box)
        m[max(0, y - TEXT_GROW):min(H, y + h + TEXT_GROW), max(0, x - TEXT_GROW):min(W, x + w + TEXT_GROW)] = True
    return m


def _colour_metric(orig, rend, seg, drawn, rend_hex, bg_hex, bg_rgb, unmasked, merge):
    groups = [(i, [i], rend_hex[i]) for i in drawn]
    bg_ids = [i for i, r in enumerate(seg.regions)
              if max(abs(a - b) for a, b in zip(r.rgb, bg_rgb)) <= merge]
    if bg_ids:
        groups.append((None, bg_ids, bg_hex))
    ok = seg.flat & unmasked
    res = []
    for key, ids, tok in groups:
        if key is not None:
            x, y, w, h = seg.regions[key].box
            sub = (seg.labels[y:y + h, x:x + w] == key) & ok[y:y + h, x:x + w]
            pix_o, pix_r = orig[y:y + h, x:x + w][sub], rend[y:y + h, x:x + w][sub]
            box = [int(x), int(y), int(w), int(h)]
        else:
            sel = np.isin(seg.labels, ids) & ok
            pix_o, pix_r = orig[sel], rend[sel]
            ys, xs = np.nonzero(sel)
            box = ([int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)]
                   if len(ys) else [0, 0, 0, 0])
        n = len(pix_o)
        if n == 0:
            continue
        mo, mr = np.median(pix_o, axis=0), np.median(pix_r, axis=0)
        de = float(delta_e(rgb_to_lab(mo), rgb_to_lab(mr)))
        res.append({"box": box, "de": de, "token": tok, "n": n})
    total = sum(r["n"] for r in res)
    if not total:
        return {"score": None, "mean_de": None, "regions": 0, "worst": []}
    good = sum(r["n"] for r in res if r["de"] <= DE_OK)
    mean_de = sum(r["de"] * r["n"] for r in res) / total
    worst = sorted(res, key=lambda r: -r["de"])[:3]
    return {"score": _r(100.0 * good / total), "mean_de": _r(mean_de, 2), "regions": len(res),
            "worst": [{"box": w["box"], "de": _r(w["de"], 2), "token": w["token"]} for w in worst]}


def _structure_metric(orig, tok_lab, tok_rgb, unmasked):
    H, W = orig.shape[:2]
    uniq, inv = np.unique(_pack(orig), return_inverse=True)
    idx, dist = _nearest(_unpack(uniq), tok_lab)
    tmap = tok_rgb[idx][inv.reshape(-1)].reshape(H, W, 3)
    near_de = dist[inv.reshape(-1)].reshape(H, W)
    n = int(unmasked.sum())
    if not n:
        return {"coverage": None, "ssim": None}
    cov = 100.0 * float((near_de[unmasked] < DE_OK).sum()) / n
    sm = ssim_map(_gray(tmap), _gray(orig))
    return {"coverage": _r(cov), "ssim": _r(float(sm[unmasked].mean()), 3)}


def _inside(inner, outer):
    ix, iy, iw, ih = inner
    ox, oy, ow, oh = outer
    return ix >= ox - 1 and iy >= oy - 1 and ix + iw <= ox + ow + 1 and iy + ih <= oy + oh + 1


def _geometry_metric(tokens, sc, orig, rend):
    H, W = orig.shape[:2]
    scale, merge = float(sc.scale), tolerances(sc)[1]
    checks = passed = 0
    fails = []

    def record(ok, box, name, measured, token):
        nonlocal checks, passed
        checks += 1
        if ok:
            passed += 1
        elif len(fails) < MAX_FAILURES:
            fails.append({"box": list(box), "check": name, "measured": measured, "token": token})

    for c in tokens.get("components") or []:
        if c.get("kind") not in KINDS:
            continue
        boxes = _file_sources(c, sc.file)
        if not boxes:
            continue
        rad, fill = c.get("radius") or {}, _hexval(c.get("fill"))
        height, padh = _num(c.get("height")), _num(c.get("padding_horizontal"))
        pill = rad.get("kind") == "pill" or _val(rad) == "full"
        rv = _num(rad)
        label = c.get("label") or {}
        lbls = _file_sources(label.get("size_pt"), sc.file) + _file_sources(label.get("color"), sc.file)
        for box in boxes:
            x, y, w, h = box
            if fill and (pill or rv is not None):
                r_px = h / 2.0 if pill else rv * scale
                s = int(min(round(r_px) + 2, w, h))
                fc = np.array(hex_to_rgb(fill), np.int16)
                num = den = 0.0
                for cx, cy in ((x, y), (x + w - s, y), (x, y + h - s), (x + w - s, y + h - s)):
                    x0, y0 = max(0, cx), max(0, cy)
                    x1, y1 = min(W, cx + s), min(H, cy + s)
                    if x1 <= x0 or y1 <= y0:
                        continue
                    mo = np.abs(orig[y0:y1, x0:x1].astype(np.int16) - fc).max(axis=2) <= merge
                    mr = np.abs(rend[y0:y1, x0:x1].astype(np.int16) - fc).max(axis=2) <= merge
                    # source boxes are whole pixels grown outward: forgive a 1 px boundary shift
                    k = np.ones((3, 3), np.uint8)
                    near_o = cv2.dilate(mo.astype(np.uint8), k).astype(bool)
                    near_r = cv2.dilate(mr.astype(np.uint8), k).astype(bool)
                    num += float(((mo & ~near_r) | (mr & ~near_o)).sum())
                    den += mo.size
                if den:
                    agree = 1.0 - num / den
                    record(agree >= CORNER_PASS, box, "corner", _r(agree, 3), "full" if pill else rv)
            if height is not None:
                mh = h / scale
                record(abs(mh - height) <= HEIGHT_TOL, box, "height", _r(mh, 2), height)
            if padh is not None:
                inside = [b for b in lbls if _inside(b, box)]
                if inside:
                    mp = (inside[0][0] - x) / scale
                    record(abs(mp - padh) <= PADDING_TOL, box, "padding", _r(mp, 2), padh)
    return {"score": _r(100.0 * passed / checks) if checks else None,
            "checks": checks, "passed": passed, "failures": fails}


# ---------------------------------------------------------------- driver

def _screen_lines(sc, metrics, lines_by_screen, ocr):
    if lines_by_screen is not None and sc.file in lines_by_screen:
        return lines_by_screen[sc.file]
    return read_text(sc, metrics, (ocr or {}).get(sc.file))


def _score_screen(tokens, sc, entry, lines, out_dir, chrome):
    seg = segment(sc)
    mode = entry.get("mode") or seg.mode
    tok_hex = token_colors(tokens, mode)
    if not tok_hex:
        raise FidelityError("no colour tokens for the %s mode of %s" % (mode, sc.file))
    tok_rgb = np.array([hex_to_rgb(h) for h in tok_hex], np.uint8)
    tok_lab = rgb_to_lab(tok_rgb.astype(np.float64))
    merge = tolerances(sc)[1]
    H, W = sc.rgb.shape[:2]

    html, drawn, bg_hex = build_html(tokens, sc, seg, tok_hex, tok_lab)
    stem = Path(sc.file).stem
    fdir = out_dir / "fidelity"
    fdir.mkdir(parents=True, exist_ok=True)
    (fdir / (stem + ".html")).write_text(html, encoding="utf-8")
    rend = _render_png(fdir / (stem + ".html"), fdir / (stem + ".png"), sc, chrome)

    mask = _text_mask(lines, (H, W)) | seg.busy
    grad = [i for i, r in enumerate(seg.regions) if r.gradient]
    if grad:
        mask |= np.isin(seg.labels, grad)
    unmasked = ~mask

    rend_hex = {}
    if drawn:
        near, _ = _nearest(np.array([seg.regions[i].rgb for i in drawn], np.uint8), tok_lab)
        rend_hex = {i: tok_hex[int(j)] for i, j in zip(drawn, near)}
    colour = _colour_metric(sc.rgb, rend, seg, drawn, _drawn_colors(tokens, sc, seg, drawn, rend_hex),
                            bg_hex, hex_to_rgb(seg.background), unmasked, merge)
    structure = _structure_metric(sc.rgb, tok_lab, tok_rgb, unmasked)
    geometry = _geometry_metric(tokens, sc, sc.rgb, rend)
    score = _mean([colour["score"], structure["coverage"],
                   None if structure["ssim"] is None else structure["ssim"] * 100.0, geometry["score"]])
    return {"file": sc.file, "score": _r(score), "colour": colour, "structure": structure,
            "geometry": geometry, "reconstruction": "fidelity/%s.png" % stem}


def _drawn_colors(tokens, sc, seg, drawn, rend_hex):
    """Token colour painted for each drawn region (a matched component paints its own fill token)."""
    comps = _component_boxes(tokens, sc.file)
    out = dict(rend_hex)
    for i in drawn:
        best = None
        for cb, c in comps:
            q = _iou(cb, seg.regions[i].box)
            if q > IOU_MATCH and (best is None or q > best[0]):
                best = (q, c)
        if best and _hexval(best[1].get("fill")):
            out[i] = _hexval(best[1].get("fill"))
    return out


def run_fidelity(out_dir, lines_by_screen=None) -> dict:
    from .pipeline import _json_default
    out_dir = Path(out_dir)
    chrome = find_chrome()
    if not chrome:
        raise FidelityError(NO_CHROME)
    tokens = json.loads((out_dir / "tokens.json").read_text(encoding="utf-8"))
    tokens.pop("fidelity", None)  # never feeds the reconstruction
    platform = tokens.get("platform", "ios")
    metrics = font_metrics(platform, tokens.get("font"), tokens.get("font_ratio"))
    ocr = None
    if lines_by_screen is None and (out_dir / "ocr.json").exists():
        ocr = json.loads((out_dir / "ocr.json").read_text(encoding="utf-8"))

    results = []
    for entry in tokens.get("screens") or []:
        sc = load_screens([str(out_dir / entry["path"])], platform, entry.get("scale"))[0]
        lines = _screen_lines(sc, metrics, lines_by_screen, ocr)
        results.append(_score_screen(tokens, sc, entry, lines, out_dir, chrome))

    fid = {
        "score": _r(_mean([s["score"] for s in results])),
        "colour_score": _r(_mean([s["colour"]["score"] for s in results])),
        "coverage": _r(_mean([s["structure"]["coverage"] for s in results])),
        "ssim": _r(_mean([s["structure"]["ssim"] for s in results]), 3),
        "geometry_score": _r(_mean([s["geometry"]["score"] for s in results])),
        "renderer": "headless Chrome",
        "method": "see FIDELITY.md",
        "screens": results,
    }
    tokens["fidelity"] = fid
    text = json.dumps(tokens, indent=2, ensure_ascii=False, default=_json_default)
    tokens = json.loads(text)
    (out_dir / "tokens.json").write_text(text + "\n", encoding="utf-8")
    (out_dir / "FIDELITY.md").write_text(render_fidelity_md(tokens), encoding="utf-8")
    for fname, content in render.render_all(tokens).items():
        (out_dir / fname).parent.mkdir(parents=True, exist_ok=True)
        (out_dir / fname).write_text(content, encoding="utf-8")
    from .preview import write_preview
    write_preview(out_dir)
    return tokens["fidelity"]


# ---------------------------------------------------------------- FIDELITY.md

def _f(v, nd=1, suffix=""):
    return "-" if v is None else ("%." + str(nd) + "f%s") % (v, suffix)


def method_md() -> str:
    """The definitions and the proves / does-not-prove section (one source for FIDELITY.md and docs)."""
    return "\n".join([
        "## How it is measured",
        "",
        "- Every flat region of the screenshot becomes an absolutely positioned box filled with its nearest "
        "token colour (CIEDE2000). A box that matches a component's measured box takes that component's "
        "radius, border and shadow tokens. Hairlines become 1 device pixel lines. Text, icons, photos and "
        "gradients are not drawn and are masked out of every metric.",
        "- Colour: median colour of each region in the screenshot against the same region rendered by Chrome. "
        "The score is the share of area within dE 2.3.",
        "- Coverage: share of the unmasked pixels whose nearest token colour is within dE 2.3.",
        "- SSIM: structural similarity (Gaussian window, sigma 1.5) between the luminance of the screenshot and "
        "of the screenshot re-coloured with token colours only, averaged over the unmasked pixels.",
        "- Geometry: for each measured component box, corner shape against its radius token, height token "
        "and horizontal padding token.",
        "",
        "## What it proves / what it does not",
        "",
        "- Proves: the tokens reproduce the colours of the flat surfaces through a browser; the token palette "
        "covers the pixels; component radius, height and padding re-render at their measured boxes.",
        "- Does not prove: layout (the boxes are copied from the screenshot's own segmentation), text, icons "
        "or images.",
        "- Colour and coverage are partly circular: the tokens were measured on these same pixels, so they "
        "measure quantisation and merging loss, not independent truth.",
        "- SSIM on a palette-quantised image is weak (dominated by flat areas and its stabilising constants): "
        "it is reported, not trusted.",
    ])


def render_fidelity_md(tokens) -> str:
    fid = tokens.get("fidelity") or {}
    lines = [
        "# Fidelity: %s" % tokens.get("app", ""),
        "",
        "Fidelity score: **%s / 100** (colour %s, palette coverage %s, SSIM %s, geometry %s), "
        "measured by re-rendering every screenshot from tokens.json alone with %s." % (
            _f(fid.get("score")), _f(fid.get("colour_score")), _f(fid.get("coverage")),
            _f(fid.get("ssim"), 3), _f(fid.get("geometry_score")), fid.get("renderer", "a browser")),
        "",
        "| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |",
        "|---|---|---|---|---|---|",
    ]
    for s in fid.get("screens") or []:
        col, st, geo = s.get("colour") or {}, s.get("structure") or {}, s.get("geometry") or {}
        lines.append("| %s | %s | %s, %s | %s | %s | %s/%s |" % (
            s["file"], _f(s.get("score")), _f(col.get("score")), _f(col.get("mean_de"), 2),
            _f(st.get("coverage")), _f(st.get("ssim"), 3), geo.get("passed", 0), geo.get("checks", 0)))
    lines += [
        "",
        "Each reconstruction is written to `fidelity/<screen>.png` next to its `fidelity/<screen>.html`.",
        "",
    ] + method_md().split("\n") + [
        "",
    ]
    worst = []
    for s in fid.get("screens") or []:
        for w in (s.get("colour") or {}).get("worst") or []:
            worst.append((w["de"], s["file"], w))
    worst.sort(key=lambda t: -t[0])
    if worst:
        lines += ["## Largest colour differences", "", "| Screen | Box (x, y, w, h px) | Token | dE |", "|---|---|---|---|"]
        for de, f, w in worst[:5]:
            lines.append("| %s | %s | %s | %s |" % (f, ", ".join(str(v) for v in w["box"]), w["token"], _f(de, 2)))
        lines.append("")
    fails = [(s["file"], f) for s in fid.get("screens") or [] for f in (s.get("geometry") or {}).get("failures") or []]
    if fails:
        lines += ["## Geometry checks that failed", "", "| Screen | Box | Check | Measured | Token |", "|---|---|---|---|---|"]
        for fn, f in fails[:12]:
            lines.append("| %s | %s | %s | %s | %s |" % (fn, ", ".join(str(v) for v in f["box"]), f["check"],
                                                       f["measured"], f["token"]))
        lines.append("")
    return "\n".join(lines)
