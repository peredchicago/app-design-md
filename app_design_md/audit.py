"""Audit: check the claims of any design file against what was measured (tokens.json).

Claims are extracted from Markdown / source code / CSS / JSON token files; each one is
compared to the nearest *measured* value of the same kind. Nothing is guessed: a claim of a
kind we did not measure gets the verdict "not measured".
"""
import json
import re
from pathlib import Path

import numpy as np

from .colorutil import delta_e, hex_to_rgb, rgb_to_lab

KINDS = ("color", "type", "radius", "spacing")
KIND_TITLES = {"color": "Colours", "type": "Type sizes", "radius": "Corner radii", "spacing": "Spacing and sizes"}
VERDICTS = ("differs", "not measured", "close", "match")

COLOR_MATCH, COLOR_CLOSE = 2.0, 5.0
NUM_MATCH, NUM_CLOSE = 0.5, 2.0

_KEYWORDS = {
    "type": ("font", "size", "text", "type", "title", "body", "caption", "headline"),
    "radius": ("radius", "corner", "rounded"),
    "spacing": ("padding", "margin", "spacing", "gap", "gutter", "inset", "height"),
}
_KW_RE = re.compile(r"(?<![a-z])(%s)" % "|".join(w for ws in _KEYWORDS.values() for w in ws))
_KW_KIND = {w: k for k, ws in _KEYWORDS.items() for w in ws}
_HEX_RE = re.compile(r"(?<![\w&/#])#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?!\w)")
_OX_RE = re.compile(r"(?<![\w])0[xX]([0-9a-fA-F]{8}|[0-9a-fA-F]{6})(?![\w])")
_SIZE_RE = re.compile(r"(?<![\w.#])(\d+(?:\.\d+)?)\s*(pt|px|dp|sp)\b")
_LINE_HEIGHT_RE = re.compile(r"(?i)line[-_ ]?height")
_COLOR_CTX_RE = re.compile(r"(?i)color|rgb|hex|tint|fill|background|foreground")
_HEX_FULL = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})")
_DIM_RE = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*(pt|px|dp|sp)\s*$")


class Claims(list):
    """List of claim dicts; `.unclassified` counts sizes found but not attributable to a kind."""
    unclassified = 0


class Rows(list):
    """List of audit rows; `.unclassified` is carried over from the claims."""
    unclassified = 0


# ---------------------------------------------------------------- extraction

def _norm_hex(digits):
    """-> (#RRGGBB, alpha note or None) from 3/6/8 hex digits (RRGGBBAA)."""
    d = digits.upper()
    if len(d) == 3:
        d = "".join(c * 2 for c in d)
    note = None
    if len(d) == 8:
        note = "alpha %s dropped" % d[6:]
        d = d[:6]
    return "#" + d, note


def _ctx(before):
    c = re.sub(r"[\s|`:*\-=(\[{\"',]+$", "", before)
    c = re.sub(r"^[\s|`:*\-=#>]+", "", c)
    return c[-40:].strip()


def _kw_kind(text, pos_start, pos_end, whole_line):
    """Kind of the size at [pos_start, pos_end) from the keyword nearest to it (same segment first)."""
    low = whole_line
    bounds = [0] + [m.end() for m in re.finditer(r"[,;|]", low[:pos_start])]
    seg_start = bounds[-1]
    m_end = re.search(r"[,;|]", low[pos_end:])
    seg_end = pos_end + m_end.start() if m_end else len(low)
    for lo, hi in ((seg_start, seg_end), (0, len(low))):
        best = None
        for m in _KW_RE.finditer(low, lo, hi):
            if m.start() < pos_start:
                dist = pos_start - m.end()
            else:
                dist = m.start() - pos_end
            dist = max(dist, 0)
            if best is None or dist < best[0]:
                best = (dist, _KW_KIND[m.group(1)])
        if best:
            return best[1]
    return None


