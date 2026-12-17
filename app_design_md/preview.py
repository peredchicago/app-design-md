"""preview.html (inspection page for one app) and docs/index.html (list of measured apps).

Both pages are self-contained: inline CSS and JS, system fonts, no network resource.
"""
import html
import json
import os
from pathlib import Path

BASE_CSS = """
:root{--paper:#F7F4EF;--surface:#FFFDFA;--ink:#1E1A16;--ink-2:#5E554C;--rule:#E4DDD3;
--accent:#B4532A;--accent-wash:rgba(180,83,42,.16);
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
--sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
--mono:ui-monospace,"SF Mono","Cascadia Mono",Consolas,monospace}
*{box-sizing:border-box}
html{background:var(--paper)}
body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 var(--sans);-webkit-text-size-adjust:100%}
::selection{background:var(--accent-wash)}
.wrap{max-width:1112px;margin:0 auto;padding:32px 24px 96px}
h1,h2,h3{font-family:var(--serif);font-weight:400;color:var(--ink)}
h1{font-size:28px;line-height:1.2;margin:0}
a{color:var(--ink);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
a:hover{color:var(--accent)}
a:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:2px}
.mono{font-family:var(--mono);font-size:13px;font-variant-numeric:tabular-nums}
.muted{color:var(--ink-2)}
.links{display:flex;flex-wrap:wrap;gap:4px 18px;margin:12px 0 0;padding:0;list-style:none}
"""

PREVIEW_CSS = """
.top h1{display:inline}
.plat{color:var(--ink-2);margin-left:12px}
.facts{color:var(--ink-2);margin:6px 0 0}
.layout{margin-top:32px}
@media (min-width:960px){
.layout{display:grid;grid-template-columns:380px minmax(0,620px);gap:56px;align-items:start}
.scene{position:sticky;top:24px}
.side>h2:first-child{margin-top:0}
}
.stage{position:relative;width:min(360px,100%,calc((100vh - 210px)*var(--ar)));min-width:200px;
border:1px solid var(--rule);border-radius:18px;overflow:hidden;background:var(--surface)}
.stage img{display:block;width:100%;height:auto}
.stage svg{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none}
.stage svg rect{fill:var(--accent-wash);stroke:var(--accent);stroke-width:2;vector-effect:non-scaling-stroke}
.stage svg line{stroke:var(--accent);stroke-width:2;stroke-dasharray:8 6;vector-effect:non-scaling-stroke}
@keyframes fade{from{opacity:0}to{opacity:1}}
.fx{animation:fade 160ms ease-out}
.thumbs{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}
.th{position:relative;width:48px;padding:0;border:2px solid transparent;border-radius:8px;
background:none;cursor:pointer;font:inherit}
.th img{display:block;width:100%;height:auto;border-radius:5px;border:1px solid var(--rule)}
.th[aria-current="true"]{border-color:var(--accent)}
.th .n{position:absolute;right:-6px;bottom:-6px;min-width:18px;padding:0 5px;border-radius:9px;
background:var(--accent);color:#fff;font:600 11px/18px var(--mono);text-align:center}
.th .n[hidden]{display:none}
.th:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cap{margin:12px 0 0;color:var(--ink-2);font-size:13px;line-height:1.5;max-width:360px;overflow-wrap:anywhere}
.cap span{display:block}
.side h2{font-size:20px;line-height:1.3;margin:40px 0 12px}
.side h3{font-size:16px;line-height:1.3;margin:20px 0 6px;color:var(--ink-2)}
.side ul{list-style:none;margin:0;padding:0}
.side li+li{margin-top:2px}
.note{color:var(--ink-2);margin:0 0 8px;font-size:13px}
.m{display:grid;grid-template-columns:28px minmax(0,1fr) auto;gap:2px 12px;align-items:center;
width:100%;margin:0;padding:10px 12px;background:transparent;border:1px solid transparent;
border-radius:10px;color:var(--ink);font:inherit;text-align:left;cursor:pointer;
transition:transform 140ms cubic-bezier(.23,1,.32,1)}
.m.noi{grid-template-columns:minmax(0,1fr) auto}
.m .ic{grid-row:1 / span 2}
.m .l{min-width:0;overflow-wrap:anywhere}
.m .v{font-family:var(--mono);font-size:13px;font-variant-numeric:tabular-nums;text-align:right}
.m .meta{grid-column:2 / -1;color:var(--ink-2);font-family:var(--mono);font-size:13px;
font-variant-numeric:tabular-nums;line-height:1.4}
.m.noi .meta{grid-column:1 / -1}
.m.t{display:block}
.m.t .smp{display:block;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
line-height:1.3;font-family:var(--sans)}
.m.t .meta{display:block;margin-top:4px}
@media (hover:hover){.m:hover{background:var(--surface)}}
.m[aria-pressed="true"]{background:var(--surface);border-color:var(--accent)}
.m:active{transform:scale(.985)}
.m:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.sw{display:block;width:28px;height:28px;border-radius:8px;border:1px solid rgba(0,0,0,.08)}
.rd{display:block;width:28px;height:28px;border:1.5px solid var(--ink);border-right:0;border-bottom:0;background:transparent}
.nm{color:var(--ink-2)}
.nm li{padding:2px 12px}
@media (prefers-reduced-motion:reduce){.fx{animation:none}.m{transition:none}.m:active{transform:none}}
"""

