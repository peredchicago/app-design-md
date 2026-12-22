"""Capture public web pages as iPhone screenshots (390x844 pt @3x = 1170x2532 px).

Drives headless Chrome through the DevTools protocol (CDP) with real device
emulation (viewport, user agent, touch, color scheme), so layouts are truly mobile.
Needs the optional dependency websocket-client: pip install 'app-design-md[capture]'.

A <out>.json metadata file (url, captured_utc, viewport, user_agent, dark, click,
scroll) is written next to each PNG. One Chrome instance serves a whole batch.
--click: click the first visible button/a/[role=button] whose trimmed text equals one of
the "|"-separated texts (case-insensitive), e.g. to dismiss cookie banners.
"""
import base64
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1")
CLICK_JS = """(()=>{const t=%s;for(const e of document.querySelectorAll('button,a,[role=button]')){
const s=(e.innerText||e.textContent||'').trim().toLowerCase();if(!s||!t.includes(s))continue;
const r=e.getBoundingClientRect(),c=getComputedStyle(e);
if(r.width>0&&r.height>0&&c.visibility!='hidden'&&c.display!='none'){e.click();return s;}}return null;})()"""

WEBSOCKET_HINT = "capture needs websocket-client: pip install 'app-design-md[capture]'"
CHROME_HINT = "Chrome or Chromium not found; install it or set CHROME=/path/to/chrome"


class CaptureError(Exception):
    """A user-facing capture error (missing Chrome, missing dependency, bad input)."""


