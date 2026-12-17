"""specimen.html: a phone-sized page composed ONLY from the neutral model, next to the real screenshot.

Every colour and size lives in the <style id="tokens"> block as CSS custom properties (colours per
mode). The phone's own CSS only reads var(--...). Anything not measured is drawn hatched.
"""
import html

from ..preview import BASE_CSS
from .model import fmt
from .web import _shadow_css

E = html.escape
NM = "not measured"

SPECIMEN_CSS = """
.wrap{max-width:1180px}
.sub{color:var(--ink-2);margin:6px 0 0}
.modes{display:flex;gap:8px;margin:24px 0 0}
.mode-btn{font:inherit;padding:6px 16px;border:1px solid var(--rule);border-radius:999px;background:var(--surface);
color:var(--ink);cursor:pointer}
.mode-btn[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.mode-btn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cols{display:flex;flex-direction:column;gap:40px;margin-top:28px;align-items:flex-start}
.col{min-width:0;max-width:100%;width:var(--pw,390px)}
@media (min-width:900px){.cols{flex-direction:row}.col{flex:0 0 var(--pw,390px)}}
.col h2{font-size:16px;margin:0 0 10px}
.ref img{display:block;max-width:100%;height:auto;border:1px solid var(--rule)}
.ref[hidden],.nmnote[hidden]{display:none}
.nmnote,.cap2{margin:12px 0 0;font:12px/1.5 var(--mono);color:var(--ink-2);max-width:100%;overflow-wrap:anywhere}
.phone .cap2{margin:0 var(--margin,0px) 8px;font-size:11px}
.nm{display:flex;align-items:center;justify-content:center;min-height:40px;margin:8px var(--margin,0px);padding:4px 8px;
color:var(--color-text-primary,var(--ink));border:1px dashed var(--rule);
border:1px dashed rgba(128,128,128,.4);border:1px dashed color-mix(in srgb,currentColor 30%,transparent);
background:repeating-linear-gradient(45deg,transparent 0 6px,rgba(128,128,128,.18) 6px 7px);
background:repeating-linear-gradient(45deg,transparent 0 6px,color-mix(in srgb,currentColor 13%,transparent) 6px 7px);
text-align:center}
.nm .tag{background:var(--paper);color:var(--ink);font:11px/1.3 var(--mono);border-radius:4px;padding:1px 6px}
.phone{max-width:100%;overflow:hidden;border:1px solid var(--rule);border-radius:18px;
background:var(--color-background,transparent);color:var(--color-text-primary,inherit);font-family:var(--font)}
.phone .sb{height:var(--status-h);background:var(--color-background,transparent)}
.phone .nav{display:flex;align-items:center;justify-content:center;height:var(--nav-h);
background:var(--color-background,transparent);border-bottom:var(--hair,0px) solid var(--color-separator,transparent)}
.phone .pad{padding:0 var(--margin,0px)}
.phone .field{display:flex;align-items:center;margin:8px var(--margin,0px)}
.phone .card{margin:8px var(--margin,0px);padding:var(--card-pad);background:var(--color-surface,transparent)}
.phone .row{display:flex;flex-direction:column;justify-content:center;height:var(--row-h);padding:0 var(--margin,0px);
border-bottom:var(--hair,0px) solid var(--color-separator,transparent)}
.phone .btns{display:flex;flex-wrap:wrap;gap:8px;padding:8px var(--margin,0px)}
.phone .cmp{display:inline-flex;align-items:center;justify-content:center;white-space:nowrap}
.phone .tabs{display:flex;justify-content:space-around;align-items:center;height:var(--tab-h);
background:var(--color-background,transparent);border-top:var(--hair,0px) solid var(--color-separator,transparent);
color:var(--color-text-secondary,inherit)}
.phone .t1{color:var(--color-text-primary,inherit)}
.phone .t2{color:var(--color-text-secondary,inherit)}
@media (prefers-reduced-motion:no-preference){.ref img,.phone{transition:opacity 120ms ease-out}}
html.bare,html.bare body{background:transparent}
.bare .wrap{max-width:none;margin:0;padding:0}
.bare header,.bare .modes,.bare .col h2,.bare .nmnote,.bare .col+.col{display:none}
.bare .cols{margin:0}
.bare .col{flex:none}
html.bare{overflow:hidden}
.bare .phone{min-height:100vh;border:0;border-radius:0}
"""

