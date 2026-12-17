"""Shadows in every output: DESIGN.md section 6, Swift / Kotlin / RN / CSS / Tailwind / DTCG, preview
and specimen. Unmeasured or incomplete levels are comments only; old tokens (no "shadows") say so."""
import copy
import json
import re

from app_design_md import render
from app_design_md.codegen import kotlin, specimen, swift, web
from app_design_md.codegen.model import build
from app_design_md.preview import write_preview
from test_codegen_web import _comp, _m, hand_tokens
from test_preview import _png

BOX1 = {"file": "home.png", "box": [0, 0, 100, 40]}
BOX2 = {"file": "list.png", "box": [8, 90, 120, 60]}


def _lv(name, blur, ox, oy, op, srcs, occ=3):
    def meas(v, unit="pt"):
        return {"value": v, "unit": unit, "uncertainty": 0.1, "sources": srcs}
    return {"name": name, "blur": meas(blur), "spread": meas(0.0),
            "offset_x": meas(ox) if ox is not None else
            {"value": None, "status": "not measured", "reason": "needs both left and right sides free"},
            "offset_y": meas(oy), "opacity": meas(op, "alpha"), "color": meas("#000000", "hex"),
            "fit_r2": 0.99, "occurrences": occ, "screens": 1, "confidence": 0.8, "sources": srcs,
            "model": "css box-shadow (Gaussian, sigma = blur / 2)"}


def shadow_tokens():
    t = hand_tokens()
    t["components"] = [_comp("card", "card", "light", "#F6F8FA", occ=3, radius=12)]
    t["shadows"] = {"levels": [_lv("level1", 12.0, 0.0, 4.0, 0.2, [BOX1]),
                               _lv("level2", 24.0, None, 8.0, 0.3, [BOX2])],
                    "checked": 9, "rejected": {"falloff too weak": 2, "no falloff around surfaces": 3}}
    return t


def files(t):
    m = build(copy.deepcopy(t))
    return {"swift": swift.render(m), "kotlin": kotlin.render(m), "ts": web.render_ts(m),
            "css": web.render_css(m), "tw": web.render_tailwind(m), "dtcg": web.render_dtcg(m)}


# ---------------------------------------------------------------- measured
def test_code_targets_level1():
    f = files(shadow_tokens())
    assert "  --shadow-level1: 0px 4px 12px 0px rgba(0, 0, 0, 0.20);" in f["css"]
    assert '        level1: "0px 4px 12px 0px rgba(0, 0, 0, 0.20)",' in f["tw"]
    assert "shadowRadius: 6," in f["ts"] and 'boxShadow: "0px 4px 12px 0px rgba(0, 0, 0, 0.20)"' in f["ts"]
    assert "shadowOffset: { width: 0, height: 4 }" in f["ts"] and "shadows," in f["ts"]
    d = json.loads(f["dtcg"])["shadow"]["level1"]
    assert d["$type"] == "shadow" and d["$value"]["offsetY"] == "4px" and d["$value"]["color"] == "#00000033"
    assert d["$value"]["blur"] == "12px" and d["$value"]["spread"] == "0px" and "3 surfaces" in d["$description"]
    assert ".shadow(color: Color.black.opacity(0.2), radius: 6, x: 0, y: 4)" in f["swift"]
    assert "func appShadowLevel1() -> some View" in f["swift"] and "radius = blur / 2" in f["swift"]
    assert "val Level1 = ShadowToken(12.dp, 0.dp, 0.dp, 4.dp, Color(0x33000000))" in f["kotlin"]
    assert "data class ShadowToken(" in f["kotlin"] and "Modifier.dropShadow" in f["kotlin"]


def test_incomplete_level_is_comment_only():
    f = files(shadow_tokens())
    assert "level2" not in json.loads(f["dtcg"]).get("shadow", {})
    assert "shadow.level2 (" in json.loads(f["dtcg"])["$description"]
    for name in ("css", "tw", "ts", "swift", "kotlin"):
        lines = [l for l in f[name].splitlines() if "level2" in l.lower()]
        assert lines, name
        for l in lines:
            assert re.match(r"\s*(//|/\*)", l), (name, l)
            assert "x not measured" in l, (name, l)
    assert "appShadowLevel2" not in f["swift"] and "ShadowToken(24" not in f["kotlin"]
    assert "--shadow-level2:" not in re.sub(r"/\*.*?\*/", "", f["css"])


