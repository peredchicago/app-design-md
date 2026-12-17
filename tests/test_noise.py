"""Non-regression tests for the noise seen on real (web, photo-heavy) captures."""
import copy
import re

import pytest

import synth
from app_design_md.colors import analyze_colors
from app_design_md.spacing import analyze_spacing
from app_design_md.typography import TextLine, analyze_typography, read_text, ui_lines
from util import load_one, num


def _rect(x, y, w, h, color, radius=0):
    return {"x": x, "y": y, "w": w, "h": h, "radius": radius, "color": color}


# ------------------------------------------------------------ 1. status bar

@pytest.fixture(scope="module")
def no_status(tmp_path_factory):
    spec = copy.deepcopy(synth.TRUTH_LIGHT)
    spec["status_bar"] = False
    # a web page header: short text in the top 60 pt that is NOT a status bar
    spec["texts"].append({"x": 16, "baseline": 36, "text": "Explore", "size": 18, "weight": 600,
                          "color": "#000000"})
    sc = load_one(spec, tmp_path_factory.mktemp("nostatus"))
    return analyze_spacing([sc], {sc.file: read_text(sc)})


def test_no_status_bar_not_inferred(no_status):
    st = no_status["status_bar_height"]
    assert st["value"] is None, st
    assert "no status bar" in st["reason"]


def test_nav_bar_measured_from_top_without_status_bar(no_status):
    nav = no_status["nav_bar_height"]
    assert nav["value"] is not None, nav
    assert abs(num(nav) - 91) <= 1, nav


# ------------------------------------------------------------ 2. plausible bars

def _no_tab_spec(rule_y):
    """TRUTH_LIGHT without its tab bar; a full-width hairline at rule_y instead."""
    s = copy.deepcopy(synth.TRUTH_LIGHT)
    s["rects"] = [r for r in s["rects"] if r["y"] != 761]
    s["lines"] = [ln for ln in s["lines"] if ln["y"] != 761]
    s["texts"] = [t for t in s["texts"] if t["baseline"] != 800]
    s["lines"].append({"x": 0, "y": rule_y, "w": 390, "thickness_pt": 0.33, "color": "#C6C6C8"})
    return s


@pytest.mark.parametrize("rule_y", [814, 774], ids=["30pt_from_bottom", "70pt_empty_band"])
def test_fake_tab_bar_not_measured(rule_y, tmp_path):
    sc = load_one(_no_tab_spec(rule_y), tmp_path)
    r = analyze_spacing([sc], {sc.file: read_text(sc)})
    tb = r["tab_bar_height"]
    assert tb["value"] is None, tb
    assert tb["reason"]


def test_real_tab_bar_kept(tmp_path):
    sc = load_one(synth.TRUTH_LIGHT, tmp_path)
    r = analyze_spacing([sc], {sc.file: read_text(sc)})
    assert abs(num(r["tab_bar_height"]) - 83) <= 1


def test_implausible_nav_bar_not_measured(tmp_path):
    s = copy.deepcopy(synth.TRUTH_LIGHT)
    s["status_bar"] = False
    s["lines"] = [ln for ln in s["lines"] if ln["y"] != 91]
    s["lines"].append({"x": 0, "y": 200, "w": 390, "thickness_pt": 0.33, "color": "#C6C6C8"})
    sc = load_one(s, tmp_path)
    nav = analyze_spacing([sc], {sc.file: read_text(sc)})["nav_bar_height"]
    assert nav["value"] is None, nav


# ------------------------------------------------------------ 3. radii

def test_edge_banner_gives_no_radius(tmp_path):
    s = copy.deepcopy(synth.TRUTH_LIGHT)
    s["rects"].append(_rect(0, 728, 120, 28, "#34C759"))   # flush left, above the tab bar
    sc = load_one(s, tmp_path)
    r = analyze_spacing([sc], {sc.file: read_text(sc)})
    nums = [m for m in r["radii"] if m.get("kind") != "pill"]
    assert not any(m.get("kind") == "square" or num(m) < 1 for m in nums), r["radii"]
    vals = [num(m) for m in nums]
    for m in r["radii"]:
        if m.get("kind") == "pill":
            vals += m["half_height_pt"]
    for target in (12, 20, 25):
        assert any(abs(v - target) <= 2 for v in vals), (target, vals)


# ------------------------------------------------------------ 4. non-UI text

HOLIDAY = {"x": 40, "baseline": 590, "text": "Holiday hits", "size": 30, "weight": 700,
           "color": "#000000"}


@pytest.fixture(scope="module")
def photo_text(tmp_path_factory):
    spec = copy.deepcopy(synth.TRUTH_PHOTO)
    spec["photo"] = {"x": 16, "y": 524, "w": 358, "h": 110, "seed": 1}   # wide enough for the text
    spec["overlay_texts"] = [HOLIDAY]
    sc = load_one(spec, tmp_path_factory.mktemp("phototext"))
    return sc, read_text(sc)