INDEX_CSS = """
.wrap{max-width:760px}
.lead{color:var(--ink-2);margin:6px 0 0}
.apps{list-style:none;margin:32px 0 0;padding:0;border-top:1px solid var(--rule)}
.app{display:grid;grid-template-columns:96px minmax(0,1fr);gap:20px;padding:24px 0;
border-bottom:1px solid var(--rule)}
.app img{display:block;width:96px;height:auto;border-radius:12px;border:1px solid var(--rule)}
.app h2{font-size:22px;line-height:1.25;margin:0}
.app .stats{margin:4px 0 0;color:var(--ink-2)}
.chips{display:flex;flex-wrap:wrap;gap:6px 16px;margin:12px 0 0;padding:0;list-style:none}
.chips li{display:flex;align-items:center;gap:6px}
.chips i{display:block;width:20px;height:20px;border-radius:6px;border:1px solid rgba(0,0,0,.08)}
.app .links{margin-top:12px}
footer{margin-top:32px;color:var(--ink-2);font-size:13px}
"""

JS = r"""
(function(){
var D=JSON.parse(document.getElementById('data').textContent);
var S=D.screens,M=D.measures,NS='http://www.w3.org/2000/svg';
var img=document.getElementById('shot'),svg=document.getElementById('ov');
var cap1=document.getElementById('cap1'),cap2=document.getElementById('cap2');
var thumbs=[].slice.call(document.querySelectorAll('.th'));
var btns=[].slice.call(document.querySelectorAll('.m'));
var cur=0,sel=null;
function count(m,file){var n=0;m.sources.forEach(function(s){if(s.file===file)n++;});return n;}
function el(tag,attrs){var e=document.createElementNS(NS,tag);for(var k in attrs)e.setAttribute(k,attrs[k]);return e;}
function plural(n){return n+' source'+(n===1?'':'s');}
function marginLines(g,s,pt){
  var x=pt*s.scale;
  [x,s.w-x].forEach(function(px){g.appendChild(el('line',{x1:px,x2:px,y1:0,y2:s.h,'class':'fx'}));});
}
function render(){
  var s=S[cur],m=sel?M[sel]:null,i;
  if(img.getAttribute('src')!==s.path)img.setAttribute('src',s.path);
  img.setAttribute('alt',s.file+' screenshot');
  svg.setAttribute('viewBox','0 0 '+s.w+' '+s.h);
  while(svg.firstChild)svg.removeChild(svg.firstChild);
  if(m===null){
    if(D.margin!==null){var g0=el('g',{opacity:'.55'});marginLines(g0,s,D.margin);svg.appendChild(g0);}
  }else if(m.kind==='margin'){
    var g1=el('g',{});marginLines(g1,s,m.num);svg.appendChild(g1);
  }else{
    m.sources.forEach(function(b){
      if(b.file!==s.file)return;
      svg.appendChild(el('rect',{x:b.box[0],y:b.box[1],width:b.box[2],height:b.box[3],'class':'fx'}));
    });
  }
  thumbs.forEach(function(t,k){
    t.setAttribute('aria-current',k===cur?'true':'false');
    var n=m?count(m,S[k].file):0,b=t.querySelector('.n');
    b.textContent=n;b.hidden=!n;
  });
  cap1.textContent=s.file+' · '+s.w+'×'+s.h+' · '+s.mode;
  if(m){
    var here=count(m,s.file);
    cap2.textContent=m.label+' · '+m.value+' · '+plural(here)+' here · '+(m.sources.length-here)+' on other screens';
  }else cap2.textContent='';
  btns.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-key')===sel?'true':'false');});
}
function select(key,fromHash){
  if(key&&!M[key]&&M['dark:'+key])key='dark:'+key;
  if(!key||!M[key]||key===sel){sel=null;}
  else{
    sel=key;
    var m=M[key],first=-1;
    for(var k=0;k<S.length&&first<0;k++)if(count(m,S[k].file))first=k;
    if(first>=0)cur=first;
  }
  render();
  try{history.replaceState(null,'',sel?'#select='+encodeURIComponent(sel):location.pathname+location.search);}catch(e){}
  if(fromHash&&sel){var b=document.querySelector('.m[data-key="'+sel.replace(/"/g,'')+'"]');
    if(b)window.requestAnimationFrame(function(){var r=b.getBoundingClientRect();
      if(r.top<0||r.bottom>window.innerHeight)window.scrollTo(0,Math.max(0,window.pageYOffset+r.top-120));});}
}
btns.forEach(function(b){b.addEventListener('click',function(){select(b.getAttribute('data-key'));});});
thumbs.forEach(function(t,k){t.addEventListener('click',function(){cur=k;render();});});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&sel){sel=null;render();try{history.replaceState(null,'',location.pathname+location.search);}catch(x){}}});
function fromHash(){
  var h=location.hash.match(/select=([^&]+)/);
  if(h){var k=decodeURIComponent(h[1]);if(k!==sel||!sel){sel=null;select(k,true);}}
}
window.addEventListener('hashchange',function(){var h=location.hash.match(/select=([^&]+)/);if(h&&decodeURIComponent(h[1])!==sel)fromHash();});
render();
fromHash();
})();
"""

