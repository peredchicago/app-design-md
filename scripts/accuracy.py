"""Accuracy report against KNOWN ground truth (synthetic screens), Markdown on stdout.

Usage: .venv/Scripts/python.exe scripts/accuracy.py
"""
import copy
import os
import platform
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import synth  # noqa: E402
from app_design_md.colors import analyze_colors  # noqa: E402
from app_design_md.colorutil import delta_e, hex_to_rgb, rgb_to_lab  # noqa: E402
from app_design_md.screens import load_screens  # noqa: E402
from app_design_md.shadows import analyze_shadows  # noqa: E402
from app_design_md.spacing import analyze_spacing  # noqa: E402
from app_design_md.typography import analyze_typography, read_text, ui_lines  # noqa: E402

LIGHT = synth.TRUTH_LIGHT
DARK = synth.TRUTH_DARK


def _truth_colors(spec):
    """Ground-truth hex per role, read from the spec."""
    rects = spec["rects"]
    texts = spec["texts"]
    card = rects[0]["color"]
    accent = rects[3]["color"]
    sep = spec["lines"][0]["color"]
    prim = next(t for t in texts if t["text"] == "Settings")["color"]
    sec = next(t for t in texts if t["text"] == "General preferences")["color"]
    return {"background": spec["bg"], "surface": card, "accent": accent,
            "separator": sep, "text_primary": prim, "text_secondary": sec}


def _de(a, b):
    la = rgb_to_lab(np.array(hex_to_rgb(a), dtype=np.float64))
    lb = rgb_to_lab(np.array(hex_to_rgb(b), dtype=np.float64))
    return float(delta_e(la, lb))


def _val(m):
    if isinstance(m, dict):
        return m.get("value")
    return m


def _at2x(spec):
    s = copy.deepcopy(spec)
    s["scale"] = 2
    return s


VARIANTS = [
    ("LIGHT PNG", LIGHT, "png"),
    ("LIGHT JPEG q80", LIGHT, "jpg"),
    ("DARK PNG", DARK, "png"),
    ("LIGHT @2x", _at2x(LIGHT), "png"),
]


def measure(spec, kind, folder, label):
    img = synth.make_screen(spec)
    path = Path(folder) / (label.replace(" ", "_").replace("@", "at") + "." + kind)
    if kind == "jpg":
        synth.save_jpeg(img, str(path), 80)
    else:
        img.save(str(path))
    sc = load_screens([str(path)], "ios")[0]
    raw = read_text(sc)
    lines = ui_lines(sc, raw)
    lbs = {sc.file: lines}
    col = analyze_colors([sc], lbs)
    typ = analyze_typography([sc], lbs)
    spa = analyze_spacing([sc], lbs)
    return sc, lines, col, typ, spa


def color_errors(spec, col):
    out = []
    for role, hx in _truth_colors(spec).items():
        m = col["roles"].get(role)
        v = _val(m) if m else None
        out.append(_de(v, hx) if v else float("inf"))
    return out


def text_errors(spec, sc, lines):
    truths = [t for t in spec["texts"] if t["size"] >= 12]
    errs, found = [], 0
    for t in truths:
        word = t["text"].split()[0].lower()
        cands = [l for l in lines if word in l.text.lower()]
        if not cands:
            continue
        found += 1
        best = min(cands, key=lambda l: abs(l.baseline_y / sc.scale - t["baseline"]))
        errs.append(abs(best.size_pt - t["size"]))
    return errs, found, len(truths)


def line_height_error(typ):
    best = None
    for e in typ.get("scale", []):
        if abs(_val(e["size_pt"]) - 17) <= 1 and e.get("line_height_pt"):
            lh = _val(e["line_height_pt"])
            if lh is None:
                continue
            err = abs(lh - 22)
            best = err if best is None else min(best, err)
    return best if best is not None else float("inf")


def single_err(spa, key, truth):
    v = _val(spa.get(key)) if spa.get(key) else None
    return abs(v - truth) if v is not None else float("inf")


def radii_errors(spa):
    vals = []
    for r in spa.get("radii", []):
        if r.get("kind") == "pill":  # the capsule carries its half heights
            vals += [h for h in (r.get("half_height_pt") or [])]
        elif isinstance(_val(r), (int, float)):
            vals.append(_val(r))
    out = []
    for t in (12, 20, 25):
        out.append(min((abs(v - t) for v in vals), default=float("inf")))
    return out


def _save(spec, kind, folder, label):
    img = synth.make_screen(spec)
    path = Path(folder) / (label.replace(" ", "_") + "." + kind)
    if kind == "jpg":
        synth.save_jpeg(img, str(path), 80)
    else:
        img.save(str(path))
    return load_screens([str(path)], "ios")[0]


def shadow_errors(res, exp):
    """Per-quantity error lists; expected levels are matched to measured ones by blur."""
    exps = exp if isinstance(exp, list) else [exp]
    levels = list(res.get("levels", []))
    out = {k: [] for k in ("blur", "offset", "spread", "alpha")}
    used = set()
    for ex in exps:
        best = None
        for i, lv in enumerate(levels):
            if i in used:
                continue
            d = abs(_val(lv["blur"]) - ex["blur"])
            if best is None or d < best[0]:
                best = (d, i)
        if best is None:
            for k in out:
                out[k].append(float("inf"))
            continue
        used.add(best[1])
        lv = levels[best[1]]
        out["blur"].append(best[0])
        out["spread"].append(abs(_val(lv["spread"]) - ex["spread"]))
        out["alpha"].append(abs(_val(lv["opacity"]) - ex["alpha"]))
        oy = _val(lv["offset_y"])
        offs = [abs(oy - ex["y"]) if oy is not None else float("inf")]
        ox = _val(lv["offset_x"])
        if ox is not None:
            offs.append(abs(ox - ex["x"]))
        out["offset"].append(max(offs))
    return out


