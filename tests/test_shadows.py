"""CSS box-shadow measurement against known-truth synthetic screens (PNG and JPEG q80)."""
import pytest

import synth
from app_design_md.colorutil import hex_to_rgb
from app_design_md.shadows import analyze_shadows
from util import load_one, num

MODES = ("png", "jpeg")
WITH_SHADOW = [n for n, (_, e) in synth.SHADOW_TRUTHS.items() if e is not None]
NO_SHADOW = [n for n, (_, e) in synth.SHADOW_TRUTHS.items() if e is None]
# the second level of the two-level screen is made of short cards (80 pt): their left / right
# sides are too short for a 30 pt blur, so only the vertical offset is measurable there
OFFSET_X_UNKNOWN = {("two_levels", 1)}
# other screens of the suite: no shadow anywhere
EXISTING = {"truth_light": synth.TRUTH_LIGHT, "truth_dark": synth.TRUTH_DARK,
            "truth_photo": synth.TRUTH_PHOTO}


def _run(spec, folder, mode):
    sc = load_one(spec, folder, "s.jpg" if mode == "jpeg" else "s.png", jpeg=(mode == "jpeg"))
    return analyze_shadows([sc], {})


@pytest.fixture(scope="module")
def results(tmp_path_factory):
    out = {}
    for name, (spec, _) in synth.SHADOW_TRUTHS.items():
        for mode in MODES:
            out[(name, mode)] = _run(spec, tmp_path_factory.mktemp("%s_%s" % (name, mode)), mode)
    for name, spec in EXISTING.items():
        for mode in MODES:
            out[(name, mode)] = _run(spec, tmp_path_factory.mktemp("%s_%s" % (name, mode)), mode)
    return out


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("name", WITH_SHADOW)
def test_shadow_levels_match_truth(results, name, mode):
    expected = synth.SHADOW_TRUTHS[name][1]
    expected = expected if isinstance(expected, list) else [expected]
    res = results[(name, mode)]
    assert "levels" in res, res
    levels = res["levels"]
    assert len(levels) == len(expected), [(l["blur"]["value"], l["opacity"]["value"]) for l in levels]
    for i, (lv, ex) in enumerate(zip(levels, expected)):
        assert lv["name"] == "level%d" % (i + 1)
        assert abs(num(lv["blur"]) - ex["blur"]) <= 2, (name, mode, lv["blur"])
        assert abs(num(lv["spread"]) - ex["spread"]) <= 1.5, (name, mode, lv["spread"])
        if (name, i) in OFFSET_X_UNKNOWN:
            assert lv["offset_x"]["value"] is None
            assert lv["offset_x"]["reason"] == "needs both left and right sides free"
        else:
            assert abs(num(lv["offset_x"]) - ex["x"]) <= 1, (name, mode, lv["offset_x"])
        assert abs(num(lv["offset_y"]) - ex["y"]) <= 1, (name, mode, lv["offset_y"])
        assert abs(num(lv["opacity"]) - ex["alpha"]) <= 0.05, (name, mode, lv["opacity"])
        r, g, b = hex_to_rgb(num(lv["color"]))
        assert max(r, g, b) <= 8, (name, mode, lv["color"])
        assert lv["fit_r2"] >= 0.95
        assert lv["occurrences"] >= 2


@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("name", NO_SHADOW + list(EXISTING))
def test_no_shadow_not_measured(results, name, mode):
    res = results[(name, mode)]
    assert "levels" not in res, res
    assert res["value"] is None and res["status"] == "not measured"
    assert res["reason"]
    assert isinstance(res["rejected"], dict)


def test_no_shadow_reasons(results):
    assert results[("none_plain", "png")]["reason"] == "no falloff around surfaces"
    assert results[("none_border", "png")]["reason"].startswith("edge too sharp")
    assert results[("none_gradient", "png")]["reason"] in ("background not uniform",
                                                            "no falloff around surfaces")


@pytest.mark.parametrize("mode", MODES)
def test_output_carries_sources_and_rejections(results, mode):
    res = results[("light_a", mode)]
    assert res["checked"] == 3 and res["rejected"] == {}
    lv = res["levels"][0]
    assert lv["model"].startswith("css box-shadow")
    assert lv["occurrences"] == 3 and lv["screens"] == 1
    assert 0 < lv["confidence"] <= 0.95
    assert len(lv["sources"]) == 3
    for s in lv["sources"]:
        assert s["file"] == "s.jpg" if mode == "jpeg" else s["file"] == "s.png"
        x, y, w, h = s["box"]
        assert w > 0 and h > 0
    for key in ("blur", "spread", "offset_x", "offset_y", "opacity", "color"):
        v = lv[key]
        assert v["sources"] and v["occurrences"] == 3 and "uncertainty" in v
    two = results[("two_levels", mode)]
    assert [l["name"] for l in two["levels"]] == ["level1", "level2"]
    assert two["levels"][0]["blur"]["value"] < two["levels"][1]["blur"]["value"]
    rej = results[("none_plain", mode)]["rejected"]
    assert rej and sum(rej.values()) == results[("none_plain", mode)]["checked"] == 3