ROLE_LABELS = {
    "background": "Background", "surface": "Surface", "surface_2": "Surface 2",
    "surface_3": "Surface 3", "text_primary": "Text primary", "text_secondary": "Text secondary",
    "text_tertiary": "Text tertiary", "accent": "Accent", "on_accent": "On accent",
    "separator": "Separator",
}
ROLE_ORDER = list(ROLE_LABELS)
SPACING_KEYS = ["margin_horizontal", "card_padding", "gutter", "stack_gap", "list_row_height",
                "separator_thickness", "status_bar_height", "nav_bar_height", "tab_bar_height",
                "grid"]
E = html.escape


def _num(m):
    v = m.get("value") if isinstance(m, dict) else m
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _fmt(v):
    return str(int(v)) if float(v) == int(v) else ("%.2f" % v).rstrip("0").rstrip(".")


def _human(key):
    if key == "tab_bar_height":  # a full-width bottom band; it is not proven to hold tabs
        return "Bottom bar height"
    return key.replace("_", " ").capitalize()


def _role_label(role):
    return ROLE_LABELS.get(role) or ("Other" if role in ("other", "chromatic", "", None)
                                     else _human(str(role)))


def _sources(m):
    if not isinstance(m, dict):
        return []
    return [{"file": s["file"], "box": [int(v) for v in s["box"]]}
            for s in (m.get("sources") or []) if s.get("file") and s.get("box")]


