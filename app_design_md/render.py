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
WEIGHT_NAMES = {  # nearest bucket -> (swiftui, compose, numeric css)
    100: ("ultraLight", "Thin"), 200: ("thin", "ExtraLight"), 300: ("light", "Light"),
    400: ("regular", "Normal"), 500: ("medium", "Medium"), 600: ("semibold", "SemiBold"),
    700: ("bold", "Bold"), 800: ("heavy", "ExtraBold"), 900: ("black", "Black"),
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


def camel(s):
    parts = [p for p in re.split(r"[^0-9A-Za-z]+", str(s)) if p]
    if not parts:
        return "x"
    out = parts[0][:1].lower() + parts[0][1:] + "".join(p[:1].upper() + p[1:] for p in parts[1:])
    return ("n" + out) if out[0].isdigit() else out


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


def weight_bucket(w):
    n = weight_num(w)
    if n is None:
        return None
    return min(WEIGHT_NAMES, key=lambda k: abs(k - n))


class T:
    """Read-only view over the tokens with tolerant accessors."""

    def __init__(self, tokens):
        self.raw = tokens or {}
        self.app = str(self.raw.get("app") or "App")
        self.platform = str(self.raw.get("platform") or "ios").lower()
        self.platform_label = "Android" if self.platform == "android" else "iOS"
        self.screens = list(self.raw.get("screens") or [])
        self.n = len(self.screens)
        c = self.raw.get("colors") or {}
        self.palette = list(c.get("palette") or [])
        self.roles = c.get("roles") or {}
        self.colors = c
        ty = self.raw.get("typography") or {}
        self.font = ty.get("font_family")
        self.scale = list(ty.get("scale") or [])
        self.sp = self.raw.get("spacing") or {}
        self.primary_mode = self._primary_mode()
        self.names = self._names()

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

    def _names(self):
        """camelCase unique names for every palette entry, derived from the role."""
        used, out = set(), []
        for e in self.palette:
            base = camel(e.get("role") or "color")
            if e.get("mode") and e["mode"] != self.primary_mode:
                base = camel(e["mode"] + " " + (e.get("role") or "color"))
            name, k = base, 2
            while name in used:
                name = "%s%d" % (base, k)
                k += 1
            used.add(name)
            out.append(name)
        return out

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
        out = [r for r in (self.sp.get("radii") or []) if num(r) is not None]
        return sorted(out, key=lambda r: num(r))

    def radii_values(self):
        seen = []
        for r in self.radii():
            v = fmt(num(r))
            if v not in seen:
                seen.append(v)
        return seen

    def touch(self):
        return [x for x in (self.sp.get("touch_targets") or []) if num(x) is not None]

    def sizes(self):
        seen = []
        for s in self.scale:
            n = num(s.get("size_pt"))
            if n is not None and fmt(n) not in seen:
                seen.append(fmt(n))
        return seen

    def not_measured_roles(self):
        return [(r, self.roles[r]) for r in STD_ROLES
                if r in self.roles and hexval(self.roles[r]) is None]


def title_role(t):
    for want in ("large_title", "title", "title_2", "title_3", "headline"):
        for s in t.scale:
            if s.get("role") == want and num(s.get("size_pt")) is not None:
                return s
    return None


def caption_role(t):
    for want in ("caption", "footnote", "subheadline"):
        for s in t.scale:
            if s.get("role") == want and num(s.get("size_pt")) is not None:
                return s
    return None


def scale_size_text(s, unit="pt"):
    m = s.get("size_pt")
    v = vs(m, unit)
    return v if v is not None else nm_text(m)


def lh_text(s):
    m = s.get("line_height_pt")
    v = vs(m, "pt")
    return v if v is not None else nm_text(m, reason(m) or "no multi-line block")


def screens_table(t):
    rows = ["| File | Size (px) | Scale | Width (pt) | Mode | Scale confidence |",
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
    return ("Not measured in v0.1: letter spacing, shadows, elevation, motion, icon sets, "
            "component names, Dynamic Type behaviour.")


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
    a("- Type scale: %s" % ("%d sizes — %s pt" % (len(sz), ", ".join(sz)) if sz else NM))
    a("- Horizontal margin: %s" % mdv(t.sp_get("margin_horizontal")))
    rv = t.radii_values()
    a("- Corner radii: %s" % (", ".join(rv) + " pt" if rv else nm_text(None, "no radius in tokens")))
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
    for s in t.scale:
        sm = s.get("size_pt")
        occ = sm.get("occurrences") if isinstance(sm, dict) else None
        wt = weight_num(s.get("weight"))
        sample = str(s.get("sample") or "")
        if len(sample) > 40:
            sample = sample[:37] + "..."
        a("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            cell(s.get("role", NM)), cell(scale_size_text(s)),
            wt if wt is not None else NM, cell(lh_text(s)), NM,
            "`%s`" % s["color"] if s.get("color") else NM,
            occ if occ is not None else NM,
            cell(s.get("nearest_platform_style") or NM),
            cell(sample) if sample else NM))
    if not t.scale:
        a("| %s | | | | | | | | |" % NM)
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
    a("### Buttons")
    a("")
    btn = [x for x in t.touch() if str(x.get("kind", "")).lower() == "button"]
    for x in btn:
        a("- Touch target%s: %s%s" % (
            "", vs(x), dash(prov(x, N)) + (" (meets minimum: %s)" % ("yes" if x.get("meets_minimum") else "no")
                                           if "meets_minimum" in x else "")))
    pills = [r for r in t.radii() if str(r.get("kind", "")).lower() == "pill"]
    for r in pills:
        a("- Pill radius: %s%s" % (vs(r), dash(prov(r, N))))
    if not btn:
        a("- Button touch target: %s" % nm_text(None, "no button-sized target in tokens"))
    if not pills:
        a("- Pill radius: %s" % nm_text(None, "no pill radius in tokens"))
    a("")
    a("<!-- agent: name the button styles you recognise in the screenshots and describe them using only the measured values above -->")
    a("")
    a("### Cards & Containers")
    a("")
    rr = t.radii()
    if rr:
        for r in rr:
            k = r.get("kind")
            a("- Corner radius %s%s%s" % (vs(r), " (%s)" % k if k else "", dash(prov(r, N))))
    else:
        a("- Corner radii: %s" % nm_text(t.sp.get("radii") if isinstance(t.sp.get("radii"), dict)
                                         else None, "no radius in tokens"))
    cp = t.sp_get("card_padding")
    a("- Card padding: %s%s" % (mdv(cp), dash(prov(cp, N)) if vs(cp) else ""))
    a("")
    a("<!-- agent: name the card and container components you recognise and describe them using only the measured values above -->")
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
    a("### Distinctive Components")
    a("")
    a("*%s* — component names can be added by an agent, see SKILL.md." % NM)
    a("")
    a("<!-- agent: list the distinctive components seen in the screenshots here, naming them and citing the measured values above -->")
    a("")

    # 5 ------------------------------------------------------------------
    a("## 5. Layout Principles")
    a("")
    a("### Spacing System")
    a("")
    grid = t.sp_get("grid")
    a("- Base grid: %s%s" % (mdv(grid, "pt"), dash(prov(grid, N)) if vs(grid) else ""))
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
    if rr:
        for r in rr:
            k = r.get("kind")
            a("- %s%s%s" % (vs(r), " (%s)" % k if k else "", dash(prov(r, N))))
    else:
        a("- %s" % nm_text(None, "no radius in tokens"))
    a("")

    # 6 ------------------------------------------------------------------
    a("## 6. Depth & Elevation")
    a("")
    a("- Shadows: *%s* — v0.1 does not measure shadows or motion." % NM)
    a("- Elevation: *%s* — v0.1 does not measure shadows or motion." % NM)
    a("- Motion: *%s* — v0.1 does not measure shadows or motion." % NM)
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
        do.append("Do align spacing to the %s pt grid" % fmt(g))
    if rv:
        do.append("Do use only the measured corner radii: %s pt" % ", ".join(rv))
        dont.append("Don't introduce corner radii outside %s pt" % ", ".join(rv))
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
        dont.append("Don't use type sizes outside the measured scale: %s pt" % ", ".join(sz))
    if g:
        dont.append("Don't use spacing values off the %s pt grid" % fmt(g))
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
                ", %s pt wide" % fmt(wpt) if wpt is not None else ""))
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
    bits.append("Corner radii: %s." % (", ".join(rv) + " pt" if rv else NM))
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