def test_ui_lines_drops_text_over_photo(photo_text):
    sc, lines = photo_text
    assert any("holiday" in l.text.lower() for l in lines), "precondition: OCR reads the overlay"
    raw = analyze_typography([sc], {sc.file: lines})
    assert any("holiday" in e["sample"].lower() for e in raw["scale"] + raw["other_sizes"])
    kept = ui_lines(sc, lines)
    assert not any("holiday" in l.text.lower() for l in kept)
    res = analyze_typography([sc], {sc.file: kept})
    assert not any("holiday" in e["sample"].lower()
                   for e in res["scale"] + res["other_sizes"]), res["scale"]
    sizes = [num(e["size_pt"]) for e in res["scale"]]
    for target in (34, 22, 17):
        assert any(abs(s - target) <= 1 for s in sizes), (target, sizes)


def test_ui_lines_keeps_normal_ui_text(tmp_path):
    sc = load_one(synth.TRUTH_LIGHT, tmp_path)
    lines = read_text(sc)
    kept = ui_lines(sc, lines)
    wanted = [l for l in lines if l.score >= 0.7 and l.size_pt >= 7]
    assert wanted and len(kept) == len(wanted)


def _line(sc, text, size, weight, i, score=0.95, fg="#000000"):
    y = (300 + 40 * i) * 3
    return TextLine(file=sc.file, text=text, box=(48, y, 40 * len(text), int(size * 3 * 0.7)),
                    size_pt=size, cap_px=size * 3 * 0.705, x_px=None, weight=weight, fg=fg,
                    bg="#FFFFFF", baseline_y=float(y + size * 2), left_x=48.0, score=score)


def test_ui_lines_drops_low_score_and_tiny(tmp_path):
    sc = load_one(synth.TRUTH_LIGHT, tmp_path)
    lines = [_line(sc, "Hello world", 17, 400, 0), _line(sc, "Noisy words", 17, 400, 1, score=0.6),
             _line(sc, "Tiny print", 6, 400, 2)]
    kept = ui_lines(sc, lines)
    assert [l.text for l in kept] == ["Hello world"]


# ------------------------------------------------------------ 5. type scale

@pytest.fixture(scope="module")
def light_screen(tmp_path_factory):
    return load_one(synth.TRUTH_LIGHT, tmp_path_factory.mktemp("ts"))


def test_weight_family_merges_regular_and_medium(light_screen):
    sc = light_screen
    lines = [_line(sc, "Regular line one", 17, 400, 0), _line(sc, "Medium line two", 17, 500, 1),
             _line(sc, "Regular line three", 17.3, 400, 2)]
    res = analyze_typography([sc], {sc.file: lines})
    assert len(res["scale"]) == 1, res["scale"]
    e = res["scale"][0]
    assert e["weight"]["value"] == 400          # median class weighted by characters
    assert e["size_pt"]["occurrences"] == 3


def test_bold_family_stays_apart(light_screen):
    sc = light_screen
    lines = [_line(sc, "Regular line one", 17, 400, 0), _line(sc, "Regular line two", 17, 400, 1),
             _line(sc, "Bold heading", 17, 600, 2), _line(sc, "Bolder heading", 17, 700, 3)]
    res = analyze_typography([sc], {sc.file: lines})
    assert len(res["scale"]) == 2, [(e["role"], e["weight"]["value"]) for e in res["scale"]]


def test_single_short_entry_not_published(light_screen):
    sc = light_screen
    lines = [_line(sc, "Regular line one", 17, 400, 0), _line(sc, "Regular line two", 17, 400, 1),
             _line(sc, "Odd", 15, 400, 2)]
    res = analyze_typography([sc], {sc.file: lines})
    assert [num(e["size_pt"]) for e in res["scale"]] == [17]
    lines.append(_line(sc, "Odd long single line", 15, 400, 3))   # >= 12 characters: kept
    res = analyze_typography([sc], {sc.file: lines})
    assert sorted(num(e["size_pt"]) for e in res["scale"]) == [15, 17]


def test_duplicate_role_names_are_simple(light_screen):
    sc = light_screen
    lines = []
    for i, size in enumerate((17, 17, 18.2, 18.2, 19.4, 19.4, 21, 21)):
        lines.append(_line(sc, "Some text line %d" % i, size, 400, i))
    res = analyze_typography([sc], {sc.file: lines})
    roles = [e["role"] for e in res["scale"]]
    assert len(set(roles)) == len(roles), roles
    assert not any(re.search(r"_\d+_\d+$", r) for r in roles), roles


# ------------------------------------------------------------ 6. text roles

def test_white_on_black_banner_is_not_a_text_role(tmp_path):
    s = copy.deepcopy(synth.TRUTH_LIGHT)
    s["texts"] = [t for t in s["texts"] if t["baseline"] not in (560, 582, 604)]
    s["rects"].append(_rect(16, 520, 358, 60, "#000000"))
    s["texts"].append({"x": 28, "baseline": 556, "text": "Special offer today only",
                       "size": 17, "weight": 600, "color": "#FFFFFF"})
    sc = load_one(s, tmp_path)
    lines = read_text(sc)
    assert any("special" in l.text.lower() for l in lines), "precondition: OCR reads the banner"
    roles = analyze_colors([sc], {sc.file: lines})["roles"]
    assert roles["text_tertiary"].get("value") != "#FFFFFF", roles["text_tertiary"]
    for k in ("text_primary", "text_secondary"):
        assert roles[k].get("value") != "#FFFFFF", roles[k]