def fmt(x):
    return "n/a" if x is None or x == float("inf") else "%.2f" % x


def table(title, rows, tol_label, tol, unit=""):
    """rows: list of (variant, [errors]). Verdict on max error."""
    print("### %s\n" % title)
    print("| Variant | max%s | mean%s | tolerance | verdict |" % (unit, unit))
    print("|---|---|---|---|---|")
    for name, errs in rows:
        errs = list(errs)
        if not errs:
            print("| %s | n/a | n/a | %s | FAIL |" % (name, tol_label))
            continue
        mx = max(errs)
        fin = [e for e in errs if e != float("inf")]
        mean = sum(fin) / len(fin) if len(fin) == len(errs) else float("inf")
        ok = mx < tol if tol_label.startswith("dE") else mx <= tol
        print("| %s | %s | %s | %s | %s |" % (name, fmt(mx), fmt(mean), tol_label,
                                              "PASS" if ok else "FAIL"))
    print()


def main():
    res = {}
    with tempfile.TemporaryDirectory() as tmp:
        for label, spec, kind in VARIANTS:
            sc, lines, col, typ, spa = measure(spec, kind, tmp, label)
            terr, found, expected = text_errors(spec, sc, lines)
            res[label] = dict(
                shadow_levels=len(analyze_shadows([sc], {sc.file: lines}).get("levels", [])),
                colors=color_errors(spec, col),
                text=terr, found=found, expected=expected,
                lh=line_height_error(typ),
                margin=single_err(spa, "margin_horizontal", 16),
                gutter=single_err(spa, "gutter", 12),
                row=single_err(spa, "list_row_height", 44),
                nav=single_err(spa, "nav_bar_height", 44),
                tab=single_err(spa, "tab_bar_height", 83),
                radii=radii_errors(spa),
            )

    print("# Accuracy report (known ground truth)\n")
    print("Variants: " + ", ".join(v[0] for v in VARIANTS) + ".\n")

    names = [v[0] for v in VARIANTS]
    table("Colors (DeltaE 2000, 6 roles)", [(n, res[n]["colors"]) for n in names], "dE < 2", 2)
    table("Text size error (pt, truth texts >= 12 pt)",
          [(n, res[n]["text"]) for n in names], "+-1 pt", 1, " (pt)")

    print("### Text lines found\n")
    print("| Variant | found / expected | verdict |")
    print("|---|---|---|")
    for n in names:
        r = res[n]
        print("| %s | %d / %d | %s |" % (n, r["found"], r["expected"],
                                         "PASS" if r["found"] == r["expected"] else "FAIL"))
    print()

    table("Paragraph line height (truth 22 pt)", [(n, [res[n]["lh"]]) for n in names],
          "+-1 pt", 1, " (pt)")
    table("Horizontal margin (truth 16 pt)", [(n, [res[n]["margin"]]) for n in names],
          "+-1 pt", 1, " (pt)")
    table("Gutter (truth 12 pt)", [(n, [res[n]["gutter"]]) for n in names],
          "+-1 pt", 1, " (pt)")
    table("List row height (truth 44 pt)", [(n, [res[n]["row"]]) for n in names],
          "+-1 pt", 1, " (pt)")
    table("Nav bar height (truth 44 pt)", [(n, [res[n]["nav"]]) for n in names],
          "+-1 pt", 1, " (pt)")
    table("Tab bar height (truth 83 pt)", [(n, [res[n]["tab"]]) for n in names],
          "+-1 pt", 1, " (pt)")
    table("Corner radii (truth 12 / 20 / 25 pt, nearest measured radius)",
          [(n, res[n]["radii"]) for n in names], "+-2 pt", 2, " (pt)")

    sh_rows = {k: [] for k in ("blur", "offset", "spread", "alpha")}
    fp_rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for name, (spec, exp) in synth.SHADOW_TRUTHS.items():
            for kind, mode in (("png", "PNG"), ("jpg", "JPEG q80")):
                label = "%s %s" % (name.replace("_", " "), mode)
                r = analyze_shadows([_save(spec, kind, tmp, label)], {})
                if exp is None:
                    fp_rows.append((label, [len(r.get("levels", []))]))
                else:
                    for k, v in shadow_errors(r, exp).items():
                        sh_rows[k].append((label, v))
    table("Shadow blur (CSS blur = 2 sigma)", sh_rows["blur"], "+-2 pt", 2, " (pt)")
    table("Shadow offset x/y (max of both errors when measured)", sh_rows["offset"],
          "+-1 pt", 1, " (pt)")
    table("Shadow spread", sh_rows["spread"], "+-1.5 pt", 1.5, " (pt)")
    table("Shadow opacity", sh_rows["alpha"], "+-0.05", 0.05, "")
    fp_rows += [(n, [res[n]["shadow_levels"]]) for n in names]
    table("Shadow false positives (measured levels on screens without a shadow)",
          fp_rows, "0 levels", 0, "")

    print("Generated by scripts/accuracy.py on Python %s" % platform.python_version())


if __name__ == "__main__":
    main()
