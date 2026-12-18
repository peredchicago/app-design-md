"""Regenerate examples/<app>/ from the committed screenshots.

Usage: .venv/Scripts/python scripts/regen_examples.py [app ...]

For each example: run OCR once and commit it as ocr.json (the only stage that can drift with the
OCR engine or the OS), then run the whole analysis from that OCR. tests/test_examples.py re-runs
the analysis with the call recorded in tokens.json and checks the output is identical.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app_design_md.pipeline import analyze  # noqa: E402
from app_design_md.screens import load_screens  # noqa: E402
from app_design_md.typography import ocr_raw  # noqa: E402

NOTE = "Mobile website (logged out) captured in iPhone emulation, not the native app"
NOTE_ANDROID = "Native Android app on a Pixel 10, captured with adb"
NOTE_ANDROID_BLUR = NOTE_ANDROID + "; personal data masked"
# --font only where the rendered font was checked against the font file (see SOURCES.md)
RECIPES = {
    "github": dict(name="GitHub", platform="web", note=NOTE, font="Segoe UI"),
    "airbnb": dict(name="Airbnb", platform="web", note=NOTE),
    "mastodon": dict(name="Mastodon", platform="web", note=NOTE),
    "spotify": dict(name="Spotify", platform="web", note=NOTE),
    "calculator-android": dict(name="Calculator", platform="android", note=NOTE_ANDROID),
    "spotify-android": dict(name="Spotify", platform="android", note=NOTE_ANDROID_BLUR),
    "chess-android": dict(name="Chess.com", platform="android", note=NOTE_ANDROID_BLUR),
    "uber-android": dict(name="Uber", platform="android", note=NOTE_ANDROID_BLUR),
    "alibaba-android": dict(name="Alibaba.com", platform="android", note=NOTE_ANDROID),
}


def screen_files(folder):
    """Committed order (tokens.json) when present, else alphabetical."""
    tj = folder / "tokens.json"
    if tj.exists():
        return [s["file"] for s in json.loads(tj.read_text(encoding="utf-8"))["screens"]]
    return sorted(p.name for p in (folder / "screens").glob("*.png"))


def regen(app):
    folder = ROOT / "examples" / app
    recipe = RECIPES[app]
    paths = [folder / "screens" / f for f in screen_files(folder)]
    screens = load_screens([str(p) for p in paths], recipe["platform"])
    ocr = {sc.file: ocr_raw(sc) for sc in screens}
    (folder / "ocr.json").write_text(json.dumps(ocr, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    ocr = json.loads((folder / "ocr.json").read_text(encoding="utf-8"))  # same path as the test
    analyze([str(p) for p in paths], out_dir=folder, ocr=ocr, fidelity=True, **recipe)
    print("regenerated", folder)


if __name__ == "__main__":
    for a in sys.argv[1:] or RECIPES:
        regen(a)