def find_chrome():
    """Path of a Chrome/Chromium executable, or None. The CHROME env var wins."""
    env = os.environ.get("CHROME")
    if env and os.path.isfile(env):
        return env
    cands = []
    if sys.platform.startswith("win"):
        for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            base = os.environ.get(var)
            if base:
                cands.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
        cands += ["C:/Program Files/Google/Chrome/Application/chrome.exe",
                  "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"]
    elif sys.platform == "darwin":
        cands.append("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        cands.append(os.path.expanduser("~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"))
    for c in cands:
        if os.path.isfile(c):
            return c
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    return None


def default_out(url, dark=False):
    """./captures/<host>.png (<host>-dark.png with dark)."""
    host = urlparse(url if "://" in url else "//" + url).hostname or "page"
    return str(Path("captures") / (host + ("-dark" if dark else "") + ".png"))


def _import_websocket():
    try:
        import websocket
    except ImportError:  # also raised when sys.modules['websocket'] is None
        raise CaptureError(WEBSOCKET_HINT) from None
    return websocket


class Cdp:
    def __init__(self, ws_url, websocket):
        self.websocket = websocket
        self.ws = websocket.create_connection(ws_url, suppress_origin=True, timeout=60)
        self.n, self.events = 0, []

    def call(self, method, **params):
        self.n += 1
        self.ws.send(json.dumps({"id": self.n, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError(f"{method}: {m['error']}")
                return m.get("result", {})
            self.events.append(m.get("method"))

    def wait_event(self, name, timeout):
        end = time.time() + timeout
        while name not in self.events and time.time() < end:
            self.ws.settimeout(max(0.1, end - time.time()))
            try:
                self.events.append(json.loads(self.ws.recv()).get("method"))
            except self.websocket.WebSocketTimeoutException:
                break
        self.ws.settimeout(60)
        return name in self.events

    def sleep(self, s):  # keep draining the socket while waiting
        self.wait_event("__never__", s)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def http(url, method="GET"):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, method=method), timeout=5))


def shoot(cdp, shot):
    dark, click, scroll = bool(shot.get("dark")), shot.get("click"), shot.get("scroll")
    cdp.call("Emulation.setEmulatedMedia",
             features=[{"name": "prefers-color-scheme", "value": "dark" if dark else "light"}])
    cdp.events.clear()
    error = cdp.call("Page.navigate", url=shot["url"]).get("errorText")
    if error:  # Chrome now shows its own error page: not a screenshot of the site
        raise RuntimeError(f"cannot load {shot['url']}: {error}")
    if not cdp.wait_event("Page.loadEventFired", 30):
        print("  load timeout (continuing)")
    cdp.sleep(shot.get("wait_ms", 6000) / 1000)
    found = None
    if click:
        expr = CLICK_JS % json.dumps([t.strip().lower() for t in click.split("|")])
        found = cdp.call("Runtime.evaluate", expression=expr, returnByValue=True).get("result", {}).get("value")
        print(f"  click {click!r}: " + (f"clicked {found!r}" if found else "no button found"))
        cdp.sleep(2)
    if scroll:
        cdp.call("Runtime.evaluate", expression=f"window.scrollTo(0,{int(scroll)})")
        cdp.sleep(1.5)
    data = base64.b64decode(cdp.call("Page.captureScreenshot", format="png",
                                     captureBeyondViewport=False)["data"])
    out = shot["out"]
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    w, h = struct.unpack(">II", data[16:24])
    print(f"  {out}: {w}x{h}, {len(data)} bytes"
          + ("" if (w, h) == (1170, 2532) else "  WARNING: expected 1170x2532"))
    meta = {"url": shot["url"], "captured_utc": datetime.now(timezone.utc).isoformat(),
            "viewport": "390x844@3", "user_agent": UA, "dark": dark, "click": click,
            "scroll": scroll, "click_found": found}
    with open(os.path.splitext(out)[0] + ".json", "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    return out


def run(shots):
    """Capture every shot ({"url","out","dark"?,"click"?,"scroll"?,"wait_ms"?}) with one Chrome.

    Returns the list of PNG paths written. Raises CaptureError for a missing Chrome or
    missing websocket-client.
    """
    chrome = find_chrome()
    if not chrome:
        raise CaptureError(CHROME_HINT)
    websocket = _import_websocket()
    prof = tempfile.mkdtemp(prefix="app-design-md-chrome-")
    port = free_port()
    proc = subprocess.Popen(
        [chrome, "--headless=new", f"--remote-debugging-port={port}", f"--user-data-dir={prof}",
         "--hide-scrollbars", "--mute-audio", "--no-first-run", "--lang=en-US",
         "--remote-allow-origins=*", "about:blank"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    written = []
    try:
        base = f"http://127.0.0.1:{port}"
        for _ in range(60):
            try:
                http(base + "/json/version")
                break
            except Exception:
                time.sleep(0.5)
        try:
            tab = http(base + "/json/new?about:blank", "PUT")
        except Exception:
            tab = http(base + "/json/new?about:blank")
        cdp = Cdp(tab["webSocketDebuggerUrl"], websocket)
        cdp.call("Page.enable")
        cdp.call("Emulation.setDeviceMetricsOverride", width=390, height=844,
                 deviceScaleFactor=3, mobile=True)
        cdp.call("Emulation.setUserAgentOverride", userAgent=UA, platform="iPhone",
                 acceptLanguage="en-US")
        cdp.call("Emulation.setTouchEmulationEnabled", enabled=True, maxTouchPoints=5)
        for s in shots:
            print(s["url"], flush=True)
            try:
                written.append(shoot(cdp, s))
            except Exception as e:
                print(f"  FAILED: {e}")
        cdp.ws.close()
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except Exception:
            proc.kill()
        time.sleep(1)
        shutil.rmtree(prof, ignore_errors=True)
    return written


def shots_from_args(url, out=None, dark=False, click=None, scroll=None, wait_ms=6000, batch=None):
    """Build the shot list from CLI-style arguments. Raises CaptureError on bad input."""
    if batch:
        try:
            with open(batch, encoding="utf-8") as f:
                shots = json.load(f)
        except (OSError, ValueError) as e:
            raise CaptureError(f"cannot read batch file {batch}: {e}") from None
        if not isinstance(shots, list) or not all(isinstance(s, dict) and "url" in s for s in shots):
            raise CaptureError("batch file must be a JSON list of objects with at least a 'url'")
        for s in shots:
            s.setdefault("out", default_out(s["url"], bool(s.get("dark"))))
        return shots
    if not url:
        raise CaptureError("give a URL or --batch shots.json")
    return [{"url": url, "out": out or default_out(url, dark), "dark": dark, "click": click,
             "scroll": scroll, "wait_ms": wait_ms}]


def main(argv=None):
    """Legacy entry point used by scripts/capture_web.py (URL OUT.png | --batch FILE)."""
    import argparse
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--batch")
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--click")
    ap.add_argument("--scroll", type=int)
    ap.add_argument("--wait-ms", type=int, default=6000)
    a = ap.parse_args(argv)
    try:
        run(shots_from_args(a.url, a.out, a.dark, a.click, a.scroll, a.wait_ms, a.batch))
    except CaptureError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2
    return 0