def _meta(m, total):
    parts = []
    if m.get("occurrences") is not None:
        parts.append("%s×" % m["occurrences"])
    if m.get("screens") is not None:
        parts.append("%s/%s screens" % (m["screens"], max(total, int(m["screens"]))))
    if m.get("confidence") is not None:
        parts.append("conf %s" % _fmt(m["confidence"]))
    return " · ".join(parts)


def _read(out_dir):
    tj = Path(out_dir) / "tokens.json"
    if not tj.is_file():
        raise FileNotFoundError("tokens.json not found in %s (run `analyze` first)" % out_dir)
    return json.loads(tj.read_text(encoding="utf-8"))


def _screens(t):
    res = []
    for s in t.get("screens", []):
        f = s.get("file", "")
        res.append({"file": f, "path": s.get("path") or "screens/%s" % f,
                    "w": int(s.get("width_px") or 0), "h": int(s.get("height_px") or 0),
                    "scale": float(s.get("scale") or 1), "mode": s.get("mode") or "light"})
    return res


class _Reg:
    """Registers measures (key -> data for the page script) and renders their buttons."""

    def __init__(self):
        self.measures = {}

    def key(self, base):
        k, n = base, 2
        while k in self.measures:
            k = "%s-%d" % (base, n)
            n += 1
        return k

    def add(self, base, label, value, sources, kind="box", num=None):
        k = self.key(base)
        d = {"label": label, "value": value, "kind": kind, "sources": sources}
        if num is not None:
            d["num"] = num
        self.measures[k] = d
        return k


def _button(key, icon, label, value, meta, cls=""):
    return ("<li><button type=\"button\" class=\"m %s\" data-key=\"%s\" aria-pressed=\"false\">%s"
            "<span class=\"l\">%s</span><span class=\"v\">%s</span><span class=\"meta\">%s</span>"
            "</button></li>" % (cls if icon else ("noi " + cls).strip(), E(key, quote=True), icon,
                                E(label), E(value), E(meta)))


def _colors_html(t, reg, total, screens):
    pal = (t.get("colors") or {}).get("palette", [])
    out, nm = [], []
    modes = []
    for c in pal:
        md = c.get("mode") or "light"
        if md not in modes:
            modes.append(md)
    modes.sort(key=lambda x: (x != "light", x))
    for md in modes:
        entries = [c for c in pal if (c.get("mode") or "light") == md]
        roled = [c for c in entries if c.get("role") in ROLE_ORDER]
        roled.sort(key=lambda c: ROLE_ORDER.index(c["role"]))
        others = [c for c in entries if c.get("role") not in ROLE_ORDER]
        in_mode = len([s for s in screens if s["mode"] == md]) or total
        prefix = "dark:" if md == "dark" else ""
        rows = []
        for c in roled + others:
            hx = str(c.get("hex", ""))
            role = c.get("role")
            label = _role_label(role)
            base = prefix + (role if role in ROLE_ORDER else "color:" + hx.lstrip("#").lower())
            k = reg.add(base, label, hx, _sources(c))
            share = c.get("area_share")
            pct = ("%d %%" % round(share * 100) if share >= .005 else "<1 %") if share is not None else ""
            meta = (pct + " · " if pct else "") + \
                _meta({"screens": c.get("screens"), "confidence": c.get("confidence")}, in_mode)
            icon = "<span class=\"ic sw\" style=\"background:%s\"></span>" % E(hx, quote=True)
            rows.append(_button(k, icon, label, hx, meta))
        if len(modes) > 1:
            out.append("<h3>%s</h3>" % _human(md))
        out.append("<ul>%s</ul>" % "".join(rows))
        roles = (t.get("colors") or {}).get("roles_dark" if md == "dark" else "roles") or {}
        for r in ROLE_ORDER:
            m = roles.get(r)
            if isinstance(m, dict) and m.get("value") is None:
                lab = _role_label(r) + (" (%s)" % md if len(modes) > 1 else "")
                nm.append((lab, m.get("reason") or m.get("status") or "not measured"))
    return "".join(out), nm


