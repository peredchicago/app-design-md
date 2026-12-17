"""Neutral theme model -> Theme.kt (Jetpack Compose, Material 3). Measured values only; the rest is comments."""
import re

WEIGHTS = [(100, "Thin"), (200, "ExtraLight"), (300, "Light"), (400, "Normal"), (500, "Medium"),
           (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold"), (900, "Black")]
SLOTS = {"large_title": "headlineLarge", "title_1": "headlineMedium", "title_2": "headlineSmall",
         "title_3": "titleLarge", "headline": "titleMedium", "body": "bodyLarge", "callout": "bodyMedium",
         "subheadline": "labelLarge", "footnote": "bodySmall", "caption_1": "labelMedium",
         "caption_2": "labelSmall"}
M3 = [("primary", "accent"), ("onPrimary", "on_accent"), ("background", "background"),
      ("onBackground", "text_primary"), ("surface", "background"), ("onSurface", "text_primary"),
      ("surfaceVariant", "surface"), ("onSurfaceVariant", "text_secondary"), ("outline", "separator"),
      ("outlineVariant", "separator")]
SHAPES = ["small", "medium", "large"]


def one(s):
    return re.sub(r"\s+", " ", str(s if s is not None else "")).strip()


def fmt(v):
    v = float(v)
    return str(int(round(v))) if abs(v - round(v)) < 1e-9 else ("%.2f" % v).rstrip("0").rstrip(".")


def klit(h):
    return "Color(0xFF%s)" % str(h).lstrip("#").upper()


def weight(w):
    return "FontWeight." + min(WEIGHTS, key=lambda p: abs(p[0] - float(w)))[1]


def reason(n):
    m = re.match(r"^not measured \((.*)\)$", one(n))
    return m.group(1) if m else one(n)


def cap(s):
    return s[:1].upper() + s[1:]


def _comp_header(c):
    t = "// %s %s (inferred) · %s" % (c.get("variant") or "", c["kind"], one(c.get("note")))
    if c.get("paired"):
        t += " · dark values from a look-alike on dark screens (inferred)"
    if not c.get("confirmed"):
        t += " · observation, not confirmed"
    return t


def _pick(d, prefix, obj):
    """Compose expression choosing between light/dark members that exist."""
    L, D = d.get("light"), d.get("dark")
    if L and D:
        return "if (dark) AppComponents.%s.%sDark else AppComponents.%s.%sLight" % (obj, prefix, obj, prefix)
    return "AppComponents.%s.%s%s" % (obj, prefix, "Light" if L else "Dark")


def _components(m):
    comps = m.get("components") or []
    obs = m.get("components_observed") or []
    if not comps and not obs:
        return []
    o = ["// Components measured on the screenshots (only measured members exist; the rest are comments).",
         "object AppComponents {"]
    funcs = []
    for c in comps:
        obj = cap(c["name"])
        o.append("    " + _comp_header(c))
        o.append("    object %s {" % obj)
        i = "        "
        if c.get("height") is not None:
            o.append(i + "val height = %s.dp" % fmt(c["height"]))
        else:
            o.append(i + "// height: not measured")
        r = c.get("radius")
        if r == "pill":
            o.append(i + "val shape = RoundedCornerShape(50)")
        elif r is not None:
            o.append(i + "val shape = RoundedCornerShape(%s.dp)" % fmt(r))
        else:
            o.append(i + "// shape: corner radius not measured")
        if c.get("padding_h") is not None:
            o.append(i + "val horizontalPadding = %s.dp" % fmt(c["padding_h"]))
        else:
            o.append(i + "// horizontalPadding: %s" % reason(c.get("padding_note") or "not measured"))
        for k in ("light", "dark"):
            if c["fill"].get(k):
                o.append(i + "val container%s = %s" % (cap(k), klit(c["fill"][k])))
        b = c.get("border")
        if b:
            for k in ("light", "dark"):
                if b.get(k):
                    o.append(i + "val border%s = %s" % (cap(k), klit(b[k])))
            o.append(i + "val borderWidth = %s.dp" % fmt(b["width"]))
        lab = c.get("label")
        if lab:
            for k in ("light", "dark"):
                if (lab.get("color") or {}).get(k):
                    o.append(i + "val label%s = %s" % (cap(k), klit(lab["color"][k])))
            o.append(i + "val labelStyle = TextStyle(fontSize = %s.sp, fontWeight = %s)" % (
                fmt(lab["size"]), weight(lab["weight"])))
        else:
            o.append(i + "// label: not measured")
        o.append("    }")
        if c["kind"] == "button":
            args = ["containerColor = " + _pick(c["fill"], "container", obj)]
            if lab and lab.get("color"):
                args.append("contentColor = " + _pick(lab["color"], "label", obj))
            funcs += ["", "// Usage: Button(onClick = {}, colors = %sColors()) { Text(\"Code\") }" % obj,
                      "@Composable",
                      "fun %sColors(dark: Boolean = isSystemInDarkTheme()) = ButtonDefaults.buttonColors(" % obj]
            funcs += ["    %s%s" % (a, "," if j < len(args) - 1 else "") for j, a in enumerate(args)]
            funcs.append(")")
    for t in obs:
        o.append("    // observed, not confirmed: %s" % one(t))
    o += ["}"] + funcs + [""]
    return o


def _shadows(m):
    sh = m.get("shadows") or []
    if not sh:
        return ["// Shadows: %s" % reason(m.get("shadows_missing") or "not measured"), ""]
    o = ["// Shadows (measured CSS box-shadow model). Modifier.shadow(elevation) uses Material's key+ambient "
         "light model, not a CSS Gaussian: no elevation reproduces these values. Closest: Modifier.dropShadow "
         "(Compose 1.9+) with these values; check its radius convention against a render.",
         "data class ShadowToken(val blur: Dp, val spread: Dp, val offsetX: Dp, val offsetY: Dp, val color: Color)",
         "object AppShadows {"]
    for s in sh:
        cap_name = cap(s["name"])
        if not s["complete"]:
            o.append("    // %s: not applied, incomplete. Measured: %s. %s" % (
                cap_name, s["parts"], one(s["reasons"])))
            continue
        a = int(round(min(1.0, max(0.0, s["opacity"])) * 255))
        o.append("    val %s = ShadowToken(%s.dp, %s.dp, %s.dp, %s.dp, Color(0x%02X%s)) // %s" % (
            cap_name, fmt(s["blur"]), fmt(s["spread"]), fmt(s["x"]), fmt(s["y"]), a,
            s["color"].lstrip("#").upper(), one(s["note"])))
    return o + ["}", ""]


def render(m):
    slug = re.sub(r"[^a-z0-9]", "", m["app"].lower()) or "app"
    o = ["// Generated by %s from tokens.json — %s (%s)." % (m["generator"], m["app"], m["platform_label"]),
         "// Every number below was measured on the screenshots (provenance in the comment next to it). "
         "Role names are inferred.",
         "// Unmeasured values are comments, never numbers.",
         "// Font family: %s (%s): %s. Not embedded: system font used." % (
             m["font"].get("family") or "not identified", m["font"].get("status") or "unknown",
             one(m["font"].get("reason")) or "no reason recorded")]
    if m.get("unit") == "px":
        o.append("// Units: CSS px from a mobile website capture (1 CSS px = 1 pt/dp).")
    o += ["", "package %s.theme" % slug, "",
          "import androidx.compose.foundation.isSystemInDarkTheme",
          "import androidx.compose.foundation.shape.RoundedCornerShape",
          "import androidx.compose.material3.*",
          "import androidx.compose.runtime.Composable",
          "import androidx.compose.ui.graphics.Color",
          "import androidx.compose.ui.text.TextStyle",
          "import androidx.compose.ui.text.font.FontWeight",
          "import androidx.compose.ui.unit.Dp",
          "import androidx.compose.ui.unit.dp",
          "import androidx.compose.ui.unit.sp", ""]
    modes = [k for k in ("light", "dark") if k in m["modes"]]
    # ---- raw colours
    o.append("object AppColors {")
    byrole = {}
    for c in m["colors"]:
        why = []
        for k in ("light", "dark"):
            if c.get(k):
                byrole[(c["role"], k)] = "AppColors.%s%s" % (c["name"], cap(k))
                o.append("    val %s%s = %s // %s" % (c["name"], cap(k), klit(c[k]), one(c.get("note_" + k))))
            else:
                r = reason(c.get("note_" + k)) if k in c else (
                    "not found on %s screens" % k if k in modes else "no %s screen" % k)
                if r not in why:
                    why.append(r)
        if not c.get("light") and not c.get("dark"):
            o.append("    // %s: not measured (%s)" % (c["name"], "; ".join(why) or "no screen analysed"))
        elif why:
            o.append("    // %s: %s value not measured (%s)" % (
                c["name"], "dark" if c.get("light") else "light", "; ".join(why)))
    for e in m["extra_colors"]:
        o.append("    val %s = %s // %s screens only · %s" % (e["name"], klit(e["hex"]), e["mode"], one(e.get("note"))))
    o += ["}", ""]
    # ---- Material 3 schemes
    o += ["// Material 3 mapping (naming convention, inferred): primary<-accent, onPrimary<-on_accent,",
          "// background/surface<-background, onBackground/onSurface<-text_primary, surfaceVariant<-surface,",
          "// onSurfaceVariant<-text_secondary, outline/outlineVariant<-separator.",
          "// Slots not measured stay at the Material 3 defaults and are listed below each scheme."]
    for k in modes:
        fn = "lightColorScheme" if k == "light" else "darkColorScheme"
        used = [(slot, role) for slot, role in M3 if (role, k) in byrole]
        left = [slot for slot, role in M3 if (role, k) not in byrole]
        o.append("val %sColors = %s(" % (cap(k), fn))
        for slot, role in used:
            o.append("    %s = %s," % (slot, byrole[(role, k)]))
        o.append(")")
        if left:
            o.append("// %s: Material 3 defaults for %s (not measured)" % (k, ", ".join(left)))
        o.append("")
    # ---- typography
    o += ["// Type roles -> Material 3 slots (naming convention, not a measurement): " +
          ", ".join("%s->%s" % kv for kv in SLOTS.items()) + "."]
    o.append("val AppTypography = Typography(")
    for t in m["text_styles"]:
        slot = SLOTS.get(t["role"])
        if not slot:
            o.append("    // %s: no Material 3 slot for role %s" % (t["name"], t["role"]))
            continue
        args = ["fontSize = %s.sp" % fmt(t["size"]), "fontWeight = %s" % weight(t["weight"])]
        if t.get("line_height") is not None:
            args.append("lineHeight = %s.sp" % fmt(t["line_height"]))
        o.append("    %s = TextStyle(%s), // %s · %s" % (slot, ", ".join(args), t["name"], one(t.get("note"))))
        if t.get("line_height") is None:
            o.append("    // %s lineHeight: %s" % (slot, reason(t.get("line_height_note") or "not measured")))
    for s in m.get("text_styles_skipped") or []:
        o.append("    // skipped: %s" % one(s))
    o += [")", ""]
    # ---- shapes
    o.append("val AppShapes = Shapes(")
    for i, r in enumerate(m["radii"]):
        if i < len(SHAPES):
            o.append("    %s = RoundedCornerShape(%s.dp), // %s · %s" % (
                SHAPES[i], fmt(r["value"]), r["name"], one(r.get("note"))))
        else:
            o.append("    // %s: %s dp, no free Material 3 slot · %s" % (r["name"], fmt(r["value"]), one(r.get("note"))))
    if m.get("pill"):
        o.append("    // pill: RoundedCornerShape(50) / CircleShape — %s" % one(m["pill"].get("note")))
    for r in m.get("radii_observed") or []:
        o.append("    // observed, not confirmed: %s" % one(r))
    o += [")", ""]
    # ---- dimens
    o.append("object Dimens {")
    for s in m["spacing"]:
        if s.get("value") is not None:
            o.append("    val %s = %s.dp // %s" % (s["name"], fmt(s["value"]), one(s.get("note"))))
        else:
            o.append("    // %s: %s" % (s["name"], one(s.get("note")) or "not measured"))
    o += ["}", ""]
    o += _shadows(m)
    o += _components(m)
    # ---- theme
    o += ["@Composable",
          "fun AppTheme(darkTheme: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {"]
    if len(modes) == 2:
        scheme = "if (darkTheme) DarkColors else LightColors"
    elif modes:
        o.append("    // only %s screens were measured: no %s scheme" % (
            modes[0], "dark" if modes[0] == "light" else "light"))
        scheme = "%sColors" % cap(modes[0])
    else:
        scheme = None
    o.append("    MaterialTheme(")
    if scheme:
        o.append("        colorScheme = %s," % scheme)
    o += ["        typography = AppTypography,", "        shapes = AppShapes,", "        content = content", "    )", "}"]
    return "\n".join(o) + "\n"
