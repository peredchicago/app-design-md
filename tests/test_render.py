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
    assert set(out) == {"DESIGN.md", "DESIGN-swiftui.md", "DESIGN-android.md", "DESIGN-expo.md",
                        "PROMPT.md", "specimen.html", "theme/Theme.swift", "theme/Theme.kt", "theme/theme.ts", "theme/tokens.css",
                        "theme/tailwind.preset.js", "theme/tokens.dtcg.json"}
    allowed = {h.upper() for h in HEX.findall(json.dumps(t))}
    for h in (c["hex"] for c in t["colors"]["palette"]):
        assert h.lower() in out["DESIGN.md"].lower(), h
    for name, text in out.items():
        if name == "specimen.html":  # page chrome has its own palette; its tokens block is tested in test_specimen
            continue
        invented = {h.upper() for h in HEX.findall(text)} - allowed
        assert not invented, (name, invented)
        if name.endswith(".md"):
            assert "not measured" in text, name
    # the platform guides embed exactly the generated theme files (no drift)
    assert out["theme/Theme.swift"].rstrip() in out["DESIGN-swiftui.md"]
    assert out["theme/Theme.kt"].rstrip() in out["DESIGN-android.md"]
    assert out["theme/theme.ts"].rstrip() in out["DESIGN-expo.md"]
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
    sw, kt, ex = out["theme/Theme.swift"], out["theme/Theme.kt"], out["theme/theme.ts"]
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


# ------------------------------------------------------------ components + contrast

def _component_tokens():
    t = tokens()
    src = [source("a.png", 16, 640, 358, 50)]
    lab_src = [source("a.png", 160, 655, 70, 20)]
    btn = {
        "kind": "button", "variant": "filled", "inferred": True,
        "fill": measured("#007AFF", "hex", src, 2, 1, 0.85),
        "border": not_measured("no border detected"),
        "radius": measured("full", "capsule", src, 2, 1, 0.85, kind="pill"),
        "height": measured(50, "pt", src, 2, 1, 0.85),
        "padding_horizontal": not_measured("full-width: label centred"),
        "label": {"size_pt": measured(17, "pt", lab_src, 2, 1, 0.85),
                  "weight": measured(600, "weight", lab_src, 2, 1, 0.85),
                  "color": measured("#FFFFFF", "hex", lab_src, 2, 1, 0.85),
                  "text_style": "headline", "color_role": None},
        "occurrences": 2, "screens": 1, "confidence": 0.85, "confirmed": True, "sources": src,
    }
    card = {
        "kind": "card", "variant": "card", "inferred": True,
        "fill": measured("#FFFFFF", "hex", src, 1, 1, 0.65),
        "border": measured("#C6C6C8", "hex", src, 1, 1, 0.65,
                           thickness=measured(0.5, "pt", src, 1, 1, 0.65)),
        "radius": measured(12, "pt", src, 1, 1, 0.65, kind="rounded"),
        "height": not_measured("content-driven"),
        "padding_horizontal": measured(16, "pt", src, 1, 1, 0.65),
        "label": not_measured("card holds several text rows"),
        "occurrences": 1, "screens": 1, "confidence": 0.65, "confirmed": False, "sources": src,
    }
    t["components"] = [btn, card]
    t["contrast"] = [
        {"fg": "#000000", "bg": "#FFFFFF", "mode": "light", "ratio": 21.0, "occurrences": 5,
         "chars": 90 - i, "min_size_pt": 17, "large_text": False, "aa": "pass", "aaa": "pass",
         "sources": src} for i in range(14)]
    t["contrast"][0].update({"fg": "#8E8E93", "bg": "#F2F2F7", "ratio": 2.95, "aa": "fail",
                             "aaa": "fail", "min_size_pt": 13})
    return t


def test_component_bullets():
    md = render_all(_component_tokens())["DESIGN.md"]
    s4 = _section(md, "## 4. Component Stylings", "## 5.")
    assert "<!-- agent" not in s4
    for h in ("### Buttons", "### Chips", "### Text fields", "### Cards", "### List rows",
              "### Navigation", "### Lists"):
        assert h in s4, h
    assert ("- **filled button** (inferred) — fill `#007AFF` · no border detected · radius pill · "
            "height 50 pt · padding not measured (full-width: label centred) · "
            "label 17 pt / 600 `#FFFFFF` (headline) · 2 occurrences · 1/1 screens · e.g. `a.png`") in s4
    btn_line = [l for l in s4.splitlines() if l.startswith("- **filled button**")][0]
    assert "not confirmed" not in btn_line
    card_line = [l for l in s4.splitlines() if l.startswith("- **card**")][0]
    assert "border `#C6C6C8` 0.5 pt" in card_line and "height not measured (content-driven)" in card_line
    assert card_line.endswith("(observation, not confirmed)")
    assert "- *not measured* — no chip detected" in s4
    assert "- *not measured* — no text field detected" in s4
    assert "- *not measured* — no list row detected" in s4


def test_no_components_all_not_measured():
    md = render_all(tokens())["DESIGN.md"]
    s4 = _section(md, "## 4. Component Stylings", "## 5.")
    assert "- *not measured* — no button detected" in s4 and "no card detected" in s4
    assert "<!-- agent" not in s4


def test_contrast_table():
    md = render_all(_component_tokens())["DESIGN.md"]
    s2 = _section(md, "### Contrast (WCAG 2.x)", "## 3.")
    assert "| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |" in s2
    assert "| `#8E8E93` | `#F2F2F7` | light | 2.95:1 | fail | fail | 13 pt | 5 |" in s2
    assert s2.count("\n| `#") == 12
    assert "2 more pairs in tokens.json" in s2
    assert md.index("### Contrast (WCAG 2.x)") < md.index("## 3. Typography Rules")
    assert md.index("### Contrast (WCAG 2.x)") > md.index("## 2. Color Palette & Roles")
