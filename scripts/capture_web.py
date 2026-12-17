"""Capture public mobile web pages as iPhone screenshots (390x844 pt @3x = 1170x2532 px).

Drives headless Chrome through the DevTools protocol (CDP) with real device
emulation (viewport, user agent, touch, color scheme), so layouts are truly mobile.
Requires: pip install websocket-client (only for building examples).

Single page:  python scripts/capture_web.py URL OUT.png [--dark] [--click "Accept|OK"]
                                             [--scroll 800] [--wait-ms 6000]
Batch:        python scripts/capture_web.py --batch shots.json
  shots.json = [{"url", "out", "dark"?, "click"?, "scroll"?, "wait_ms"?}, ...]
  One Chrome instance is used for the whole batch; an OUT.json metadata file
  (url, captured_utc, viewport, user_agent, dark, click, scroll) is written next to each PNG.
--click: click the first visible button/a/[role=button] whose trimmed text equals one of
  the "|"-separated texts (case-insensitive), e.g. to dismiss cookie banners.
"""
import argparse, base64, json, os, shutil, socket, struct, subprocess, tempfile, time
import urllib.request
from datetime import datetime, timezone
import websocket

CHROME = os.environ.get("CHROME", "C:/Program Files/Google/Chrome/Application/chrome.exe")
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1")
CLICK_JS = """(()=>{const t=%s;for(const e of document.querySelectorAll('button,a,[role=button]')){
const s=(e.innerText||e.textContent||'').trim().toLowerCase();if(!s||!t.includes(s))continue;
const r=e.getBoundingClientRect(),c=getComputedStyle(e);
if(r.width>0&&r.height>0&&c.visibility!='hidden'&&c.display!='none'){e.click();return s;}}return null;})()"""


class Cdp:
    def __init__(self, ws_url):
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
            except websocket.WebSocketTimeoutException:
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
    cdp.call("Emulation.setEmulatedMedia", features=[{"name": "prefers-color-scheme", "value": "dark" if dark else "light"}])
    cdp.events.clear()
    cdp.call("Page.navigate", url=shot["url"])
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
    data = base64.b64decode(cdp.call("Page.captureScreenshot", format="png", captureBeyondViewport=False)["data"])
    out = shot["out"]
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    w, h = struct.unpack(">II", data[16:24])
    print(f"  {out}: {w}x{h}, {len(data)} bytes" + ("" if (w, h) == (1170, 2532) else "  WARNING: expected 1170x2532"))
    meta = {"url": shot["url"], "captured_utc": datetime.now(timezone.utc).isoformat(), "viewport": "390x844@3",
            "user_agent": UA, "dark": dark, "click": click, "scroll": scroll, "click_found": found}
    with open(os.path.splitext(out)[0] + ".json", "w") as f:
        json.dump(meta, f, indent=2)


def run(shots):
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tests", "_out", "chrome-profile")
    os.makedirs(root, exist_ok=True)
    prof, port = tempfile.mkdtemp(dir=root), free_port()
    proc = subprocess.Popen([CHROME, "--headless=new", f"--remote-debugging-port={port}", f"--user-data-dir={prof}",
                             "--hide-scrollbars", "--mute-audio", "--no-first-run", "--lang=en-US",
                             "--remote-allow-origins=*", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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
        cdp = Cdp(tab["webSocketDebuggerUrl"])
        cdp.call("Page.enable")
        cdp.call("Emulation.setDeviceMetricsOverride", width=390, height=844, deviceScaleFactor=3, mobile=True)
        cdp.call("Emulation.setUserAgentOverride", userAgent=UA, platform="iPhone", acceptLanguage="en-US")
        cdp.call("Emulation.setTouchEmulationEnabled", enabled=True, maxTouchPoints=5)
        for s in shots:
            print(s["url"], flush=True)
            try:
                shoot(cdp, s)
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


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--batch")
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--click")
    ap.add_argument("--scroll", type=int)
    ap.add_argument("--wait-ms", type=int, default=6000)
    a = ap.parse_args(argv)
    if a.batch:
        with open(a.batch, encoding="utf-8") as f:
            shots = json.load(f)
    elif a.url and a.out:
        shots = [{"url": a.url, "out": a.out, "dark": a.dark, "click": a.click, "scroll": a.scroll, "wait_ms": a.wait_ms}]
    else:
        ap.error("give URL OUT.png or --batch shots.json")
    run(shots)


if __name__ == "__main__":
    main()
