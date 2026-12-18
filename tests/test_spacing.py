import pytest

import synth
from app_design_md.spacing import analyze_spacing
from app_design_md.typography import read_text
from util import load_one, num


@pytest.fixture(scope="module")
def sp(tmp_path_factory):
    sc = load_one(synth.TRUTH_LIGHT, tmp_path_factory.mktemp("sp"))
    lines = {sc.file: read_text(sc)}
    return analyze_spacing([sc], lines)


def near(m, target, tol):
    assert m["value"] is not None, m
    assert abs(num(m) - target) <= tol, (num(m), target)


def test_margins_gutter(sp):
    near(sp["margin_horizontal"], 16, 1)
    near(sp["gutter"], 12, 1)


def test_radii(sp):
    vals = [num(r) for r in sp["radii"] if r.get("kind") != "pill"]
    assert any(abs(v - 12) <= 2 for v in vals), vals
    assert any(abs(v - 20) <= 2 for v in vals), vals
    pills = [r for r in sp["radii"] if r.get("kind") == "pill"]
    assert len(pills) == 1, sp["radii"]
    assert pills[0]["value"] == "full" and pills[0]["unit"] == "capsule"
    assert any(abs(h - 25) <= 2 for h in pills[0]["half_height_pt"]), pills[0]
    assert all("confirmed" in r for r in sp["radii"])


def test_bars(sp):
    near(sp["list_row_height"], 44, 1)
    near(sp["tab_bar_height"], 83, 1)
    near(sp["nav_bar_height"], 44, 1)
    near(sp["status_bar_height"], 47, 1)


def test_grid_and_touch(sp):
    assert sp["grid"]["value"] in (4, 8)
    assert any(abs(num(t) - 50) <= 1 for t in sp["touch_targets"])


def test_grid_weighted_by_occurrences():
    # GitHub-like: margin 16 (x6), padding 16.5 (x6), gutter 8 (x4), stack 8 (x8) and a few
    # one-off content heights. Counting distinct values said "no grid"; occurrences say 8.
    from app_design_md.measure import measured
    from app_design_md.spacing import _grid

    def m(v, n):
        return measured(v, "pt", [{"file": "a.png", "box": [0, 0, 1, 1]}], n, 1, 0.9)

    class _S:
        def __init__(self, h):
            self.h = h

        def src(self):
            return {"file": "a.png", "box": [0, 0, 1, 1]}

    class _C:
        scale, file = 1.0, "a.png"
        shapes = [_S(h) for h in (53, 26, 28.5, 114, 129)]

    g = _grid([_C()], [m(16, 6), m(16.5, 6), m(8, 4), m(8, 8), None])
    assert g["value"] == 8, g


def test_sources(sp):
    def walk(o):
        if isinstance(o, dict):
            if "value" in o and o["value"] is not None and "unit" in o:
                yield o
            for v in o.values():
                yield from walk(v)
        elif isinstance(o, list):
            for v in o:
                yield from walk(v)
    ms = list(walk(sp))
    assert ms
    for m in ms:
        assert m["sources"], m


@pytest.mark.parametrize("spec_name", ["TRUTH_LIGHT", "TRUTH_DARK"])
def test_jpeg(spec_name, tmp_path):
    sc = load_one(getattr(synth, spec_name), tmp_path, "s.jpg", jpeg=True)
    r = analyze_spacing([sc], {sc.file: read_text(sc)})
    near(r["margin_horizontal"], 16, 1)
    near(r["gutter"], 12, 1)
    vals = [num(m) for m in r["radii"] if m.get("kind") != "pill"]
    assert any(abs(v - 12) <= 2 for v in vals), vals
    assert any(abs(v - 20) <= 2 for v in vals), vals
    assert any(m.get("kind") == "pill" and any(abs(h - 25) <= 2 for h in m["half_height_pt"])
               for m in r["radii"]), r["radii"]
    near(r["tab_bar_height"], 83, 1)
    near(r["nav_bar_height"], 44, 1)


def test_radii_confirmation_gate():
    """A radius is confirmed only with >= 2 occurrences and confidence >= 0.8."""
    from app_design_md.spacing import _Shape, _radii

    class Reg:  # minimal context: _radii only reads shapes, scale, W, H
        pass

    def shape(r, x0=20, y0=100):
        s = _Shape("a.png", x0, y0, x0 + 200, y0 + 100, None)
        s.kind, s.r_px, s.ncorners = "rounded", r * 2.0, 4
        return s

    def pill(y0):
        s = _Shape("a.png", 20, y0, 320, y0 + 100, None)
        s.kind, s.r_px, s.ncorners = "pill", 50.0, 4
        return s

    c = Reg()
    c.scale, c.W, c.H, c.file = 2.0, 400, 2000, "a.png"
    c.shapes = [shape(12, y0=100 + 150 * i) for i in range(5)] + [shape(30, y0=1000), shape(30, y0=1200)] \
        + [pill(1500), pill(1700), pill(1850)]
    out = _radii([c])
    byk = {(m["kind"], m["value"]): m for m in out}
    assert byk[("rounded", 12.0)]["confirmed"] is True
    assert byk[("rounded", 30.0)]["confirmed"] is False  # 2 shapes: confidence < 0.8
    assert byk[("rounded", 30.0)]["occurrences"] == 2
    pills = [m for m in out if m["kind"] == "pill"]
    assert len(pills) == 1 and pills[0]["value"] == "full"
    assert pills[0]["occurrences"] == 3 and pills[0]["half_height_pt"] == [25.0]
    assert pills[0]["confirmed"] == (pills[0]["occurrences"] >= 2 and pills[0]["confidence"] >= 0.8)


def test_android_status_row_not_measured():
    import numpy as np
    from app_design_md.screens import Screen
    from app_design_md.typography import TextLine

    sc = 2.625
    img = np.full((2424, 1080, 3), 255, dtype=np.uint8)
    img[74:102, 800:900] = 40  # signal icons inside the status row
    screen = Screen(file="a.png", path="a.png", rgb=img, scale=sc, width_pt=1080 / sc,
                    platform="android", scale_confidence=0.9)

    def tl(text, x, y, w, h):
        return TextLine(file="a.png", text=text, box=(x, y, w, h), size_pt=h / sc / 0.7,
                        cap_px=h * 0.7, x_px=None, weight=400, fg="#000000", bg="#FFFFFF",
                        baseline_y=float(y + h), left_x=float(x), score=0.95)

    lines = [tl("09:41 M", 89, 65, 166, 43), tl("100D ' 0", 755, 65, 248, 47),
             tl("Hello world", 60, 400, 400, 50)]
    res = analyze_spacing([screen], {"a.png": lines})
    m = res["status_bar_height"]
    assert m["value"] is None, m
    assert "Android status bar height depends on the device" in str(m), m
