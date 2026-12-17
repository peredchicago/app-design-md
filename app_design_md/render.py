"""Pure-Python templates: tokens -> DESIGN.md, DESIGN-swiftui.md, DESIGN-android.md, DESIGN-expo.md.

No AI, no invented values: every number and color comes from the tokens; anything absent or
`value is None` is written as "not measured" (with the reason when there is one).
"""
import re
from collections import Counter

NM = "not measured"

STD_ROLES = ["background", "surface", "surface_2", "surface_3", "accent", "separator",
             "text_primary", "text_secondary", "text_tertiary", "on_accent"]
ROLE_TITLES = {
    "background": "Background", "surface": "Surface", "surface_2": "Surface 2",
    "surface_3": "Surface 3", "accent": "Accent", "separator": "Separator",
    "text_primary": "Text primary", "text_secondary": "Text secondary",
    "text_tertiary": "Text tertiary", "on_accent": "Text on accent",
}


# ----------------------------------------------------------------------------- helpers

def num(m):
    """Number out of a bare number or a measure dict; None when absent."""
    if isinstance(m, dict):
        m = m.get("value")
    if isinstance(m, bool) or m is None:
        return None
    try:
        f = float(m)
    except (TypeError, ValueError):
        return None
    return f


def fmt(n):
    f = float(n)
    if abs(f - round(f)) < 1e-9:
        return str(int(round(f)))
    return ("%.2f" % f).rstrip("0").rstrip(".")


def reason(m):
    if isinstance(m, dict):
        r = m.get("reason")
        if r:
            return str(r)
    return None


def hexval(m):
    v = m.get("value") if isinstance(m, dict) else m
    if isinstance(v, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", v):
        return v
    return None


def unit_of(m, default):
    u = m.get("unit") if isinstance(m, dict) else None
    if u in (None, "", "hex", "weight"):
        return "" if u in ("hex", "weight") else default
    return str(u)


def vs(m, unit="pt"):
    """Value as text with its unit, or None when not measured."""
    v = m.get("value") if isinstance(m, dict) else m
    if v is None:
        return None
    u = unit_of(m, unit)
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, (int, float)):
        return fmt(v) + (" " + u if u else "")
    if isinstance(v, (list, tuple)):
        return " × ".join(fmt(x) if isinstance(x, (int, float)) else str(x) for x in v) + \
            (" " + u if u else "")
    return str(v)


def nm_text(m=None, why=None):
    r = why or reason(m)
    return "*%s*%s" % (NM, " (%s)" % r if r else "")


def mdv(m, unit="pt"):
    s = vs(m, unit)
    return s if s is not None else nm_text(m)


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ").strip()




def pct(share):
    p = float(share) * 100
    if p >= 10:
        return str(int(round(p)))
    if p >= 1:
        return ("%.1f" % p).rstrip("0").rstrip(".")
    return ("%.2f" % p).rstrip("0").rstrip(".")


def src_text(m, md=True):
    srcs = m.get("sources") if isinstance(m, dict) else None
    if not srcs:
        return None
    s = srcs[0]
    f = s.get("file")
    box = s.get("box")
    if not f:
        return None
    f_txt = "`%s`" % f if md else str(f)
    if box and len(box) == 4:
        return "e.g. %s @ x=%s y=%s w=%s h=%s" % ((f_txt,) + tuple(fmt(b) for b in box))
    return "e.g. %s" % f_txt


def prov(m, n_screens=None, share=None, md=True, occ=True):
    """Compact provenance: share · screens · confidence · example box."""
    if not isinstance(m, dict):
        return ""
    parts = []
    if share:
        parts.append("%s %% of screen area" % pct(share))
    elif occ and m.get("occurrences") is not None:
        parts.append("%s occurrence%s" % (m["occurrences"], "" if m["occurrences"] == 1 else "s"))
    sc = m.get("screens")
    if sc is not None:
        parts.append("%s/%s screens" % (sc, n_screens) if n_screens else "%s screens" % sc)
    if m.get("confidence") is not None:
        parts.append("confidence %s" % fmt(m["confidence"]))
    s = src_text(m, md)
    if s:
        parts.append(s)
    return " · ".join(parts)


def dash(p):
    return " — " + p if p else ""


def weight_num(w):
    n = num(w)
    return None if n is None else int(round(n))