def _extract_text(text):
    claims = Claims()
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        snippet = line[:120]
        for m in _HEX_RE.finditer(raw):
            value, note = _norm_hex(m.group(1))
            claims.append({"line": n, "kind": "color", "value": value, "unit": "hex",
                           "text": snippet, "context": _ctx(raw[:m.start()]), "note": note})
        if _COLOR_CTX_RE.search(raw):
            for m in _OX_RE.finditer(raw):
                d = m.group(1).upper()
                note = None
                if len(d) == 8:  # Kotlin / Android ARGB
                    if d[:2] != "FF":
                        note = "alpha %s dropped" % d[:2]
                    d = d[2:]
                claims.append({"line": n, "kind": "color", "value": "#" + d, "unit": "hex",
                               "text": snippet, "context": _ctx(raw[:m.start()]), "note": note})
        # sizes: camelCase split so that fontSize -> font Size; line-height is not a spacing
        norm = _LINE_HEIGHT_RE.sub(lambda m: " " * len(m.group()), raw)
        norm = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", norm).lower()
        for m in _SIZE_RE.finditer(norm):
            kind = _kw_kind(norm, m.start(), m.end(), norm)
            if kind is None:
                claims.unclassified += 1
                continue
            claims.append({"line": n, "kind": kind, "value": float(m.group(1)), "unit": m.group(2),
                           "text": snippet, "context": _ctx(norm[:m.start()]), "note": None})
    return claims


def _kind_from_keys(keys):
    """Kind from the last key only (bare numbers): avoids classifying 'occurrences' under 'size_pt'."""
    if not keys:
        return None
    k = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", str(keys[-1])).lower()
    k = _LINE_HEIGHT_RE.sub(" ", k)
    m = _KW_RE.search(k)
    return _KW_KIND[m.group(1)] if m else None


def _kind_from_path(keys):
    for key in reversed(keys):
        k = _kind_from_keys([key])
        if k:
            return k
    return None


def _extract_json(text, data):
    claims = Claims()
    lines = text.splitlines()
    cursor = [0]

    def locate(key, raw):
        for needle_key in (True, False):
            for i in range(cursor[0], len(lines)):
                ln = lines[i]
                if raw in ln and (not needle_key or (key is not None and '"%s"' % key in ln)):
                    cursor[0] = i
                    return i + 1, ln.strip()[:120]
        return cursor[0] + 1, (lines[cursor[0]].strip()[:120] if cursor[0] < len(lines) else "")

    def add(kind, value, unit, keys, raw, note=None):
        key = next((k for k in reversed(keys) if isinstance(k, str)), None)
        line, snippet = locate(keys[-1] if keys and isinstance(keys[-1], str) else key, raw)
        claims.append({"line": line, "kind": kind, "value": value, "unit": unit, "text": snippet,
                       "context": ".".join(str(k) for k in keys)[-60:], "note": note})

    def dim_kind(keys, dtype):
        if dtype == "fontSize":
            return "type"
        return _kind_from_path(keys)

    def walk(node, keys, dtype):
        if isinstance(node, dict):
            dtype = node.get("$type", dtype) if isinstance(node.get("$type", dtype), str) else dtype
            for k, v in node.items():
                if k == "$type" or k == "$description":
                    continue
                if k == "$value":
                    walk_value(v, keys, dtype)
                else:
                    walk(v, keys + [k], dtype)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                if isinstance(v, (dict, list)):
                    walk(v, keys + [i], dtype)
        else:
            walk_value(node, keys, dtype, bare=True)

    def walk_value(v, keys, dtype, bare=False):
        # `bare` = plain JSON value (not DTCG): only strict keyword keys are classified
        if isinstance(v, str):
            s = v.strip()
            if _HEX_FULL.fullmatch(s):
                value, note = _norm_hex(s[1:])
                add("color", value, "hex", keys, s, note)
                return
            m = _DIM_RE.match(s)
            if m:
                kind = dim_kind(keys, dtype) if not bare else _kind_from_keys(keys) or (
                    "type" if dtype == "fontSize" else None)
                if kind is None and bare:
                    kind = _kind_from_path(keys)
                if kind is None:
                    claims.unclassified += 1
                    return
                add(kind, float(m.group(1)), m.group(2), keys, s)
        elif isinstance(v, bool):
            return
        elif isinstance(v, (int, float)):
            kind = "type" if dtype == "fontSize" else (_kind_from_keys(keys) if bare else dim_kind(keys, dtype))
            if kind is None:
                return
            last = str(keys[-1]) if keys else ""
            unit = next((u for u in ("pt", "px", "dp", "sp") if last.lower().endswith("_" + u)), "")
            add(kind, float(v), unit, keys, str(v))
        elif isinstance(v, dict) and "value" in v and "unit" in v and isinstance(v["value"], (int, float)):
            kind = "type" if dtype == "fontSize" else dim_kind(keys, dtype)
            if kind is None:
                claims.unclassified += 1
                return
            add(kind, float(v["value"]), str(v["unit"]), keys, str(v["value"]))

    walk(data, [], None)
    return claims


