from types import SimpleNamespace

import pytest

import synth
from app_design_md.typography import TextLine, analyze_typography, font_metrics, read_text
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


# ------------------------------------------------------------ ladder roles, metrics, snapping

LADDER = {"large_title", "title_1", "title_2", "title_3", "headline", "body", "callout",
          "subheadline", "footnote", "caption_1", "caption_2"}


def _fake_screen():
    return SimpleNamespace(file="a.png", scale=3, scale_confidence=0.95, platform="ios")


def _tl(i, text, size, weight, fg):
    y = (200 + 30 * i) * 3
    return TextLine(file="a.png", text=text, box=(48, y, 40 * len(text), int(size * 3 * 0.7)),
                    size_pt=size, cap_px=size * 3 * 0.705, x_px=None, weight=weight, fg=fg,
                    bg="#FFFFFF", baseline_y=float(y + size * 2), left_x=48.0, score=0.95)


def _github_like():
    sc = _fake_screen()
    grey, black = "#59636E", "#1F2328"
    spec = [("Body text in grey, a long line", 14, 400, grey),
            ("Another grey body line here", 14, 400, grey),
            ("Black body", 14, 400, black),
            ("Black two", 14, 400, black),
            ("Semibold body label", 14, 600, black),
            ("Semibold body label two", 14, 600, black),
            ("Regular sixteen", 16, 400, black),
            ("Regular sixteen too", 16, 400, black),
            ("Semibold sixteen heading", 16, 600, black),
            ("Semibold sixteen heading two", 16, 600, black),
            ("Eighteen semibold title", 18, 600, black),
            ("Eighteen semibold again", 18, 600, black),
            ("Small twelve text", 12, 400, grey),
            ("Small twelve text two", 12, 400, grey),
            ("Tiny bold", 10.5, 700, grey),
            ("Tiny bold two", 10.5, 700, grey)]
    lines = [_tl(i, *s) for i, s in enumerate(spec)]
    return sc, lines


def test_ladder_roles_github_like():
    sc, lines = _github_like()
    res = analyze_typography([sc], {sc.file: lines})
    by_role = {e["role"]: e for e in res["scale"]}
    assert len(by_role) == len(res["scale"])
    assert set(by_role) <= LADDER, set(by_role)
    assert {r: num(by_role[r]["size_pt"]) for r in by_role} == {
        "title_2": 18, "title_3": 16, "body": 14, "headline": 14, "subheadline": 12,
        "footnote": 10.5}
    assert [e["role"] for e in res["scale"]] == [
        "title_2", "title_3", "body", "headline", "subheadline", "footnote"]
    t3 = by_role["title_3"]
    assert {w["weight"] for w in t3["weights"]} == {400, 600}
    assert num(t3["weight"]) == 600          # semibold has more characters
    assert num(by_role["headline"]["weight"]) == 600
    body = by_role["body"]
    assert body["colors"][0]["hex"] == "#59636E"   # character-weighted, not line-count
    assert body["color"] == "#59636E"
    assert "inferred" in res["roles_note"]
    assert res["other_sizes"] == []
    assert by_role["subheadline"]["size_pt"]["snapped"] is True
    assert by_role["footnote"]["size_pt"]["snapped"] is False
    assert by_role["footnote"]["size_pt"]["raw"] == 10.5


def test_slot_colors_do_not_mix_light_and_dark():
    def screen(name, mode):
        return SimpleNamespace(file=name, scale=3, scale_confidence=0.95, platform="ios",
                               mode=mode)

    def line(name, i, text, fg):
        ln = _tl(i, text, 14, 400, fg)
        ln.file = name
        return ln

    l1, l2, d1 = screen("l1.png", "light"), screen("l2.png", "light"), screen("d1.png", "dark")
    lines = {
        "l1.png": [line("l1.png", 0, "Light body text one", "#59636E"),
                   line("l1.png", 1, "Light body text two", "#59636E")],
        "l2.png": [line("l2.png", 0, "Light body text three", "#59636E")],
        "d1.png": [line("d1.png", 0, "Dark body text one", "#9198A1"),
                   line("d1.png", 1, "Dark body text two", "#9198A1"),
                   line("d1.png", 2, "Dark body text three", "#9198A1")],
    }
    res = analyze_typography([l1, l2, d1], lines)
    body = {e["role"]: e for e in res["scale"]}["body"]
    assert body["color"] == "#59636E"
    assert [c["hex"] for c in body["colors"]] == ["#59636E"]
    assert body["color_dark"] == "#9198A1"
    assert [c["hex"] for c in body["colors_dark"]] == ["#9198A1"]
    assert "color_mode" not in body

    # slot seen only on the non-primary mode: colour from those lines, mode flagged
    only = analyze_typography([l1, l2, d1], {"d1.png": lines["d1.png"]})
    b = only["scale"][0]
    assert b["color"] == "#9198A1" and b["color_mode"] == "dark"
    assert "color_dark" not in b


