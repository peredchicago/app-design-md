"""Palette pollution: blurred zones, edge strips, small logos, near-duplicate colours."""
import pytest

from app_design_md.colors import analyze_colors
from util import de_hex, load_one


def _rect(x, y, w, h, color, radius=0):
    return {"x": x, "y": y, "w": w, "h": h, "radius": radius, "color": color}


def _spec(**kw):
    s = {"scale": 3, "width": 390, "height": 844, "bg": "#FFFFFF", "status_bar": False,
         "rects": [], "texts": [], "lines": []}
    s.update(kw)
    return s


def _palette(spec, tmp_path):
    sc = load_one(spec, tmp_path)
    return analyze_colors([sc])


def _has(res, hexv, tol=3.0):
    return [e for e in res["palette"] if de_hex(e["hex"], hexv) < tol]


@pytest.mark.parametrize("blur", [1.5, 2.5, 3])
def test_blurred_zones_not_in_palette(tmp_path, blur):
    spec = _spec(
        rects=[_rect(16, 300, 358, 120, "#F2F2F7", 12), _rect(16, 460, 170, 100, "#E5F0FF", 12)],
        blurs=[{"kind": "bar", "x": 40, "y": 100, "w": 65, "h": 8, "radius": 4, "color": "#D8DADC", "blur": blur},
               {"kind": "disc", "x": 250, "y": 90, "w": 40, "h": 40, "color": "#C9B8A8", "blur": blur}])
    res = _palette(spec, tmp_path)
    assert not _has(res, "#D8DADC"), res["palette"]
    assert not _has(res, "#C9B8A8"), res["palette"]
    assert _has(res, "#F2F2F7", 1.0) and _has(res, "#E5F0FF", 1.0)
    # nothing else than the sharp colours (no blur halo such as #FCFCFC)
    for e in res["palette"]:
        assert any(de_hex(e["hex"], c) < 0.5 for c in ("#FFFFFF", "#F2F2F7", "#E5F0FF")), e


def test_card_with_drop_shadow_stays_surface(tmp_path):
    spec = _spec(bg="#F2F2F7", rects=[_rect(16, 200, 358, 200, "#FFFFFF", 12)],
                 shadows=[{"x": 16, "y": 200, "w": 358, "h": 200, "radius": 12, "blur": 6, "dy": 4}])
    res = _palette(spec, tmp_path)
    surf = res["roles"]["surface"]
    assert surf.get("value", "").upper() == "#FFFFFF", res["roles"]


def test_edge_strip_not_in_palette(tmp_path):
    spec = _spec(rects=[_rect(16, 200, 300, 200, "#F2F2F7", 12), _rect(388, 0, 2, 844, "#191F1B")])
    res = _palette(spec, tmp_path)
    assert not _has(res, "#191F1B", 1.0), res["palette"]


def test_small_logo_is_icon_not_role(tmp_path):
    spec = _spec(bg="#000000", rects=[_rect(0, 0, 390, 52, "#000000"), _rect(16, 15, 22, 22, "#FFFFFF"),
                                      _rect(16, 300, 358, 200, "#1C1C1E", 12)])
    res = _palette(spec, tmp_path)
    for e in _has(res, "#FFFFFF", 1.0):
        assert e["role"] == "icon", e
        assert e.get("small_shapes_only") is True
    for name, m in res["roles"].items():
        if isinstance(m, dict) and m.get("value"):
            assert m["value"].upper() != "#FFFFFF" or name.startswith("text_"), (name, m)


def test_near_duplicates_merged(tmp_path):
    spec = _spec(rects=[_rect(16, 300, 120, 60, "#DFE4E9"), _rect(200, 500, 70, 40, "#DCE2E8")])
    res = _palette(spec, tmp_path)
    ents = [e for e in res["palette"] if de_hex(e["hex"], "#DFE4E9") < 2.5]
    assert len(ents) == 1, ents
    assert ents[0]["hex"].upper() == "#DFE4E9"
    assert [m["hex"].upper() for m in ents[0]["merged"]] == ["#DCE2E8"]


def test_distinct_tokens_not_merged(tmp_path):
    spec = _spec(rects=[_rect(0, 300, 390, 150, "#F6F8FA")])
    res = _palette(spec, tmp_path)
    assert res["roles"]["background"]["value"].upper() == "#FFFFFF"
    assert res["roles"]["surface"]["value"].upper() == "#F6F8FA"
    assert len(_has(res, "#F6F8FA", 0.5)) == 1 and len(_has(res, "#FFFFFF", 0.5)) == 1
