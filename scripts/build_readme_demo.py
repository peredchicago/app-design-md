"""Render the README demo GIF (docs/img/demo.gif) from scripts/readme_demo.html.

Each frame is a Playwright screenshot after calling window.setTime(t); ffmpeg then
builds an optimised GIF (palettegen + paletteuse), 10 fps, looping forever.

Usage: python scripts/build_readme_demo.py   (needs playwright and ffmpeg on PATH;
set CHROME to override the Chrome path used when Playwright's own Chromium is missing)
"""
import os
import subprocess
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("CHROME", "C:/Program Files/Google/Chrome/Application/chrome.exe")
FPS = 10
FRAMES = 95  # t = 0.0 ... 9.4


def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(executable_path=CHROME)


def main():
    out = ROOT / "docs" / "img" / "demo.gif"
    out.parent.mkdir(parents=True, exist_ok=True)
    page_url = (ROOT / "scripts" / "readme_demo.html").as_uri()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(viewport={"width": 800, "height": 450}, device_scale_factor=1)
        page.goto(page_url)
        page.wait_for_function("document.getElementById('shot').complete")
        keep = os.environ.get("DEMO_KEEP")
        for i in range(FRAMES):
            page.evaluate("t => window.setTime(t)", i / FPS)
            page.screenshot(path=f"{tmp}/f{i:03d}.png")
        browser.close()
        if keep:
            import shutil
            shutil.copytree(tmp, keep, dirs_exist_ok=True)
        vf = ("split[a][b];[a]palettegen=stats_mode=diff[p];"
              "[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                        "-i", f"{tmp}/f%03d.png", "-vf", vf, "-loop", "0", str(out)], check=True)
    print(out, f"{out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
