"""Regenerate example previews, build docs/ and the README screenshots in docs/img/.

Usage: python scripts/build_docs_images.py   (needs Chrome; set CHROME to override its path)
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app_design_md.preview import write_preview  # noqa: E402

CHROME = os.environ.get("CHROME", "C:/Program Files/Google/Chrome/Application/chrome.exe")
SHOTS = [  # (output, page, window)
    ("hero.png", "docs/index.html", "1440,900"),
    ("preview-github.png", "docs/examples/github/preview.html#select=accent", "1440,1000"),
    ("preview-spotify.png", "docs/examples/spotify/preview.html#select=accent", "1440,1000"),
    ("specimen-github.png", "docs/examples/github/specimen.html", "1280,1000"),
]


def _build_docs():
    spec = importlib.util.spec_from_file_location("build_docs", ROOT / "scripts" / "build_docs.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.build()


def main():
    # previews first, so that build_docs copies the fresh ones into docs/examples/
    for d in sorted((ROOT / "examples").iterdir()):
        if (d / "tokens.json").is_file():
            write_preview(d)
    _build_docs()
    (ROOT / "docs" / "img").mkdir(parents=True, exist_ok=True)
    for out, page, win in SHOTS:
        url = (ROOT / page.split("#")[0]).as_uri() + ("#" + page.split("#")[1] if "#" in page else "")
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--virtual-time-budget=5000",
                        "--window-size=" + win, "--screenshot=" + str(ROOT / "docs" / "img" / out), url],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
        print("docs/img/" + out)


if __name__ == "__main__":
    main()