# ----------------------------------------------------------------------------- SwiftUI

def _swift_weight(w):
    b = weight_bucket(w)
    return None if b is None else WEIGHT_NAMES[b][0]


def _kt_weight(w):
    b = weight_bucket(w)
    return None if b is None else WEIGHT_NAMES[b][1]


def _hex6(h):
    return h.lstrip("#").upper()


def spacing_items(t):
    items = []
    for key, name in (("margin_horizontal", "margin"), ("card_padding", "cardPadding"),
                      ("gutter", "gutter"), ("stack_gap", "stackGap"),
                      ("list_row_height", "listRowHeight"),
                      ("separator_thickness", "separatorThickness")):
        items.append((name, key, t.sp_get(key)))
    return items


def radius_items(t):
    used, out = set(), []
    for r in t.radii():
        v = fmt(num(r))
        k = r.get("kind")
        base = camel("%s %s" % (k, v)) if k else "r" + v.replace(".", "_")
        name, i = base, 2
        while name in used:
            name = "%s_%d" % (base, i)
            i += 1
        used.add(name)
        out.append((name, r))
    return out


def bar_items(t):
    return [("statusBarHeight", "status_bar_height"), ("navBarHeight", "nav_bar_height"),
            ("tabBarHeight", "tab_bar_height")]


