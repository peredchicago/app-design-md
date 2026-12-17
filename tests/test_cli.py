import json

import pytest

import synth
from app_design_md.cli import main
from util import write_png


def test_missing_input(capsys):
    assert main(["analyze", "nope.png", "--name", "x"]) == 2
    err = capsys.readouterr().err
    assert "error: input not found: nope.png" in err


def test_unsupported_extension(tmp_path, capsys):
    p = tmp_path / "a.txt"
    p.write_text("x")
    assert main(["analyze", str(p), "--name", "x"]) == 2
    assert "unsupported" in capsys.readouterr().err


def test_help():
    with pytest.raises(SystemExit) as e:
        main(["--help"])
    assert e.value.code == 0


def test_end_to_end(tmp_path):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    b = write_png(synth.TRUTH_DARK, tmp_path / "b.png")
    out = tmp_path / "out"
    assert main(["analyze", a, b, "--name", "demo", "--out", str(out)]) == 0
    for f in ("tokens.json", "DESIGN.md", "DESIGN-swiftui.md", "DESIGN-android.md",
              "DESIGN-expo.md", "preview.html"):
        assert (out / f).exists(), f
    data = json.loads((out / "tokens.json").read_text(encoding="utf-8"))
    for k in ("app", "platform", "screens", "colors", "typography", "spacing"):
        assert k in data
    assert "font" not in data


def test_font_recorded(tmp_path):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    out = tmp_path / "out"
    assert main(["analyze", a, "--name", "demo", "--out", str(out), "--font", "Segoe UI"]) == 0
    data = json.loads((out / "tokens.json").read_text(encoding="utf-8"))
    fam = data["typography"]["font_family"]
    assert fam["value"] == "Segoe UI" and fam["status"] == "given"
    assert data["font"] == "Segoe UI"


def test_unknown_font(tmp_path, capsys):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    assert main(["analyze", a, "--name", "x", "--out", str(tmp_path / "o"), "--font", "Nope"]) == 2
    err = capsys.readouterr().err
    assert "Nope" in err and "SF Pro" in err and "Segoe UI" in err


def test_font_ratio_out_of_range(tmp_path, capsys):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    assert main(["analyze", a, "--name", "x", "--out", str(tmp_path / "o"),
                 "--font-ratio", "1.5"]) == 2
    assert "font-ratio" in capsys.readouterr().err


def test_platform_web_accepted(tmp_path):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    out = tmp_path / "out"
    assert main(["analyze", a, "--name", "demo", "--out", str(out), "--platform", "web"]) == 0
    data = json.loads((out / "tokens.json").read_text(encoding="utf-8"))
    assert data["platform"] == "web"
    assert data["typography"]["scale"]
    assert all(e["nearest_platform_style"] is None for e in data["typography"]["scale"])


def _walk_units(o, acc):
    if isinstance(o, dict):
        if "unit" in o:
            acc.append(o["unit"])
        for v in o.values():
            _walk_units(v, acc)
    elif isinstance(o, list):
        for v in o:
            _walk_units(v, acc)


def test_platform_web_units(tmp_path):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    out = tmp_path / "out"
    assert main(["analyze", a, "--name", "demo", "--out", str(out), "--platform", "web"]) == 0
    data = json.loads((out / "tokens.json").read_text(encoding="utf-8"))
    assert data["unit"] == "px"
    units = []
    _walk_units(data["spacing"], units)
    _walk_units(data["typography"], units)
    assert "px" in units and "pt" not in units
    assert data["spacing"]["status_bar_height"]["value"] is None
    assert "web page capture" in data["spacing"]["status_bar_height"]["reason"]
    md = (out / "DESIGN.md").read_text(encoding="utf-8")
    assert "(mobile web)" in md.splitlines()[0]
    for x in data["spacing"]["touch_targets"]:
        assert x["minimum"] == 44 and x["minimum_source"] == "WCAG 2.5.5"


def test_ios_unit_pt(tmp_path):
    a = write_png(synth.TRUTH_LIGHT, tmp_path / "a.png")
    out = tmp_path / "out"
    assert main(["analyze", a, "--name", "demo", "--out", str(out)]) == 0
    data = json.loads((out / "tokens.json").read_text(encoding="utf-8"))
    assert data["unit"] == "pt"
    for x in data["spacing"]["touch_targets"]:
        assert x["minimum"] == 44 and x["minimum_source"] == "Apple HIG"
