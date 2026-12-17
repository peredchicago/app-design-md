import glob
import json
import os
import re
import shutil
import subprocess

import pytest

from app_design_md.codegen import kotlin, swift
from app_design_md.codegen.model import build

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(file, x=0, y=0, w=10, h=10):
    return {"file": file, "box": [x, y, w, h]}


def meas(value, occ=5, scr=2, file="a.png", **kw):
    d = {"value": value, "occurrences": occ, "screens": scr, "sources": [src(file)]}
    d.update(kw)
    return d


def tokens():
    return {
        "app": "Demo App", "platform": "ios", "generator": "app-design-md test",
        "screens": [{"mode": "light"}, {"mode": "light"}, {"mode": "dark"}],
        "colors": {
            "roles": {
                "background": meas("#F2F2F7"),
                "accent": meas("#007AFF"),
                "text_primary": meas("#000000"),
                "text_tertiary": {"value": None, "reason": "no text of this contrast found"},
            },
            "roles_dark": {
                "background": meas("#000000", file="d.png"),
                "text_primary": meas("#FFFFFF", file="d.png"),
            },
            "palette": [{"hex": "#34C759", "role": "chromatic", "mode": "light", "occurrences": 3,
                         "screens": 2, "sources": [src("a.png")]}],
        },
        "typography": {
            "font_family": {"value": "SF Pro", "status": "given", "reason": "given with --font"},
            "scale": [{"role": "body", "size_pt": meas(17), "weight": {"value": 400},
                       "line_height_pt": {"value": 22}, "color": "#000000"}],
        },
        "spacing": {
            "margin_horizontal": meas(16),
            "radii": [
                dict(meas(12), confirmed=True),
                {"kind": "pill", "confirmed": True, "occurrences": 4, "screens": 2, "sources": [src("a.png")]},
                dict(meas(9.5, occ=1, scr=1), confirmed=False),
            ],
        },
    }


@pytest.fixture(scope="module")
def model():
    return build(tokens())


def test_swift_golden(model):
    t = swift.render(model)
    assert "import SwiftUI" in t and "import UIKit" in t
    assert "static let background = Color(light: 0xF2F2F7, dark: 0x000000)" in t
    line = next(x for x in t.splitlines() if "static let accent" in x)
    assert "Color(UIColor(hex: 0x007AFF))" in line
    assert "light only: no dark value measured (no dark value" not in line
    assert "// light only: no dark value measured (" in line
    assert "// textTertiary: not measured (no text of this contrast found" in t
    assert not any("static let textTertiary" in x for x in t.splitlines())
    assert "static let green" in t
    assert "static let body = Font.system(size: 17, weight: .regular)" in t
    assert "static let body: CGFloat = 22" in t
    assert "static let small: CGFloat = 12" in t
    assert "// pill: use Capsule()" in t
    assert "9.5" in t
    for x in t.splitlines():
        if "9.5" in x:
            assert x.strip().startswith("// observed, not confirmed")
    assert "Colors.textPrimary" in t
    assert "Not embedded: system font used." in t


def test_kotlin_golden(model):
    t = kotlin.render(model)
    assert "package demoapp.theme" in t
    assert "val backgroundLight = Color(0xFFF2F2F7)" in t
    assert "val backgroundDark = Color(0xFF000000)" in t
    assert "val accentLight = Color(0xFF007AFF)" in t
    assert "val accentDark" not in t
    assert "val LightColors = lightColorScheme(" in t
    assert "val DarkColors = darkColorScheme(" in t
    assert "bodyLarge = TextStyle(fontSize = 17.sp" in t
    assert "lineHeight = 22.sp" in t
    assert "small = RoundedCornerShape(12.dp)" in t
    assert "// pill: RoundedCornerShape(50) / CircleShape" in t
    assert "textTertiary: not measured (no text of this contrast found" in t
    assert "val textTertiary" not in t
    for x in t.splitlines():
        if "9.5" in x:
            assert "observed, not confirmed" in x
    assert "colorScheme = if (darkTheme) DarkColors else LightColors" in t


def test_kotlin_single_mode():
    tk = tokens()
    del tk["colors"]["roles_dark"]
    t = kotlin.render(build(tk))
    assert "val DarkColors" not in t
    assert "only light screens were measured: no dark scheme" in t
    assert "colorScheme = LightColors" in t


def test_swift_dark_only_comment():
    tk = tokens()
    tk["screens"] = [{"mode": "dark"}]
    tk["colors"] = {"roles": {"background": meas("#000000")}}
    t = swift.render(build(tk))
    assert "static let background = Color(UIColor(hex: 0x000000))" in t


def strip(code):
    out = []
    for line in code.splitlines():
        line = re.sub(r"//.*", "", line)
        line = re.sub(r'"(\\.|[^"\\])*"', '""', line)
        out.append(line)
    return "\n".join(out)


def balanced(code):
    st, pairs = [], {")": "(", "}": "{", "]": "["}
    for ch in strip(code):
        if ch in "({[":
            st.append(ch)
        elif ch in pairs:
            if not st or st.pop() != pairs[ch]:
                return False
    return not st


EXAMPLES = sorted(glob.glob(os.path.join(ROOT, "examples", "*", "tokens.json")))


@pytest.mark.parametrize("path", EXAMPLES)
def test_examples_wellformed(path):
    with open(path, encoding="utf-8") as f:
        m = build(json.load(f))
    for name, text in (("swift", swift.render(m)), ("kotlin", kotlin.render(m))):
        assert balanced(text), name
        for bad in ("None", "nan", "null"):
            assert not re.search(r"\b%s\b" % bad, text), (name, bad)