def extract_claims(path):
    """Claims of a design file: list of {line, kind, value, unit, text, context, note}."""
    path = Path(path)
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(text)
        except ValueError:
            data = None
        if data is not None:
            return _extract_json(text, data)
    return _extract_text(text)


# ------------------------------------------------------------------ measured

def _prov(leaf):
    src = (leaf.get("sources") or [None])[0]
    first = None
    if isinstance(src, dict) and src.get("file"):
        first = "%s (%s)" % (src["file"], ",".join(str(v) for v in src.get("box", [])))
    return {"occurrences": leaf.get("occurrences"), "screens": leaf.get("screens"), "source": first}


def _is_leaf(d):
    return isinstance(d, dict) and "value" in d and "unit" in d and "status" not in d


_SKIP_KEYS = {"sources", "contrast", "screens", "weight", "weights", "line_height_pt", "raw", "chars",
              "colors", "nearest_platform_style"}


def measured_index(tokens):
    """Every measured value of tokens.json, by kind: {kind: [{value, label, prov, ...}]} plus 'unit'."""
    idx = {k: [] for k in KINDS}
    idx["unit"] = tokens.get("unit") or "px"
    from .codegen.model import _modes
    primary = _modes(tokens)[0]

    def put(kind, value, label, leaf, priority=0):
        entry = {"value": value, "label": label, "prov": _prov(leaf), "priority": priority}
        if kind == "color":
            entry["lab"] = rgb_to_lab(np.array(hex_to_rgb(value), dtype=float))
        idx[kind].append(entry)

    def leaf_kind(path, leaf):
        if leaf.get("unit") == "hex" and isinstance(leaf["value"], str) and _HEX_FULL.fullmatch(leaf["value"]):
            return "color"
        v = leaf["value"]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or leaf.get("unit") not in ("px", "pt", "dp", "sp"):
            return None
        keys = [str(p) for p in path if not isinstance(p, int)]
        if "size_pt" in keys:
            return "type"
        if "radius" in keys or "radii" in keys:
            return "radius"
        if any("thickness" in k for k in keys):
            return None
        if keys and keys[0] == "spacing":
            return "spacing"
        if keys and keys[-1] in ("height", "padding_horizontal", "padding_vertical", "padding"):
            return "spacing"
        return None

    def label_of(path, leaf, comp):
        keys = [p for p in path if not isinstance(p, int)]
        if comp is not None:
            tail = ".".join(k for k in keys if k != "components")
            head = [str(comp.get("kind", "component"))]
            if comp.get("variant") and comp["variant"] != head[0]:
                head.append(str(comp["variant"]))
            return "%s (%s) %s" % (" ".join(head), comp.get("mode", ""), tail)
        if keys[:2] == ["colors", "roles"] or (len(keys) > 1 and str(keys[1]).startswith("roles")):
            suffix = str(keys[1])[len("roles_"):] if str(keys[1]).startswith("roles_") else None
            return "%s (%s)" % (keys[-1], suffix or primary)  # bare "roles" = the primary mode
        if keys[:2] == ["typography", "scale"] and isinstance(path[2], int):
            return "%s size" % (node_at(path[:3]).get("role") or "text style %d" % path[2])
        if keys[:2] == ["typography", "other_sizes"]:
            return "other size"
        if keys and keys[0] == "spacing":
            tail = [k for k in keys[1:] if k != "value"]
            return " ".join(tail).replace("_", " ") or "spacing"
        return ".".join(str(k) for k in keys)

    def node_at(path):
        n = tokens
        for p in path:
            n = n[p]
        return n

    def walk(node, path, comp):
        if isinstance(node, dict):
            if _is_leaf(node):
                if node["value"] is None:
                    return
                kind = leaf_kind(path, node)
                if kind:
                    put(kind, node["value"].upper() if kind == "color" else float(node["value"]),
                        label_of(path, node, comp), node, 0 if comp is None else 1)
                return
            if "status" in node and "value" in node and node.get("value") is None:
                return
            for k, v in node.items():
                if k in _SKIP_KEYS:
                    continue
                walk(v, path + [k], comp)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                nxt = v if path and path[0] == "components" and len(path) == 1 else comp
                walk(v, path + [i], nxt)

    pal = ((tokens.get("colors") or {}).get("palette")) or []
    for e in pal:
        if isinstance(e, dict) and isinstance(e.get("hex"), str):
            put("color", e["hex"].upper(), "palette %s (%s)" % (e["hex"].upper(), e.get("role") or "unassigned"), e, 2)
    for key in ("colors", "typography", "spacing", "components"):
        if key == "colors":
            for k, v in (tokens.get("colors") or {}).items():
                if k != "palette":
                    walk(v, ["colors", k], None)
        else:
            walk(tokens.get(key), [key], None)
    return idx