def _type_html(t, reg, total):
    ty = t.get("typography") or {}
    rows, nm = [], []
    for s in ty.get("scale", []):
        role = s.get("role", "")
        size, wt, lh = s.get("size_pt"), _num(s.get("weight")), _num(s.get("line_height_pt"))
        sz = _num(size)
        if sz is None:
            nm.append((_human(role) + " size", (size or {}).get("reason", "not measured")))
            continue
        k = reg.add("type:" + role, role, "%s pt" % _fmt(sz), _sources(size))
        meta = " · ".join([
            role, "%s pt" % _fmt(sz), _fmt(wt) if wt is not None else "—",
            "line %s pt" % _fmt(lh) if lh is not None else "line —",
            str(s.get("color") or "—"),
            "%s×" % size.get("occurrences", 1) if isinstance(size, dict) else "—"])
        style = "font-size:%spx;font-weight:%s" % (_fmt(sz), _fmt(wt) if wt is not None else 400)
        rows.append("<li><button type=\"button\" class=\"m t\" data-key=\"%s\" aria-pressed=\"false\">"
                    "<span class=\"smp\" style=\"%s\">%s</span><span class=\"meta\">%s</span>"
                    "</button></li>" % (E(k, quote=True), style, E(str(s.get("sample", role))),
                                        E(meta)))
    fam = ty.get("font_family")
    note = ""
    if isinstance(fam, dict) and fam.get("value"):
        note = "<p class=\"note\">Font family: %s (%s)</p>" % (
            E(str(fam["value"])), E(str(fam.get("status") or "measured")))
    return note + "<ul>%s</ul>" % "".join(rows), nm


def _spacing_html(t, reg, total, screens):
    sp = t.get("spacing") or {}
    rows, nm = [], []

    def val(m):
        v = m.get("value")
        u = m.get("unit") or "pt"
        s = ("%s %s" % (_fmt(v), u)) if isinstance(v, (int, float)) else str(v)
        return s + (" (inferred)" if m.get("status") == "inferred" else "")

    def meta(m):
        return _meta(m, total)

    for key in SPACING_KEYS:
        m = sp.get(key)
        if not isinstance(m, dict):
            continue
        if m.get("value") is None:
            nm.append((_human(key), m.get("reason") or m.get("status") or "not measured"))
            continue
        label = _human(key)
        if key == "margin_horizontal":
            k = reg.add(key, label, val(m), _sources(m), kind="margin", num=_num(m))
        else:
            k = reg.add(key, label, val(m), _sources(m))
        rows.append(_button(k, "", label, val(m), meta(m)))
    for key, label, pre in (("radii", "Radius", "radius"), ("touch_targets", "Touch target", "touch")):
        for m in sp.get(key) or []:
            if not isinstance(m, dict) or m.get("value") is None:
                continue
            kind = m.get("kind")
            lab = label + (" (%s)" % kind if kind else "")
            if _num(m) is None:  # the pill / capsule entry: value "full", half heights in the list
                hh = m.get("half_height_pt")
                txt = "capsule" + (", half heights %s %s" % (", ".join(_fmt(h) for h in hh), t.get("unit") or "pt")
                                   if isinstance(hh, list) and hh else "")
                k = reg.add("%s:pill" % pre, lab, txt, _sources(m))
                icon = "<span class=\"ic rd\" style=\"border-radius:999px\"></span>"
                rows.append(_button(k, icon, lab, txt, meta(m)))
                continue
            k = reg.add("%s:%s" % (pre, _fmt(m["value"])), lab, val(m), _sources(m))
            icon = ""
            if pre == "radius":
                icon = "<span class=\"ic rd\" style=\"border-radius:%spx\"></span>" % _fmt(m["value"])
            rows.append(_button(k, icon, lab, val(m), meta(m)))
    return "<ul>%s</ul>" % "".join(rows), nm


