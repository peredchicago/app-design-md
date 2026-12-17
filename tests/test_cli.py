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
