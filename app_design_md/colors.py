"""Palette, color roles and provenance."""
import numpy as np

from .colorutil import hex_to_rgb, rgb_to_hex, rgb_to_lab
from .measure import measured, not_measured, source
from .colorutil import delta_e
from .regions import is_jpeg, segment
from .typography import status_lines

CHROMA_MIN = 20.0       # C* above this = chromatic
NEUTRAL_MAX = 8.0       # C* below this = neutral
SURFACE_MIN_SHARE = 0.01
CANVAS_CONTRAST_MAX = 1.5  # text bg vs screen bg: above this the text is not on canvas/card
EDGE_STRIP_PT = 2       # x scale: a region touching the image edge thinner than this is a strip
SMALL_SHAPE_PT = 44     # x scale: logos, icons, avatars are no larger than this
NEAR_DUPLICATE_DE = 2.0  # DeltaE2000 under which a non-solid color is absorbed by a stronger one


def _chroma(rgb):
    lab = rgb_to_lab(np.array(rgb, dtype=np.float64))
    return float(np.hypot(lab[1], lab[2]))


def _luminance(rgb):
    a = np.array(rgb, dtype=np.float64) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    return float(0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2])


def _contrast(rgb1, rgb2):
    l1, l2 = _luminance(rgb1), _luminance(rgb2)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


INK_MERGE = 6  # max RGB channel difference under which two text inks are one color

class _Obs:
    """One observation of a color: a region, a hairline, a text ink or a background."""
    __slots__ = ("rgb", "kind", "area", "screen", "box", "chars", "weight", "sharp", "on")

    def __init__(self, rgb, kind, area, screen, box, chars=0, weight=0.0, sharp=False, on=None):
        self.rgb, self.kind, self.area, self.screen, self.box = rgb, kind, area, screen, box
        self.chars, self.weight, self.sharp = chars, weight, sharp
        self.on = on  # ink only: rgb of the background the text sits on


class _Group:
    def __init__(self, obs):
        self.rgb = obs.rgb
        self.obs = [obs]

    @property
    def hex(self):
        return rgb_to_hex(self.rgb)

    def of(self, kind):
        return [o for o in self.obs if o.kind == kind]

    @property
    def area(self):
        return sum(o.area for o in self.obs if o.kind in ("region", "hairline"))

    @property
    def screens(self):
        return {o.screen for o in self.obs}

    @property
    def chars(self):
        return sum(o.chars for o in self.obs)

    @property
    def ink_weight(self):
        return sum(o.weight for o in self.obs)

    def ink_weight_on(self, pred):
        """Ink weight of the text lines whose own background satisfies pred(rgb)."""
        return sum(o.weight for o in self.obs if o.kind == "ink" and o.on is not None and pred(o.on))


def _merge_groups(observations, merge):
    """Greedy merge (RGB, max channel), seeds taken by decreasing area then characters."""
    obs = sorted(observations, key=lambda o: (-o.area, -o.chars))
    groups = []
    for o in obs:
        for g in groups:
            # anti-aliased small text shifts the measured ink by a few levels: merge inks wider
            # (only ink-to-ink: an ink must not be absorbed by a nearby flat region color)
            tol = max(merge, INK_MERGE) if (o.kind == "ink" and g.obs[0].kind == "ink") else merge
            if max(abs(a - b) for a, b in zip(o.rgb, g.rgb)) <= tol:
                g.obs.append(o)
                break
        else:
            groups.append(_Group(o))
    return groups


def _sources(group, ink_first=False):
    if ink_first:  # text roles: point at the text lines, not at a same-colored surface
        ordered = sorted(group.obs, key=lambda o: (o.kind != "ink", -o.chars))
    else:
        ordered = sorted(group.obs, key=lambda o: (o.kind not in ("region", "hairline"), -o.area, -o.chars))
    out = []
    for o in ordered:
        if o.box is None:
            continue
        out.append(source(o.screen, *o.box))
        if len(out) >= 8:
            break
    return out


