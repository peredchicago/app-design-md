"""Fidelity score: tokens-only reconstruction rendered by headless Chrome."""
import json
import re
import shutil

import numpy as np
import pytest

import synth
from app_design_md import fidelity
from app_design_md.capture import find_chrome
from app_design_md.cli import main
from util import write_png

needs_chrome = pytest.mark.skipif(find_chrome() is None, reason="Chrome / Chromium not installed")
HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def _read(folder):
    return json.loads((folder / "tokens.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def analyzed(tmp_path_factory):
    folder = tmp_path_factory.mktemp("fid")
    png = write_png(synth.TRUTH_LIGHT, folder / "a.png")
    out = folder / "out"
    assert main(["analyze", png, "--name", "t", "--out", str(out)]) == 0
    return out


@needs_chrome
def test_analyze_writes_fidelity(analyzed):
    tokens = _read(analyzed)
    fid = tokens["fidelity"]
    print("FIDELITY (a)", {k: fid[k] for k in ("score", "colour_score", "coverage", "ssim", "geometry_score")})
    assert (analyzed / "FIDELITY.md").exists()
    assert (analyzed / "fidelity" / "a.png").exists()
    assert (analyzed / "fidelity" / "a.html").exists()
    assert fid["renderer"] == "headless Chrome"
    assert fid["screens"][0]["file"] == "a.png"
    assert fid["screens"][0]["reconstruction"] == "fidelity/a.png"
    assert fid["score"] >= 85
    assert fid["colour_score"] >= 90
    assert "Fidelity score" in (analyzed / "FIDELITY.md").read_text(encoding="utf-8")


def _shift_hex(o, d):
    if isinstance(o, dict):
        return {k: _shift_hex(v, d) for k, v in o.items()}
    if isinstance(o, list):
        return [_shift_hex(v, d) for v in o]
    if isinstance(o, str) and HEX.match(o):
        v = [min(255, int(o[i:i + 2], 16) + d) for i in (1, 3, 5)]
        return "#%02X%02X%02X" % tuple(v)
    return o


@needs_chrome
def test_wrong_tokens_score_lower(analyzed, tmp_path):
    good = _read(analyzed)["fidelity"]
    bad_dir = tmp_path / "bad"
    shutil.copytree(analyzed, bad_dir)
    tokens = _read(bad_dir)
    tokens.pop("fidelity")
    tokens["colors"] = _shift_hex(tokens["colors"], 28)
    tokens["components"] = _shift_hex(tokens["components"], 28)
    for c in tokens["components"]:
        r = c.get("radius")
        if isinstance(r, dict) and isinstance(r.get("value"), (int, float)):
            r["value"] += 8
    (bad_dir / "tokens.json").write_text(json.dumps(tokens, indent=2) + "\n", encoding="utf-8")
    bad = fidelity.run_fidelity(bad_dir)
    print("FIDELITY (b)", {k: bad[k] for k in ("score", "colour_score", "coverage", "ssim", "geometry_score")})
    assert bad["score"] <= good["score"] - 15
    assert bad["colour_score"] <= good["colour_score"] - 40
    if good["geometry_score"] is not None and bad["geometry_score"] is not None:
        assert bad["geometry_score"] < good["geometry_score"]


def test_no_chrome(analyzed, tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(fidelity, "find_chrome", lambda: None)
    folder = tmp_path / "nochrome"
    shutil.copytree(analyzed, folder)
    t = _read(folder)
    t.pop("fidelity", None)
    (folder / "tokens.json").write_text(json.dumps(t, indent=2) + "\n", encoding="utf-8")
    assert main(["fidelity", str(folder)]) == 2
    assert "Chrome" in capsys.readouterr().err
    assert main(["fidelity", str(tmp_path / "missing")]) == 2

    png = write_png(synth.TRUTH_LIGHT, tmp_path / "b.png")
    out = tmp_path / "out2"
    assert main(["analyze", png, "--name", "t", "--out", str(out)]) == 0
    assert "fidelity skipped" in capsys.readouterr().err
    assert "fidelity" not in _read(out)

    out3 = tmp_path / "out3"
    assert main(["analyze", png, "--name", "t", "--out", str(out3), "--no-fidelity"]) == 0
    assert "fidelity" not in capsys.readouterr().err.replace("--no-fidelity", "")
    assert "fidelity" not in _read(out3)
    assert not (out3 / "FIDELITY.md").exists()


def test_ssim():
    rng = np.random.default_rng(0)
    a = rng.integers(0, 256, (64, 64)).astype(np.float64)
    assert np.allclose(fidelity.ssim_map(a, a), 1.0)
    b = np.clip(a + rng.normal(0, 40, a.shape), 0, 255)
    assert fidelity.ssim_map(a, b).mean() < 0.9
    flat = np.full((64, 64), 128.0)
    assert fidelity.ssim_map(flat, flat + 30).mean() < 1.0
