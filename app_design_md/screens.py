"""Image loading and pixel-density detection."""
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image

IOS_WIDTHS = (320, 375, 390, 393, 402, 414, 428, 430, 440)
ANDROID_DENSITIES = [1.5, 2, 2.625, 2.75, 3, 3.5, 4]
WEB_ANDROID_WIDTHS = (360, 384, 393, 411, 412)  # common Android CSS viewport widths (web captures)


@dataclass
class Screen:
    file: str
    path: str
    rgb: np.ndarray
    scale: float
    width_pt: float
    platform: str
    scale_confidence: float


def detect_scale(width_px, platform):
    if platform == "android":
        best = None
        for d in ANDROID_DENSITIES:
            w = width_px / d
            if 320 <= w <= 480:
                dist = abs(w - 411)
                if best is None or dist < best[0]:
                    best = (dist, d, w)
        if best:
            return (best[1], round(best[2], 2), 0.6)
        return (width_px / 411, 411.0, 0.3)
    for s in (3, 2, 1):
        w = width_px / s
        for known in IOS_WIDTHS:
            if abs(w - known) <= 1:
                # web: a viewport width is ambiguous (device pixel ratio unknown), lower confidence
                return (s, float(known), 0.8 if platform == "web" else 0.95)
    if platform == "web":
        best = None
        for d in ANDROID_DENSITIES:
            w = width_px / d
            dist = min(abs(w - k) for k in WEB_ANDROID_WIDTHS)
            if dist <= 1 and (best is None or dist < best[0]):
                best = (dist, d, w)
        if best:
            return (best[1], round(best[2], 2), 0.6)
    return (width_px / 390, 390.0, 0.3)


def load_screens(paths, platform, scale=None):
    out = []
    for p in paths:
        try:
            with Image.open(p) as im:
                im.load()
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    im = im.convert("RGBA")
                    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
                    im = Image.alpha_composite(bg, im)
                rgb = np.array(im.convert("RGB"), dtype=np.uint8)
        except Exception as e:
            raise ValueError("cannot read image: %s (%s)" % (p, e)) from e
        w_px = rgb.shape[1]
        if scale:
            sc, wpt, conf = float(scale), w_px / float(scale), 1.0
        else:
            sc, wpt, conf = detect_scale(w_px, platform)
        out.append(Screen(Path(p).name, str(p), rgb, sc, wpt, platform, conf))
    return out