def write_preview(out_dir) -> Path:
    out_dir = Path(out_dir)
    t = _read(out_dir)
    screens = _screens(t)
    total = len(screens)
    reg = _Reg()
    colors, nm1 = _colors_html(t, reg, total, screens)
    types, nm2 = _type_html(t, reg, total)
    spacing, nm3 = _spacing_html(t, reg, total, screens)
    nm = nm1 + nm2 + nm3

    first = screens[0] if screens else {"file": "", "path": "", "w": 1, "h": 1, "scale": 1,
                                        "mode": "light"}
    dims = {}
    for s in screens:
        dims[(s["w"], s["h"], s["scale"])] = dims.get((s["w"], s["h"], s["scale"]), 0) + 1
    w, h, sc = max(dims, key=dims.get) if dims else (1, 1, 1)
    plat = {"ios": "iOS", "android": "Android"}.get(str(t.get("platform", "")).lower(),
                                                    str(t.get("platform", "")))
    facts = " · ".join([
        "%d screen%s" % (total, "" if total == 1 else "s"), plat,
        "%d×%d @%sx" % (w, h, _fmt(sc)), str(t.get("generator") or "app-design-md")])
    links = ["DESIGN.md", "DESIGN-swiftui.md", "DESIGN-android.md", "DESIGN-expo.md", "tokens.json"]
    if (out_dir / "specimen.html").is_file():
        links.insert(0, "specimen.html")
    links += [f for f in ("COMPARISON.md", "SOURCES.md") if (out_dir / f).is_file()]
    margin = _num((t.get("spacing") or {}).get("margin_horizontal"))
    data = {"app": t.get("app", ""), "screens": screens, "measures": reg.measures,
            "margin": margin}
    data_json = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")

    thumbs = "".join(
        "<button type=\"button\" class=\"th\" data-i=\"%d\" aria-label=\"%s\" aria-current=\"%s\">"
        "<img src=\"%s\" alt=\"\"><span class=\"n\" hidden></span></button>"
        % (i, E(s["file"], quote=True), "true" if i == 0 else "false", E(s["path"], quote=True))
        for i, s in enumerate(screens))
    nm_html = ""
    if nm:
        nm_html = ("<h2>Not measured</h2><ul class=\"nm\">%s</ul>" % "".join(
            "<li>%s: %s</li>" % (E(a), E(b)) for a, b in nm))
    name = E(str(t.get("app", "")))
    body = """<div class="wrap">
<header class="top"><h1>%(name)s</h1><span class="plat">%(plat)s</span>
<p class="facts">%(facts)s</p>
<ul class="links">%(links)s</ul></header>
<main class="layout">
<section class="scene" aria-label="Screens">
<div class="stage"><img id="shot" src="%(src)s" alt="%(alt)s"><svg id="ov" viewBox="0 0 %(w)d %(h)d" aria-hidden="true"></svg></div>
<div class="thumbs">%(thumbs)s</div>
<p class="cap" aria-live="polite"><span id="cap1" class="mono"></span><span id="cap2" class="mono"></span></p>
</section>
<div class="side">
<h2>Colors</h2>%(colors)s
<h2>Type scale</h2>%(types)s
<h2>Spacing &amp; shape</h2>%(spacing)s
%(nm)s
</div>
</main>
</div>""" % {
        "name": name, "plat": E(plat), "facts": E(facts),
        "links": "".join("<li><a href=\"%s\">%s</a></li>" % (E(f, quote=True), E(f)) for f in links),
        "src": E(first["path"], quote=True), "alt": E(first["file"] + " screenshot", quote=True),
        "w": first["w"], "h": first["h"], "thumbs": thumbs, "colors": colors, "types": types,
        "spacing": spacing, "nm": nm_html}
    page = ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<title>%s design tokens</title><style>%s%s</style></head>\n<body style=\"--ar:%.4f\">\n%s\n"
            "<script type=\"application/json\" id=\"data\">%s</script>\n<script>%s</script>\n"
            "</body></html>\n") % (name, BASE_CSS, PREVIEW_CSS,
                                   (first["w"] / first["h"]) if first["h"] else 0.46, body,
                                   data_json, JS)
    out = out_dir / "preview.html"
    out.write_text(page, encoding="utf-8")
    return out


