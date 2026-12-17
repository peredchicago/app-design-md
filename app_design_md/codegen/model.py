"""tokens.json -> one neutral theme model shared by every code generator.

Rules (the copier's contract):
- only measured values become numbers; anything else is a `missing` reason (a comment in code);
- a colour role is ONE token with a light and a dark value (paired by role across modes);
  a value measured in one mode only stays single-mode and says so;
- extra (non-role) colours and type styles enter the code only when seen at least twice;
  radii only when `confirmed` (>= 2 shapes, confidence >= 0.8);
- names are semantic for roles and hue/lightness based for the rest (gray100, blue600...),
  stable and unique.
"""
import math
import re

import numpy as np

from ..colorutil import hex_to_rgb, rgb_to_lab

ROLES = ["background", "surface", "surface_2", "surface_3", "accent", "separator",
         "text_primary", "text_secondary", "text_tertiary", "on_accent"]
SPACING = [("margin_horizontal", "margin"), ("card_padding", "cardPadding"), ("gutter", "gutter"),
           ("stack_gap", "stackGap"), ("list_row_height", "listRowHeight"),
           ("separator_thickness", "hairline"), ("nav_bar_height", "navBarHeight"),
           ("tab_bar_height", "bottomBarHeight"), ("grid", "grid")]
RADIUS_NAMES = ["small", "medium", "large", "xLarge", "xxLarge"]
# hue angle (CIE Lab, degrees) upper bounds -> family
HUES = [(45, "red"), (75, "orange"), (105, "yellow"), (165, "green"), (225, "teal"), (300, "blue"),
        (330, "purple"), (350, "pink"), (360, "red")]
GRAY_CHROMA = 8.0


def camel(s):
    parts = [p for p in re.split(r"[^0-9A-Za-z]+", str(s)) if p]
    out = parts[0].lower() + "".join(p[:1].upper() + p[1:] for p in parts[1:]) if parts else "x"
    return out if not out[0].isdigit() else "n" + out


def num(m):
    v = m.get("value") if isinstance(m, dict) else m
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def fmt(v):
    v = float(v)
    return str(int(round(v))) if abs(v - round(v)) < 1e-9 else ("%.2f" % v).rstrip("0").rstrip(".")


def note(m, n_screens=None):
    """Short provenance: '9 occurrences · 3/4 screens · github_repo.png @0,456 1170x2076'."""
    if not isinstance(m, dict):
        return ""
    bits = []
    if m.get("occurrences") is not None:
        bits.append("%s occurrence%s" % (m["occurrences"], "" if m["occurrences"] == 1 else "s"))
    if m.get("screens") is not None:
        bits.append("%s/%s screens" % (m["screens"], n_screens) if n_screens else "%s screens" % m["screens"])
    src = (m.get("sources") or [None])[0]
    if src and src.get("box"):
        x, y, w, h = src["box"]
        bits.append("%s @%d,%d %dx%d" % (src["file"], x, y, w, h))
    return " · ".join(bits)


def missing(m, default="not measured"):
    r = m.get("reason") if isinstance(m, dict) else None
    return "not measured (%s)" % r if r else default


