"""Bench: compare the GitHub example's measured tokens to Primer's official tokens.

Usage: .venv/Scripts/python scripts/bench_primer.py [--out docs/BENCH.md]
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app_design_md.colorutil import delta_e, hex_to_rgb, rgb_to_lab  # noqa: E402

PRIMER = ROOT / "bench" / "primer"
TOKENS = ROOT / "examples" / "github" / "tokens.json"
DE_TOL = 2.0
PX_TOL = 1.0
THICK_TOL = 0.5
NOT_BENCH = "not benchmarked"

COLOUR_ROWS = [
    ("fgColor-default", "text_primary"),
    ("fgColor-muted", "text_secondary"),
    ("fgColor-accent", "accent"),
    ("bgColor-default", "background"),
    ("bgColor-muted", "surface"),
    ("borderColor-default", "separator"),
]

_DECL = re.compile(r"^\s*--([A-Za-z0-9_-]+)\s*:\s*(.*?)\s*;")
_VAR = re.compile(r"^var\(--([A-Za-z0-9_-]+)\)$")
_HEX = re.compile(r"^#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?$")


def parse_css(text):
    """Parse `--name: value; /** comment */` lines into a dict {name: value}."""
    out = {}
    for line in text.splitlines():
        line = re.sub(r"/\*.*?\*/", "", line)
        m = _DECL.match(line)
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def parse_colour_file(path):
    """First block only: from line 6 up to the line before the @media block."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    end = len(lines)
    for i, ln in enumerate(lines):
        if ln.startswith("@media (prefers-color-scheme"):
            end = i
            break
    return parse_css("\n".join(lines[5:end]))


def resolve(name, *scopes, depth=5):
    """Resolve a token to a literal, following var() references. None if unresolved."""
    merged = {}
    for s in reversed(scopes):
        merged.update(s)
    val = merged.get(name)
    for _ in range(depth):
        if val is None:
            return None
        m = _VAR.match(val)
        if not m:
            return val
        val = merged.get(m.group(1))
    return None


def to_px(val):
    m = re.fullmatch(r"(-?[0-9.]+)(rem|px)", val or "")
    if not m:
        return None
    return float(m.group(1)) * (16 if m.group(2) == "rem" else 1)


def de(a, b):
    return float(delta_e(rgb_to_lab(hex_to_rgb(a)), rgb_to_lab(hex_to_rgb(b))))


def _role_hex(entry):
    if isinstance(entry, dict) and entry.get("value"):
        return entry["value"], None
    reason = "role absent from tokens.json"
    if isinstance(entry, dict):
        reason = entry.get("reason") or entry.get("status") or reason
    return None, reason


def nearest(palette, mode, primer_hex):
    best = None
    for p in palette:
        if p.get("mode") != mode:
            continue
        cands = [(p["hex"], p.get("role"))] + [(m["hex"], p.get("role")) for m in p.get("merged", [])]
        for hx, role in cands:
            d = de(primer_hex, hx)
            if best is None or d < best[0]:
                best = (d, hx, role)
    return best


def colour_rows(tokens, primer_vars, mode, roles):
    rows = []
    palette = tokens["colors"]["palette"]
    for tok, role in COLOUR_ROWS:
        val = primer_vars.get(tok)
        if val is None or not _HEX.match(val):
            rows.append(dict(token=tok, primer="not in local files", role=role, measured="-",
                             de=None, verdict="FAIL", note="Primer token not in local files", near="-"))
            continue
        phex = val[:7].upper()
        mhex, reason = _role_hex((roles or {}).get(role))
        near = nearest(palette, mode, phex)
        near_s = "-" if near is None else "%s (%s) dE %.2f" % (near[1], near[2], near[0])
        if mhex is None:
            rows.append(dict(token=tok, primer=phex, role=role, measured="not measured: " + reason,
                             de=None, verdict="FAIL", note="not measured", near=near_s))
            continue
        d = de(phex, mhex)
        note = ""
        if d >= DE_TOL:  # say which Primer token the measured colour is, if any (fact, not excuse)
            same = sorted(n for n, v in primer_vars.items() if n.startswith(("bgColor-", "fgColor-", "borderColor-"))
                          and isinstance(v, str) and _HEX.match(v) and de(v[:7], mhex) < DE_TOL)
            if same:
                note = "measured hex is Primer --%s" % ", --".join(same[:2])
        rows.append(dict(token=tok, primer=phex, role=role, measured=mhex.upper(), de=d,
                         verdict="PASS" if d < DE_TOL else "FAIL", note=note, near=near_s))
    return rows


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def colour_table(rows):
    body = []
    for r in rows:
        verdict = r["verdict"] + (" (%s)" % r["note"] if r["note"] else "")
        body.append([r["token"], r["primer"], r["role"], r["measured"],
                     "-" if r["de"] is None else "%.2f" % r["de"], verdict, r["near"]])
    return md_table(["Primer token", "Primer hex", "Measured role", "Measured hex", "dE2000",
                     "Verdict", "Nearest measured colour of that mode"], body)