def _rel(target, start):
    return os.path.relpath(str(target), str(start)).replace("\\", "/")


def write_index(examples_dir, out_path) -> Path:
    examples_dir, out_path = Path(examples_dir), Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ex = _rel(examples_dir, out_path.parent)
    readme = _rel(examples_dir.parent / "README.md", out_path.parent)
    apps = sorted((d for d in examples_dir.iterdir() if (d / "tokens.json").is_file()),
                  key=lambda d: d.name.lower())
    items = []
    for d in apps:
        t = json.loads((d / "tokens.json").read_text(encoding="utf-8"))
        base = "%s/%s" % (ex, d.name)
        scr = t.get("screens") or []
        n = len(scr)
        stats = ["%d screen%s" % (n, "" if n == 1 else "s")]
        body = next((s for s in (t.get("typography") or {}).get("scale", [])
                     if s.get("role") == "body" and _num(s.get("size_pt")) is not None), None)
        if body:
            stats.append("body %s pt" % _fmt(_num(body["size_pt"])))
        sp = t.get("spacing") or {}
        if _num(sp.get("margin_horizontal")) is not None:
            stats.append("margin %s pt" % _fmt(_num(sp["margin_horizontal"])))
        radii = [_num(r) for r in (sp.get("radii") or []) if _num(r) is not None][:3]
        if radii:
            stats.append("radii %s pt" % ", ".join(_fmt(r) for r in sorted(radii)))
        roles, roles_dark = (t.get("colors") or {}).get("roles") or {}, \
            (t.get("colors") or {}).get("roles_dark") or {}
        chips = []
        for r in ("background", "surface", "text_primary", "accent"):
            hx = next((_ for _ in (roles.get(r, {}).get("value") if isinstance(roles.get(r), dict) else None,
                                   roles_dark.get(r, {}).get("value") if isinstance(roles_dark.get(r), dict) else None)
                       if _), None)
            if hx:
                chips.append("<li><i style=\"background:%s\"></i><span class=\"mono\">%s</span></li>"
                             % (E(hx, quote=True), E(hx)))
        links = [("Preview", "preview.html"), ("Specimen", "specimen.html"), ("DESIGN.md", "DESIGN.md")]
        if (d / "COMPARISON.md").is_file():
            links.append(("Comparison", "COMPARISON.md"))
        if (d / "SOURCES.md").is_file():
            links.append(("Sources", "SOURCES.md"))
        thumb = ""
        if scr:
            p = scr[0].get("path") or "screens/%s" % scr[0].get("file", "")
            thumb = "<img src=\"%s/%s\" alt=\"%s screenshot\">" % (
                E(base, quote=True), E(p, quote=True), E(str(scr[0].get("file", "")), quote=True))
        items.append(
            "<li class=\"app\"><div>%s</div><div><h2>%s</h2><p class=\"stats mono\">%s</p>"
            "<ul class=\"chips\">%s</ul><ul class=\"links\">%s</ul></div></li>"
            % (thumb, E(str(t.get("app", d.name))), E(" · ".join(stats)), "".join(chips),
               "".join("<li><a href=\"%s/%s\">%s</a></li>" % (E(base, quote=True), f, lab)
                       for lab, f in links)))
    page = ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<title>app-design-md</title><style>%s%s</style></head>\n<body>\n<main class=\"wrap\">"
            "<header><h1>app-design-md</h1>"
            "<p class=\"lead\">Design systems measured on the screen, not invented. "
            "<a href=\"%s\">README</a></p></header>\n<ul class=\"apps\">%s</ul>\n"
            "<footer>Brands and screenshots belong to their owners. Measured from public mobile "
            "websites; see each Sources page.</footer></main>\n</body></html>\n"
            ) % (BASE_CSS, INDEX_CSS, E(readme, quote=True), "\n".join(items))
    out_path.write_text(page, encoding="utf-8")
    return out_path