def _analyze_mode(screens, segs, lines_by_screen, merge, total_px, mode):
    obs = []
    bg_obs = []
    scale_of = {sc.file: float(sc.scale) for sc in screens}
    for sc in screens:
        seg = segs[sc.file]
        scale = float(sc.scale)
        img_h, img_w = sc.rgb.shape[:2]
        strips = []
        for r in seg.regions:
            if r.gradient or r.busy:
                continue
            x, y, w, h = r.box
            if (x <= 0 or y <= 0 or x + w >= img_w or y + h >= img_h) and min(w, h) < EDGE_STRIP_PT * scale:
                strips.append(r.rgb)  # thin strip along the image edge: capture border, not a design color
                continue
            sharp = r.fill >= 0.6 and min(w, h) >= 4 * scale
            obs.append(_Obs(r.rgb, "region", r.area, sc.file, r.box, sharp=sharp))
        for h in seg.hairlines:
            hc = hex_to_rgb(h.hex)
            if any(max(abs(a - b) for a, b in zip(hc, c)) <= merge for c in strips):
                continue  # same colour as this screen's capture border strip
            obs.append(_Obs(hex_to_rgb(h.hex), "hairline", (h.x1 - h.x0) * h.thickness, sc.file,
                            (h.x0, h.y, h.x1 - h.x0, h.thickness)))
        bg_obs.append((hex_to_rgb(seg.background), sc))
        sc_lines = (lines_by_screen or {}).get(sc.file, []) or []
        sys_ui = {id(l) for l in status_lines(sc_lines, sc.scale)}  # system status bar, not the app
        for ln in sc_lines:
            if id(ln) in sys_ui:
                continue
            chars = len((ln.text or "").replace(" ", ""))
            if chars == 0 or not ln.fg:
                continue
            size = max(float(getattr(ln, "size_pt", 0) or 0), 1.0)
            x, y, w, h = (int(v) for v in ln.box)
            obs.append(_Obs(hex_to_rgb(ln.fg), "ink", 0, sc.file, (x, y, w, h), chars=chars,
                            weight=chars * size * size,
                            on=hex_to_rgb(ln.bg) if getattr(ln, "bg", None) else None))

    groups = _merge_groups(obs, merge)

    # background: majority of the per-screen backgrounds
    bg_groups = _merge_groups([_Obs(c, "bg", 0, s.file, None, chars=0) for c, s in bg_obs], merge)
    bg_rgb = max(bg_groups, key=lambda g: len(g.obs)).rgb
    bg_group = None
    for g in groups:
        if max(abs(a - b) for a, b in zip(g.rgb, bg_rgb)) <= merge and g.of("region"):
            bg_group = g
            break
    if bg_group is None:
        sc0 = bg_obs[0][1]
        bg_group = _Group(_Obs(bg_rgb, "region", 0, sc0.file, (0, 0, 1, 1)))
        groups.append(bg_group)
    bg_rgb = bg_group.rgb

    # drop chromatic groups that are not credible brand colors
    kept = []
    for g in groups:
        if g is not bg_group and _chroma(g.rgb) > CHROMA_MIN:
            regs = g.of("region")
            credible = (len(g.screens) >= 2 and (regs or g.of("ink"))) or any(o.sharp for o in regs) \
                or bool(g.of("ink"))
            if not credible:
                continue
        if not (g.of("region") or g.of("hairline") or g.of("ink")):
            continue
        kept.append(g)
    groups = kept

    # small isolated blobs (logos, icons, avatars): no ink, no hairline, only small regions
    for g in groups:
        regs = g.of("region")
        g.small_shapes_only = bool(
            g is not bg_group and regs and not g.of("ink") and not g.of("hairline")
            and all(max(o.box[2], o.box[3]) <= SMALL_SHAPE_PT * scale_of[o.screen] for o in regs))

    for g in groups:
        g.share = g.area / float(total_px)
    # confidence needs the share
    def conf(g):
        has_shape = bool(g.of("region") or g.of("hairline"))
        n = len(g.screens)
        if has_shape:
            return 0.9 if (n >= 2 or g.share >= 0.05) else 0.7
        return 0.7 if n >= 2 else 0.5

    roles = {}
    entry_role = {}

    def put(role, g):
        roles[role] = g
        entry_role.setdefault(id(g), role)

    put("background", bg_group)

    # surfaces: neutral, different from the background
    surf = [g for g in groups if g is not bg_group and not g.small_shapes_only
            and _chroma(g.rgb) < NEUTRAL_MAX
            and g.share >= SURFACE_MIN_SHARE
            and max(abs(a - b) for a, b in zip(g.rgb, bg_rgb)) > merge]
    surf.sort(key=lambda g: -g.share)
    for name, g in zip(("surface", "surface_2", "surface_3"), surf):
        put(name, g)

    # accent
    chroma_groups = [g for g in groups if g is not bg_group and _chroma(g.rgb) > CHROMA_MIN]
    chroma_groups.sort(key=lambda g: (-len(g.screens), -(g.share + 0.0005 * g.chars)))
    if chroma_groups:
        put("accent", chroma_groups[0])

    # separator: most frequent hairline color
    hair = [(g, len(g.of("hairline"))) for g in groups if g.of("hairline")]
    if hair:
        put("separator", max(hair, key=lambda t: t[1])[0])

    # text roles
    if lines_by_screen:
        # only text sitting on a neutral background (canvas, cards) defines text roles;
        # labels on colored buttons are reported as on_accent instead
        # ...and only when that background is the screen background or a card of the same
        # family (WCAG contrast < 1.5 with it): white text on a black banner in a light
        # screen is not one of the screen's text colors
        def on_neutral(rgb):
            return _chroma(rgb) < NEUTRAL_MAX and _contrast(rgb, bg_rgb) < CANVAS_CONTRAST_MAX
        cand = [g for g in groups if g.ink_weight_on(on_neutral) > 0 and _chroma(g.rgb) <= CHROMA_MIN]
        bands = {"text_primary": lambda c: c >= 7,
                 "text_secondary": lambda c: 2 <= c < 7,
                 "text_tertiary": lambda c: c < 2}
        for role, test in bands.items():
            pool = [g for g in cand if test(_contrast(g.rgb, bg_rgb))]
            if pool:
                put(role, max(pool, key=lambda g: g.ink_weight_on(on_neutral)))
        acc = roles.get("accent")
        if acc is not None:
            def on_acc(rgb):
                return max(abs(a - b) for a, b in zip(rgb, acc.rgb)) <= 3 * INK_MERGE
            pool = [g for g in groups if g is not acc and g.ink_weight_on(on_acc) > 0]
            if pool:
                roles["on_accent"] = max(pool, key=lambda g: g.ink_weight_on(on_acc))

    role_names = ["background", "surface", "surface_2", "surface_3", "accent", "separator",
                  "text_primary", "text_secondary", "text_tertiary", "on_accent"]
    out_roles = {}
    for role in role_names:
        g = roles.get(role)
        if g is None:
            if (role.startswith("text_") or role == "on_accent") and not lines_by_screen:
                continue
            if role in ("surface_2", "surface_3"):
                continue
            reason = {"accent": "no chromatic color seen on 2 screens or as a sharp shape",
                      "separator": "no hairline found",
                      "on_accent": "no text found on the accent color",
                      "surface": "no neutral surface color above 1% of the pixels"}.get(
                          role, "no text of this contrast found" if role.startswith("text_")
                          else "not found")
            out_roles[role] = not_measured(reason)
            continue
        is_text = role.startswith("text_") or role == "on_accent"
        if is_text:
            n_occ = len(g.of("ink"))
            out_roles[role] = measured(g.hex, "hex", _sources(g, ink_first=True), n_occ,
                                       len({o.screen for o in g.of("ink")}), conf(g), role=role)
            continue
        n_occ = len(g.of("region")) + len(g.of("hairline")) or len(g.of("ink"))
        out_roles[role] = measured(g.hex, "hex", _sources(g), n_occ, len(g.screens), conf(g),
                                   role=role)

    def n_occ_of(g):
        return len(g.of("region")) + len(g.of("hairline")) or len(g.of("ink"))

    # near-duplicate merge (palette only): a non-solid color within DeltaE2000 < 2 of a color with
    # more evidence is absorbed; roles (solid) are never merged away
    role_ids = {id(g) for g in roles.values()} | set(entry_role)

    def solid(g):
        return (id(g) in role_ids or g.share >= SURFACE_MIN_SHARE
                or len({o.screen for o in g.of("region") if o.sharp}) >= 2)

    def evidence(g):
        return (solid(g), n_occ_of(g), g.share)

    labs = {id(g): rgb_to_lab(np.array(g.rgb, dtype=np.float64)) for g in groups}
    into = {}
    for g in groups:
        if solid(g):
            continue
        best = None
        for o in groups:
            if o is g or evidence(o) <= evidence(g):
                continue
            d = float(delta_e(labs[id(g)], labs[id(o)]))
            if d < NEAR_DUPLICATE_DE and (best is None or d < best[0]):
                best = (d, o)
        if best is not None:
            into[id(g)] = best[1]
    absorbed = {}
    for g in groups:
        if id(g) in into:
            t = into[id(g)]
            while id(t) in into:
                t = into[id(t)]
            absorbed.setdefault(id(t), []).append(g)

    palette = []
    for g in sorted(groups, key=lambda g: -g.share):
        if id(g) in into:
            continue
        role = entry_role.get(id(g))
        if role is None:
            if g.small_shapes_only:
                role = "icon"
            else:
                role = "chromatic" if _chroma(g.rgb) > CHROMA_MIN else "other"
        entry = {"hex": g.hex, "role": role, "area_share": round(g.share, 4),
                 "screens": len(g.screens), "occurrences": n_occ_of(g),
                 "confidence": round(conf(g), 2), "sources": _sources(g), "mode": mode}
        if g.small_shapes_only:
            entry["small_shapes_only"] = True
        if id(g) in absorbed:
            entry["merged"] = [{"hex": m.hex, "occurrences": n_occ_of(m),
                                "area_share": round(m.share, 4)} for m in absorbed[id(g)]]
        palette.append(entry)
    return palette, out_roles