JS = """
(function(){
var btns=document.querySelectorAll('.mode-btn');
function set(m){
document.querySelector('.phone').setAttribute('data-mode',m);
btns.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-mode')===m?'true':'false')});
document.querySelectorAll('[data-for]').forEach(function(e){e.hidden=e.getAttribute('data-for')!==m});
}
btns.forEach(function(b){b.addEventListener('click',function(){set(b.getAttribute('data-mode'))})});
var h=location.hash;
if(h.indexOf('#phone')===0){
document.documentElement.className+=' bare';
var m=h.slice(7).replace(/^-/,'');
if(m&&document.querySelector('.mode-btn[data-mode="'+m+'"]'))set(m);
}
})();
"""


def _iou(a, b):
    try:
        ax, ay, aw, ah = a["box"]
        bx, by, bw, bh = b["box"]
    except (KeyError, TypeError, ValueError):
        return 0.0
    iw = min(ax + aw, bx + bw) - max(ax, bx)
    ih = min(ay + ah, by + bh) - max(ay, by)
    if iw <= 0 or ih <= 0:
        return 0.0
    inter = iw * ih
    return inter / (aw * ah + bw * bh - inter)


def _slug(s):
    return str(s).replace("_", "-").lower()


def _px(v, u):
    return "%s %s" % (fmt(v), u)