def _hexv(m):
    v = m.get("value") if isinstance(m, dict) else None
    return v.upper() if isinstance(v, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", v) else None


def color_name(hx):
    """Hue family + lightness step: gray100 (light) ... gray900 (dark), blue600, green500."""
    L, a, b = (float(v) for v in rgb_to_lab(np.array(hex_to_rgb(hx), dtype=np.float64)))
    chroma = math.hypot(a, b)
    if chroma < GRAY_CHROMA:
        fam = "gray"
    else:
        h = math.degrees(math.atan2(b, a)) % 360
        fam = next(f for lim, f in HUES if h < lim)
    step = int(min(950, max(50, round((100.0 - L) / 5.0) * 50)))
    return fam, step


def _modes(tokens):
    """(primary mode, {mode: roles dict})."""
    c = tokens.get("colors") or {}
    modes = [s.get("mode") for s in tokens.get("screens") or [] if s.get("mode")]
    primary = max(("light", "dark"), key=lambda m: (modes.count(m), m == "light")) if modes else "light"
    out = {primary: c.get("roles") or {}}
    for k, v in c.items():
        if k.startswith("roles_"):
            out[k[len("roles_"):]] = v or {}
    return primary, out


def build(tokens):
    tokens = tokens or {}
    n = len(tokens.get("screens") or [])
    platform = str(tokens.get("platform") or "ios")
    unit = tokens.get("unit") or ("px" if platform == "web" else "pt")
    primary, roles = _modes(tokens)
    model = {
        "app": str(tokens.get("app") or "App"),
        "platform": platform,
        "platform_label": {"android": "Android", "web": "mobile web"}.get(platform, "iOS"),
        "unit": unit,
        "generator": tokens.get("generator") or "app-design-md",
        "modes": sorted(roles),
        "primary_mode": primary,
    }

    # ---- colours: one token per role, light + dark
    colors, taken = [], set()
    for role in ROLES:
        entry = {"name": camel(role), "role": role}
        seen = False
        for mode in ("light", "dark"):
            m = (roles.get(mode) or {}).get(role)
            if m is None:
                continue
            seen = True
            hx = _hexv(m)
            entry[mode] = hx
            entry["note_" + mode] = note(m, n) if hx else missing(m)
        if seen:
            colors.append(entry)
            taken.add(entry["name"])
    model["colors"] = colors

    # ---- extra colours: palette entries without a role, seen at least twice, not icon-only
    role_hex = {(m, c.get(m)) for c in colors for m in ("light", "dark") if c.get(m)}
    extras, used = [], set(taken)
    pal = sorted((tokens.get("colors") or {}).get("palette") or [],
                 key=lambda e: (-(e.get("occurrences") or 0), e.get("hex", "")))
    for e in pal:
        hx = str(e.get("hex", "")).upper()
        mode = e.get("mode") or primary
        if e.get("role") not in ("other", "chromatic") or (mode, hx) in role_hex:
            continue
        if (e.get("occurrences") or 0) < 2:
            continue
        fam, step = color_name(hx)
        name = "%s%d" % (fam, step)
        k = 2
        while name in used:
            name = "%s%d_%d" % (fam, step, k)
            k += 1
        used.add(name)
        extras.append({"name": name, "hex": hx, "mode": mode, "note": note(e, n)})
    model["extra_colors"] = extras

    # ---- text styles: ladder slots seen at least twice
    ty = tokens.get("typography") or {}
    font = ty.get("font_family") or {}
    model["font"] = {"family": font.get("value"), "status": font.get("status"), "reason": font.get("reason")}
    light_by_hex = {c.get(primary): c["name"] for c in colors if c.get(primary)}
    styles, skipped = [], []
    for s in ty.get("scale") or []:
        sm = s.get("size_pt") or {}
        size = num(sm)
        if size is None:
            continue
        if (sm.get("occurrences") or 0) < 2:
            skipped.append("%s %s %s seen once" % (s.get("role"), fmt(size), unit))
            continue
        lh = num(s.get("line_height_pt"))
        col = str(s.get("color") or "").upper() or None
        styles.append({
            "name": camel(s.get("role") or "style"), "role": s.get("role"), "size": size,
            "weight": int(num(s.get("weight")) or 400), "line_height": lh,
            "line_height_note": None if lh is not None else missing(s.get("line_height_pt")),
            "color": col, "color_token": light_by_hex.get(col), "note": note(sm, n),
        })
    model["text_styles"] = styles
    model["text_styles_skipped"] = skipped

    # ---- spacing
    sp = tokens.get("spacing") or {}
    spacing = []
    for key, name in SPACING:
        m = sp.get(key)
        if m is None:
            continue
        v = num(m)
        spacing.append({"name": name, "key": key, "value": v,
                        "note": note(m, n) if v is not None else missing(m)})
    model["spacing"] = spacing

    # ---- radii: confirmed only
    radii, observed, pill = [], [], None
    for r in sp.get("radii") or []:
        if r.get("kind") == "pill":
            if r.get("confirmed"):
                pill = {"name": "pill", "note": note(r, n)}
            else:
                observed.append("pill (%s)" % note(r, n))
            continue
        v = num(r)
        if v is None:
            continue
        (radii if r.get("confirmed") else observed).append(
            {"value": v, "note": note(r, n)} if r.get("confirmed") else "%s %s (%s)" % (fmt(v), unit, note(r, n)))
    radii.sort(key=lambda r: r["value"])
    for i, r in enumerate(radii):
        r["name"] = RADIUS_NAMES[i] if i < len(RADIUS_NAMES) else "r" + fmt(r["value"]).replace(".", "_")
    model["radii"] = radii
    model["pill"] = pill
    model["radii_observed"] = observed
    return model
