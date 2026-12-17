import pytest

import synth
from app_design_md.typography import analyze_typography, read_text
from util import load_one, num

TRUTHS = [t for t in synth.TRUTH_LIGHT["texts"] if t["size"] >= 12]


@pytest.fixture(scope="module", params=["png", "jpeg"])
def ty(request, tmp_path_factory):
    jpeg = request.param == "jpeg"
    sc = load_one(synth.TRUTH_LIGHT, tmp_path_factory.mktemp(request.param),
                  "s.jpg" if jpeg else "s.png", jpeg=jpeg)
    lines = read_text(sc)
    return request.param, lines, analyze_typography([sc], {sc.file: lines})


@pytest.mark.parametrize("t", TRUTHS, ids=lambda t: t["text"])
def test_each_text_found(ty, t):
    _, lines, _ = ty
    word = t["text"].split()[0].lower()
    ok = [l for l in lines if word in l.text.lower() and abs(l.size_pt - t["size"]) <= 1]
    assert ok, (t["text"], [(l.text, l.size_pt) for l in lines])


def test_weights(ty):
    kind, lines, _ = ty
    if kind != "png":
        pytest.skip("weights checked on PNG")
    big = [l for l in lines if "settings" in l.text.lower()]
    row = [l for l in lines if "airplane" in l.text.lower()]
    assert big and big[0].weight >= 600
    assert row and row[0].weight <= 500


def test_scale(ty):
    _, _, res = ty
    assert res["font_family"]["status"] == "assumed"
    sizes = [num(e["size_pt"]) if "size_pt" in e else num(e) for e in res["scale"]]
    for target in (34, 22, 17, 13, 12):
        assert any(abs(s - target) <= 1 for s in sizes), (target, sizes)


def test_line_height_and_roles(ty):
    kind, _, res = ty
    if kind != "png":
        pytest.skip("line height checked on PNG")
    e17 = [e for e in res["scale"] if abs(num(e["size_pt"]) - 17) <= 1]
    assert any(abs(num(e["line_height_pt"]) - 22) <= 1 for e in e17 if e.get("line_height_pt"))
    # entries carry `chars` (character count) for the "most frequent" criterion
    assert max(res["scale"], key=lambda e: e["chars"])["role"] == "body"
    e34 = [e for e in res["scale"] if abs(num(e["size_pt"]) - 34) <= 1]
    assert e34 and e34[0]["role"] == "large_title"
