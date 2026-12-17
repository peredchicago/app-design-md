"""Regenerate example previews, docs/index.html and the README screenshots in docs/img/.

Usage: python scripts/build_docs_images.py   (needs Chrome; set CHROME to override its path)
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app_design_md.preview import write_index, write_preview  # noqa: E402

CHROME = os.environ.get("CHROME", "C:/Program Files/Google/Chrome/Application/chrome.exe")
SHOTS = [  # (output, page, window)
    ("preview-github.png", "examples/github/preview.html#select=accent", "1440,1000"),
    ("preview-spotify.png", "examples/spotify/preview.html#select=accent", "1440,1000"),
    ("index.png", "docs/index.html", "1440,900"),
]


def main():
    for d in sorted((ROOT / "examples").iterdir()):
        if (d / "tokens.json").is_file():
            write_preview(d)
    write_index(ROOT / "examples", ROOT / "docs" / "index.html")
    (ROOT / "docs" / "img").mkdir(parents=True, exist_ok=True)
    for out, page, win in SHOTS:
        url = (ROOT / page.split("#")[0]).as_uri() + ("#" + page.split("#")[1] if "#" in page else "")
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--virtual-time-budget=3000", "--window-size=" + win,
                        "--screenshot=" + str(ROOT / "docs" / "img" / out), url],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        print("docs/img/" + out)


if __name__ == "__main__":
    main()
