"""Render the README banner (docs/img/banner.png) from scripts/readme_banner.html with headless Chrome.

Usage: python scripts/build_readme_banner.py   (set CHROME to override the Chrome path)
"""
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("CHROME", "C:/Program Files/Google/Chrome/Application/chrome.exe")


def main():
    out = ROOT / "docs" / "img" / "banner.png"
    page = (ROOT / "scripts" / "readme_banner.html").as_uri()
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1.5", "--default-background-color=00000000",
                    "--window-size=1680,860", f"--screenshot={out}", page],
                   check=True, capture_output=True)
    print(out)


if __name__ == "__main__":
    main()