def role_not_measured_comments(t, prefix):
    out = []
    for r, m in t.not_measured_roles():
        out.append("%s%s: %s: %s" % (prefix, NM, r, reason(m) or "no reason given"))
    return out


def render_swiftui(t):
    N = t.n
    L = []
    a = L.append
    a("# %s (%s) — SwiftUI values, measured" % (t.app, t.platform_label))
    a("")
    a("Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in "
      "Provenance; a value that could not be measured is a `// not measured: <reason>` comment, "
      "never a made-up number.")
    a("")
    a("## 1. Color Tokens")
    a("")
    a("```swift")
    a("import SwiftUI")
    a("")
    a("extension Color {")
    a("    init(hex: UInt32, opacity: Double = 1) {")
    a("        self.init(.sRGB,")
    a("                  red: Double((hex >> 16) & 0xFF) / 255,")
    a("                  green: Double((hex >> 8) & 0xFF) / 255,")
    a("                  blue: Double(hex & 0xFF) / 255,")
    a("                  opacity: opacity)")
    a("    }")
    a("")
    for e, name in zip(t.palette, t.names):
        hx = e.get("hex", "")
        a("    static let %s = Color(hex: 0x%s) // %s — %s mode%s" % (
            name, _hex6(hx), hx, e.get("mode") or NM,
            dash(prov(e, N, e.get("area_share"), md=False))))
    if not t.palette:
        a("    // %s: no palette in tokens" % NM)
    for c in role_not_measured_comments(t, "    // "):
        a(c)
    a("}")
    a("```")
    a("")
    a("## 2. Typography")
    a("")
    a("```swift")
    f = t.font or {}
    a("// Font family: %s (%s)%s" % (f.get("value") or NM, f.get("status") or "not measured",
                                    " — %s" % f["reason"] if f.get("reason") else ""))
    a("// Letter spacing: %s" % NM)
    a("enum AppFont {")
    used = set()
    for s in t.scale:
        name = camel(s.get("role") or "style")
        k = 2
        base = name
        while name in used:
            name = "%s%d" % (base, k)
            k += 1
        used.add(name)
        size = num(s.get("size_pt"))
        p = prov(s.get("size_pt"), N, md=False)
        if size is None:
            a("    // %s: %s" % (NM, "%s size: %s" % (s.get("role"), reason(s.get("size_pt")) or "no reason given")))
            continue
        wn = _swift_weight(s.get("weight"))
        a("    /// %s — %s pt%s%s" % (s.get("role"), fmt(size),
                                    ", weight %s" % weight_num(s.get("weight")) if wn else "",
                                    " (%s)" % p if p else ""))
        if wn:
            a("    static let %s = Font.system(size: %s, weight: .%s)" % (name, fmt(size), wn))
        else:
            a("    static let %s = Font.system(size: %s) // weight %s" % (name, fmt(size), NM))
        lh = num(s.get("line_height_pt"))
        if lh is not None:
            a("    static let %sLineSpacing: CGFloat = %s // line height %s − size %s" % (
                name, fmt(lh - size), fmt(lh), fmt(size)))
        else:
            a("    // %s: %s (%sLineSpacing)" % (NM, reason(s.get("line_height_pt"))
                                            or "no multi-line block", name))
    if not t.scale:
        a("    // %s: no typography scale in tokens" % NM)
    a("}")
    a("```")
    a("")
    a("## 3. Spacing & Radii")
    a("")
    a("```swift")
    a("enum Spacing {")
    for name, key, m in spacing_items(t):
        v = num(m)
        if v is None:
            a("    // %s: %s: %s" % (NM, key, reason(m) or "absent from tokens"))
        else:
            a("    static let %s: CGFloat = %s // %s" % (name, fmt(v), prov(m, N, md=False) or key))
    g = t.sp_get("grid")
    if num(g) is not None:
        a("    static let grid: CGFloat = %s // %s" % (fmt(num(g)), prov(g, N, md=False) or "grid"))
    else:
        a("    // %s: grid: %s" % (NM, reason(g) or "absent from tokens"))
    a("}")
    a("")
    a("enum Radius {")
    ri = radius_items(t)
    for name, r in ri:
        a("    static let %s: CGFloat = %s // %s" % (name, fmt(num(r)), prov(r, N, md=False) or "radius"))
    if not ri:
        a("    // %s: no corner radius in tokens" % NM)
    a("}")
    a("```")
    a("")
    a("## 4. Bars & Touch Targets")
    a("")
    a("```swift")
    a("enum Bars {")
    for name, key in bar_items(t):
        m = t.sp_get(key)
        v = num(m)
        if v is None:
            a("    // %s: %s: %s" % (NM, key, reason(m) or "absent from tokens"))
        else:
            extra = ""
            if isinstance(m, dict):
                if m.get("status"):
                    extra += " (%s)" % m["status"]
                if num(m.get("content_height")) is not None:
                    extra += " content height %s" % fmt(num(m["content_height"]))
            a("    static let %s: CGFloat = %s%s // %s" % (name, fmt(v), "", (prov(m, N, md=False) + extra).strip()))
    a("}")
    a("")
    tt = t.touch()
    if tt:
        for x in tt:
            a("// touch target%s: %s pt%s — %s" % (
                " (%s)" % x["kind"] if x.get("kind") else "", fmt(num(x)),
                ", meets_minimum: %s" % ("true" if x.get("meets_minimum") else "false")
                if "meets_minimum" in x else "", prov(x, N, md=False)))
    else:
        a("// %s: touch targets: none in tokens" % NM)
    a("```")
    a("")
    a("## 5. Provenance")
    a("")
    L += screens_table(t)
    a("")
    a(not_measured_note(t))
    a("")
    return "\n".join(L)