@pytest.mark.skipif(not shutil.which("swiftc"), reason="swiftc not on PATH")
@pytest.mark.parametrize("path", EXAMPLES)
def test_swift_parses(path, tmp_path):
    with open(path, encoding="utf-8") as f:
        text = swift.render(build(json.load(f)))
    p = tmp_path / "Theme.swift"
    p.write_text(text, encoding="utf-8")
    r = subprocess.run(["swiftc", "-parse", str(p)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


# ---------------------------------------------------------------- components
def _comp(kind, variant, mode, fill, occ=3, confirmed=True, radius=None, height=None, pad=None,
          border=None, label=None):
    c = {"kind": kind, "variant": variant, "mode": mode, "fill": meas(fill, occ=occ),
         "occurrences": occ, "screens": 1, "confirmed": confirmed, "sources": [src("a.png")]}
    if radius == "pill":
        c["radius"] = {"kind": "pill", "occurrences": occ, "screens": 1, "sources": [src("a.png")]}
    elif radius is not None:
        c["radius"] = meas(radius, kind="rounded")
    if height is not None:
        c["height"] = meas(height)
    if pad is not None:
        c["padding_horizontal"] = meas(pad)
    if border:
        c["border"] = dict(meas(border), thickness=meas(1.0))
    if label:
        c["label"] = {"size_pt": meas(label[0]), "weight": meas(label[1]), "color": meas(label[2])}
    return c


def comp_model():
    tk = tokens()
    tk["components"] = [
        _comp("button", "filled", "light", "#1F883D", radius=6, height=32, pad=16, border="#1F793A",
              label=(14, 600, "#FFFFFF")),
        _comp("button", "filled", "dark", "#238636", radius=6, height=32, pad=16, border="#449854",
              label=(14, 600, "#FFFFFF")),
        _comp("chip", "tonal", "light", "#DDF4FF", radius="pill", height=26, label=(12, 600, "#0969DA")),
        _comp("card", "card", "light", "#F6F8FA", occ=1, confirmed=False),
    ]
    return build(tk)


def _twin_model(*comps):
    tk = tokens()
    tk["components"] = list(comps)
    return build(tk)["components"]


def test_twin_seen_once_gives_no_other_mode_value():
    c, = _twin_model(_comp("button", "filled", "light", "#1F883D", radius=6, height=32),
                     _comp("button", "filled", "dark", "#238636", occ=1, radius=6, height=32))
    assert c["fill"] == {"light": "#1F883D"} and not c["paired"]


def test_twin_is_used_once_and_its_source_is_cited():
    a, b = _twin_model(_comp("button", "filled", "light", "#1F883D", occ=4, radius=6, height=32),
                       _comp("button", "filled", "light", "#2DA44E", occ=3, radius=6, height=32),
                       _comp("button", "filled", "dark", "#238636", occ=2, radius=6, height=32))
    assert a["fill"].get("dark") == "#238636" and "dark" not in b["fill"]
    assert "a.png" in a["note"].split("dark look-alike")[1]


def test_prompt_says_paired_values_are_inferred():
    from app_design_md.codegen import prompt
    tk = tokens()
    tk["components"] = [_comp("button", "filled", "light", "#1F883D", radius=6, height=32),
                        _comp("button", "filled", "dark", "#238636", radius=6, height=32)]
    line = [ln for ln in prompt.render(build(tk)).splitlines() if ln.startswith("- filledButton")][0]
    assert "dark values from a look-alike (inferred)" in line


def test_swift_components():
    t = swift.render(comp_model())
    assert "enum Components {" in t
    assert "struct FilledButtonStyle: ButtonStyle {" in t
    assert "struct TonalChipStyle: ButtonStyle {" in t
    assert "Capsule().fill(Color(UIColor(hex: 0xDDF4FF)))" in t
    assert "RoundedRectangle(cornerRadius: 6).fill(Color(light: 0x1F883D, dark: 0x238636))" in t
    assert ".frame(minHeight: 32)" in t and ".padding(.horizontal, 16)" in t
    assert ".font(.system(size: 14, weight: .semibold))" in t
    assert "// pressed state: not measured (static screenshots)" in t
    assert "// horizontal padding:" in t  # chip: padding not measured -> comment only
    assert 'Button("Code") {}.buttonStyle(AppTheme.Components.FilledButtonStyle())' in t
    assert "dark values from a look-alike on dark screens (inferred)" in t
    assert "seen once" in t
    for line in t.splitlines():
        if "seen once" in line:
            assert line.strip().startswith("// observed, not confirmed")
    assert balanced(t)


def test_kotlin_components():
    t = kotlin.render(comp_model())
    assert "object AppComponents {" in t and "object FilledButton {" in t
    assert "val containerLight = Color(0xFF1F883D)" in t and "val containerDark = Color(0xFF238636)" in t
    assert "val height = 32.dp" in t and "val shape = RoundedCornerShape(6.dp)" in t
    assert "val horizontalPadding = 16.dp" in t and "val borderWidth = 1.dp" in t
    assert "val labelStyle = TextStyle(fontSize = 14.sp, fontWeight = FontWeight.SemiBold)" in t
    assert "val shape = RoundedCornerShape(50)" in t  # pill chip
    chip = t.split("object TonalChip {")[1].split("    }")[0]
    assert "containerDark" not in chip and "horizontalPadding =" not in chip
    assert "// horizontalPadding:" in chip
    assert "fun FilledButtonColors(dark: Boolean = isSystemInDarkTheme()) = ButtonDefaults.buttonColors(" in t
    assert ("containerColor = if (dark) AppComponents.FilledButton.containerDark "
            "else AppComponents.FilledButton.containerLight") in t
    for line in t.splitlines():
        if "seen once" in line:
            assert line.strip().startswith("// observed, not confirmed")
    assert balanced(t)
