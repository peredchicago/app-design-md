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
    model["components"], model["components_observed"] = _components(tokens, primary, n, styles)
    model["shadows"], model["shadows_missing"] = _shadows(tokens.get("shadows"), unit)
    fid = tokens.get("fidelity")
    model["fidelity"] = num({"value": fid.get("score")}) if isinstance(fid, dict) and fid.get("score") is not None else None
    return model


def _shadows(sh, unit="pt"):
    """(levels, missing reason). A level is `complete` only when blur, spread, x, y, opacity and
    colour are all measured; the others are comments in the code."""
    if not isinstance(sh, dict):
        return [], "not measured by this version"
    if not isinstance(sh.get("levels"), list) or not sh["levels"]:
        return [], str(sh.get("reason") or "not measured")
    out = []
    for i, lv in enumerate(sh["levels"], 1):
        e = {"name": camel(lv.get("name") or "level%d" % i), "blur": num(lv.get("blur")),
             "spread": num(lv.get("spread")), "x": num(lv.get("offset_x")), "y": num(lv.get("offset_y")),
             "opacity": num(lv.get("opacity")), "color": _hexv(lv.get("color"))}
        e["complete"] = all(e[k] is not None for k in ("blur", "spread", "x", "y", "opacity", "color"))
        txt = " / ".join(b for b in (
            "%s surfaces" % lv["occurrences"] if lv.get("occurrences") is not None else "",
            "%s screens" % lv["screens"] if lv.get("screens") is not None else "") if b)
        if num(lv.get("confidence")) is not None:
            txt += ", conf %s" % fmt(lv["confidence"])
        if num(lv.get("fit_r2")) is not None:
            txt += ", fit R2 %s" % fmt(lv["fit_r2"])
        why = ["%s %s" % (lab, missing(lv.get(k))) for k, lab, got in (
            ("blur", "blur", e["blur"]), ("spread", "spread", e["spread"]), ("offset_x", "x", e["x"]),
            ("offset_y", "y", e["y"]), ("opacity", "opacity", e["opacity"]),
            ("color", "colour", e["color"])) if got is None]
        e["note"] = txt.strip(", ") + ("; " + "; ".join(why) if why else "")
        e["parts"] = ", ".join(
            [("%s %s %s" % (lab, fmt(v), unit)) for lab, v in (
                ("blur", e["blur"]), ("spread", e["spread"]), ("x", e["x"]), ("y", e["y"])) if v is not None]
            + (["opacity %s" % fmt(e["opacity"])] if e["opacity"] is not None else [])
            + (["colour %s" % e["color"]] if e["color"] else [])) or "nothing"
        e["reasons"] = "; ".join(w for w in why)
        e["sources"] = [s for s in (lv.get("sources") or []) if isinstance(s, dict)]
        out.append(e)
    return out, None


def _radius_key(c):
    r = c.get("radius") or {}
    return "pill" if r.get("kind") == "pill" else num(r)


def _counterpart(c, others):
    """Same component in the other mode (inferred): same kind, radius, height, label style."""
    best = None
    for o in others:
        if o["kind"] != c["kind"]:
            continue
        ra, rb = _radius_key(c), _radius_key(o)
        if (ra == "pill") != (rb == "pill") or (ra not in (None, "pill") and rb not in (None, "pill")
                                                and abs(ra - rb) > 1.5):
            continue
        ha, hb = num(c.get("height")), num(o.get("height"))
        if ha is not None and hb is not None and abs(ha - hb) > 1.5:
            continue
        sa = (c.get("label") or {}).get("text_style")
        sb = (o.get("label") or {}).get("text_style")
        if sa and sb and sa != sb:
            continue
        fa, fb = _hexv(c.get("fill")), _hexv(o.get("fill"))
        if fa and fb and (_chroma(fa) > CHROMATIC) != (_chroma(fb) > CHROMATIC):
            continue  # a brand-coloured button does not turn grey in the other mode
        score = (o.get("variant") == c.get("variant"), o.get("occurrences") or 0)
        if best is None or score > best[0]:
            best = (score, o)
    return best[1] if best else None


CHROMATIC = 20.0


def _chroma(hx):
    _, a, b = (float(v) for v in rgb_to_lab(np.array(hex_to_rgb(hx), dtype=np.float64)))
    return math.hypot(a, b)


def _components(tokens, primary, n, styles):
    """Variants of the primary mode seen >= 2 times; the other mode's look-alike gives the dark
    (or light) values. Single observations become comments."""
    comps = [c for c in tokens.get("components") or [] if c.get("kind") in ("button", "chip", "text_field", "card")]
    style_names = {s["role"]: s["name"] for s in styles}
    main = [c for c in comps if (c.get("mode") or primary) == primary]
    # a look-alike only lends its values when it passes the same >= 2 gate, and only once
    others = [c for c in comps if (c.get("mode") or primary) != primary and (c.get("occurrences") or 0) >= 2]
    other_mode = "dark" if primary == "light" else "light"
    out, observed, used = [], [], set()
    for c in sorted(main, key=lambda c: -(c.get("occurrences") or 0)):
        fill = _hexv(c.get("fill"))
        label = "%s %s (fill %s)" % (c.get("variant"), c["kind"], fill or "not measured")
        if (c.get("occurrences") or 0) < 2 or fill is None:
            observed.append("%s seen once · %s" % (label, note(c, n)))
            continue
        variant = c.get("variant") or ""
        base = camel(c["kind"] if variant == c["kind"] else "%s %s" % (variant, c["kind"]))  # no "cardCard"
        name, k = base, 2
        while name in used:
            name, k = "%s%d" % (base, k), k + 1
        used.add(name)
        twin = _counterpart(c, others)
        twin_note = ""
        if twin is not None:
            others.remove(twin)
            twin_note = " · %s look-alike%s: %s" % (
                other_mode, "" if twin.get("variant") == c.get("variant") else " (%s)" % twin.get("variant"),
                note(twin, n))
        lab = c.get("label") or {}
        lab_ok = isinstance(lab, dict) and num(lab.get("size_pt")) is not None
        r = _radius_key(c)
        entry = {
            "name": name, "kind": c["kind"], "variant": c.get("variant"),
            "fill": {primary: fill}, "border": None, "radius": r,
            "height": num(c.get("height")), "padding_h": num(c.get("padding_horizontal")),
            "padding_note": None if num(c.get("padding_horizontal")) is not None else missing(c.get("padding_horizontal")),
            "label": None, "paired": twin is not None,
            "confirmed": bool(c.get("confirmed")), "note": note(c, n) + twin_note,
            "sources": [s for s in (c.get("sources") or []) if isinstance(s, dict)],
        }
        if twin is not None and _hexv(twin.get("fill")):
            entry["fill"][other_mode] = _hexv(twin.get("fill"))
        b = c.get("border") or {}
        if _hexv(b):
            entry["border"] = {primary: _hexv(b), "width": num(b.get("thickness")) or 1.0}
            tb = (twin or {}).get("border") or {}
            if _hexv(tb):
                entry["border"][other_mode] = _hexv(tb)
        if lab_ok:
            entry["label"] = {"size": num(lab["size_pt"]), "weight": int(num(lab.get("weight")) or 400),
                              "style": style_names.get(lab.get("text_style")),
                              "color": {primary: _hexv(lab.get("color"))}}
            tl = (twin or {}).get("label") or {}
            if isinstance(tl, dict) and _hexv(tl.get("color")):
                entry["label"]["color"][other_mode] = _hexv(tl.get("color"))
        out.append(entry)
    return out, observed
