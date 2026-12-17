"""Write docs/index.html (list of measured apps) for GitHub Pages served from the repo root.

  python scripts/build_docs.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app_design_md.preview import write_index  # noqa: E402

if __name__ == "__main__":
    print(write_index(ROOT / "examples", ROOT / "docs" / "index.html"))