def analyze_colors(screens, lines_by_screen=None) -> dict:
    screens = list(screens)
    if not screens:
        return {"palette": [], "roles": {"background": not_measured("no screens")}}
    segs = {sc.file: segment(sc) for sc in screens}
    merge = 5 if any(is_jpeg(sc) for sc in screens) else 2
    total_px = sum(int(sc.rgb.shape[0]) * int(sc.rgb.shape[1]) for sc in screens)

    by_mode = {"light": [], "dark": []}
    for sc in screens:
        by_mode[segs[sc.file].mode].append(sc)
    present = [m for m in ("light", "dark") if by_mode[m]]
    major = max(present, key=lambda m: (len(by_mode[m]), m == "light"))

    result = {}
    palettes = {}
    for m in present:
        palettes[m] = _analyze_mode(by_mode[m], segs, lines_by_screen, merge, total_px, m)
    palette, roles = palettes[major]
    result["palette"] = list(palette)
    result["roles"] = roles
    for m in present:
        if m != major:
            result["palette"].extend(palettes[m][0])
            result["roles_" + m] = palettes[m][1]
    return result


# ---------------------------------------------------------------- WCAG contrast of text

def _hex_clusters(chars_by_hex, tol=INK_MERGE):
    """hex -> representative hex (the most-characters hex of each group of near colours)."""
    rep = {}
    centres = []
    for hx, _ in sorted(chars_by_hex.items(), key=lambda kv: (-kv[1], kv[0])):
        rgb = hex_to_rgb(hx)
        for c, crgb in centres:
            if max(abs(a - b) for a, b in zip(rgb, crgb)) <= tol:
                rep[hx] = c
                break
        else:
            centres.append((hx, rgb))
            rep[hx] = hx
    return rep