# --------------------------------------------------------------------- audit

def _pick(cands, dists):
    best = min(range(len(cands)), key=lambda i: (round(float(dists[i]), 6), cands[i]["priority"],
                                                -(cands[i]["prov"]["occurrences"] or 0)))
    return cands[best], float(dists[best])


def audit(claims, tokens):
    """One row per distinct (kind, value): nearest measured value of the same kind and a verdict."""
    idx = measured_index(tokens)
    groups = {}
    for c in claims:
        key = (c["kind"], c["value"])
        g = groups.setdefault(key, {"kind": c["kind"], "value": c["value"], "units": [], "lines": [],
                                    "texts": [], "contexts": [], "notes": []})
        if c.get("unit") and c["unit"] not in g["units"]:
            g["units"].append(c["unit"])
        g["lines"].append(c["line"])
        g["texts"].append(c.get("text", ""))
        if c.get("context") and c["context"] not in g["contexts"]:
            g["contexts"].append(c["context"])
        if c.get("note") and c["note"] not in g["notes"]:
            g["notes"].append(c["note"])
    rows = Rows()
    rows.unclassified = getattr(claims, "unclassified", 0)
    for g in groups.values():
        g["lines"] = sorted(set(g["lines"]))
        cands = idx[g["kind"]]
        row = dict(g, nearest=None, gap=None, verdict="not measured", unit=idx["unit"])
        if cands:
            if g["kind"] == "color":
                lab = rgb_to_lab(np.array(hex_to_rgb(g["value"]), dtype=float))
                dists = delta_e(lab[None, :], np.stack([c["lab"] for c in cands]))
            else:
                dists = [abs(c["value"] - g["value"]) for c in cands]
            near, gap = _pick(cands, dists)
            lo, hi = (COLOR_MATCH, COLOR_CLOSE) if g["kind"] == "color" else (NUM_MATCH, NUM_CLOSE)
            row["nearest"] = {k: near[k] for k in ("value", "label", "prov")}
            row["gap"] = gap
            row["verdict"] = "match" if (gap < lo if g["kind"] == "color" else gap <= lo) else (
                "close" if (gap < hi if g["kind"] == "color" else gap <= hi) else "differs")
        rows.append(row)
    return rows


# -------------------------------------------------------------------- render

def _fmt_num(v):
    return ("%g" % round(v, 3))


def _prov_text(p):
    parts = []
    if p.get("occurrences") is not None:
        parts.append("%s occ" % p["occurrences"])
    if p.get("screens") is not None:
        parts.append("%s screens" % p["screens"])
    if p.get("source"):
        parts.append(p["source"])
    return " · ".join(parts) or "—"


def _cell(s):
    return str(s).replace("|", "\\|")


