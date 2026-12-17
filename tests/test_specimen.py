import json
import re
from pathlib import Path

import pytest

from app_design_md.codegen.model import build
from app_design_md.render import render_all

ROOT = Path(__file__).resolve().parent.parent
APPS = ["github", "airbnb", "mastodon", "spotify"]
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")


def load(app):
    return json.loads((ROOT / "examples" / app / "tokens.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("app", APPS)
def test_only_from_tokens(app):
    t = load(app)
    allowed = {h.lower() for h in HEX.findall(json.dumps(t))}
    out = render_all(t)
    block = re.search(r'<style id="tokens">(.*?)</style>', out["specimen.html"], re.S).group(1)
    got = {h.lower() for h in HEX.findall(block)}
    assert got and got <= allowed, got - allowed
    prompt = {h.lower() for h in HEX.findall(out["PROMPT.md"])}
    assert prompt and prompt <= allowed, prompt - allowed
    assert len(out["PROMPT.md"].splitlines()) < 70


@pytest.mark.parametrize("app", APPS)
def test_toggle_and_reference(app):
    t = load(app)
    model = build(t)
    page = render_all(t)["specimen.html"]
    btns = re.findall(r'<button type="button" class="mode-btn" data-mode="([^"]+)" aria-pressed="(true|false)"', page)
    assert sorted(m for m, _ in btns) == sorted(model["modes"])
    assert [p for _, p in btns].count("true") == 1
    for mode in model["modes"]:
        files = [s["file"] for s in t["screens"] if (s.get("mode") or model["primary_mode"]) == mode]
        m = re.search(r'data-for="%s"[^>]*><img src="([^"]+)"' % mode, page)
        assert m, mode
        src = m.group(1)
        assert src == "screens/" + files[0]
        assert (ROOT / "examples" / app / src).is_file()


def test_missing_components_are_hatched():
    t = {"app": "Bare", "platform": "ios", "generator": "x",
         "screens": [{"file": "a.png", "mode": "light", "width_pt": 390.0}],
         "colors": {"roles": {"background": {"value": "#FFFFFF", "occurrences": 3, "screens": 1,
                                             "status": "measured"}}},
         "spacing": {}}
    out = render_all(t)
    assert "search field · not measured" in out["specimen.html"]
    assert "tab bar · not measured" in out["specimen.html"]
    nm = out["PROMPT.md"].split("## Not measured")[1]
    assert "search field" in nm and "tab bar" in nm


def test_render_all_keys():
    out = render_all(load("github"))
    assert "specimen.html" in out and "PROMPT.md" in out


def test_no_button_or_chip_is_hatched_and_listed():
    t = load("spotify")
    kinds = {c["kind"] for c in build(t)["components"]}
    out = render_all(t)
    for kind, label in (("button", "buttons"), ("chip", "chips")):
        if kind not in kinds:
            assert "%s · not measured" % label in out["specimen.html"]
            assert label in out["PROMPT.md"].split("## Not measured")[1]
    bare = {"app": "Bare", "platform": "ios", "generator": "x",
            "screens": [{"file": "a.png", "mode": "light", "width_pt": 390.0}], "colors": {}, "spacing": {}}
    out = render_all(bare)
    nm = out["PROMPT.md"].split("## Not measured")[1]
    for label in ("buttons", "chips"):
        assert "%s · not measured" % label in out["specimen.html"]
        assert label in nm


def test_primary_mode_first():
    t = load("github")
    model = build(t)
    out = render_all(t)
    order = re.findall(r'class="mode-btn" data-mode="([^"]+)"', out["specimen.html"])
    assert order[0] == model["primary_mode"] == "light" and sorted(order) == sorted(model["modes"])
    line = [x for x in out["PROMPT.md"].splitlines() if x.startswith("Modes:")][0]
    assert line.startswith("Modes: light, dark")


def test_bare_phone_mode():
    page = render_all(load("github"))["specimen.html"]
    assert "location.hash" in page and "indexOf('#phone')===0" in page
    assert "html.bare,html.bare body{background:transparent}" in page
    assert ".bare header,.bare .modes" in page
    assert ".bare .phone{min-height:100vh;" in page


def test_fidelity_in_header():
    t = load("github")
    assert "Fidelity" in render_all(t)["specimen.html"]
    t.pop("fidelity")
    out = render_all(t)["specimen.html"]
    assert "Fidelity" not in out and "FIDELITY.md" not in out