class _Spec:
    def __init__(self, model, screens, status_bar_height=None):
        self.m = model
        self.screens = screens or []
        self.u = model["unit"]
        self.modes = model["modes"]
        self.vars = {mode: [] for mode in self.modes}   # per-mode custom properties (colours)
        self.nums = []                                   # shared custom properties (sizes)
        self.css = []                                    # classes for text styles / components
        self.nm_all = []                                 # not measured in any mode
        self.nm_mode = {mode: [] for mode in self.modes}
        self.sp = {s["key"]: s["value"] for s in model["spacing"] if s["value"] is not None}
        if status_bar_height is not None:
            self.sp["status_bar_height"] = status_bar_height
        self.colors = {c["role"]: c for c in model["colors"]}
        self.styles = model["text_styles"]

    # ---- helpers
    def color(self, role):
        """Define --color-<role> per mode when measured; return the var name (or None)."""
        c = self.colors.get(role)
        if not c:
            return None
        name = "--color-" + _slug(role)
        got = False
        for mode in self.modes:
            if c.get(mode):
                self.vars[mode].append((name, c[mode]))
                got = True
            else:
                self.nm_mode[mode].append("color " + role)
        return name if got else None

    def color_desc(self, role):
        c = self.colors.get(role) or {}
        vals = ["%s %s" % (c[m], m) for m in self.modes if c.get(m)]
        return "%s %s" % (role.replace("_", " "), " / ".join(vals) if vals else NM)

    def num(self, key, var, label):
        v = self.sp.get(key)
        if v is None:
            if label not in self.nm_all:
                self.nm_all.append(label)
            return None
        self.nums.append((var, "%spx" % fmt(v)))
        return v

    def style(self, *roles, pick="max"):
        for r in roles:
            for s in self.styles:
                if s["role"] == r:
                    return s
        if not self.styles:
            return None
        return (max if pick == "max" else min)(self.styles, key=lambda s: s["size"])

    def style_css(self, s):
        if not s:
            return ""
        return "font-size:%spx;font-weight:%s%s" % (
            fmt(s["size"]), s["weight"], ";line-height:%spx" % fmt(s["line_height"]) if s["line_height"] else "")

    def style_desc(self, s):
        return "%s %s/%s" % (s["name"], _px(s["size"], self.u), s["weight"]) if s else "text style " + NM

    def hatch(self, label, title=""):
        return '<div class="nm" title="%s"><span class="tag">%s</span></div>' % (E(title or label, quote=True), E(label))

    # ---- parts
    def status(self):
        if "status_bar_height" not in self.sp:
            return ""
        self.num("status_bar_height", "--status-h", "status bar height")
        self.color("background")
        return '<div class="sb" title="%s"></div>' % E("%s · status bar height %s" % (
            self.color_desc("background"), _px(self.sp["status_bar_height"], self.u)), quote=True)

    def nav(self):
        self.color("background")
        self.color("separator")
        hs = self.style("headline", "title_3")
        if self.num("nav_bar_height", "--nav-h", "nav bar height") is None:
            return self.hatch("nav bar · not measured")
        self.num("separator_thickness", "--hair", "separator thickness")
        title = "%s · %s · separator %s · nav bar height %s" % (
            self.color_desc("background"), self.style_desc(hs), self.color_desc("separator"),
            _px(self.sp["nav_bar_height"], self.u))
        return '<div class="nav" title="%s"><span style="%s">Title</span></div>' % (
            E(title, quote=True), E(self.style_css(hs), quote=True))

    def large_title(self):
        s = self.style()
        if not s:
            return self.hatch("large title · not measured")
        self.color("text_primary")
        return '<div class="pad" style="%s;padding-top:8px" title="%s">Title</div>' % (
            E(self.style_css(s), quote=True),
            E("%s · %s · margin %s" % (self.color_desc("text_primary"), self.style_desc(s),
                                         _px(self.sp["margin_horizontal"], self.u)
                                         if "margin_horizontal" in self.sp else NM), quote=True))

    def comp_css(self, i, c):
        """Class .cI with component values as vars; returns (class name, title)."""
        cls = "c%d" % i
        pre = "--%s-" % cls
        parts, desc = [], [c["name"]]
        for mode in self.modes:
            if (c.get("fill") or {}).get(mode):
                self.vars[mode].append((pre + "fill", c["fill"][mode]))
            else:
                self.nm_mode[mode].append("%s fill" % c["name"])
            b = c.get("border")
            if b and b.get(mode):
                self.vars[mode].append((pre + "border", b[mode]))
            lab = c.get("label")
            if lab and (lab.get("color") or {}).get(mode):
                self.vars[mode].append((pre + "label", lab["color"][mode]))
            elif lab:
                self.nm_mode[mode].append("%s label colour" % c["name"])
        fill = c.get("fill") or {}
        desc.append("fill " + (" / ".join("%s %s" % (fill[m], m) for m in self.modes if fill.get(m)) or NM))
        parts.append("background:var(%sfill,transparent)" % pre)
        b = c.get("border")
        if b and b.get("width") is not None:
            parts.append("border:%spx solid var(%sborder,transparent)" % (fmt(b["width"]), pre))
            desc.append("border %s" % _px(b["width"], self.u))
        r = c.get("radius")
        if r == "pill":
            parts.append("border-radius:999px")
            desc.append("radius pill")
        elif r is not None:
            parts.append("border-radius:%spx" % fmt(r))
            desc.append("radius " + _px(r, self.u))
        else:
            self.nm_all.append("%s radius" % c["name"])
        if c.get("height") is not None:
            parts.append("height:%spx" % fmt(c["height"]))
            desc.append("height " + _px(c["height"], self.u))
        else:
            self.nm_all.append("%s height" % c["name"])
        if c.get("padding_h") is not None:
            parts.append("padding:0 %spx" % fmt(c["padding_h"]))
            desc.append("padding " + _px(c["padding_h"], self.u))
        else:
            self.nm_all.append("%s padding" % c["name"])
        lab = c.get("label")
        if lab:
            parts.append("color:var(%slabel,inherit);font-size:%spx;font-weight:%s" % (pre, fmt(lab["size"]), lab["weight"]))
            desc.append("label %s/%s" % (_px(lab["size"], self.u), lab["weight"]))
        self.css.append(".phone .%s{%s}" % (cls, ";".join(parts)))
        return cls, " · ".join(desc)

    def comps(self, kind):
        return [(i, c) for i, c in enumerate(self.m["components"]) if c["kind"] == kind]

    def search(self):
        found = self.comps("text_field")
        if not found:
            return self.hatch("search field · not measured")
        i, c = found[0]
        cls, title = self.comp_css(i, c)
        return '<div class="field"><span class="cmp %s" style="width:100%%;justify-content:flex-start" title="%s">Search</span></div>' % (
            cls, E(title, quote=True))

    def shadow_for(self, comp=None):
        """(css box-shadow, level name) of a complete measured level: the one whose sources overlap
        the component's (same file, box IoU > 0.5), else the first complete one; (None, None) if none."""
        done = [s for s in self.m.get("shadows") or [] if s.get("complete")]
        if not done:
            return None, None
        best = done[0]
        for s in done:
            if comp and any(_iou(a, b) > 0.5 for a in s.get("sources") or [] for b in comp.get("sources") or []
                            if a.get("file") == b.get("file")):
                best = s
                break
        return _shadow_css(best), best["name"]

    def cards(self):
        found = self.comps("card")
        out = []
        if found:
            i, c = found[0]
            cls, title = self.comp_css(i, c)
            pad = self.num("card_padding", "--card-pad", "card padding")
            style = "" if pad is not None else "padding:0"
            sh, lvl = self.shadow_for(c)
            if sh:
                style += (";" if style else "") + "box-shadow:" + sh
                title += " · shadow %s" % lvl
            body = ('<div class="t1" style="%s">Title</div><div class="t2" style="%s">Secondary text</div>' % (
                E(self.style_css(self.style("headline", "body")), quote=True),
                E(self.style_css(self.style("subheadline", "footnote", pick="min")), quote=True)))
            self.color("text_primary")
            self.color("text_secondary")
            return "".join('<div class="card %s" style="%s" title="%s">%s</div>' % (
                cls, style, E(title, quote=True), body) for _ in range(2))
        # composed from tokens (inferred)
        radii = self.m["radii"]
        surf = self.color("surface")
        pad = self.num("card_padding", "--card-pad", "card padding")
        if not (surf and pad is not None and radii):
            need = [n for n, ok in (("surface colour", surf), ("padding", pad is not None), ("radius", radii)) if not ok]
            if radii == []:
                self.nm_all.append("radius (no confirmed radius)")
            return self.hatch("card · not measured (needs %s)" % ", ".join(need)) * 2
        r = radii[-1]["value"]
        self.color("text_primary")
        self.color("text_secondary")
        title = "composed from tokens (inferred) · %s · card padding %s · radius %s" % (
            self.color_desc("surface"), _px(pad, self.u), _px(r, self.u))
        body = ('<div class="t1" style="%s">Title</div><div class="t2" style="%s">Secondary text</div>'
                % (
                    E(self.style_css(self.style("headline", "body")), quote=True),
                    E(self.style_css(self.style("subheadline", "footnote", pick="min")), quote=True)))
        sh, lvl = self.shadow_for()
        if sh:
            title += " · shadow %s" % lvl
        card = '<div class="card" style="border-radius:%spx%s" title="%s">%s</div>' % (
            fmt(r), ";box-shadow:" + sh if sh else "", E(title, quote=True), body)
        return card + '<div class="cap2">composed from tokens (inferred)</div>' + card

    def rows(self):
        self.color("separator")
        self.color("text_primary")
        self.color("text_secondary")
        if self.num("list_row_height", "--row-h", "list row height") is None:
            return "".join(self.hatch("list row · not measured") for _ in range(3))
        self.num("separator_thickness", "--hair", "separator thickness")
        p, s = self.style("body", "callout"), self.style("subheadline", "footnote", "caption_1", pick="min")
        title = "%s · %s · %s · %s · row height %s" % (
            self.color_desc("text_primary"), self.style_desc(p), self.color_desc("text_secondary"),
            self.style_desc(s), _px(self.sp["list_row_height"], self.u))
        return "".join('<div class="row" title="%s"><span class="t1" style="%s">Primary text</span>'
                       '<span class="t2" style="%s">Secondary text</span></div>' % (
                           E(title, quote=True), E(self.style_css(p), quote=True), E(self.style_css(s), quote=True))
                       for _ in range(3))

    def buttons(self, kind, label):
        found = self.comps(kind)
        if not found:
            return self.hatch("%s · not measured" % ("buttons" if kind == "button" else "chips"))
        out = []
        for i, c in found:
            cls, title = self.comp_css(i, c)
            out.append('<span class="cmp %s" title="%s">%s</span>' % (cls, E(title, quote=True), label))
        return '<div class="btns">%s</div>' % "".join(out)

    def tabs(self):
        self.color("background")
        if self.num("tab_bar_height", "--tab-h", "tab bar height") is None:
            return self.hatch("tab bar · not measured")
        self.color("separator")
        self.num("separator_thickness", "--hair", "separator thickness")
        s = self.style("caption_1", "footnote", "subheadline", pick="min")
        title = "%s · %s · tab bar height %s" % (self.color_desc("background"), self.style_desc(s),
                                                  _px(self.sp["tab_bar_height"], self.u))
        return '<div class="tabs" title="%s" style="%s">%s</div>' % (
            E(title, quote=True), E(self.style_css(s), quote=True), "".join("<span>Tab</span>" for _ in range(4)))


