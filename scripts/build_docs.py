"""Build docs/ as a self-contained GitHub Pages site (Pages serves the /docs folder only).

  python scripts/build_docs.py

Writes docs/examples/<app>/ (copied from examples/), docs/index.html, docs/bench.html,
docs/accuracy.html, docs/fidelity.html (+ docs/FIDELITY.md) and docs/.nojekyll. Every measured value on the pages is read from
tokens.json, BENCH.md and ACCURACY.md at build time. docs/examples/ is owned by this script.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app_design_md.fidelity import method_md  # noqa: E402
from app_design_md.preview import BASE_CSS  # noqa: E402

DOCS = ROOT / "docs"
REPO = "https://github.com/peredchicago/app-design-md"
HERO_APP = "github"
HERO_ROLES = ["background", "surface", "text_primary", "accent", "separator"]
CHIP_ROLES = ["background", "surface", "text_primary", "text_secondary", "accent", "separator"]
COPY_FILES = ["preview.html", "specimen.html", "tokens.json", "DESIGN.md", "DESIGN-swiftui.md",
              "DESIGN-android.md", "DESIGN-expo.md", "PROMPT.md", "AUDIT.md", "COMPARISON.md", "SOURCES.md", "FIDELITY.md"]
THEME_FILES = ["Theme.swift", "Theme.kt", "theme.ts", "tokens.css", "tailwind.preset.js", "tokens.dtcg.json"]
PLATFORMS = {"ios": "iOS", "android": "Android", "web": "Web"}
COMMANDS = ("pipx install git+https://github.com/peredchicago/app-design-md\n"
            "app-design-md analyze shots/*.png --name Acme --platform ios --out design/acme")


def esc(s):
    return html.escape(str(s), quote=True)


# ------------------------------------------------------------------ copy

def copy_examples():
    out = DOCS / "examples"
    if out.exists():
        shutil.rmtree(out)
    apps = []
    for d in sorted((ROOT / "examples").iterdir()):
        if not (d / "tokens.json").is_file():
            continue
        dst = out / d.name
        dst.mkdir(parents=True)
        for f in COPY_FILES:
            if (d / f).is_file():
                shutil.copy2(d / f, dst / f)
        for sub in ("screens", "theme"):
            if (d / sub).is_dir():
                shutil.copytree(d / sub, dst / sub)
        if (d / "fidelity").is_dir():  # reconstruction PNGs only, not the .html they came from
            shutil.copytree(d / "fidelity", dst / "fidelity", ignore=shutil.ignore_patterns("*.html"))
        apps.append(d.name)
    (DOCS / ".nojekyll").write_text("", encoding="utf8")
    return apps


# ------------------------------------------------------------------ markdown subset

def inline(text):
    parts = re.split(r"(`[^`]*`)", esc(text))
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) >= 2:
            out.append("<code>%s</code>" % p[1:-1])
            continue
        p = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p)
        p = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                   lambda m: '<a href="%s">%s</a>' % (m.group(2), m.group(1))
                   if not m.group(2).lower().startswith("javascript:") else m.group(1), p)
        out.append(p)
    return "".join(out)


def _cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def parse_md(text):
    """Blocks: ('h', level, text) ('p', text) ('table', header, rows) ('ul'|'ol', items) ('code', text)."""
    lines = text.replace("\r\n", "\n").split("\n")
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.strip().startswith("```"):
            i += 1
            buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            blocks.append(("code", "\n".join(buf)))
        elif re.match(r"#{1,6}\s", ln):
            m = re.match(r"(#{1,6})\s+(.*)", ln)
            blocks.append(("h", len(m.group(1)), m.group(2).strip()))
            i += 1
        elif ln.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1]):
            header = _cells(ln)
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(_cells(lines[i]))
                i += 1
            blocks.append(("table", header, rows))
        elif re.match(r"\s*([-*]|\d+\.)\s+", ln):
            kind = "ol" if re.match(r"\s*\d+\.", ln) else "ul"
            items = []
            while i < len(lines) and re.match(r"\s*([-*]|\d+\.)\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]))
                i += 1
            blocks.append((kind, items))
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not re.match(r"#{1,6}\s|```|\s*([-*]|\d+\.)\s+", lines[i]) \
                    and not lines[i].lstrip().startswith("|"):
                buf.append(lines[i].strip())
                i += 1
            if not buf:  # safety: never loop forever
                buf.append(ln.strip())
                i += 1
            blocks.append(("p", " ".join(buf)))
    return blocks


def table_html(header, rows, cls=""):
    def cell(tag, c):
        k = ' class="fail"' if c.upper().startswith("FAIL") else ""
        return "<%s%s>%s</%s>" % (tag, k, inline(c), tag)
    head = "<tr>%s</tr>" % "".join(cell("th", c) for c in header)
    body = "".join("<tr>%s</tr>" % "".join(cell("td", c) for c in r) for r in rows)
    return '<div class="tw"><table%s><thead>%s</thead><tbody>%s</tbody></table></div>' % (
        ' class="%s"' % cls if cls else "", head, body)


def render_blocks(blocks):
    out = []
    for b in blocks:
        if b[0] == "h":
            out.append("<h%d>%s</h%d>" % (b[1], inline(b[2]), b[1]))
        elif b[0] == "p":
            out.append("<p>%s</p>" % inline(b[1]))
        elif b[0] == "table":
            out.append(table_html(b[1], b[2]))
        elif b[0] in ("ul", "ol"):
            out.append("<%s>%s</%s>" % (b[0], "".join("<li>%s</li>" % inline(x) for x in b[1]), b[0]))
        elif b[0] == "code":
            out.append("<pre><code>%s</code></pre>" % esc(b[1]))
    return "\n".join(out)


def tables_with_heading(blocks):
    """Yield (nearest preceding heading text, header, rows)."""
    cur = ""
    for b in blocks:
        if b[0] == "h":
            cur = b[2]
        elif b[0] == "table":
            yield cur, b[1], b[2]


# ------------------------------------------------------------------ CSS and JS

DOCS_CSS = """
a:hover{color:var(--ink)}
@media (hover:hover) and (pointer:fine){a:hover{color:var(--accent)}}
body{font-size:16px;line-height:1.5}
.wrap{max-width:1168px;padding:0 24px 80px}
.bar{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:8px 24px;padding:16px 0;border-bottom:1px solid var(--rule)}
.mark{font:22px/1.2 var(--serif);text-decoration:none}
.bar nav{display:flex;flex-wrap:wrap;gap:4px 24px}
.bar nav a{text-decoration:none;padding:4px 0}
.bar nav a[aria-current="page"]{text-decoration:underline;text-underline-offset:6px}
h1{font-size:clamp(32px,3.4vw,48px);line-height:1.1;margin:24px 0 0;letter-spacing:-.01em}
h2{font-size:32px;line-height:1.2;margin:96px 0 16px}
h3{font-size:22px;line-height:1.3;margin:0}
p,li{max-width:75ch}
.lede{font-size:18px;line-height:1.5;color:var(--ink-2);margin:12px 0 0;max-width:68ch}
.cmd{display:flex;align-items:flex-start;gap:8px;margin:16px 0 0;padding:0 8px 0 0;background:var(--surface);border:1px solid var(--rule);border-radius:10px;max-width:100%;width:max-content}
.cmd pre{flex:1 1 auto;min-width:0;margin:0;padding:12px 8px 12px 16px;overflow-x:auto;font:13px/1.6 var(--mono)}
@media (max-width:560px){.cmd{flex-direction:column;align-items:stretch;padding:0 0 8px}.cmd .cp{align-self:flex-start;margin-left:16px}}
.cmd code{font:inherit}
button{font:inherit;color:inherit;cursor:pointer}
.cp{flex:none;margin-top:8px;min-width:72px;min-height:32px;padding:4px 12px;border:1px solid var(--rule);border-radius:8px;background:var(--paper);font-size:13px}
button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
button:active{transform:scale(.97)}
button{transition:transform 160ms cubic-bezier(.23,1,.32,1)}
@media (hover:hover) and (pointer:fine){.cp:hover{border-color:var(--ink-2)}}
.loop{--w:clamp(200px,calc((100vh - 404px) / __RATIO__),300px);margin:24px 0 0;display:grid;grid-template-columns:var(--w) minmax(0,1fr) var(--w);gap:32px;align-items:start}
.loop figure{margin:0;min-width:0}
.loop figcaption{margin-top:8px;font-size:13px;color:var(--ink-2)}
.frame{position:relative;width:var(--w);aspect-ratio:__W__ / __H__;border:1px solid var(--rule);border-radius:16px;overflow:hidden;background:var(--surface)}
.frame img{display:block;width:100%;height:auto}
.frame svg{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none}
.bx{fill:var(--accent-wash);fill-opacity:.35;stroke:var(--accent);stroke-width:2;vector-effect:non-scaling-stroke;transition:opacity 160ms ease-out,fill-opacity 160ms ease-out}
.tg{position:absolute;min-width:16px;height:16px;padding:0 4px;border-radius:8px;background:var(--accent);color:#fff;font:600 11px/16px var(--mono);text-align:center;pointer-events:none;transition:opacity 160ms ease-out}
.frame.has-on .bx,.frame.has-on .tg{opacity:.3}
.frame.has-on .bx.on{opacity:1;fill-opacity:1}
.frame.has-on .tg.on{opacity:1}
.ph iframe{position:absolute;left:0;top:0;border:0;transform-origin:0 0;background:transparent}
.toks{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
.toks li{max-width:none;border-bottom:1px solid var(--rule)}
.tk{display:grid;grid-template-columns:20px 16px minmax(0,1fr) auto;gap:0 12px;align-items:center;width:100%;margin:0;padding:8px;border:0;border-radius:0;background:none;text-align:left}
.tk.plain{cursor:default}
.tk .n{font:12px/1 var(--mono);color:var(--ink-2);text-align:right}
.tk .sw{width:16px;height:16px;border-radius:4px;border:1px solid var(--rule)}
.tk .nm{overflow-wrap:anywhere}
.tk .v{font:13px/1.4 var(--mono);font-variant-numeric:tabular-nums;text-align:right}
.tk .pv{grid-column:3 / -1;margin-top:2px;font:12px/1.4 var(--mono);font-variant-numeric:tabular-nums;color:var(--ink-2);overflow-wrap:anywhere}
.tk.plain .nm{grid-column:2 / 4}
@media (hover:hover) and (pointer:fine){button.tk:hover{background:var(--surface)}}
button.tk:focus-visible{background:var(--surface)}
.apps{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
.apps .app{max-width:none;display:grid;grid-template-columns:96px minmax(0,1fr);gap:24px;padding:24px 0;border-bottom:1px solid var(--rule)}
.app img{display:block;width:96px;height:auto;border:1px solid var(--rule);border-radius:12px;background:var(--surface)}
.app p{margin:4px 0 0}
.app .note,.facts{color:var(--ink-2)}
.chips{display:flex;flex-wrap:wrap;gap:8px 16px;margin:12px 0 0;padding:0;list-style:none}
.chips li{display:inline-flex;align-items:center;gap:8px;font:12px/1.4 var(--mono)}
.chips i{width:12px;height:12px;border-radius:3px;border:1px solid var(--rule);display:block}
.lk{display:flex;flex-wrap:wrap;gap:4px 20px;margin:12px 0 0;padding:0;list-style:none}
.lk li{display:block}
.lk .lab{color:var(--ink-2)}
.tw{overflow-x:auto;margin:16px 0}
table{border-collapse:collapse;width:100%;font-size:14px;font-variant-numeric:tabular-nums}
th,td{padding:8px 16px 8px 0;text-align:left;vertical-align:top;border-bottom:1px solid var(--rule)}
th{font-weight:600;color:var(--ink-2);white-space:nowrap}
td.fail{color:var(--accent);font-weight:600}
table.sm{width:auto;min-width:min(100%,360px)}
code{font:13px/1.4 var(--mono)}
.prose h1{margin-top:40px}
.prose h2{font-size:28px;margin:56px 0 12px}
.prose h3{font-size:22px;margin:40px 0 8px}
.prose p,.prose li{margin:12px 0}
.prose ul,.prose ol{padding-left:24px}
.prose pre{overflow-x:auto;background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:12px 16px}
.more{margin:16px 0 0}
footer{margin-top:96px;padding-top:24px;border-top:1px solid var(--rule);color:var(--ink-2);font-size:14px}
footer p{margin:0;max-width:75ch}
@media (max-width:860px){
.loop{--w:min(300px,100%);grid-template-columns:minmax(0,1fr);gap:24px}
.tk{padding:8px 0}
h2{margin-top:64px}
}
@media (max-width:480px){.apps .app{grid-template-columns:minmax(0,1fr);gap:16px}h2{font-size:28px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = """
(function(){
var cb=document.querySelector('.cp');
if(cb){cb.addEventListener('click',function(){
var t=document.getElementById('cmd').textContent;
function done(){cb.textContent='Copied';setTimeout(function(){cb.textContent='Copy'},1500)}
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,fb)}else{fb()}
function fb(){var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();try{document.execCommand('copy');done()}catch(e){}document.body.removeChild(a)}
})}
var fr=document.getElementById('shotframe');
if(fr){
var els=fr.querySelectorAll('[data-i]');
var rows=document.querySelectorAll('.tk[data-i]');
var fine=window.matchMedia('(hover:hover) and (pointer:fine)');
function show(i){fr.classList.add('has-on');els.forEach(function(e){e.classList.toggle('on',e.getAttribute('data-i')===i)})}
function clear(){var a=document.activeElement;if(a&&a.classList&&a.classList.contains('tk')&&a.getAttribute('data-i')&&a.matches(':focus-visible')){show(a.getAttribute('data-i'));return}fr.classList.remove('has-on');els.forEach(function(e){e.classList.remove('on')})}
rows.forEach(function(r){var i=r.getAttribute('data-i');
r.addEventListener('focus',function(){show(i)});
r.addEventListener('blur',clear);
r.addEventListener('click',function(){show(i)});
r.addEventListener('mouseenter',function(){if(fine.matches)show(i)});
r.addEventListener('mouseleave',function(){if(fine.matches)clear()});
});
}
var ph=document.querySelector('.ph');
if(ph){var f=ph.querySelector('iframe');var pw=parseFloat(f.getAttribute('width'));
function fit(){f.style.transform='scale('+(ph.clientWidth/pw)+')'}
fit();if(window.ResizeObserver)new ResizeObserver(fit).observe(ph);else window.addEventListener('resize',fit);
}
})();
"""


# ------------------------------------------------------------------ page chrome

def page(title, desc, body, script="", prose=False, ratio=(1, 2)):
    css = DOCS_CSS.replace("__RATIO__", "%.4f" % (ratio[1] / ratio[0])).replace("__W__", str(ratio[0])).replace(
        "__H__", str(ratio[1]))
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><style>%s%s%s</style></head>\n'
            '<body><div class="wrap%s">%s</div>%s</body></html>\n') % (
        esc(title), esc(desc), BASE_CSS, css, "", " prose" if prose else "", body,
        "<script>%s</script>" % script if script else "")


def header(current=""):
    links = [("Examples", "index.html#examples", "examples"), ("Bench", "bench.html", "bench"),
             ("Accuracy", "accuracy.html", "accuracy"),
             ("Fidelity", "fidelity.html", "fidelity"), ("Source", REPO, "")]
    nav = "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if k and k == current else "", t)
                  for t, h, k in links)
    return ('<header class="bar"><a class="mark" href="index.html">app-design-md</a>'
            '<nav aria-label="Primary">%s</nav></header>') % nav


def footer():
    return ('<footer><p>MIT licence for code and documents. Screenshots belong to their owners and are shown only '
            'to document the measurements; private user names and avatars are blurred. '
            '<a href="%s">Repository</a></p></footer>') % REPO


# ------------------------------------------------------------------ data helpers

def load_tokens(app):
    return json.loads((ROOT / "examples" / app / "tokens.json").read_text(encoding="utf8"))


def prov(tok, nscreens, src=None):
    src = src or (tok.get("sources") or [None])[0]
    s = "%s occurrences · %s/%s screens" % (tok.get("occurrences", "?"), tok.get("screens", "?"), nscreens)
    if src:
        x, y, w, h = src["box"]
        s += " · %s @%s,%s %s×%s" % (src["file"], x, y, w, h)
    return s


def loop_data(t):
    screens = t["screens"]
    roles = t["colors"]["roles"]
    light = [s for s in screens if s.get("mode") == "light"] or screens

    def score(s):  # the light screen that holds the first source box of most roles
        return sum(1 for r in HERO_ROLES if (roles.get(r) or {}).get("sources", [{}])[0].get("file") == s["file"])
    best = max(light, key=score)
    toks = []
    for r in HERO_ROLES:
        tok = roles.get(r) or {}
        if tok.get("value") is None:
            continue
        src = next((x for x in tok.get("sources", []) if x["file"] == best["file"]), None)
        if src:
            toks.append({"role": r, "tok": tok, "src": src})
    extra = []
    body = next((s for s in t["typography"]["scale"] if s["role"] == "body"), None)
    if body and body["size_pt"].get("value") is not None:
        lh = (body.get("line_height_pt") or {}).get("value")
        v = "%s %s / %s%s" % (fmt(body["size_pt"]["value"]), t["unit"], body["weight"]["value"],
                              " / %s %s" % (fmt(lh), t["unit"]) if lh else "")
        extra.append(("Body text", v, prov(body["size_pt"], len(screens))))
    radii = t["spacing"].get("radii") or []
    ok = [r for r in radii if r.get("confirmed") and r.get("kind") == "rounded"] or \
         [r for r in radii if r.get("confirmed")]
    if ok:
        r = max(ok, key=lambda x: x.get("occurrences", 0))
        v = "pill" if r.get("kind") == "pill" else "%s %s" % (fmt(r["value"]), t["unit"])
        extra.append(("Radius", v, prov(r, len(screens))))
    return best, toks, extra


def fmt(v):
    return ("%g" % v) if isinstance(v, (int, float)) else str(v)


# ------------------------------------------------------------------ landing sections

def hero(t):
    best, toks, extra = loop_data(t)
    W, H = best["width_px"], best["height_px"]
    ns = len(t["screens"])
    pw = best.get("width_pt") or 390
    ph = round(pw * H / W)
    rects, tags, rows = [], [], []
    for n, d in enumerate(toks, 1):
        x, y, w, h = d["src"]["box"]
        rects.append('<rect class="bx" data-i="%d" x="%d" y="%d" width="%d" height="%d"/>' % (n, x, y, w, h))
        tags.append('<span class="tg" data-i="%d" style="left:min(calc(%.3f%% + 4px),calc(100%% - 28px));top:min(calc(%.3f%% + 4px),calc(100%% - 24px))">%d</span>' % (
            n, x / W * 100, y / H * 100, n))
        rows.append(
            '<li><button type="button" class="tk" data-i="%d"><span class="n">%d</span>'
            '<span class="sw" style="background:%s"></span><span class="nm">%s</span>'
            '<span class="v">%s</span><span class="pv">%s</span></button></li>' % (
                n, n, esc(d["tok"]["value"]), esc(d["role"]), esc(d["tok"]["value"]),
                esc(prov(d["tok"], ns, d["src"]))))
    for name, v, p in extra:
        rows.append('<li><div class="tk plain"><span class="nm">%s</span><span class="v">%s</span>'
                    '<span class="pv">%s</span></div></li>' % (esc(name), esc(v), esc(p)))
    src = "examples/%s/%s" % (HERO_APP, best["path"])
    body = (
        header() +
        '<main><section class="hero" aria-labelledby="h1"><h1 id="h1">Copy a mobile app\'s design system from its screenshots</h1>'
        '<p class="lede">Colours, type, spacing, radii and components are measured on the pixels. '
        'Every value keeps the box it was read from; what cannot be measured says so.</p>'
        '<div class="cmd"><pre><code id="cmd">%s</code></pre><button type="button" class="cp">Copy</button></div>'
        '<div class="loop">'
        '<figure><div class="frame" id="shotframe"><img src="%s" width="%d" height="%d" '
        'alt="%s %s screenshot with the measured boxes drawn on it">'
        '<svg viewBox="0 0 %d %d" preserveAspectRatio="none" aria-hidden="true">%s</svg>%s</div>'
        '<figcaption>Screenshot</figcaption></figure>'
        '<figure><ul class="toks" aria-label="Measured tokens">%s</ul><figcaption>Measured</figcaption></figure>'
        '<figure><div class="frame ph"><iframe src="examples/%s/specimen.html#phone-%s" title="Specimen rebuilt from tokens.json" '
        'loading="lazy" width="%s" height="%d"></iframe></div><figcaption>Rebuilt from tokens.json only</figcaption></figure>'
        '</div></section>'
    ) % (esc(COMMANDS), esc(src), W, H, esc(t["app"]), esc(best.get("mode", "")), W, H, "".join(rects),
         "".join(tags), "".join(rows), HERO_APP, esc(best.get("mode", "light")), fmt(pw), ph)
    return body


def role_chips(t):
    roles = t["colors"]["roles"]
    out = []
    for r in CHIP_ROLES:
        v = (roles.get(r) or {}).get("value")
        if v:
            out.append('<li><i style="background:%s"></i>%s</li>' % (esc(v), esc(v)))
    return '<ul class="chips" aria-label="Role colours">%s</ul>' % "".join(out[:6])


def examples_section(apps):
    items = []
    for app in apps:
        t = load_tokens(app)
        base = "examples/%s/" % app
        s0 = t["screens"][0]
        modes = []
        for s in t["screens"]:
            if s.get("mode") and s["mode"] not in modes:
                modes.append(s["mode"])
        facts = "%d screens, %s, %s" % (len(t["screens"]), " and ".join(modes) or "no mode",
                                        PLATFORMS.get(t.get("platform"), t.get("platform", "")))
        links = []
        for label, f in (("Preview", "preview.html"), ("Specimen", "specimen.html"), ("DESIGN.md", "DESIGN.md"),
                         ("Prompt", "PROMPT.md"), ("Audit", "AUDIT.md"), ("Comparison", "COMPARISON.md"),
                         ("Fidelity", "FIDELITY.md")):
            if (DOCS / base / f).is_file():
                links.append('<li><a href="%s%s">%s</a></li>' % (base, f, label))
        theme = ['<li><a href="%stheme/%s" download>%s</a></li>' % (base, f, f)
                 for f in THEME_FILES if (DOCS / base / "theme" / f).is_file()]
        thumb = ""
        if (DOCS / base / s0["path"]).is_file():
            thumb = '<img src="%s%s" width="%d" height="%d" loading="lazy" alt="%s, first screen: %s">' % (
                base, esc(s0["path"]), s0["width_px"], s0["height_px"], esc(t["app"]), esc(s0["file"]))
        items.append(
            '<li class="app">%s<div><h3>%s</h3><p class="note">%s</p><p class="facts">%s</p>%s'
            '<ul class="lk" aria-label="%s files">%s</ul>%s</div></li>' % (
                thumb, esc(t["app"]), esc(t.get("note", "")), esc(facts), role_chips(t), esc(t["app"]),
                "".join(links),
                '<ul class="lk" aria-label="%s theme files"><li class="lab">Theme files</li>%s</ul>' % (
                    esc(t["app"]), "".join(theme)) if theme else ""))
    names = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight",
             9: "Nine", 10: "Ten"}
    title = "%s app%s, measured" % (names.get(len(apps), str(len(apps))), "" if len(apps) == 1 else "s")
    return '<section id="examples" aria-labelledby="ex"><h2 id="ex">%s</h2><ul class="apps">%s</ul></section>' % (
        esc(title), "".join(items))


def bench_section(blocks):
    summary = None
    for b in blocks:
        if b[0] == "p" and re.search(r"\d+/\d+ PASS", b[1]):
            summary = b[1]
            break
    rows = []
    if summary:
        for part in summary.split("·"):
            if ":" in part:
                k, v = part.split(":", 1)
                rows.append([k.strip(), v.strip()])
    fails = []
    for head, hdr, trs in tables_with_heading(blocks):
        low = [h.lower() for h in hdr]
        if "verdict" not in low:
            continue
        vi = low.index("verdict")
        for r in trs:
            if len(r) > vi and r[vi].upper().startswith("FAIL"):
                d = dict(zip(low, r))
                mode = re.search(r"\((\w+)\)", head)
                primer_hex = d.get("primer hex", "?").strip("` ")
                s = "One miss: Primer's %s%s is `%s`; the tool gave the %s role to `%s`" % (
                    mode.group(1) + " " if mode else "", d.get("primer token", "?").strip("` "), primer_hex,
                    d.get("measured role", "?").strip("` ").replace("_", " "), d.get("measured hex", "?").strip("` "))
                near = re.match(r"`?(#[0-9A-Fa-f]{6})`?\s*\((\w+)\)\s*dE\s*0(\.0+)?\b",
                                (d.get("nearest measured colour of that mode") or "").strip())
                if near and near.group(1).upper() == primer_hex.upper():
                    role = near.group(2)
                    words = {"surface_2": "a second surface", "surface_3": "a third surface"}
                    s += " and measured `%s` as %s" % (primer_hex, words.get(role, role.replace("_", " ")))
                fails.append(s + ".")
    h2 = "Checked against Primer"
    out = '<section aria-labelledby="bn"><h2 id="bn">%s</h2>' % h2
    out += table_html(["Quantity", "Result"], rows, "sm") if rows else ""
    for f in fails:
        out += "<p>%s</p>" % inline(f)
    out += '<p class="more"><a href="bench.html">Full bench</a></p></section>'
    return out


def accuracy_section(blocks):
    total = ok = 0
    by_heading = {}
    for head, hdr, trs in tables_with_heading(blocks):
        low = [h.lower() for h in hdr]
        if "verdict" in low:
            vi = low.index("verdict")
            for r in trs:
                if len(r) > vi and r[vi].upper().split(" ")[0] in ("PASS", "FAIL"):
                    total += 1
                    ok += r[vi].upper().startswith("PASS")
        by_heading[head] = (hdr, trs)

    def pick(prefix):
        for h, (hdr, trs) in by_heading.items():
            if h.lower().startswith(prefix):
                low = [x.lower() for x in hdr]
                mi = next((i for i, x in enumerate(low) if x.startswith("max")), None)
                if mi is not None:
                    return {r[0]: r[mi] for r in trs}, hdr[mi], h
        return {}, "", ""
    col, _, ch = pick("colo")
    txt, _, th = pick("text size")
    def label(k):  # "LIGHT JPEG q80" -> "Light JPEG q80"
        first, _, rest = k.partition(" ")
        return (first[:1] + first[1:].lower() + (" " + rest if rest else ""))
    rows = [[label(k), col.get(k, "-"), txt.get(k, "-")] for k in (col or txt)]
    cap = lambda h, d: re.sub(r"\s*\(.*", "", h) or d  # noqa: E731
    head = ["Variant", "%s, max dE2000" % cap(ch, "Colors"), "%s, max pt" % cap(th, "Text size")]
    out = '<section aria-labelledby="ac"><h2 id="ac">Accuracy on known truths</h2>'
    out += ("<p>Synthetic screens are drawn from known tokens, then measured as PNG, JPEG, dark and @2x variants: "
            "%d of %d checks pass.</p>" % (ok, total))
    out += table_html(head, rows, "sm") if rows else ""
    out += '<p class="more"><a href="accuracy.html">Full report</a></p></section>'
    return out


# ------------------------------------------------------------------ fidelity page

def _n(v, nd=1):
    return "-" if v is None else ("%." + str(nd) + "f") % v


def fidelity_md(apps):
    """docs/FIDELITY.md: the method (one source in fidelity.py), a summary and one table per example."""
    rows, sections = [], []
    for app in apps:
        t = load_tokens(app)
        fid = t.get("fidelity")
        if not fid:
            continue
        scr = fid.get("screens") or []
        rows.append("| [%s](examples/%s/FIDELITY.md) | %d | %s | %s | %s | %s | %s |" % (
            t["app"], app, len(scr), _n(fid.get("score")), _n(fid.get("colour_score")), _n(fid.get("coverage")),
            _n(fid.get("ssim"), 3), _n(fid.get("geometry_score"))))
        sec = ["## %s" % t["app"], "",
               "| Screen | Score | Colour (score, mean dE) | Coverage | SSIM | Geometry (passed/checks) |",
               "|---|---|---|---|---|---|"]
        for s in scr:
            col, st, geo = s.get("colour") or {}, s.get("structure") or {}, s.get("geometry") or {}
            sec.append("| %s | %s | %s, %s | %s | %s | %s/%s |" % (
                s["file"], _n(s.get("score")), _n(col.get("score")), _n(col.get("mean_de"), 2),
                _n(st.get("coverage")), _n(st.get("ssim"), 3), geo.get("passed", 0), geo.get("checks", 0)))
        sections.append("\n".join(sec) + "\n")
    head = ["# Fidelity: rebuilt from tokens", "",
            "Each screenshot is rebuilt from tokens.json alone in headless Chrome and compared with the original. "
            "Run it with `app-design-md fidelity DIR`; every example folder carries its own FIDELITY.md.", "",
            "## Summary", "",
            "| Example | Screens | Score | Colour | Coverage | SSIM | Geometry |",
            "|---|---|---|---|---|---|---|"] + rows + [""]
    return "\n".join(head) + "\n" + method_md() + "\n\n" + "\n".join(sections)


# ------------------------------------------------------------------ build

def build():
    apps = copy_examples()
    bench_blocks = parse_md((DOCS / "BENCH.md").read_text(encoding="utf8"))
    acc_blocks = parse_md((DOCS / "ACCURACY.md").read_text(encoding="utf8"))
    fid_text = fidelity_md(apps)
    (DOCS / "FIDELITY.md").write_text(fid_text, encoding="utf8")
    fid_blocks = parse_md(fid_text)
    t = load_tokens(HERO_APP)
    hero_html = hero(t)
    best, _, _ = loop_data(t)
    W, H = best["width_px"], best["height_px"]
    css = ""
    body = hero_html + examples_section(apps) + bench_section(bench_blocks) + accuracy_section(acc_blocks)
    body += "</main>" + footer()
    html_ = page("app-design-md: copy a mobile app's design system from its screenshots",
                 "Measured colours, type, spacing, radii and components from screenshots, each value with its source box.",
                 body, script=JS, ratio=(W, H))
    (DOCS / "index.html").write_text(html_, encoding="utf8")
    for name, blocks, cur, desc in (("bench.html", bench_blocks, "bench", "Bench against official Primer tokens"),
                                    ("accuracy.html", acc_blocks, "accuracy", "Accuracy against known ground truth"),
                                    ("fidelity.html", fid_blocks, "fidelity", "Fidelity of tokens.json against the screenshots")):
        title = next((b[2] for b in blocks if b[0] == "h" and b[1] == 1), name)
        page_html = page(title + " - app-design-md", desc,
                         header(cur) + "<main>" + render_blocks(blocks) + "</main>" + footer(), prose=True)
        (DOCS / name).write_text(page_html, encoding="utf8")
    return [DOCS / "index.html", DOCS / "bench.html", DOCS / "accuracy.html", DOCS / "fidelity.html"]


if __name__ == "__main__":
    for p in build():
        print(p)
