"""PROMPT.md: a compact prompt for an AI coding tool, written only from the neutral model."""
from .model import fmt

NM = "not measured"


def _both(entry, modes):
    parts = []
    for m in modes:
        parts.append("%s %s" % (m, entry.get(m) or NM))
    return " / ".join(parts)


def _comp_line(c, modes, u):
    bits = []
    fill = c.get("fill") or {}
    if fill:
        bits.append("fill " + " / ".join("%s %s" % (m, fill[m]) for m in modes if fill.get(m)))
    b = c.get("border")
    if b:
        bits.append("border %s px %s" % (fmt(b["width"]) if b.get("width") is not None else NM,
                                         " / ".join("%s %s" % (m, b[m]) for m in modes if b.get(m))))
    r = c.get("radius")
    if r is not None:
        bits.append("radius pill" if r == "pill" else "radius %s %s" % (fmt(r), u))
    if c.get("height") is not None:
        bits.append("height %s %s" % (fmt(c["height"]), u))
    if c.get("padding_h") is not None:
        bits.append("horizontal padding %s %s" % (fmt(c["padding_h"]), u))
    lab = c.get("label")
    if lab:
        col = " / ".join("%s %s" % (m, lab["color"][m]) for m in modes if (lab.get("color") or {}).get(m))
        bits.append("label %s %s/%s%s" % (c.get("label", {}).get("style") or "", fmt(lab["size"]), lab["weight"],
                                          " " + col if col else ""))
    paired = ""
    if c.get("paired"):
        paired = ", %s values from a look-alike (inferred)" % (modes[1] if len(modes) > 1 else "other-mode")
    return "- %s (%s, kind inferred%s%s): %s" % (
        c["name"], c["kind"], "" if c.get("confirmed") else ", not confirmed", paired, "; ".join(bits) or NM)


def render(model) -> str:
    u = model["unit"]
    prim = model.get("primary_mode")
    modes = ([prim] if prim in model["modes"] else []) + [m for m in model["modes"] if m != prim]
    L = ["# Prompt: %s" % model["app"], "",
         "Recreate the look of %s (%s) using ONLY the tokens below, measured on screenshots by app-design-md. "
         "Do not invent values: anything marked not measured must be left as a TODO, not guessed."
         % (model["app"], model["platform_label"]), "", "Modes: %s. Units: %s." % (", ".join(modes), u), ""]
    nm = []

    L.append("## Colors")
    for c in model["colors"]:
        L.append("- %s: %s" % (c["role"], _both(c, modes)))
        for m in modes:
            if not c.get(m):
                nm.append("color %s (%s)" % (c["role"], m))
    L.append("")

    L.append("## Type")
    f = model.get("font") or {}
    if f.get("family"):
        L.append("- font: %s (%s)" % (f["family"], f.get("status") or "given"))
    else:
        L.append("- font: %s" % NM)
        nm.append("font family")
    for s in model["text_styles"]:
        L.append("- %s: %s %s, weight %s, line height %s" % (
            s["name"], fmt(s["size"]), u, s["weight"],
            "%s %s" % (fmt(s["line_height"]), u) if s["line_height"] is not None else NM))
        if s["line_height"] is None:
            nm.append("line height of %s" % s["name"])
    L.append("")

    L.append("## Spacing")
    for s in model["spacing"]:
        if s["value"] is None:
            nm.append({"nav_bar_height": "nav bar height", "tab_bar_height": "tab bar height",
                       "list_row_height": "list row height"}.get(s["key"], "spacing %s" % s["name"]))
        else:
            L.append("- %s: %s %s" % (s["name"], fmt(s["value"]), u))
    L.append("")

    have = {s["key"] for s in model["spacing"] if s["value"] is not None}
    for key, label in (("nav_bar_height", "nav bar height"), ("tab_bar_height", "tab bar height"),
                       ("list_row_height", "list row height")):
        if key not in have:
            nm.append(label)

    L.append("## Radii")
    for r in model["radii"]:
        L.append("- %s: %s %s" % (r["name"], fmt(r["value"]), u))
    if model.get("pill"):
        L.append("- pill: fully rounded")
    if not model["radii"] and not model.get("pill"):
        L.append("- %s" % NM)
        nm.append("radii")
    L.append("")

    L.append("## Components")
    for c in model["components"]:
        L.append(_comp_line(c, modes, u))
    if not model["components"]:
        L.append("- %s" % NM)
    kinds = {c["kind"] for c in model["components"]}
    for kind, label in (("button", "buttons"), ("chip", "chips"), ("text_field", "search field"), ("card", "card")):
        if kind not in kinds:
            nm.append("%s component" % label if label in ("search field", "card") else label)
    L.append("")

    L.append("## Not measured (leave as TODO)")
    seen = []
    for x in nm:
        if x not in seen:
            seen.append(x)
    L.append("- " + "; ".join(seen) if seen else "- nothing flagged")
    L.append("")
    return "\n".join(L)