def _is_large(size_pt, weight):
    # WCAG "large" = 18 typographic pt or 14 pt bold = 24 / 18.67 CSS px; our sizes are CSS px / iOS pt
    return size_pt >= 24.0 or (size_pt >= 18.66 and (weight or 0) >= 700)


def contrast_pairs(screens, lines_by_screen) -> list:
    """WCAG 2.x contrast of every (text colour, background colour) pair seen on UI text lines."""
    by_mode = {}
    for sc in screens:
        mode = segment(sc).mode
        sc_lines = (lines_by_screen or {}).get(sc.file, []) or []
        sys_ui = {id(l) for l in status_lines(sc_lines, sc.scale)}  # system status bar, not the app
        for ln in sc_lines:
            if id(ln) in sys_ui:
                continue
            fg, bg = getattr(ln, "fg", None), getattr(ln, "bg", None)
            if not fg or not bg:
                continue
            by_mode.setdefault(mode, []).append((ln, fg.upper(), bg.upper()))
    out = []
    for mode, items in by_mode.items():
        n_fg, n_bg = {}, {}
        for ln, fg, bg in items:
            n = len(ln.text.strip())
            n_fg[fg] = n_fg.get(fg, 0) + n
            n_bg[bg] = n_bg.get(bg, 0) + n
        rf, rb = _hex_clusters(n_fg), _hex_clusters(n_bg)
        groups = {}
        for ln, fg, bg in items:
            groups.setdefault((rf[fg], rb[bg]), []).append(ln)
        for (fg, bg), lns in groups.items():
            large = all(_is_large(float(l.size_pt), l.weight) for l in lns)
            ratio = round(float(_contrast(hex_to_rgb(fg), hex_to_rgb(bg))), 2)
            out.append({
                "fg": fg, "bg": bg, "mode": mode, "ratio": ratio,
                "occurrences": len(lns),
                "chars": sum(len(l.text.strip()) for l in lns),
                "min_size_pt": round(min(float(l.size_pt) for l in lns), 1),
                "large_text": bool(large),
                "aa": "pass" if ratio >= (3.0 if large else 4.5) else "fail",
                "aaa": "pass" if ratio >= (4.5 if large else 7.0) else "fail",
                "sources": [source(l.file, *l.box) for l in lns[:4]],
            })
    out.sort(key=lambda p: (-p["chars"], -p["occurrences"], p["fg"], p["bg"]))
    return out