def spacing_rows(tokens, scale_px, primer_vars):
    sp = tokens["spacing"]
    rows, skipped = [], []
    for key in ("margin_horizontal", "card_padding", "gutter", "stack_gap", "list_row_height"):
        e = sp.get(key) or {}
        v = e.get("value")
        if v is None:
            skipped.append((key, e.get("reason") or e.get("status") or "not measured"))
            continue
        if not scale_px:
            skipped.append((key, "size.css has no --base-size-* values"))
            continue
        name, px = min(scale_px.items(), key=lambda kv: abs(kv[1] - v))
        gap = v - px
        rows.append([key, "%g px" % v, "base-size-%s = %g px" % (name, px), "%+.2f px" % gap,
                     "PASS" if abs(gap) <= PX_TOL else "FAIL"])
    e = sp.get("separator_thickness") or {}
    bw = to_px(resolve("borderWidth-default", primer_vars))
    if e.get("value") is None or bw is None:
        skipped.append(("separator_thickness", e.get("reason") or "Primer borderWidth-default unresolved"))
    else:
        gap = e["value"] - bw
        rows.append(["separator_thickness (tolerance 0.5 px)", "%g px" % e["value"],
                     "borderWidth-default = %g px" % bw, "%+.2f px" % gap,
                     "PASS" if abs(gap) <= THICK_TOL else "FAIL"])
    return rows, skipped


def scale_size(tokens, role):
    for s in tokens["typography"]["scale"]:
        if s.get("role") == role:
            return s["size_pt"]["value"]
    return None


def not_benchmarked(tokens, primer_vars, skipped_spacing):
    rows = []
    unresolved = "the --base-text-size-* primitives are not in bench/primer"
    for label, tok, role in (("body size (text-body-size-medium)", "text-body-size-medium", "body"),
                             ("small size (text-body-size-small)", "text-body-size-small", "subheadline"),
                             ("caption size (text-caption-size)", "text-caption-size", "footnote")):
        m = scale_size(tokens, role)
        info = ("measured %s px (typography.scale role %s), information only" % (m, role)
                if m is not None else "no measured value")
        px = to_px(resolve(tok, primer_vars))
        if px is None:
            rows.append([label, NOT_BENCH + ": " + unresolved, info, NOT_BENCH])
        else:
            rows.append([label, NOT_BENCH + ": resolves to %g px but no comparison is wired" % px, info, NOT_BENCH])
    radii = [r["value"] for r in tokens["spacing"].get("radii", []) if isinstance(r.get("value"), (int, float))]
    has_radius = any("radius" in k.lower() for k in primer_vars)
    reason = NOT_BENCH + ("" if has_radius else ": no radius token exists in the local Primer files")
    rows.append(["border radius", reason,
                 "measured radii %s px (information only)" % ", ".join("%g" % r for r in radii), NOT_BENCH])
    for key, why in skipped_spacing:
        rows.append([key, NOT_BENCH + ": " + why, "-", NOT_BENCH])
    return rows


def primary_mode(tokens):
    scr = tokens.get("screens") or []
    return scr[0].get("mode", "light") if scr else "light"


def resolve_all(colour_vars, others):
    out = dict(colour_vars)
    for k in list(out):
        r = resolve(k, colour_vars, *others)
        if r is not None:
            out[k] = r
    return out


def generate(out_path):
    tokens = json.loads(TOKENS.read_text(encoding="utf-8"))
    light = parse_colour_file(PRIMER / "light.css")
    dark = parse_colour_file(PRIMER / "dark.css")
    border = parse_css((PRIMER / "border.css").read_text(encoding="utf-8"))
    typo = parse_css((PRIMER / "typography.css").read_text(encoding="utf-8"))
    size = parse_css((PRIMER / "size.css").read_text(encoding="utf-8"))
    others = [border, typo, size]
    scale = {}
    for k, v in size.items():
        m = re.fullmatch(r"base-size-(\d+)", k)
        px = to_px(v)
        if m and px is not None:
            scale[m.group(1)] = px

    prim = primary_mode(tokens)
    other = "dark" if prim == "light" else "light"
    roles = {prim: tokens["colors"].get("roles"), other: tokens["colors"].get("roles_" + other)}
    lrows = colour_rows(tokens, resolve_all(light, others), "light", roles["light"])
    drows = colour_rows(tokens, resolve_all(dark, others), "dark", roles["dark"])
    prim_vars = {}
    for d in others:
        prim_vars.update(d)
    srows, skipped = spacing_rows(tokens, scale, prim_vars)
    nb = not_benchmarked(tokens, prim_vars, skipped)

    allc = lrows + drows
    summary = "Colours: %d/%d PASS · Spacing: %d/%d PASS · Not benchmarked: %d" % (
        sum(r["verdict"] == "PASS" for r in allc), len(allc),
        sum(r[-1] == "PASS" for r in srows), len(srows), len(nb))

    doc = [
        "# Bench: GitHub example vs Primer (official tokens)", "",
        "This compares what the analyzer measured on the GitHub example (examples/github/tokens.json) "
        "with GitHub's official Primer tokens stored in bench/primer. The screenshots are the public "
        "mobile website captured in iPhone emulation (platform web, units CSS px). Tolerances: "
        "dE2000 < 2 for colours, within 1 px for spacing (0.5 px for border thickness).", "",
        summary, "",
        "## Colours (light)", "", colour_table(lrows), "",
        "## Colours (dark)", "", colour_table(drows), "",
        "## Spacing & border", "",
        md_table(["Measured token", "Measured", "Nearest Primer size", "Gap", "Verdict"], srows), "",
        "## Not benchmarked", "",
        md_table(["Item", "Reason", "Measured (information only)", "Verdict"], nb), "",
        "Generated by scripts/bench_primer.py from bench/primer (Primer primitives v11.10.1) "
        "and examples/github/tokens.json", "",
    ]
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(doc), encoding="utf-8")
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "docs" / "BENCH.md"))
    args = ap.parse_args(argv)
    print(generate(args.out))


if __name__ == "__main__":
    main()