class T:
    """Read-only view over the tokens with tolerant accessors."""

    def __init__(self, tokens):
        self.raw = tokens or {}
        self.app = str(self.raw.get("app") or "App")
        self.platform = str(self.raw.get("platform") or "ios").lower()
        self.platform_label = {"android": "Android", "web": "mobile web"}.get(self.platform, "iOS")
        self.unit = "px" if self.platform == "web" else "pt"  # web measurements are CSS px
        self.screens = list(self.raw.get("screens") or [])
        self.n = len(self.screens)
        c = self.raw.get("colors") or {}
        self.palette = list(c.get("palette") or [])
        self.roles = c.get("roles") or {}
        self.colors = c
        ty = self.raw.get("typography") or {}
        self.font = ty.get("font_family")
        self.scale = list(ty.get("scale") or [])
        self.other_sizes = list(ty.get("other_sizes") or [])
        self.roles_note = ty.get("roles_note")
        self.sp = self.raw.get("spacing") or {}
        self.primary_mode = self._primary_mode()

    def _primary_mode(self):
        bg = hexval(self.roles.get("background"))
        if bg:
            for e in self.palette:
                if str(e.get("hex", "")).upper() == bg.upper() and e.get("mode"):
                    return e["mode"]
        for e in self.palette:
            if e.get("mode"):
                return e["mode"]
        return "light"

    def entry_for(self, hx, mode=None):
        mode = mode or self.primary_mode
        found = None
        for e in self.palette:
            if str(e.get("hex", "")).upper() == str(hx).upper():
                if e.get("mode") == mode:
                    return e
                found = found or e
        return found

    def role(self, name):
        return self.roles.get(name)

    def body(self):
        for s in self.scale:
            if s.get("role") == "body":
                return s
        return None

    def modes(self):
        c = Counter(s.get("mode") for s in self.screens if s.get("mode"))
        return c

    def sp_get(self, key):
        return self.sp.get(key)

    def radii(self):
        """Numeric radii (rounded / square), confirmed or not; the pill is `pill()`."""
        out = [r for r in (self.sp.get("radii") or [])
               if isinstance(r, dict) and num(r) is not None
               and str(r.get("kind", "")).lower() != "pill"]
        return sorted(out, key=lambda r: num(r))

    @staticmethod
    def is_confirmed(r):
        """Confirmed flag of a radius entry (derived from its counts for older tokens)."""
        if "confirmed" in r:
            return bool(r["confirmed"])
        occ, conf = num(r.get("occurrences")), num(r.get("confidence"))
        return occ is not None and conf is not None and occ >= 2 and conf >= 0.8

    def radius_rules(self):
        """Confirmed numeric radii (>= 2 occurrences, confidence >= 0.8), sorted."""
        return [r for r in self.radii() if self.is_confirmed(r)]

    def radius_observations(self):
        return [r for r in self.radii() if not self.is_confirmed(r)]

    def pill(self):
        for r in (self.sp.get("radii") or []):
            if isinstance(r, dict) and str(r.get("kind", "")).lower() == "pill":
                return r
        return None

    def pill_confirmed(self):
        p = self.pill()
        return p is not None and self.is_confirmed(p)

    def radii_values(self, rs=None):
        seen = []
        for r in (self.radii() if rs is None else rs):
            v = fmt(num(r))
            if v not in seen:
                seen.append(v)
        return seen

    def radius_text(self):
        """'6, 12 pt and pill (capsule) — observations: 9.5, 14 pt'; None when nothing."""
        rules = self.radii_values(self.radius_rules())
        obs = self.radii_values(self.radius_observations())
        head = ", ".join(rules) + " " + self.unit if rules else None
        if self.pill_confirmed():
            head = (head + " and " if head else "") + "pill (capsule)"
        tail = ("observations: %s %s" % (", ".join(obs), self.unit)) if obs else None
        if self.pill() is not None and not self.pill_confirmed():
            tail = (tail + ", " if tail else "observations: ") + "pill (capsule)"
        if head and tail:
            return "%s — %s" % (head, tail)
        if head:
            return head
        if tail:
            return "none confirmed — %s" % tail
        return None

    def radius_rule_text(self):
        """Confirmed radii only ('6, 12 pt and pill (capsule)'); None when none confirmed."""
        rules = self.radii_values(self.radius_rules())
        parts = []
        if rules:
            parts.append(", ".join(rules) + " " + self.unit)
        if self.pill_confirmed():
            parts.append("pill (capsule)")
        return " and ".join(parts) if parts else None

    def touch(self):
        return [x for x in (self.sp.get("touch_targets") or []) if num(x) is not None]

    def sizes(self):
        seen = []
        for s in self.scale:
            n = num(s.get("size_pt"))
            occ = (s.get("size_pt") or {}).get("occurrences") if isinstance(s.get("size_pt"), dict) else None
            if occ is not None and occ < 2:   # seen once: not a scale step
                continue
            if n is not None and fmt(n) not in seen:
                seen.append(fmt(n))
        return seen

    def not_measured_roles(self):
        return [(r, self.roles[r]) for r in STD_ROLES
                if r in self.roles and hexval(self.roles[r]) is None]






KIND_SECTIONS = [("button", "Buttons", "button"), ("chip", "Chips", "chip"),
                 ("text_field", "Text fields", "text field"), ("card", "Cards", "card"),
                 ("list_row", "List rows", "list row")]
CONTRAST_ROWS = 12


