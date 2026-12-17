"""Minimal preview.html writer (to be redone in a later milestone)."""
import html
import json
from pathlib import Path


def _num(m):
    v = m.get("value") if isinstance(m, dict) else m
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _fmt(v):
    return str(int(v)) if float(v) == int(v) else ("%.2f" % v).rstrip("0").rstrip(".")


def write_preview(out_dir) -> Path:
    out_dir = Path(out_dir)
    tj = out_dir / "tokens.json"
    if not tj.is_file():
        raise FileNotFoundError("tokens.json not found in %s (run `analyze` first)" % out_dir)
    t = json.loads(tj.read_text(encoding="utf-8"))
    e = html.escape
    parts = ["<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">",
             "<title>%s - design preview</title>" % e(str(t.get("app", ""))),
             "<style>body{font-family:sans-serif;margin:24px}"
             ".sw{display:inline-block;width:120px;margin:4px;border:1px solid #888;font-size:12px}"
             ".sw i{display:block;height:48px}.sw span{display:block;padding:2px 4px}"
             "img{height:320px;margin:4px;border:1px solid #888}</style></head><body>",
             "<h1>%s (%s)</h1>" % (e(str(t.get("app", ""))), e(str(t.get("platform", ""))))]
    parts.append("<h2>Screens</h2><div>")
    for s in t.get("screens", []):
        p = s.get("path") or "screens/%s" % s.get("file", "")
        parts.append("<img src=\"%s\" alt=\"%s\">" % (e(p, quote=True), e(str(s.get("file", "")))))
    parts.append("</div><h2>Palette</h2><div>")
    for c in (t.get("colors") or {}).get("palette", []):
        hx = str(c.get("hex", ""))
        parts.append("<div class=\"sw\"><i style=\"background:%s\"></i><span>%s<br>%s (%s)</span></div>"
                     % (e(hx, quote=True), e(hx), e(str(c.get("role", ""))), e(str(c.get("mode", "")))))
    parts.append("</div><h2>Type scale</h2><ul>")
    for s in (t.get("typography") or {}).get("scale", []):
        size = _num(s.get("size_pt"))
        w = _num(s.get("weight"))
        parts.append("<li>%s: %s, weight %s, e.g. %s</li>" % (
            e(str(s.get("role", ""))),
            "%s pt" % _fmt(size) if size is not None else "not measured",
            _fmt(w) if w is not None else "not measured",
            e(str(s.get("sample", "")))))
    parts.append("</ul></body></html>")
    out = out_dir / "preview.html"
    out.write_text("\n".join(parts), encoding="utf-8")
    return out
