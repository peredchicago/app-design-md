"""Synthetic screens with KNOWN ground truth (all coordinates in points)."""
import copy
import math
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTS = {
    300: "C:/Windows/Fonts/segoeuil.ttf",
    400: "C:/Windows/Fonts/segoeui.ttf",
    600: "C:/Windows/Fonts/seguisb.ttf",
    700: "C:/Windows/Fonts/segoeuib.ttf",
}
if not os.path.exists(FONTS[400]) and sys.platform != "win32":  # truths are drawn in Segoe UI
    import pytest
    pytest.skip("synthetic screens need the Windows Segoe UI fonts", allow_module_level=True)
# on Windows a missing font fails loudly (FileNotFoundError) instead of hiding the known-truth tests
SS = 4  # supersampling factor


def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _font(weight, px):
    return ImageFont.truetype(FONTS.get(weight, FONTS[400]), int(round(px)))


def _gauss(a, sig):
    """Exact Gaussian blur (sigma in supersampled px) of a smooth mask. Pillow's GaussianBlur is a
    box-blur approximation (sigma ~3% wider, lighter tails), which biases a shadow-fit truth: blur
    at output resolution with a true (4 sigma) kernel, then bilinear upsample."""
    if sig <= 0:
        return a.astype(np.float64)
    h, w = a.shape
    small = cv2.resize(a, (w // SS, h // SS), interpolation=cv2.INTER_AREA)
    s = sig / SS
    k = 2 * int(math.ceil(4 * s)) + 1
    small = cv2.GaussianBlur(small, (k, k), s, borderType=cv2.BORDER_CONSTANT)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_LINEAR).astype(np.float64)


def _draw_card(big, d, c, S):
    """A card with an optional CSS box-shadow (all pt); `S` = supersampled px per pt.
    Shadow = card box grown by spread, shifted by (x, y), radius max(0, radius + spread),
    Gaussian blur sigma = blur / 2, composited under the card."""
    sh = c.get("shadow")
    if sh:
        sig = sh["blur"] / 2.0 * S
        sp = sh.get("spread", 0)
        ox, oy = sh.get("x", 0), sh.get("y", 0)
        bx0, by0 = (c["x"] + ox - sp) * S, (c["y"] + oy - sp) * S
        bx1, by1 = (c["x"] + c["w"] + ox + sp) * S - 1, (c["y"] + c["h"] + oy + sp) * S - 1
        m = int(math.ceil(4 * sig + (abs(ox) + abs(oy) + abs(sp)) * S)) + 2
        cx0 = max(0, int(min(c["x"] * S, bx0)) - m) // SS * SS      # crop aligned on the SS grid
        cy0 = max(0, int(min(c["y"] * S, by0)) - m) // SS * SS
        cx1 = min(big.width, -(-(int(max((c["x"] + c["w"]) * S, bx1)) + m) // SS) * SS)
        cy1 = min(big.height, -(-(int(max((c["y"] + c["h"]) * S, by1)) + m) // SS) * SS)
        mask = Image.new("L", (cx1 - cx0, cy1 - cy0), 0)
        ImageDraw.Draw(mask).rounded_rectangle(
            (bx0 - cx0, by0 - cy0, bx1 - cx0, by1 - cy0),
            radius=max(0.0, c.get("radius", 0) + sp) * S, fill=255)
        mk = _gauss(np.asarray(mask, np.float32) / 255.0, sig)[:, :, None] * sh.get("alpha", 0.25)
        region = np.asarray(big.crop((cx0, cy0, cx1, cy1)), np.float64)
        col = np.array(_hex(sh.get("color", "#000000")), np.float64)
        out = region * (1 - mk) + col * mk
        big.paste(Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), "RGB"), (cx0, cy0))
    x0, y0 = c["x"] * S, c["y"] * S
    x1, y1 = (c["x"] + c["w"]) * S - 1, (c["y"] + c["h"]) * S - 1
    b = c.get("border")
    kw = {"outline": _hex(b["color"]), "width": int(round(b["width_pt"] * S))} if b else {}
    d.rounded_rectangle((x0, y0, x1, y1), radius=c.get("radius", 0) * S, fill=_hex(c["color"]), **kw)


def make_screen(spec):
    sc = spec.get("scale", 3)
    wpt = spec.get("width", 390)
    hpt = spec.get("height", 844)
    S = sc * SS
    big = Image.new("RGB", (wpt * S, hpt * S), _hex(spec.get("bg", "#FFFFFF")))
    d = ImageDraw.Draw(big)

    bgg = spec.get("bg_gradient")
    if bgg:
        c1 = np.array(_hex(bgg["c1"]), dtype=np.float64)
        c2 = np.array(_hex(bgg["c2"]), dtype=np.float64)
        t = np.linspace(0, 1, hpt * S)[:, None, None]
        arr = np.repeat(c1 * (1 - t) + c2 * t, wpt * S, axis=1)
        big.paste(Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8), "RGB"), (0, 0))
        d = ImageDraw.Draw(big)
    for c in spec.get("cards", []):
        _draw_card(big, d, c, S)
    for r in spec.get("rects", []):
        x0, y0 = r["x"] * S, r["y"] * S
        x1, y1 = (r["x"] + r["w"]) * S - 1, (r["y"] + r["h"]) * S - 1
        rad = r.get("radius", 0) * S
        if rad > 0:
            d.rounded_rectangle((x0, y0, x1, y1), radius=rad, fill=_hex(r["color"]))
        else:
            d.rectangle((x0, y0, x1, y1), fill=_hex(r["color"]))

    texts = list(spec.get("texts", []))
    if spec.get("status_bar", True):
        texts.append({"x": 32, "baseline": 33, "text": "9:41", "size": 17,
                      "weight": 600, "color": spec.get("status_fg", "#000000")})
    for t in texts:
        d.text((t["x"] * S, t["baseline"] * S), t["text"],
               font=_font(t.get("weight", 400), t["size"] * S),
               fill=_hex(t["color"]), anchor="ls")

    img = big.resize((wpt * sc, hpt * sc), Image.LANCZOS)

    _paste_soft(img, spec, sc)

    g = spec.get("gradient")
    if g:
        x, y, w, h = (int(round(g[k] * sc)) for k in ("x", "y", "w", "h"))
        c1 = np.array(_hex(g["c1"]), dtype=np.float64)
        c2 = np.array(_hex(g["c2"]), dtype=np.float64)
        t = np.linspace(0, 1, h)[:, None, None]
        arr = c1 * (1 - t) + c2 * t
        arr = np.repeat(arr, w, axis=1)
        img.paste(Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8), "RGB"), (x, y))

    p = spec.get("photo")
    if p:
        x, y, w, h = (int(round(p[k] * sc)) for k in ("x", "y", "w", "h"))
        rng = np.random.default_rng(p.get("seed", 1))
        small = rng.integers(0, 256, (h // 8 + 2, w // 8 + 2, 3), dtype=np.uint8)
        ph = Image.fromarray(small, "RGB").resize((w, h), Image.BICUBIC)
        ph = ph.filter(ImageFilter.GaussianBlur(2))
        img.paste(ph, (x, y))

    dl = ImageDraw.Draw(img)
    # texts drawn on top of the photo / gradient (not supersampled; used for non-UI text tests)
    for t in spec.get("overlay_texts", []):
        dl.text((t["x"] * sc, t["baseline"] * sc), t["text"],
                font=_font(t.get("weight", 400), t["size"] * sc),
                fill=_hex(t["color"]), anchor="ls")
    for ln in spec.get("lines", []):
        th = max(1, int(round(ln["thickness_pt"] * sc)))
        x0 = int(round(ln["x"] * sc))
        y0 = int(round(ln["y"] * sc))
        x1 = int(round((ln["x"] + ln["w"]) * sc)) - 1
        dl.rectangle((x0, y0, x1, y0 + th - 1), fill=_hex(ln["color"]))
    return img


def _soft_mask(size, shape, box, radius, blur):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    if shape == "disc":
        d.ellipse(box, fill=255)
    else:
        d.rounded_rectangle(box, radius=radius, fill=255)
    return m.filter(ImageFilter.GaussianBlur(blur)) if blur > 0 else m


def _paste_soft(img, spec, sc):
    """spec['blurs']: Gaussian-blurred bar/disc (privacy blur); spec['shadows']: soft drop shadow
    under a card (the card itself must be in 'rects'; the shadow is not painted over it)."""
    for b in spec.get("blurs", []):
        box = (b["x"] * sc, b["y"] * sc, (b["x"] + b["w"]) * sc - 1, (b["y"] + b["h"]) * sc - 1)
        m = _soft_mask(img.size, b.get("kind", "bar"), box, b.get("radius", 0) * sc,
                       b.get("blur", 3) * sc)
        img.paste(Image.new("RGB", img.size, _hex(b["color"])), (0, 0), m)
    for s in spec.get("shadows", []):
        dy = s.get("dy", 4) * sc
        box = (s["x"] * sc, s["y"] * sc + dy, (s["x"] + s["w"]) * sc - 1,
               (s["y"] + s["h"]) * sc - 1 + dy)
        m = _soft_mask(img.size, "bar", box, s.get("radius", 0) * sc, s.get("blur", 6) * sc)
        card = _soft_mask(img.size, "bar", (s["x"] * sc, s["y"] * sc, (s["x"] + s["w"]) * sc - 1,
                                            (s["y"] + s["h"]) * sc - 1), s.get("radius", 0) * sc, 0)
        keep = np.minimum(np.asarray(m, np.int32), 255 - np.asarray(card, np.int32))
        img.paste(Image.new("RGB", img.size, _hex(s.get("color", "#000000"))), (0, 0),
                  Image.fromarray(keep.astype(np.uint8), "L").point(lambda v: int(v * s.get("alpha", 0.25))))


def save_jpeg(img, path, quality=80):
    img.convert("RGB").save(path, "JPEG", quality=quality)


def _spec(bg, card, fg, fg2, para, sep, accent, tab, tab_inactive, status_fg, btn_fg="#FFFFFF"):
    texts = [{"x": 16, "baseline": 135, "text": "Settings", "size": 34, "weight": 700, "color": fg}]
    for i, label in enumerate(["Airplane Mode", "Wireless Network", "Bluetooth", "Mobile Data"]):
        texts.append({"x": 32, "baseline": 160 + 28 + 44 * i, "text": label,
                      "size": 17, "weight": 400, "color": fg})
    texts.append({"x": 32, "baseline": 372, "text": "General preferences",
                  "size": 13, "weight": 400, "color": fg2})
    texts.append({"x": 32, "baseline": 424, "text": "Photos", "size": 22, "weight": 600, "color": fg})
    texts.append({"x": 217, "baseline": 424, "text": "Music", "size": 22, "weight": 600, "color": fg})
    for i, label in enumerate(["The quick brown fox jumps over",
                               "the lazy dog while seven bold",
                               "zebras march past the quay"]):
        texts.append({"x": 16, "baseline": 560 + 22 * i, "text": label,
                      "size": 17, "weight": 400, "color": para})
    texts.append({"x": 160, "baseline": 671, "text": "Continue", "size": 17,
                  "weight": 600, "color": btn_fg})
    texts.append({"x": 16, "baseline": 720, "text": "Version 17.2 build 21C62",
                  "size": 12, "weight": 400, "color": fg2})
    for label, x, col in (("Home", 48, accent), ("Search", 170, tab_inactive),
                          ("Profile", 300, tab_inactive)):
        texts.append({"x": x, "baseline": 800, "text": label, "size": 10,
                      "weight": 600, "color": col})
    rects = [
        {"x": 16, "y": 160, "w": 358, "h": 176, "radius": 12, "color": card},
        {"x": 16, "y": 392, "w": 173, "h": 120, "radius": 20, "color": card},
        {"x": 201, "y": 392, "w": 173, "h": 120, "radius": 20, "color": card},
        {"x": 16, "y": 640, "w": 358, "h": 50, "radius": 25, "color": accent},
        {"x": 0, "y": 761, "w": 390, "h": 83, "radius": 0, "color": tab},
    ]
    lines = [
        {"x": 0, "y": 91, "w": 390, "thickness_pt": 0.33, "color": sep},
        {"x": 32, "y": 204, "w": 342, "thickness_pt": 0.33, "color": sep},
        {"x": 32, "y": 248, "w": 342, "thickness_pt": 0.33, "color": sep},
        {"x": 32, "y": 292, "w": 342, "thickness_pt": 0.33, "color": sep},
        {"x": 0, "y": 761, "w": 390, "thickness_pt": 0.33, "color": sep},
    ]
    return {"scale": 3, "bg": bg, "status_bar": True, "status_fg": status_fg,
            "rects": rects, "texts": texts, "lines": lines}


TRUTH_LIGHT = _spec(bg="#F2F2F7", card="#FFFFFF", fg="#000000", fg2="#8E8E93",
                    para="#3C3C43", sep="#C6C6C8", accent="#007AFF", tab="#F9F9F9",
                    tab_inactive="#8E8E93", status_fg="#000000")

TRUTH_DARK = _spec(bg="#000000", card="#1C1C1E", fg="#FFFFFF", fg2="#8E8E93",
                   para="#EBEBF5", sep="#38383A", accent="#0A84FF", tab="#121212",
                   tab_inactive="#8E8E93", status_fg="#FFFFFF")


def _photo_spec():
    s = copy.deepcopy(TRUTH_LIGHT)
    s["texts"] = [t for t in s["texts"] if t["baseline"] not in (560, 582, 604)]
    s["gradient"] = {"x": 16, "y": 530, "w": 358, "h": 100, "c1": "#FF2D55", "c2": "#AF52DE"}
    s["photo"] = {"x": 210, "y": 392, "w": 150, "h": 110, "seed": 1}
    return s


TRUTH_PHOTO = _photo_spec()


# ---------------------------------------------------------------- CSS box-shadow truths
# Three equal cards (one wide, two side by side) with >= 40 pt free around them.
def _shadow_cards(color, shadow=None, border=None, radius=12):
    boxes = [(40, 120, 310, 140), (40, 330, 125, 150), (225, 330, 125, 150)]
    out = []
    for x, y, w, h in boxes:
        c = {"x": x, "y": y, "w": w, "h": h, "radius": radius, "color": color}
        if shadow:
            c["shadow"] = dict(shadow)
        if border:
            c["border"] = dict(border)
        out.append(c)
    return out


def _sh(x, y, blur, spread, alpha, color="#000000"):
    return {"x": x, "y": y, "blur": blur, "spread": spread, "alpha": alpha, "color": color}


def _exp(sh):
    return {"blur": sh["blur"], "spread": sh["spread"], "x": sh["x"], "y": sh["y"], "alpha": sh["alpha"]}


def _shadow_spec(bg, card, shadow=None, border=None, **extra):
    s = {"scale": 3, "width": 390, "height": 844, "bg": bg, "status_bar": True,
         "cards": _shadow_cards(card, shadow, border)}
    s.update(extra)
    return s


_LA, _LB, _LC = _sh(0, 4, 12, 0, 0.20), _sh(0, 2, 6, 0, 0.25), _sh(2, 8, 24, -4, 0.15)
_DK, _S1, _S2 = _sh(0, 6, 16, 0, 0.6), _sh(0, 2, 6, 0, 0.25), _sh(0, 10, 30, 0, 0.18)


def _two_levels():
    s = _shadow_spec("#F2F2F7", "#FFFFFF")
    # wide and short: the 30 pt blur needs >= 150 pt of straight edge (top / bottom sides); the
    # big-blur cards keep >= 120 pt above and below so that their shadow reaches the page colour
    pos = [(70, _S2), (270, _S1), (420, _S1), (620, _S2)]
    s["cards"] = [{"x": 40, "y": y, "w": 310, "h": 80, "radius": 12, "color": "#FFFFFF",
                   "shadow": dict(sh)} for y, sh in pos]
    return s


SHADOW_LIGHT_A = _shadow_spec("#F2F2F7", "#FFFFFF", _LA)
SHADOW_LIGHT_B = _shadow_spec("#F2F2F7", "#FFFFFF", _LB)
SHADOW_LIGHT_C = _shadow_spec("#F2F2F7", "#FFFFFF", _LC)
SHADOW_DARK = _shadow_spec("#1C1C1E", "#2C2C2E", _DK, status_fg="#FFFFFF")
SHADOW_TWO_LEVELS = _two_levels()
NO_SHADOW_PLAIN = _shadow_spec("#F2F2F7", "#FFFFFF")
NO_SHADOW_BORDER = _shadow_spec("#F2F2F7", "#FFFFFF", border={"color": "#C6C6C8", "width_pt": 1})
NO_SHADOW_GRADIENT = _shadow_spec("#F2F2F7", "#FFFFFF",
                                  bg_gradient={"c1": "#F2F2F7", "c2": "#D0D0D8"})

# name -> (spec, expected): expected = {"blur","spread","x","y","alpha"}, a list of them, or None
SHADOW_TRUTHS = {
    "light_a": (SHADOW_LIGHT_A, _exp(_LA)),
    "light_b": (SHADOW_LIGHT_B, _exp(_LB)),
    "light_c": (SHADOW_LIGHT_C, _exp(_LC)),
    "dark": (SHADOW_DARK, _exp(_DK)),
    "two_levels": (SHADOW_TWO_LEVELS, [_exp(_S1), _exp(_S2)]),
    "none_plain": (NO_SHADOW_PLAIN, None),
    "none_border": (NO_SHADOW_BORDER, None),
    "none_gradient": (NO_SHADOW_GRADIENT, None),
}
