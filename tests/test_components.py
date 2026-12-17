"""Components (buttons, chips, fields, cards, list rows) and WCAG contrast on the synthetic truths."""
import pytest

import synth
from app_design_md.colors import analyze_colors, contrast_pairs
from app_design_md.components import analyze_components
from app_design_md.typography import analyze_typography, read_text, ui_lines
from util import de_hex, load_one, num


def _run(spec, folder):
    sc = load_one(spec, folder)
    lines = ui_lines(sc, read_text(sc))
    by = {sc.file: lines}
    colors = analyze_colors([sc], by)
    typo = analyze_typography([sc], by)
    return sc, by, analyze_components([sc], by, typo, colors), contrast_pairs([sc], by)


@pytest.fixture(scope="module")
def light(tmp_path_factory):
    return _run(synth.TRUTH_LIGHT, tmp_path_factory.mktemp("cl"))


@pytest.fixture(scope="module")
def dark(tmp_path_factory):
    return _run(synth.TRUTH_DARK, tmp_path_factory.mktemp("cd"))


def _of(comps, kind):
    return [c for c in comps if c["kind"] == kind]


def _pair(pairs, fg, bg):
    hit = [p for p in pairs if de_hex(p["fg"], fg) < 3 and de_hex(p["bg"], bg) < 3]
    assert hit, (fg, bg, [(p["fg"], p["bg"]) for p in pairs])
    return hit[0]


def test_button(light):
    _, _, comps, _ = light
    btns = _of(comps, "button")
    assert btns, comps
    b = btns[0]
    assert de_hex(b["fill"]["value"], "#007AFF") < 2
    assert b["radius"]["kind"] == "pill" and b["radius"]["value"] == "full"
    assert abs(num(b["height"]) - 50) <= 1
    assert abs(num(b["label"]["size_pt"]) - 17) <= 1
    assert num(b["label"]["weight"]) >= 600
    assert de_hex(b["label"]["color"]["value"], "#FFFFFF") < 2
    assert b["padding_horizontal"]["value"] is None
    assert "full-width" in b["padding_horizontal"]["reason"]
    assert b["variant"] == "filled"
    assert b["border"]["value"] is None


def test_button_dark(dark):
    _, _, comps, _ = dark
    b = _of(comps, "button")[0]
    assert de_hex(b["fill"]["value"], "#0A84FF") < 2


def test_cards(light):
    _, _, comps, _ = light
    cards = _of(comps, "card")
    assert any(de_hex(c["fill"]["value"], "#FFFFFF") < 2 and abs(num(c["radius"]) - 12) <= 2
               for c in cards), cards
    assert any(c["radius"]["kind"] == "rounded" and abs(num(c["radius"]) - 20) <= 2 for c in cards)
    for c in cards:
        assert c["height"]["value"] is None and "content-driven" in c["height"]["reason"]
        assert c["variant"] == "card"


def test_list_row(light):
    _, _, comps, _ = light
    rows = _of(comps, "list_row")
    assert rows
    assert abs(num(rows[0]["height"]) - 44) <= 1
    assert de_hex(rows[0]["separator"]["value"], "#C6C6C8") < 2


def test_order(light):
    _, _, comps, _ = light
    order = ["button", "chip", "text_field", "card", "list_row"]
    idx = [order.index(c["kind"]) for c in comps]
    assert idx == sorted(idx)


def _walk(o, path=""):
    if isinstance(o, dict):
        if isinstance(o.get("value"), (int, float)) and not isinstance(o["value"], bool):
            yield path, o
        for k, v in o.items():
            yield from _walk(v, path + "/" + str(k))


@pytest.mark.parametrize("fx", ["light", "dark"])
def test_provenance_and_inferred(fx, request):
    _, _, comps, _ = request.getfixturevalue(fx)
    assert comps
    for c in comps:
        assert c["inferred"] is True
        assert c["sources"] and len(c["sources"]) <= 8
        assert isinstance(c["confirmed"], bool)
        for path, m in _walk(c):
            assert m.get("sources"), (c["kind"], path)


def test_contrast_light(light):
    _, _, _, pairs = light
    p = _pair(pairs, "#000000", "#FFFFFF")
    assert abs(p["ratio"] - 21) <= 0.5 and p["aaa"] == "pass" and p["aa"] == "pass"
    g = _pair(pairs, "#8E8E93", "#F2F2F7")
    assert abs(g["ratio"] - 2.95) <= 0.3
    assert g["aa"] == "fail" and g["aaa"] == "fail"
    assert g["min_size_pt"] <= 13 and g["sources"] and len(g["sources"]) <= 4
    assert g["mode"] == "light" and g["large_text"] is False
    chars = [q["chars"] for q in pairs]
    assert chars == sorted(chars, reverse=True)


def test_contrast_dark(dark):
    _, _, _, pairs = dark
    p = _pair(pairs, "#FFFFFF", "#1C1C1E")
    assert p["mode"] == "dark" and p["aaa"] == "pass"


def test_wcag_large_text_is_24px_or_bold_18_67px():
    # WCAG large scale is 18 pt / 14 pt bold in typographic points = 24 / 18.67 CSS px
    from app_design_md.colors import _is_large
    assert not _is_large(18.0, 400) and not _is_large(17.0, 700)
    assert _is_large(24.0, 400) and _is_large(19.0, 700) and not _is_large(19.0, 600)