def _plain(m, unit="pt"):
    """Value with unit, or 'not measured (reason)' (plain text, for the component bullets)."""
    s = vs(m, unit)
    if s is not None:
        return s
    r = reason(m)
    return NM + (" (%s)" % r if r else "")


def _component_bullet(t, c):
    N = t.n
    kind = c.get("kind")
    label_kind = {k: lk for k, _, lk in KIND_SECTIONS}.get(kind, str(kind))
    var = c.get("variant")
    name = label_kind if var in (None, "card", "row") else "%s %s" % (var, label_kind)
    parts = []
    if kind != "list_row":
        fill = hexval(c.get("fill"))
        parts.append("fill `%s`" % fill if fill else "fill " + _plain(c.get("fill")))
        bd = c.get("border")
        if hexval(bd):
            th = bd.get("thickness")
            parts.append("border `%s`%s" % (hexval(bd), " %s" % vs(th, t.unit) if vs(th, t.unit) else ""))
        else:
            parts.append("no border detected")
        rad = c.get("radius") or {}
        if str(rad.get("kind", "")).lower() == "pill":
            parts.append("radius pill")
        else:
            parts.append("radius " + _plain(rad, t.unit) + (" (%s)" % rad["kind"] if num(rad) is not None
                                                            and rad.get("kind") else ""))
    parts.append("height " + _plain(c.get("height"), t.unit))
    if kind == "list_row":
        sep = hexval(c.get("separator"))
        parts.append("separator `%s`" % sep if sep else "separator " + _plain(c.get("separator")))
    else:
        parts.append("padding " + _plain(c.get("padding_horizontal"), t.unit))
    lab = c.get("label")
    if isinstance(lab, dict) and "size_pt" in lab:
        w = weight_num(lab.get("weight"))
        col = hexval(lab.get("color"))
        extra = [x for x in (lab.get("text_style"),
                             "color role %s" % lab["color_role"] if lab.get("color_role") else None) if x]
        parts.append("label %s%s%s%s" % (
            _plain(lab.get("size_pt"), t.unit), " / %s" % w if w is not None else "",
            " `%s`" % col if col else "", " (%s)" % ", ".join(extra) if extra else ""))
    else:
        parts.append("label " + _plain(lab))
    occ = c.get("occurrences")
    if occ is not None:
        parts.append("%s occurrence%s" % (occ, "" if occ == 1 else "s"))
    if c.get("screens") is not None:
        parts.append("%s/%s screens" % (c["screens"], N) if N else "%s screens" % c["screens"])
    s = src_text(c)
    if s:
        parts.append(s)
    return "- **%s** (inferred) — %s%s" % (
        name, " · ".join(parts), "" if c.get("confirmed") else " (observation, not confirmed)")


def _contrast_lines(t):
    L = ["### Contrast (WCAG 2.x)", ""]
    pairs = sorted([p for p in (t.raw.get("contrast") or []) if isinstance(p, dict)],
                   key=lambda p: -(p.get("chars") or 0))
    if not pairs:
        return L + ["- %s — no text colour pair measured." % ("*%s*" % NM), ""]
    L.append("| Text | Background | Mode | Ratio | AA | AAA | Smallest size | Occurrences |")
    L.append("|---|---|---|---|---|---|---|---|")
    for p in pairs[:CONTRAST_ROWS]:
        big = " (large text)" if p.get("large_text") else ""
        L.append("| `%s` | `%s` | %s | %s:1 | %s%s | %s%s | %s %s | %s |" % (
            p.get("fg"), p.get("bg"), p.get("mode") or NM, fmt(p["ratio"]) if p.get("ratio") is not None else NM,
            p.get("aa") or NM, big, p.get("aaa") or NM, big,
            fmt(p["min_size_pt"]) if p.get("min_size_pt") is not None else NM, t.unit,
            p.get("occurrences", NM)))
    if len(pairs) > CONTRAST_ROWS:
        L += ["", "%d more pairs in tokens.json" % (len(pairs) - CONTRAST_ROWS)]
    L.append("")
    return L


def scale_size_text(s, unit="pt"):
    m = s.get("size_pt")
    v = vs(m, unit)
    return v if v is not None else nm_text(m)


def lh_text(s):
    m = s.get("line_height_pt")
    v = vs(m, "pt")
    return v if v is not None else nm_text(m, reason(m) or "no multi-line block")


def screens_table(t):
    rows = ["| File | Size (px) | Scale | Width (%s) | Mode | Scale confidence |" % t.unit,
            "|---|---|---|---|---|---|"]
    for s in t.screens:
        w, h = s.get("width_px"), s.get("height_px")
        rows.append("| `%s` | %s | %s | %s | %s | %s |" % (
            cell(s.get("file", "?")),
            "%s × %s" % (fmt(w), fmt(h)) if w is not None and h is not None else NM,
            "@%sx" % fmt(s["scale"]) if num(s.get("scale")) is not None else NM,
            fmt(num(s.get("width_pt"))) if num(s.get("width_pt")) is not None else NM,
            s.get("mode") or NM,
            fmt(s["scale_confidence"]) if num(s.get("scale_confidence")) is not None else NM))
    if not t.screens:
        rows.append("| %s | | | | | |" % NM)
    return rows