def test_far_level_goes_to_other_sizes():
    sc, lines = _github_like()
    lines += [_tl(20, "Huge size line one", 40, 700, "#000000"),
              _tl(21, "Huge size line two", 40, 700, "#000000")]   # 40/14: no ladder slot within 0.15
    res = analyze_typography([sc], {sc.file: lines})
    roles = [e["role"] for e in res["scale"]]
    assert set(roles) <= LADDER and len(set(roles)) == len(roles)
    assert [num(e["size_pt"]) for e in res["other_sizes"]] == [40]
    assert res["other_sizes"][0]["role"] is None


def test_font_metrics():
    assert font_metrics("ios")["name"] == "SF Pro"
    assert font_metrics("android")["name"] == "Roboto"
    web = font_metrics("web")
    assert web["name"] == "SF Pro" and web["status"] == "assumed"
    g = font_metrics("ios", font="segoe ui")
    assert g["name"] == "Segoe UI" and g["status"] == "given" and g["cap_ratio"] == 0.700
    with pytest.raises(ValueError, match="font-ratio"):
        font_metrics("ios", font="Nope")
    r = font_metrics("ios", font_ratio=0.7)
    assert r["name"] == "unknown" and r["cap_ratio"] == 0.7
    assert abs(r["x_ratio"] - 0.7 * 0.526 / 0.705) < 1e-9
    with pytest.raises(ValueError):
        font_metrics("ios", font_ratio=0.95)


def test_hinted_text_snaps_to_integer_sizes(tmp_path):
    spec = {"scale": 3, "bg": "#FFFFFF", "status_bar": False, "texts": [], "overlay_texts": []}
    words = ["Notifications settings", "Privacy and security", "Storage and backups",
             "Battery usage today"]
    for i, w in enumerate(words):
        spec["overlay_texts"].append({"x": 20, "baseline": 100 + 40 * i, "text": w,
                                      "size": 12, "color": "#000000"})
        spec["overlay_texts"].append({"x": 20, "baseline": 120 + 40 * i, "text": w + " here",
                                      "size": 14, "color": "#000000"})
    sc = load_one(spec, tmp_path)
    m = font_metrics("ios", font="Segoe UI")
    lines = read_text(sc, m)
    res = analyze_typography([sc], {sc.file: lines}, m)
    sizes = {num(e["size_pt"]): e["size_pt"]["snapped"] for e in res["scale"]}
    assert sizes == {12: True, 14: True}, [(l.text, l.size_pt) for l in lines]
    assert res["font_family"]["value"] == "Segoe UI"


def _line(text, x, y, w, h, scale=2.625):
    return TextLine(file="a.png", text=text, box=(x, y, w, h), size_pt=h / scale / 0.7,
                    cap_px=h * 0.7, x_px=None, weight=400, fg="#000000", bg="#FFFFFF",
                    baseline_y=float(y + h), left_x=float(x), score=0.95)


def test_status_lines_android_row():
    from app_design_md.typography import status_lines
    # boxes measured on the Pixel 10 captures (examples/alibaba-android): the OCR merges the clock
    # with a notification icon, and the battery level "100" gets the icon outline (1.9x taller)
    clock = _line("09:41 M", 93, 73, 154, 29)
    battery = _line("100", 921, 60, 82, 55)
    title = _line("Chess.com", 300, 50, 400, 70)      # centred on the clock row but 2.4x taller
    late = _line("12:30 PM", 89, int(70 * 2.625), 166, 43)  # below the status zone
    body = _line("Play online", 89, 600, 300, 40)
    got = status_lines([clock, battery, title, late, body], 2.625)
    assert [id(l) for l in got] == [id(clock), id(battery)]
    assert status_lines([title, late, body], 2.625) == []


def test_typography_excludes_android_status_row():
    sc = SimpleNamespace(file="a.png", scale=2.625, scale_confidence=0.95, platform="android")
    lines = [_line("09:41 M", 89, 65, 166, 43), _line("100D ' 0", 755, 65, 248, 47)]
    lines += [_tl(i, t, 16, 400, "#1F2328") for i, t in enumerate(["Normal UI line", "Another UI line"])]
    res = analyze_typography([sc], {sc.file: lines})
    assert len(res["scale"]) == 1, res["scale"]
    e = res["scale"][0]
    assert e["size_pt"]["occurrences"] == 2
    boxes = [src["box"] for src in e["size_pt"]["sources"]]
    assert all(b[1] > 300 for b in boxes), boxes  # nothing from the status row
