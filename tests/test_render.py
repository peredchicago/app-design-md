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