# ----------------------------------------------------------------------------- Compose

def render_android(t):
    N = t.n
    L = []
    a = L.append
    a("# %s (%s) — Jetpack Compose values, measured" % (t.app, t.platform_label))
    a("")
    a("Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in "
      "Provenance; a value that could not be measured is a `// not measured: <reason>` comment.")
    if t.platform != "android":
        a("")
        a("Values are iOS points used as dp (1 pt ≈ 1 dp).")
    a("")
    a("## 1. Color Tokens")
    a("")
    a("```kotlin")
    a("import androidx.compose.ui.graphics.Color")
    a("")
    a("object AppColors {")
    for e, name in zip(t.palette, t.names):
        hx = e.get("hex", "")
        a("    val %s = Color(0xFF%s) // %s — %s mode%s" % (
            name, _hex6(hx), hx, e.get("mode") or NM,
            dash(prov(e, N, e.get("area_share"), md=False))))
    if not t.palette:
        a("    // %s: no palette in tokens" % NM)
    for c in role_not_measured_comments(t, "    // "):
        a(c)
    a("}")
    a("```")
    a("")
    a("## 2. Typography")
    a("")
    a("```kotlin")
    a("import androidx.compose.material3.Typography")
    a("import androidx.compose.ui.text.TextStyle")
    a("import androidx.compose.ui.text.font.FontWeight")
    a("import androidx.compose.ui.unit.sp")
    a("")
    f = t.font or {}
    a("// Font family: %s (%s)%s" % (f.get("value") or NM, f.get("status") or "not measured",
                                    " — %s" % f["reason"] if f.get("reason") else ""))
    a("// Letter spacing: %s" % NM)
    a("object AppText {")
    used = set()
    names = {}
    for s in t.scale:
        name = camel(s.get("role") or "style")
        base, k = name, 2
        while name in used:
            name = "%s%d" % (base, k)
            k += 1
        used.add(name)
        names[id(s)] = name
        size = num(s.get("size_pt"))
        if size is None:
            a("    // %s: %s size: %s" % (NM, s.get("role"), reason(s.get("size_pt")) or "no reason given"))
            continue
        args = ["fontSize = %s.sp" % fmt(size)]
        notes = []
        wn = _kt_weight(s.get("weight"))
        if wn:
            args.append("fontWeight = FontWeight.%s" % wn)
        else:
            notes.append("weight %s" % NM)
        lh = num(s.get("line_height_pt"))
        if lh is not None:
            args.append("lineHeight = %s.sp" % fmt(lh))
        else:
            notes.append("line height %s: %s" % (NM, reason(s.get("line_height_pt")) or "no multi-line block"))
        a("    val %s = TextStyle(%s)%s // %s" % (
            name, ", ".join(args), "", "; ".join(notes + [prov(s.get("size_pt"), N, md=False)]).strip("; ")))
    if not t.scale:
        a("    // %s: no typography scale in tokens" % NM)
    a("}")
    a("")
    b = t.body()
    if b and num(b.get("size_pt")) is not None:
        a("val AppTypography = Typography(bodyLarge = AppText.%s)" % names[id(b)])
    else:
        a("// AppTypography: %s: no body style measured" % NM)
    a("```")
    a("")
    a("## 3. Spacing & Shapes")
    a("")
    a("```kotlin")
    a("import androidx.compose.foundation.shape.RoundedCornerShape")
    a("import androidx.compose.ui.unit.dp")
    a("")
    a("object Spacing {")
    for name, key, m in spacing_items(t):
        v = num(m)
        if v is None:
            a("    // %s: %s: %s" % (NM, key, reason(m) or "absent from tokens"))
        else:
            a("    val %s = %s.dp // %s" % (name, fmt(v), prov(m, N, md=False) or key))
    g = t.sp_get("grid")
    if num(g) is not None:
        a("    val grid = %s.dp // %s" % (fmt(num(g)), prov(g, N, md=False) or "grid"))
    else:
        a("    // %s: grid: %s" % (NM, reason(g) or "absent from tokens"))
    a("}")
    a("")
    a("object Shapes {")
    ri = radius_items(t)
    for name, r in ri:
        a("    val %s = RoundedCornerShape(%s.dp) // %s" % (name, fmt(num(r)),
                                                           prov(r, N, md=False) or "radius"))
    if not ri:
        a("    // %s: no corner radius in tokens" % NM)
    a("}")
    a("```")
    a("")
    a("## 4. Bars & Touch Targets")
    a("")
    a("```kotlin")
    a("object Bars {")
    for name, key in bar_items(t):
        m = t.sp_get(key)
        v = num(m)
        if v is None:
            a("    // %s: %s: %s" % (NM, key, reason(m) or "absent from tokens"))
        else:
            extra = ""
            if isinstance(m, dict):
                if m.get("status"):
                    extra += " (%s)" % m["status"]
                if num(m.get("content_height")) is not None:
                    extra += " content height %s" % fmt(num(m["content_height"]))
            a("    val %s = %s.dp // %s" % (name, fmt(v), (prov(m, N, md=False) + extra).strip()))
    a("}")
    a("")
    tt = t.touch()
    if tt:
        for x in tt:
            a("// touch target%s: %s dp%s — %s" % (
                " (%s)" % x["kind"] if x.get("kind") else "", fmt(num(x)),
                ", meets_minimum: %s" % ("true" if x.get("meets_minimum") else "false")
                if "meets_minimum" in x else "", prov(x, N, md=False)))
    else:
        a("// %s: touch targets: none in tokens" % NM)
    a("```")
    a("")
    a("## 5. Provenance")
    a("")
    L += screens_table(t)
    a("")
    a(not_measured_note(t))
    a("")
    return "\n".join(L)


