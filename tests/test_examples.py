"""The committed examples are reproducible from their screenshots.

Full pipeline from the committed OCR (ocr.json) on every OS; fresh OCR == ocr.json on Windows only
(the examples were generated there; the OCR engine's floats can differ on another OS/CPU).
"""
import json
import os
import sys
from pathlib import Path

import pytest

from app_design_md.pipeline import analyze
from app_design_md.screens import load_screens

ROOT = Path(__file__).resolve().parent.parent
APPS = sorted(p.parent.name for p in (ROOT / "examples").glob("*/tokens.json"))


def _call(tokens):
    return {k: tokens.get(k) for k in ("note", "font", "font_ratio")}


@pytest.mark.parametrize("app", APPS)
def test_example_reproduces_tokens(app, tmp_path):
    folder = ROOT / "examples" / app
    committed = json.loads((folder / "tokens.json").read_text(encoding="utf-8"))
    ocr = json.loads((folder / "ocr.json").read_text(encoding="utf-8"))
    paths = [str(folder / "screens" / s["file"]) for s in committed["screens"]]
    fresh = analyze(paths, committed["app"], committed["platform"], tmp_path, ocr=ocr, **_call(committed))
    for k in ("generator", "fidelity"):  # fidelity depends on the Chrome version
        committed.pop(k, None)
        fresh.pop(k, None)
    assert fresh == committed


@pytest.mark.skipif(sys.platform != "win32", reason="examples' OCR was recorded on Windows")
@pytest.mark.skipif(bool(os.environ.get("CI")), reason="fresh OCR depends on the installed OCR engine "
                    "version; CI checks reproducibility from the committed ocr.json")
@pytest.mark.parametrize("app", APPS)
def test_example_ocr_is_stable(app):
    from app_design_md.typography import ocr_raw
    folder = ROOT / "examples" / app
    committed = json.loads((folder / "tokens.json").read_text(encoding="utf-8"))
    ocr = json.loads((folder / "ocr.json").read_text(encoding="utf-8"))
    screens = load_screens([str(folder / "screens" / s["file"]) for s in committed["screens"]],
                           committed["platform"])
    for sc in screens:
        assert ocr_raw(sc) == ocr[sc.file], sc.file
