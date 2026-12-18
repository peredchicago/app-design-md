import numpy as np
import pytest

import synth
from app_design_md.colors import analyze_colors
from app_design_md.colorutil import delta_e, hex_to_rgb, rgb_to_lab
from app_design_md.typography import read_text
from util import de_hex, load_one

LIGHT_ROLES = {"background": "#F2F2F7", "surface": "#FFFFFF", "accent": "#007AFF",
               "separator": "#C6C6C8"}
PALETTE_KEYS = {"hex", "role", "area_share", "screens", "occurrences", "confidence",
                "sources", "mode"}


def _check_roles(res, truth, shape):
    h, w = shape
    for role, hx in truth.items():
        m = res["roles"][role]
        assert de_hex(m["value"], hx) < 2, (role, m["value"], hx)
        assert m["sources"], role
        for s in m["sources"]:
            x, y, bw, bh = s["box"]
            assert 0 <= x and 0 <= y and bw > 0 and bh > 0 and x + bw <= w and y + bh <= h


@pytest.fixture(scope="module")
def light(tmp_path_factory):
    sc = load_one(synth.TRUTH_LIGHT, tmp_path_factory.mktemp("l"))
    lines = read_text(sc)
    return sc, analyze_colors([sc], {sc.file: lines})


@pytest.fixture(scope="module")
def dark(tmp_path_factory):
    sc = load_one(synth.TRUTH_DARK, tmp_path_factory.mktemp("d"))
    return sc, analyze_colors([sc])


@pytest.fixture(scope="module")
def photo(tmp_path_factory):
    sc = load_one(synth.TRUTH_PHOTO, tmp_path_factory.mktemp("p"))
    return sc, analyze_colors([sc])


@pytest.fixture(scope="module")
def light_jpeg(tmp_path_factory):
    sc = load_one(synth.TRUTH_LIGHT, tmp_path_factory.mktemp("j"), "s.jpg", jpeg=True)
    return sc, analyze_colors([sc])


def test_light_roles(light):
    sc, res = light
    _check_roles(res, LIGHT_ROLES, sc.rgb.shape[:2])


def test_light_text_roles(light):
    _, res = light
    assert de_hex(res["roles"]["text_primary"]["value"], "#000000") < 2
    assert de_hex(res["roles"]["text_secondary"]["value"], "#8E8E93") < 2


def test_palette_entry_shape(light):
    _, res = light
    assert res["palette"]
    for e in res["palette"]:
        assert PALETTE_KEYS <= set(e), set(e)
        assert e["mode"] in ("light", "dark")


def test_dark_roles(dark):
    sc, res = dark
    _check_roles(res, {"background": "#000000", "surface": "#1C1C1E", "accent": "#0A84FF"},
                 sc.rgb.shape[:2])


def test_photo_does_not_pollute(photo):
    sc, res = photo
    assert de_hex(res["roles"]["accent"]["value"], "#007AFF") < 2
    rng = np.random.default_rng(0)
    samples = []
    for (x, y, w, h) in ((16, 530, 358, 100), (210, 392, 150, 110)):
        x0, y0, x1, y1 = (int(v * sc.scale) for v in (x, y, x + w, y + h))
        ys = rng.integers(y0, y1, 50)
        xs = rng.integers(x0, x1, 50)
        samples.append(sc.rgb[ys, xs])
    labs = rgb_to_lab(np.concatenate(samples).astype(np.float64))
    for e in res["palette"]:
        lab = rgb_to_lab(np.array(hex_to_rgb(e["hex"]), dtype=np.float64))
        if np.hypot(lab[1], lab[2]) <= 20 or de_hex(e["hex"], "#007AFF") < 2:
            continue
        assert float(delta_e(lab, labs).min()) >= 10, e["hex"]


def test_jpeg_roles(light_jpeg):
    sc, res = light_jpeg
    _check_roles(res, {"background": "#F2F2F7", "surface": "#FFFFFF", "accent": "#007AFF"},
                 sc.rgb.shape[:2])


def test_status_row_is_not_app_contrast():
    """Pixel 10 Spotify playlist: the white status text over a light cover gave a false 1.35:1 failure."""
    from app_design_md.colors import contrast_pairs
    from app_design_md.screens import Screen
    from app_design_md.typography import TextLine

    sc = 2.625
    screen = Screen(file="a.png", path="a.png", rgb=np.full((2424, 1080, 3), 255, np.uint8), scale=sc,
                    width_pt=1080 / sc, platform="android", scale_confidence=0.6)

    def tl(text, box, fg, bg):
        return TextLine(file="a.png", text=text, box=box, size_pt=box[3] / sc / 0.7, cap_px=box[3] * 0.7,
                        x_px=None, weight=400, fg=fg, bg=bg, baseline_y=float(box[1] + box[3]),
                        left_x=float(box[0]), score=0.95)

    lines = [tl("09:41 M", (93, 73, 154, 29), "#FFFFFF", "#DEDEDE"),
             tl("100", (921, 60, 82, 55), "#FFFFFF", "#DEDEDE"),
             tl("Playlist title", (60, 900, 500, 50), "#000000", "#FFFFFF")]
    pairs = contrast_pairs([screen], {"a.png": lines})
    assert [(p["fg"], p["bg"]) for p in pairs] == [("#000000", "#FFFFFF")], pairs