def test_design_md_section6_measured():
    out = render.render_all(shadow_tokens())
    md = out["DESIGN.md"]
    sec = md.split("## 6. Depth & Elevation")[1].split("## 7.")[0]
    assert "| level1 | 12 pt | 0 pt | 0 pt | 4 pt | 0.2 | `#000000` | 3 | 0.8 | 0.99 |" in sec
    assert "| level2 | 24 pt | 0 pt | not measured | 8 pt |" in sec
    assert "σ = blur / 2" in sec and "not separable from pixels" in sec and "bars (nav/tab)" in sec
    assert "9 surfaces checked; rejected: falloff too weak ×2" in sec
    assert "levels above (ordered by blur)" in sec
    assert "Shadows: *not measured*" not in sec and "Elevation: *not measured*" not in sec
    assert "Motion: *not measured* — this version does not measure motion." in sec
    assert "shadows, elevation" not in md
    assert ".shadow(color: Color.black.opacity(0.2), radius: 6, x: 0, y: 4)" in out["DESIGN-swiftui.md"]
    assert "ShadowToken" in out["DESIGN-android.md"] and "shadowRadius: 6" in out["DESIGN-expo.md"]


def test_preview_registers_levels(tmp_path):
    t = shadow_tokens()
    t["screens"][0].update({"path": "screens/home.png", "width_px": 1, "height_px": 1, "scale": 1})
    (tmp_path / "screens").mkdir()
    _png(tmp_path / "screens" / "home.png")
    (tmp_path / "tokens.json").write_text(json.dumps(t), encoding="utf-8")
    page = write_preview(tmp_path).read_text(encoding="utf-8")
    data = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1))
    m = data["measures"]["shadow:level1"]
    assert m["sources"] == [BOX1] and "blur 12 pt" in m["value"] and "y 4 pt" in m["value"]
    assert "shadow:level2" in data["measures"] and "x not measured" in data["measures"]["shadow:level2"]["value"]
    assert 'data-key="shadow:level1"' in page and "<h2>Depth</h2>" in page


def test_specimen_card_uses_overlapping_level():
    t = shadow_tokens()
    t["shadows"]["levels"][1] = _lv("level2", 24.0, 0.0, 8.0, 0.3, [{"file": "home.png", "box": [0, 0, 100, 42]}])
    html = render.render_all(t)["specimen.html"]
    card = re.search(r'<div class="card [^"]*" style="([^"]*)" title="([^"]*)"', html)
    # the card overlaps level2's box (IoU > 0.5) as well as level1's: the first overlapping level wins
    assert "box-shadow:0px 4px 12px 0px rgba(0, 0, 0, 0.20)" in card.group(1)
    assert "shadow level1" in card.group(2)
    t["shadows"]["levels"][0] = _lv("level1", 12.0, 0.0, 4.0, 0.2, [BOX2])
    card = re.search(r'<div class="card [^"]*" style="([^"]*)" title="([^"]*)"',
                     render.render_all(t)["specimen.html"])
    assert "box-shadow:0px 8px 24px 0px rgba(0, 0, 0, 0.30)" in card.group(1)
    assert "shadow level2" in card.group(2)


def test_specimen_no_complete_level_no_shadow():
    t = shadow_tokens()
    t["shadows"]["levels"] = [t["shadows"]["levels"][1]]
    assert "box-shadow" not in render.render_all(t)["specimen.html"].split("</style>", 2)[2]


# ---------------------------------------------------------------- not measured
def _check_unmeasured(t, reason, checked=None):
    f = files(t)
    out = render.render_all(t)
    sec = out["DESIGN.md"].split("## 6. Depth & Elevation")[1].split("## 7.")[0]
    assert "- Shadows: *not measured* — %s" % reason in sec
    if checked is not None:
        assert "(%s surfaces checked)" % checked in sec
    assert "Elevation: *not measured*" in sec
    assert "shadows, elevation" in out["DESIGN.md"]
    assert "--shadow-" not in f["css"] and ".shadow(" not in f["swift"] and "ShadowToken(" not in f["kotlin"]
    code = lambda x: "\n".join(l for l in x.splitlines() if not l.strip().startswith("//"))
    assert "shadowRadius" not in code(f["ts"]) and "boxShadow" not in code(f["tw"])
    assert "shadow" not in json.loads(f["dtcg"])
    assert "not measured (%s)" % reason in f["ts"]
    assert "shadow (%s)" % reason in json.loads(f["dtcg"])["$description"]
    assert "box-shadow" not in out["specimen.html"].split("</style>", 2)[2]


def test_old_tokens_without_shadows_key():
    t = hand_tokens()
    t["components"] = [_comp("card", "card", "light", "#F6F8FA", occ=3, radius=12)]
    assert "shadows" not in t
    _check_unmeasured(t, "not measured by this version")


def test_not_measured_block():
    t = shadow_tokens()
    t["shadows"] = {"value": None, "status": "not measured", "reason": "falloff too weak",
                    "checked": 7, "rejected": {"falloff too weak": 7}}
    _check_unmeasured(t, "falloff too weak", checked=7)