def render_audit_md(rows, claim_file, tokens, against_dir):
    unit = tokens.get("unit") or "px"
    counts = {v: sum(1 for r in rows if r["verdict"] == v) for v in VERDICTS}
    name = tokens.get("app") or Path(against_dir).name
    out = ["# Audit: %s against %s" % (Path(claim_file).name, name), ""]
    out.append(
        "Every claim of `%s` (%d distinct values) was compared with the values measured in `%s` "
        "(`tokens.json`). Each claim is matched to the **nearest measured value of the same kind, in any role "
        "and any mode**, so a match means the value exists among the measurements, not that the roles agree. "
        "Colours use CIEDE2000: match below 2, close from 2 to below 5, differs from 5. Sizes, radii and spacing "
        "are compared as plain numbers in the tokens' unit (%s; claims in pt, dp, sp or px are not converted): "
        "match within 0.5, close within 2, differs beyond. A kind with no measured value is reported "
        "\"not measured\", never guessed. Claims of the same kind and value are merged into one row."
        % (Path(claim_file).name, len(rows), _slash(against_dir), unit))
    out += ["", "## Summary", "", "| Verdict | Count |", "|---|---|"]
    out += ["| %s | %d |" % (v, counts[v]) for v in ("match", "close", "differs", "not measured")]
    for kind in KINDS:
        kr = [r for r in rows if r["kind"] == kind]
        if not kr:
            continue
        kr.sort(key=lambda r: (VERDICTS.index(r["verdict"]), r["lines"][0]))
        out += ["", "## %s" % KIND_TITLES[kind], "",
                "| Claim (value) | Lines | Nearest measured | Gap | Verdict | Provenance (occurrences · screens · first source) |",
                "|---|---|---|---|---|---|"]
        for r in kr:
            if kind == "color":
                claim = "`%s`" % r["value"]
            else:
                claim = "%s%s" % (_fmt_num(r["value"]), (" " + "/".join(r["units"])) if r["units"] else "")
            if r["notes"]:
                claim += " (%s)" % "; ".join(r["notes"])
            if r["contexts"]:
                claim += " — %s" % "; ".join(r["contexts"][:2])
            lines = ", ".join(str(n) for n in r["lines"])
            if r["nearest"]:
                nv = r["nearest"]["value"]
                near = ("`%s`" if kind == "color" else "%s") % (nv if kind == "color" else _fmt_num(nv))
                near += " %s" % r["nearest"]["label"]
                gap = ("ΔE %.1f" % r["gap"]) if kind == "color" else "%s %s" % (_fmt_num(r["gap"]), unit)
                prov = _prov_text(r["nearest"]["prov"])
            else:
                near = gap = prov = "—"
            verdict = "**%s**" % r["verdict"] if r["verdict"] == "differs" else r["verdict"]
            out.append("| %s | %s | %s | %s | %s | %s |" % (_cell(claim), lines, _cell(near), gap, verdict, _cell(prov)))
    out += ["", "Unclassified sizes (a number with a unit but no type, radius or spacing keyword on its line, "
                "not compared): %d." % getattr(rows, "unclassified", 0), ""]
    return "\n".join(out)


def _slash(p):
    return str(p).replace("\\", "/")


def verdict_counts(rows):
    return {v: sum(1 for r in rows if r["verdict"] == v) for v in ("match", "close", "differs", "not measured")}


def run_audit(claim_file, against_dir, out=None):
    """Read, audit and write the report. Returns (out_path, rows). Raises FileNotFoundError."""
    claim_file, against_dir = Path(claim_file), Path(against_dir)
    if not claim_file.is_file():
        raise FileNotFoundError("file not found: %s" % claim_file)
    tpath = against_dir / "tokens.json"
    if not tpath.is_file():
        raise FileNotFoundError("no tokens.json in %s" % against_dir)
    tokens = json.loads(tpath.read_text(encoding="utf-8"))
    rows = audit(extract_claims(claim_file), tokens)
    out_path = Path(out) if out else against_dir / "AUDIT.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_audit_md(rows, claim_file, tokens, against_dir), encoding="utf-8")
    return out_path, rows
