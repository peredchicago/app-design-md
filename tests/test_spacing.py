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
    vals = [num(r) for r in sp["radii"]]
    assert any(abs(v - 12) <= 2 for v in vals), vals
    assert any(abs(v - 20) <= 2 for v in vals), vals
    assert any(r.get("kind") == "pill" or abs(num(r) - 25) <= 2 for r in sp["radii"])


def test_bars(sp):
    near(sp["list_row_height"], 44, 1)
    near(sp["tab_bar_height"], 83, 1)
    near(sp["nav_bar_height"], 44, 1)
    near(sp["status_bar_height"], 47, 1)


def test_grid_and_touch(sp):
    assert sp["grid"]["value"] in (4, 8)
    assert any(abs(num(t) - 50) <= 1 for t in sp["touch_targets"])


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
    vals = [num(m) for m in r["radii"]]
    assert any(abs(v - 12) <= 2 for v in vals), vals
    assert any(abs(v - 20) <= 2 for v in vals), vals
    assert any(m.get("kind") == "pill" and abs(num(m) - 25) <= 2 for m in r["radii"]), r["radii"]
    near(r["tab_bar_height"], 83, 1)
    near(r["nav_bar_height"], 44, 1)