# ----------------------------------------------------------------------------- Expo

def _ts_str(s):
    return '"%s"' % str(s).replace("\\", "\\\\").replace('"', '\\"')


def render_expo(t):
    N = t.n
    L = []
    a = L.append
    a("# %s (%s) — Expo / React Native values, measured" % (t.app, t.platform_label))
    a("")
    a("Companion to [DESIGN.md](DESIGN.md). Every value was measured on the screenshots listed in "
      "Provenance; a value that could not be measured is a `// not measured: <reason>` comment, "
      "and a style whose value is not measured is omitted.")
    a("")
    a("## 1. theme.ts")
    a("")
    a("```ts")
    a("// theme.ts")
    a("export const colors = {")
    for e, name in zip(t.palette, t.names):
        a("  %s: %s, // %s mode%s" % (name, _ts_str(e.get("hex", "")), e.get("mode") or NM,
                                      dash(prov(e, N, e.get("area_share"), md=False))))
    if not t.palette:
        a("  // %s: no palette in tokens" % NM)
    for c in role_not_measured_comments(t, "  // "):
        a(c)
    a("} as const;")
    a("")
    f = t.font or {}
    a("// Font family: %s (%s)%s" % (f.get("value") or NM, f.get("status") or "not measured",
                                    " — %s" % f["reason"] if f.get("reason") else ""))
    a("// Letter spacing: %s" % NM)
    a("export const typography = {")
    used = set()
    tnames = {}
    for s in t.scale:
        name = camel(s.get("role") or "style")
        base, k = name, 2
        while name in used:
            name = "%s%d" % (base, k)
            k += 1
        used.add(name)
        tnames[id(s)] = name
        size = num(s.get("size_pt"))
        if size is None:
            a("  // %s: %s size: %s" % (NM, s.get("role"), reason(s.get("size_pt")) or "no reason given"))
            continue
        props = ["fontSize: %s" % fmt(size)]
        notes = []
        w = weight_num(s.get("weight"))
        if w is not None:
            props.append('fontWeight: "%d"' % w)
        else:
            notes.append("weight %s" % NM)
        lh = num(s.get("line_height_pt"))
        if lh is not None:
            props.append("lineHeight: %s" % fmt(lh))
        else:
            notes.append("line height %s: %s" % (NM, reason(s.get("line_height_pt")) or "no multi-line block"))
        a("  %s: { %s }, // %s" % (name, ", ".join(props),
                                   "; ".join(notes + [prov(s.get("size_pt"), N, md=False)]).strip("; ")))
    if not t.scale:
        a("  // %s: no typography scale in tokens" % NM)
    a("} as const;")
    a("")
    a("export const spacing = {")
    for name, key, m in spacing_items(t):
        v = num(m)
        if v is None:
            a("  // %s: %s: %s" % (NM, key, reason(m) or "absent from tokens"))
        else:
            a("  %s: %s, // %s" % (name, fmt(v), prov(m, N, md=False) or key))
    g = t.sp_get("grid")
    if num(g) is not None:
        a("  grid: %s, // %s" % (fmt(num(g)), prov(g, N, md=False) or "grid"))
    else:
        a("  // %s: grid: %s" % (NM, reason(g) or "absent from tokens"))
    for name, key in bar_items(t):
        m = t.sp_get(key)
        v = num(m)
        if v is None:
            a("  // %s: %s: %s" % (NM, key, reason(m) or "absent from tokens"))
        else:
            a("  %s: %s, // %s%s" % (name, fmt(v), prov(m, N, md=False),
                                      " (%s)" % m["status"] if isinstance(m, dict) and m.get("status") else ""))
    a("} as const;")
    a("")
    a("export const radii = {")
    ri = radius_items(t)
    for name, r in ri:
        a("  %s: %s, // %s" % (name, fmt(num(r)), prov(r, N, md=False) or "radius"))
    if not ri:
        a("  // %s: no corner radius in tokens" % NM)
    a("} as const;")
    a("```")
    a("")
    a("## 2. StyleSheet")
    a("")
    a("```ts")
    a("import { StyleSheet } from \"react-native\";")
    a("import { colors, typography, spacing, radii } from \"./theme\";")
    a("")
    cname = {id(e): n for e, n in zip(t.palette, t.names)}

    def color_ref(hx):
        e = t.entry_for(hx)
        return "colors.%s" % cname[id(e)] if e is not None and id(e) in cname else None

    styles = []  # (name, [props]) or (name, None, why)
    bgref = color_ref(hexval(t.role("background"))) if hexval(t.role("background")) else None
    props = []
    if bgref:
        props.append("backgroundColor: %s" % bgref)
    styles.append(("screen", props, "background not measured"))
    sref = color_ref(hexval(t.role("surface"))) if hexval(t.role("surface")) else None
    props = []
    if sref:
        props.append("backgroundColor: %s" % sref)
    cards = [r for r in ri if "card" in r[0].lower()]
    if cards:
        props.append("borderRadius: radii.%s" % cards[0][0])
    if num(t.sp_get("card_padding")) is not None:
        props.append("padding: spacing.cardPadding")
    styles.append(("card", props, "surface color, card radius and card padding not measured"))
    tr = title_role(t)
    props = []
    if tr:
        props.append("...typography.%s" % tnames[id(tr)])
        tp = hexval(t.role("text_primary"))
        if tp and color_ref(tp):
            props.append("color: %s" % color_ref(tp))
    styles.append(("title", props, "no title-sized text measured"))
    bd = t.body()
    props = []
    if bd and num(bd.get("size_pt")) is not None:
        props.append("...typography.%s" % tnames[id(bd)])
        tp = hexval(t.role("text_primary"))
        if tp and color_ref(tp):
            props.append("color: %s" % color_ref(tp))
    styles.append(("body", props, "no body text measured"))
    cr = caption_role(t)
    props = []
    if cr:
        props.append("...typography.%s" % tnames[id(cr)])
        ts = hexval(t.role("text_secondary"))
        if ts and color_ref(ts):
            props.append("color: %s" % color_ref(ts))
    styles.append(("caption", props, "no caption-sized text measured"))
    props = []
    aref = color_ref(hexval(t.role("accent"))) if hexval(t.role("accent")) else None
    if aref:
        props.append("backgroundColor: %s" % aref)
    pill = [r for r in ri if str(r[1].get("kind", "")).lower() == "pill"]
    if pill:
        props.append("borderRadius: radii.%s" % pill[0][0])
    btn = [x for x in t.touch() if str(x.get("kind", "")).lower() == "button"]
    if btn:
        props.append("minHeight: %s" % fmt(num(btn[0])))
    styles.append(("button", props, "accent color, pill radius and button height not measured"))
    a("export const styles = StyleSheet.create({")
    for st in styles:
        name, props, why = st
        if props:
            a("  %s: {" % name)
            for p in props:
                a("    %s," % p)
            a("  },")
        else:
            a("  // %s: omitted — %s: %s" % (name, NM, why))
    a("});")
    a("```")
    a("")
    a("## 3. Provenance")
    a("")
    L += screens_table(t)
    a("")
    a(not_measured_note(t))
    a("")
    return "\n".join(L)


def render_all(tokens) -> dict:
    t = T(tokens)
    return {
        "DESIGN.md": render_design_md(t),
        "DESIGN-swiftui.md": render_swiftui(t),
        "DESIGN-android.md": render_android(t),
        "DESIGN-expo.md": render_expo(t),
    }