def not_measured_note(t):
    sh = t.raw.get("shadows")
    done = isinstance(sh, dict) and bool(sh.get("levels"))
    return ("Not measured in v0.1: letter spacing, %smotion, icon sets, "
            "component names, Dynamic Type behaviour." % ("" if done else "shadows, elevation, "))


# ----------------------------------------------------------------------------- DESIGN.md

def _color_line(t, label, hx, m, mode=None):
    e = t.entry_for(hx, mode)
    share = e.get("area_share") if e else None
    src = m if (isinstance(m, dict) and m.get("sources")) else (e or {})
    merged = dict(src)
    if isinstance(m, dict):
        for k in ("occurrences", "screens", "confidence"):
            if m.get(k) is not None:
                merged[k] = m[k]
    return "- **%s** — `%s`%s" % (label, hx, dash(prov(merged, t.n, share)))


def _role_lines(t, names, roles, mode=None):
    lines = []
    for r in names:
        if r not in roles:
            continue
        m = roles[r]
        hx = hexval(m)
        label = ROLE_TITLES.get(r, r)
        if hx:
            lines.append(_color_line(t, label, hx, m, mode))
        else:
            lines.append("- **%s** — %s" % (label, nm_text(m)))
    return lines


def render_design_md(t):
    L = []
    a = L.append
    N = t.n
    a("# Design System of %s (%s) — measured" % (t.app, t.platform_label))
    a("")
    if t.raw.get("note"):
        a("> **Source:** %s" % t.raw["note"])
        a("")
    a("> Every value below was measured on the screenshots listed in Provenance. Roles (background, "
      "accent, text…) and the Do's and Don'ts are inferred from those measurements. Values marked "
      "*not measured* could not be measured.")
    a("")

    # 1 ------------------------------------------------------------------
    a("## 1. Visual Theme & Atmosphere")
    a("")
    modes = t.modes()
    mode_txt = ", ".join("%d %s" % (c, m) for m, c in sorted(modes.items())) if modes else None
    bg = hexval(t.role("background"))
    acc_m = t.role("accent")
    acc = hexval(acc_m)
    body = t.body()
    s1 = "This document describes %s (%s) as measured on %d screen%s%s." % (
        t.app, t.platform_label, N, "" if N == 1 else "s",
        " (%s)" % mode_txt if mode_txt else "")
    a(s1)
    a("")
    a("The canvas color is %s. The accent color is %s. Body text is %s. "
      "The horizontal margin is %s." % (
          "`%s`" % bg if bg else nm_text(t.role("background")),
          ("`%s`%s" % (acc, " (on %s/%s screens)" % (acc_m["screens"], N)
                       if isinstance(acc_m, dict) and acc_m.get("screens") is not None else ""))
          if acc else nm_text(acc_m, reason(acc_m) or "no accent in tokens"),
          ("%s" % scale_size_text(body)) if body else nm_text(None, "no body style in tokens"),
          mdv(t.sp_get("margin_horizontal"))))
    a("")
    a("### Key Characteristics")
    a("")
    a("- Screens analyzed: %d%s" % (N, " — %s" % mode_txt if mode_txt else ""))
    a("- Canvas: %s" % ("`%s`" % bg if bg else nm_text(t.role("background"))))
    a("- Accent: %s" % ("`%s`" % acc if acc else nm_text(acc_m, reason(acc_m) or "no accent in tokens")))
    if body:
        wt = weight_num(body.get("weight"))
        a("- Body text: %s, weight %s (estimated), font %s (%s)" % (
            scale_size_text(body), wt if wt is not None else NM,
            (t.font or {}).get("value") or NM, (t.font or {}).get("status") or "not measured"))
    else:
        a("- Body text: %s" % nm_text(None, "no body style in tokens"))
    sz = t.sizes()
    a("- Type scale: %s" % ("%d sizes — %s %s" % (len(sz), ", ".join(sz), t.unit) if sz else NM))
    a("- Horizontal margin: %s" % mdv(t.sp_get("margin_horizontal")))
    rt = t.radius_text()
    a("- Corner radii: %s" % (rt if rt else nm_text(None, "no radius in tokens")))
    a("- Spacing grid: %s" % mdv(t.sp_get("grid")))
    a("- Palette: %d measured colors" % len(t.palette))
    a("")

    # 2 ------------------------------------------------------------------
    a("## 2. Color Palette & Roles")
    a("")
    a("### Primary")
    a("")
    L += _role_lines(t, ["accent"], t.roles) or ["- Accent — %s" % nm_text(None, "no accent in tokens")]
    a("")
    a("### Canvas, Surfaces & Dividers")
    a("")
    canvas = _role_lines(t, ["background", "surface", "surface_2", "surface_3", "separator"], t.roles)
    L += canvas or ["- %s" % nm_text(None, "no roles in tokens")]
    a("")
    a("### Text")
    a("")
    text = _role_lines(t, ["text_primary", "text_secondary", "text_tertiary", "on_accent"], t.roles)
    L += text or ["- %s" % nm_text(None, "no text roles in tokens")]
    a("")
    a("### Other measured colors")
    a("")
    role_hex = {hexval(m).upper() for m in t.roles.values() if hexval(m)}
    others = [e for e in t.palette
              if e.get("mode", t.primary_mode) == t.primary_mode
              and str(e.get("hex", "")).upper() not in role_hex]
    if others:
        for e in others:
            a("- `%s` (%s)%s" % (e.get("hex"), e.get("role") or "other",
                                 dash(prov(e, N, e.get("area_share")))))
    else:
        a("- None: every measured color of this mode already has a role above.")
    a("")
    other_mode = "dark" if t.primary_mode == "light" else "light"
    a("### Dark Mode")
    a("")
    if t.primary_mode == "dark":
        a("The roles above were measured on dark screens.")
        a("")
    dark_entries = [e for e in t.palette if e.get("mode") == "dark" and t.primary_mode != "dark"]
    dark_roles = t.colors.get("roles_dark") or {}
    if dark_roles:
        L += _role_lines(t, STD_ROLES, dark_roles, "dark")
    for e in dark_entries:
        if not dark_roles or str(e.get("hex", "")).upper() not in {
                hexval(m).upper() for m in dark_roles.values() if hexval(m)}:
            a("- `%s` (%s)%s" % (e.get("hex"), e.get("role") or "other",
                                 dash(prov(e, N, e.get("area_share")))))
    if t.primary_mode != "dark" and not dark_roles and not dark_entries:
        a("- *%s* — no dark-mode screen was provided." % NM)
    if t.primary_mode == "dark":
        light_roles = t.colors.get("roles_light") or {}
        light_entries = [e for e in t.palette if e.get("mode") == "light"]
        if light_roles or light_entries:
            a("### Light Mode")
            a("")
            L += _role_lines(t, STD_ROLES, light_roles, "light")
            for e in light_entries:
                a("- `%s` (%s)%s" % (e.get("hex"), e.get("role") or "other",
                                     dash(prov(e, N, e.get("area_share")))))
    a("")
    L += _contrast_lines(t)

    # 3 ------------------------------------------------------------------
    a("## 3. Typography Rules")
    a("")
    a("### Font Family")
    a("")
    if t.font and t.font.get("value"):
        a("- **%s** — status: %s%s" % (t.font["value"], t.font.get("status") or "assumed",
                                      " — %s" % t.font["reason"] if t.font.get("reason") else ""))
    else:
        a("- %s" % nm_text(t.font, "no font information in tokens"))
    a("")
    a("### Hierarchy")
    a("")
    a("| Role | Size | Weight (estimated) | Line Height | Letter Spacing (not measured) | "
      "Color | Occurrences | Nearest platform style | Sample |")
    a("|---|---|---|---|---|---|---|---|---|")
    for s in t.scale + t.other_sizes:
        sm = s.get("size_pt")
        occ = sm.get("occurrences") if isinstance(sm, dict) else None
        wt = weight_num(s.get("weight"))
        wcell = str(wt) if wt is not None else NM
        extra = [str(w.get("weight")) for w in (s.get("weights") or [])
                 if w.get("weight") is not None and w.get("weight") != wt]
        if wt is not None and extra:
            wcell += " (also %s)" % ", ".join(extra)
        sample = str(s.get("sample") or "")
        if len(sample) > 40:
            sample = sample[:37] + "..."
        a("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            cell(s.get("role") or "other size (no role)"), cell(scale_size_text(s)),
            wcell, cell(lh_text(s)), NM,
            "`%s`" % s["color"] if s.get("color") else NM,
            occ if occ is not None else NM,
            cell(s.get("nearest_platform_style") or NM),
            cell(sample) if sample else NM))
    if not t.scale and not t.other_sizes:
        a("| %s | | | | | | | | |" % NM)
    a("")
    if t.roles_note:
        a("*%s*" % t.roles_note)
        a("")
    a("### Typography provenance")
    a("")
    for s in t.scale:
        p = prov(s.get("size_pt"), N)
        a("- `%s` size%s" % (s.get("role", "?"), dash(p) if p else " — " + NM))
    if not t.scale:
        a("- %s" % NM)
    a("")

    # 4 ------------------------------------------------------------------
    a("## 4. Component Stylings")
    a("")
    comps = [x for x in (t.raw.get("components") or []) if isinstance(x, dict)]

    def kind_block(kind):
        title, noun = {k: (ti, no) for k, ti, no in KIND_SECTIONS}[kind]
        a("### " + title)
        a("")
        found = [c for c in comps if c.get("kind") == kind]
        for c in found:
            a(_component_bullet(t, c))
        if not found:
            a("- *%s* — no %s detected" % (NM, noun))
        return found

    kind_block("button")
    btn = [x for x in t.touch() if str(x.get("kind", "")).lower() == "button"]
    for x in btn:
        a("- Touch target%s: %s%s" % (
            "", vs(x), dash(prov(x, N)) + (" (meets minimum: %s)" % ("yes" if x.get("meets_minimum") else "no")
                                           if "meets_minimum" in x else "")))
    pill = t.pill()
    if pill is not None:
        hh = pill.get("half_height_pt")
        a("- Pill (capsule) shapes: %s occurrence%s%s%s" % (
            pill.get("occurrences", "?"), "" if pill.get("occurrences") == 1 else "s",
            ", half heights %s %s" % (", ".join(fmt(h) for h in hh), t.unit)
            if isinstance(hh, list) and hh
            else (", half height %s" % vs(pill) if num(pill) is not None else ""),
            dash(prov(pill, N, occ=False)) + ("" if t.is_confirmed(pill) else " (observation, not confirmed)")))
    if not btn:
        a("- Button touch target: %s" % nm_text(None, "no button-sized target in tokens"))
    if pill is None:
        a("- Pill (capsule) shapes: %s" % nm_text(None, "no pill shape in tokens"))
    a("")
    kind_block("chip")
    a("")
    kind_block("text_field")
    a("")
    kind_block("card")
    rr = t.radii()
    if rr:
        for r in rr:
            k = r.get("kind")
            a("- Corner radius %s%s%s%s" % (vs(r), " (%s)" % k if k else "", dash(prov(r, N)),
                                           "" if t.is_confirmed(r) else " (observation, not confirmed)"))
    else:
        a("- Corner radii: %s" % nm_text(t.sp.get("radii") if isinstance(t.sp.get("radii"), dict)
                                         else None, "no radius in tokens"))
    cp = t.sp_get("card_padding")
    a("- Card padding: %s%s" % (mdv(cp), dash(prov(cp, N)) if vs(cp) else ""))
    a("")
    kind_block("list_row")
    a("")
    a("### Navigation")
    a("")
    for key, label in (("status_bar_height", "Status bar height"),
                       ("nav_bar_height", "Navigation bar height"),
                       ("tab_bar_height", "Bottom bar height")):
        m = t.sp_get(key)
        v = vs(m)
        extra = []
        if isinstance(m, dict):
            if m.get("status"):
                extra.append(str(m["status"]))
            if m.get("content_height") is not None:
                extra.append("content height %s" % vs(m["content_height"]
                                                      if isinstance(m["content_height"], dict)
                                                      else {"value": m["content_height"]}))
        a("- %s: %s%s%s" % (label, v if v is not None else nm_text(m),
                            " (%s)" % ", ".join(extra) if (extra and v is not None) else "",
                            dash(prov(m, N)) if v is not None else ""))
    a("")
    a("### Lists")
    a("")
    for key, label in (("list_row_height", "Row height"), ("separator_thickness", "Separator thickness")):
        m = t.sp_get(key)
        a("- %s: %s%s" % (label, mdv(m), dash(prov(m, N)) if vs(m) else ""))
    sepc = hexval(t.role("separator"))
    a("- Separator color: %s" % ("`%s`" % sepc if sepc else nm_text(t.role("separator"))))
    a("")

    # 5 ------------------------------------------------------------------
    a("## 5. Layout Principles")
    a("")
    a("### Spacing System")
    a("")
    grid = t.sp_get("grid")
    a("- Base grid: %s%s" % (mdv(grid, t.unit), dash(prov(grid, N)) if vs(grid) else ""))
    for key, label in (("card_padding", "Card padding"), ("stack_gap", "Stack gap"),
                       ("gutter", "Gutter")):
        m = t.sp_get(key)
        a("- %s: %s%s" % (label, mdv(m), dash(prov(m, N)) if vs(m) else ""))
    a("")
    a("### Grid & Container")
    a("")
    for key, label in (("margin_horizontal", "Horizontal margin"), ("gutter", "Gutter"),
                       ("stack_gap", "Stack gap")):
        m = t.sp_get(key)
        a("- %s: %s%s" % (label, mdv(m), dash(prov(m, N)) if vs(m) else ""))
    a("")
    a("### Border Radius Scale")
    a("")
    scale_r = t.radius_rules()
    obs_r = t.radius_observations()
    for r in scale_r:
        k = r.get("kind")
        a("- %s%s%s" % (vs(r), " (%s)" % k if k else "", dash(prov(r, N))))
    if t.pill_confirmed():
        a("- full (pill / capsule): half heights %s %s%s" % (
            ", ".join(fmt(h) for h in (t.pill().get("half_height_pt") or [])) or NM, t.unit,
            dash(prov(t.pill(), N))))
    if not scale_r and not t.pill_confirmed():
        a("- %s" % nm_text(None, "no confirmed radius in tokens (seen >= 2 times with confidence >= 0.8)"
                          if (obs_r or t.pill()) else "no radius in tokens"))
    if obs_r or (t.pill() is not None and not t.pill_confirmed()):
        a("")
        a("Observations (not rules: fewer than 2 shapes or confidence below 0.8):")
        a("")
        for r in obs_r:
            k = r.get("kind")
            a("  - %s%s%s" % (vs(r), " (%s)" % k if k else "", dash(prov(r, N))))
        if t.pill() is not None and not t.pill_confirmed():
            a("  - full (pill / capsule)%s" % dash(prov(t.pill(), N)))
    a("")

    # 6 ------------------------------------------------------------------
    a("## 6. Depth & Elevation")
    a("")
    sh = t.raw.get("shadows")
    levels = [l for l in ((sh or {}).get("levels") or []) if isinstance(l, dict)] if isinstance(sh, dict) else []
    if levels:
        a("| Level | Blur | Spread | X | Y | Opacity | Colour | Surfaces | Confidence | Fit R² |")
        a("|---|---|---|---|---|---|---|---|---|---|")
        for l in levels:
            a("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                cell(l.get("name", "?")), cell(vs(l.get("blur"), t.unit) or NM),
                cell(vs(l.get("spread"), t.unit) or NM), cell(vs(l.get("offset_x"), t.unit) or NM),
                cell(vs(l.get("offset_y"), t.unit) or NM),
                fmt(num(l.get("opacity"))) if num(l.get("opacity")) is not None else NM,
                "`%s`" % hexval(l.get("color")) if hexval(l.get("color")) else NM,
                fmt(l["occurrences"]) if num(l.get("occurrences")) is not None else NM,
                fmt(l["confidence"]) if num(l.get("confidence")) is not None else NM,
                fmt(l["fit_r2"]) if num(l.get("fit_r2")) is not None else NM))
        a("")
        a("- Method: falloff outside surface edges fitted with a CSS box-shadow model: Gaussian, "
          "σ = blur / 2; uncertainty = spread across surfaces.")
        a("- Opacity and colour are not separable from pixels: colour is black with the opacity that "
          "reproduces the darkening (a chromatic shadow reports the least-opaque colour that does).")
        a("- Not checked: bars (nav/tab), surfaces on a background other than the page, surfaces the "
          "same colour as the page.")
        rej = sh.get("rejected") or {}
        a("- %s surfaces checked%s." % (
            fmt(sh["checked"]) if num(sh.get("checked")) is not None else NM,
            "; rejected: " + ", ".join("%s ×%s" % (k, fmt(v)) for k, v in rej.items()) if rej else ""))
        a("- Elevation: %s." % ("levels above (ordered by blur)" if len(levels) >= 2 else "one level"))
    else:
        why = ((sh or {}).get("reason") or "not measured by this version") if isinstance(sh, dict) or sh is None \
            else "not measured by this version"
        chk = sh.get("checked") if isinstance(sh, dict) else None
        a("- Shadows: *%s* — %s%s" % (NM, why, " (%s surfaces checked)" % fmt(chk) if num(chk) is not None else ""))
        a("- Elevation: *%s* — %s" % (NM, why))
    a("- Motion: *%s* — this version does not measure motion." % NM)
    a("")

    # 7 ------------------------------------------------------------------
    a("## 7. Do's and Don'ts")
    a("")
    do, dont = [], []
    if acc:
        do.append("Do use `%s` as the accent color (most repeated chromatic color, on %s/%s screens)" % (
            acc, acc_m.get("screens", "?"), N))
    if bg:
        do.append("Do use `%s` as the screen background" % bg)
    for r, label in (("text_primary", "primary text"), ("text_secondary", "secondary text"),
                     ("text_tertiary", "tertiary text")):
        h = hexval(t.role(r))
        if h:
            do.append("Do use `%s` for %s" % (h, label))
    if body:
        wt = weight_num(body.get("weight"))
        do.append("Do set body text at %s%s" % (scale_size_text(body),
                                                ", weight %s" % wt if wt is not None else ""))
    mm = vs(t.sp_get("margin_horizontal"))
    if mm:
        do.append("Do keep a horizontal margin of %s" % mm)
    g = num(grid)
    if g:
        do.append("Do align spacing to the %s %s grid" % (fmt(g), t.unit))
    rrule = t.radius_rule_text()
    if rrule:
        do.append("Do use only the measured corner radii: %s" % rrule)
        dont.append("Don't introduce corner radii outside %s" % rrule)
    if t.palette:
        role_hex = []
        for r in ("background", "surface", "surface_2", "text_primary", "text_secondary", "accent",
                  "separator"):
            h = hexval(t.role(r))
            if h and h not in role_hex:
                role_hex.append(h)
        if role_hex:
            dont.append("Don't add base colors beyond the role colors %s" % ", ".join(
                "`%s`" % h for h in role_hex))
    if sz:
        dont.append("Don't use type sizes outside the measured scale: %s %s" % (", ".join(sz), t.unit))
    if g:
        dont.append("Don't use spacing values off the %s %s grid" % (fmt(g), t.unit))
    a("### Do")
    a("")
    L += ["- " + x for x in do] or ["- %s" % nm_text(None, "no measured values to derive rules from")]
    a("")
    a("### Don't")
    a("")
    L += ["- " + x for x in dont] or ["- %s" % nm_text(None, "no measured values to derive rules from")]
    a("")

    # 8 ------------------------------------------------------------------
    a("## 8. Responsive Behavior")
    a("")
    a("### Device Sizes")
    a("")
    if t.screens:
        for s in t.screens:
            w, h = s.get("width_px"), s.get("height_px")
            wpt = num(s.get("width_pt"))
            a("- `%s`: %s px%s%s" % (
                s.get("file", "?"),
                "%s × %s" % (fmt(w), fmt(h)) if w is not None and h is not None else NM,
                ", @%sx" % fmt(s["scale"]) if num(s.get("scale")) is not None else "",
                ", %s %s wide" % (fmt(wpt), t.unit) if wpt is not None else ""))
    else:
        a("- %s" % NM)
    a("")
    a("### Dynamic Type")
    a("")
    a("*%s* — v0.1 measures static screenshots only." % NM)
    a("")
    a("### Touch Targets")
    a("")
    tt = t.touch()
    if tt:
        for x in tt:
            a("- %s%s: %s%s%s" % (
                "kind " if x.get("kind") else "target", x.get("kind") or "", vs(x),
                " — meets minimum: %s" % ("yes" if x.get("meets_minimum") else "no")
                if "meets_minimum" in x else "", dash(prov(x, N))))
    else:
        a("- %s" % nm_text(t.sp.get("touch_targets") if isinstance(t.sp.get("touch_targets"), dict)
                           else None, "no touch target in tokens"))
    a("")

    # 9 ------------------------------------------------------------------
    a("## 9. Agent Prompt Guide")
    a("")
    a("### Quick Color Reference")
    a("")
    any_role = False
    for r in STD_ROLES:
        if r in t.roles:
            h = hexval(t.roles[r])
            a("- %s: %s" % (ROLE_TITLES[r], "`%s`" % h if h else nm_text(t.roles[r])))
            any_role = True
    if not any_role:
        a("- %s" % NM)
    a("")
    a("### Example Component Prompts")
    a("")
    bits = ["Build a screen in the measured style of %s (%s)." % (t.app, t.platform_label)]
    bits.append("Background %s." % ("`%s`" % bg if bg else NM))
    bits.append("Accent color %s." % ("`%s`" % acc if acc else NM))
    tp = hexval(t.role("text_primary"))
    if body:
        bits.append("Body text %s%s, weight %s." % (
            scale_size_text(body), ", color `%s`" % tp if tp else "",
            weight_num(body.get("weight")) if weight_num(body.get("weight")) is not None else NM))
    else:
        bits.append("Body text %s." % NM)
    bits.append("Horizontal margin %s." % (mm or NM))
    bits.append("Corner radii: %s." % (t.radius_rule_text() or NM))
    if t.sp_get("card_padding") is not None:
        bits.append("Card padding %s." % (vs(t.sp_get("card_padding")) or NM))
    a("> " + " ".join(bits))
    a("")
    a("### Iteration Guide")
    a("")
    a("- Re-run the analysis with more screenshots to measure values currently marked *%s*." % NM)
    a("- %s" % not_measured_note(t))
    a("")

    # provenance ---------------------------------------------------------
    a("## Provenance")
    a("")
    L += screens_table(t)
    a("")
    return "\n".join(L)


# ----------------------------------------------------------------------------- render_all

def render_all(tokens) -> dict:
    """{relative path: text}: DESIGN.md, the three platform guides and theme/* code files."""
    from .codegen import platform_docs, theme_files
    out = {"DESIGN.md": render_design_md(T(tokens))}
    out.update(platform_docs(tokens))
    out.update(theme_files(tokens))
    from .codegen import prompt, specimen
    from .codegen.model import build, num
    model = build(tokens)
    out["PROMPT.md"] = prompt.render(model)
    if tokens.get("screens"):
        out["specimen.html"] = specimen.render(
            model, tokens["screens"], num((tokens.get("spacing") or {}).get("status_bar_height")))
    return out