def _dedupe(seq):
    out = []
    for x in seq:
        if x not in out:
            out.append(x)
    return out


def render(model, screens, status_bar_height=None) -> str:
    sp = _Spec(model, screens, status_bar_height)
    modes, primary, u = model["modes"], model["primary_mode"], model["unit"]
    if primary not in modes and modes:
        primary = modes[0]
    modes = [primary] + [m for m in modes if m != primary]
    sp.modes = modes
    sp.vars = {m: sp.vars.get(m, []) for m in modes}
    sp.nm_mode = {m: sp.nm_mode.get(m, []) for m in modes}

    # reference screens: first of each mode (a screen without mode counts as the primary mode)
    ref, width = {}, None
    for s in sp.screens:
        mode = s.get("mode") or model["primary_mode"]
        ref.setdefault(mode, s)
    if primary in ref and ref[primary].get("width_pt"):
        width = ref[primary]["width_pt"]
    elif sp.screens and sp.screens[0].get("width_pt"):
        width = sp.screens[0]["width_pt"]

    for role in ("background", "surface", "separator", "text_primary", "text_secondary"):
        sp.color(role)
    body = [sp.status(), sp.nav(), sp.large_title(), sp.search(), sp.cards(), sp.rows(),
            sp.buttons("button", "Button"), sp.buttons("chip", "Chip"), sp.tabs()]
    # margin and text/surface roles used by several parts
    sp.num("margin_horizontal", "--margin", "horizontal margin")
    fam = (model.get("font") or {}).get("family")
    font = '"%s",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif' % str(fam).replace('"', "") if fam \
        else "system-ui,-apple-system,'Segoe UI',Roboto,sans-serif"
    if not fam:
        sp.nm_all.append("font family")
    if width is None:
        sp.nm_all.append("reference screen width")

    tokens_css = [".phone{--font:%s;%s}" % (font.replace("'", '"'), ";".join(
        "%s:%s" % (k, v) for k, v in _dedupe(sp.nums)))]
    for mode in modes:
        decl = ";".join("%s:%s" % (k, v) for k, v in _dedupe(sp.vars[mode]))
        tokens_css.append('.phone[data-mode="%s"]{%s}' % (mode, decl))
    tokens_css += _dedupe(sp.css)

    buttons = "".join('<button type="button" class="mode-btn" data-mode="%s" aria-pressed="%s">%s</button>' % (
        E(m, quote=True), "true" if m == primary else "false", E(m)) for m in modes)

    refs = []
    for m in modes:
        s = ref.get(m)
        hid = "" if m == primary else " hidden"
        if s and s.get("file"):
            refs.append('<div class="ref" data-for="%s"%s><img src="screens/%s" alt="Original screenshot (%s mode)"%s></div>' % (
                E(m, quote=True), hid, E(s["file"], quote=True), E(m),
                ' width="%s"' % fmt(width) if width else ""))
        else:
            refs.append('<div class="ref muted" data-for="%s"%s>No reference screenshot in %s mode.</div>' % (
                E(m, quote=True), hid, E(m)))

    notes = []
    for m in modes:
        items = _dedupe(sp.nm_mode[m] + sp.nm_all)
        text = "Not measured in %s: %s" % (m, ", ".join(items) if items else "nothing flagged")
        notes.append('<p class="nmnote" data-for="%s"%s>%s</p>' % (E(m, quote=True), "" if m == primary else " hidden", E(text)))

    fscore = model.get("fidelity")
    fid = ' <a href="FIDELITY.md">Fidelity %s / 100</a>' % fmt(round(fscore, 1)) if fscore is not None else ""
    style = ' style="width:%spx"' % fmt(width) if width else ""
    cols = ' style="--pw:%spx"' % fmt(width) if width else ""
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(app)s specimen</title>
<style>%(base)s%(css)s</style>
<style id="tokens">
%(tokens)s
</style></head><body><div class="wrap">
<header><h1>%(app)s <span class="muted" style="font:15px var(--sans)">%(plat)s</span></h1>
<p class="sub">Composed by app-design-md from tokens.json only. Hatched = not measured.%(fid)s</p></header>
<div class="modes" role="group" aria-label="Mode">%(buttons)s</div>
<div class="cols"%(cols)s>
<div class="col"><h2>Specimen</h2>
<div class="phone" data-mode="%(primary)s"%(style)s>
%(body)s
</div>
%(notes)s
</div>
<div class="col"><h2>Original screenshot</h2>
%(refs)s
</div>
</div></div>
<script>%(js)s</script></body></html>
""" % {"app": E(model["app"]), "plat": E(model["platform_label"]), "fid": fid, "base": BASE_CSS, "css": SPECIMEN_CSS,
       "tokens": "\n".join(tokens_css), "buttons": buttons, "primary": E(primary, quote=True), "style": style, "cols": cols,
       "body": "\n".join(b for b in body if b), "notes": "\n".join(notes), "refs": "\n".join(refs), "js": JS}
