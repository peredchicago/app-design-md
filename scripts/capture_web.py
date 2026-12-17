"""Thin wrapper kept for old commands: same as `app-design-md capture`.

Single page:  python scripts/capture_web.py URL OUT.png [--dark] [--click "Accept|OK"]
                                             [--scroll 800] [--wait-ms 6000]
Batch:        python scripts/capture_web.py --batch shots.json
  shots.json = [{"url", "out", "dark"?, "click"?, "scroll"?, "wait_ms"?}, ...]
Needs: pip install 'app-design-md[capture]'. The logic lives in app_design_md/capture.py.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from app_design_md.capture import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
