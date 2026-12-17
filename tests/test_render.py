import json
import re

from app_design_md.measure import measured, not_measured, source
from app_design_md.render import render_all

HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
SECTIONS = ["## 1. Visual Theme & Atmosphere", "## 2. Color Palette & Roles",
            "## 3. Typography Rules", "## 4. Component Stylings", "## 5. Layout Principles",
            "## 6. Depth & Elevation", "## 7. Do's and Don'ts", "## 8. Responsive Behavior",
            "## 9. Agent Prompt Guide"]


def tokens():
    src = [source("a.png", 0, 0, 10, 10)]

    def col(hx, role, mode="light"):
        return {"hex": hx, "role": role, "area_share": 0.5, "screens": 1, "occurrences": 3,
                "confidence": 0.9, "sources": src, "mode": mode}
    pal = [col("#F2F2F7", "background"), col("#FFFFFF", "surface"), col("#007AFF", "accent")]
    return {
        "app": "demo", "platform": "ios",
        "screens": [{"file": "a.png", "width_px": 1170, "height_px": 2532, "scale": 3,
                     "width_pt": 390, "scale_confidence": 0.95}],
        "colors": {"palette": pal,
                   "roles": {c["role"]: measured(c["hex"], "hex", src, 3, 1, 0.9) for c in pal}},
        "typography": {
            "font_family": {"value": "SF Pro", "status": "assumed", "reason": "iOS default"},
            "scale": [
                {"role": "large_title", "size_pt": measured(34, "pt", src, 1, 1, 0.9),
                 "weight": 700, "line_height_pt": not_measured("single line"), "chars": 8},
                {"role": "body", "size_pt": measured(17, "pt", src, 9, 1, 0.9),
                 "weight": 400, "line_height_pt": measured(22, "pt", src, 2, 1, 0.8),
                 "chars": 120},
            ]},
        "spacing": {
            "margin_horizontal": measured(16, "pt", src, 5, 1, 0.9),
            "gutter": measured(12, "pt", src, 1, 1, 0.8),
            "tab_bar_height": not_measured("no tab bar visible"),
        },
    }


def test_render_all():
    t = tokens()
    out = render_all(t)
    assert set(out) == {"DESIGN.md", "DESIGN-swiftui.md", "DESIGN-android.md", "DESIGN-expo.md"}
    allowed = {h.upper() for h in HEX.findall(json.dumps(t))}
    palette = [c["hex"] for c in t["colors"]["palette"]]
    for name, text in out.items():
        for h in palette:
            assert h.lower() in text.lower(), (name, h)
        invented = {h.upper() for h in HEX.findall(text)} - allowed
        assert not invented, (name, invented)
        assert "not measured" in text, name
    for s in SECTIONS:
        assert s in out["DESIGN.md"], s


def _radius_tokens():
    t = tokens()
    src = [source("a.png", 0, 0, 10, 10)]
    r1 = measured(6.5, "pt", src, 5, 1, 0.9, kind="rounded", confirmed=True)
    r2 = measured(9.5, "pt", src, 1, 1, 0.55, kind="rounded", confirmed=False)
    pill = measured("full", "capsule", src, 4, 1, 0.9, kind="pill", half_height_pt=[12.5, 13.0],
                    confirmed=True)
    t["spacing"]["radii"] = [r1, r2, pill]
    return t


def _section(text, start, end):
    i = text.index(start)
    return text[i:text.index(end, i)]


def test_confirmed_radii_gate_rules():
    out = render_all(_radius_tokens())
    md = out["DESIGN.md"]
    s7 = _section(md, "## 7. Do's and Don'ts", "## 8.")
    assert "6.5" in s7 and "pill (capsule)" in s7
    assert "9.5" not in s7
    s5 = _section(md, "### Border Radius Scale", "## 6.")
    assert "Observations" in s5
    assert "9.5" in s5.split("Observations")[1]
    assert "9.5" not in s5.split("Observations")[0]
    s1 = _section(md, "- Corner radii:", "- Spacing grid")
    assert "6.5" in s1 and "and pill (capsule)" in s1 and "observations: 9.5" in s1
    assert "Pill (capsule) shapes: 4 occurrences" in md and "12.5" in md
    assert "Pill radius" not in md
    prompt = _section(md, "### Example Component Prompts", "### Iteration Guide")
    assert "9.5" not in prompt and "6.5" in prompt
    sw, kt, ex = out["DESIGN-swiftui.md"], out["DESIGN-android.md"], out["DESIGN-expo.md"]
    for txt in (sw, kt, ex):
        assert "observed, not confirmed" in txt
    assert not re.search(r"static let \w+: CGFloat = 9\.5", sw)
    assert "Capsule()" in sw
    assert "RoundedCornerShape(9.5.dp)" not in kt and "CircleShape" in kt
    assert not re.search(r"^\s+\w+: 9\.5,", ex, re.M) and "9999" in ex


def test_no_confirmed_radius_no_rule():
    t = tokens()
    src = [source("a.png", 0, 0, 10, 10)]
    t["spacing"]["radii"] = [measured(9.5, "pt", src, 1, 1, 0.55, kind="rounded", confirmed=False)]
    md = render_all(t)["DESIGN.md"]
    s7 = _section(md, "## 7. Do's and Don'ts", "## 8.")
    assert "corner radii" not in s7.lower()


def test_web_units_and_label():
    t = _radius_tokens()
    t["platform"] = "web"
    md = render_all(t)["DESIGN.md"]
    assert "(mobile web)" in md.splitlines()[0]
    s1 = _section(md, "- Corner radii:", "- Spacing grid")
    assert " px" in s1 and " pt" not in s1
