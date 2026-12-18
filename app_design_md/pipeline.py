"""Orchestration: inputs -> screens -> measurements -> tokens.json + DESIGN*.md + preview.html."""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

from . import __version__
from .colors import analyze_colors, contrast_pairs
from .components import analyze_components
from .regions import segment
from .render import render_all
from .screens import load_screens
from .shadows import analyze_shadows
from .spacing import analyze_spacing
from .typography import analyze_typography, font_metrics, read_text, ui_lines
from .video import extract_keyframes, find_ffmpeg, probe_video, video_warnings

VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm"}


def _log(msg):
    print(msg, file=sys.stderr)


def _json_default(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, Path):
        return str(o)
    if isinstance(o, (set, tuple)):
        return list(o)
    raise TypeError("not JSON serializable: %r" % type(o))


def _unique_name(folder, name, taken):
    """Name unique within this run; a file left by a previous run is overwritten."""
    stem, suffix = Path(name).stem, Path(name).suffix
    dest, i = folder / name, 2
    while dest.name.lower() in taken:
        dest = folder / ("%s_%d%s" % (stem, i, suffix))
        i += 1
    taken.add(dest.name.lower())
    return dest


def _collect(inputs, screens_dir):
    """Copy images / extract video key frames into screens_dir; return the new paths."""
    out, taken = [], set()
    for item in inputs:
        src = Path(item)
        if src.suffix.lower() in VIDEO_EXT:
            tmp = screens_dir / "_keyframes"
            if tmp.exists():
                shutil.rmtree(tmp)
            ffmpeg = find_ffmpeg()
            info = probe_video(src, ffmpeg) if ffmpeg else None
            for w in video_warnings(info, ffmpeg_found=bool(ffmpeg)):
                _log("video %s: %s" % (src.name, w))
            frames = extract_keyframes(src, tmp, info)
            for f in frames:
                dest = _unique_name(screens_dir, "%s_%s" % (src.stem, f.name), taken)
                shutil.move(str(f), str(dest))
                out.append(dest)
            shutil.rmtree(tmp, ignore_errors=True)
            _log("video %s: %d key frame%s" % (src.name, len(frames), "" if len(frames) == 1 else "s"))
        else:
            dest = _unique_name(screens_dir, src.name, taken)
            try:
                same = dest.exists() and dest.resolve() == src.resolve()
            except OSError:
                same = False
            if not same:
                shutil.copy2(str(src), str(dest))
            out.append(dest)
    return out


def _fmt(x):
    x = float(x)
    return str(int(round(x))) if abs(x - round(x)) < 1e-9 else ("%.2f" % x).rstrip("0").rstrip(".")


def _px_units(o):
    """Replace every `"unit": "pt"` by "px" (web captures are measured in CSS px)."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "unit" and v == "pt":
                o[k] = "px"
            else:
                _px_units(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            _px_units(v)


def analyze(inputs, name, platform, out_dir, scale=None, note=None, font=None,
            font_ratio=None, ocr=None, fidelity=False) -> dict:
    """`ocr` (optional): {screen file name: typography.ocr_raw() output} reused instead of OCR.
    `fidelity`: also re-render the screens from the tokens with headless Chrome and score them."""
    metrics = font_metrics(platform, font, font_ratio)  # fails early on an unknown font
    out_dir = Path(out_dir)
    screens_dir = out_dir / "screens"
    out_dir.mkdir(parents=True, exist_ok=True)
    screens_dir.mkdir(parents=True, exist_ok=True)

    paths = _collect(list(inputs), screens_dir)
    if not paths:
        raise ValueError("no screens to analyze")
    screens = load_screens([str(p) for p in paths], platform, scale)

    lines_by_screen = {}
    modes = {}
    total = len(screens)
    for i, sc in enumerate(screens, 1):
        raw = read_text(sc, metrics, (ocr or {}).get(sc.file))
        lines = ui_lines(sc, raw)
        lines_by_screen[sc.file] = lines
        modes[sc.file] = segment(sc).mode
        _log("[%d/%d] %s: %dx%d @%sx (%s %s) - %d UI text lines" % (
            i, total, sc.file, sc.rgb.shape[1], sc.rgb.shape[0], _fmt(sc.scale),
            _fmt(sc.width_pt), "px" if platform == "web" else "pt", len(lines)))
        if len(lines) < len(raw):
            _log("    %d non-UI text line%s ignored (photo, low OCR score, tiny)" % (
                len(raw) - len(lines), "" if len(raw) - len(lines) == 1 else "s"))

    _log("measuring colors, typography, spacing...")
    colors = analyze_colors(screens, lines_by_screen)
    typography = analyze_typography(screens, lines_by_screen, metrics)
    spacing = analyze_spacing(screens, lines_by_screen)
    components = analyze_components(screens, lines_by_screen, typography, colors)
    shadows = analyze_shadows(screens, lines_by_screen)
    contrast = contrast_pairs(screens, lines_by_screen)

    tokens = {
        "app": name,
        **({"note": note} if note else {}),
        "platform": platform,
        **({"font": font} if font else {}),
        **({"font_ratio": font_ratio} if font_ratio is not None else {}),
        "generator": "app-design-md %s" % __version__,
        "screens": [{
            "file": sc.file,
            "width_px": int(sc.rgb.shape[1]),
            "height_px": int(sc.rgb.shape[0]),
            "scale": float(sc.scale),
            "width_pt": round(float(sc.width_pt), 2),
            "scale_confidence": float(sc.scale_confidence),
            "mode": modes[sc.file],
            "path": "screens/%s" % sc.file,
        } for sc in screens],
        "colors": colors,
        "typography": typography,
        "spacing": spacing,
        "components": components,
        "shadows": shadows,
        "contrast": contrast,
    }

    # Web measurements are CSS px: only the "unit" values change, so the `*_pt` key names
    # (size_pt, width_pt, half_height_pt...) then hold CSS px.
    if platform == "web":
        _px_units(tokens)
        if not scale and any(sc.scale_confidence < 0.9 for sc in screens):
            _log("hint: pass --scale if the device pixel ratio is known "
                 "(a web viewport width is ambiguous: 1080 px = 360 CSS px @3 or ~411 @2.625)")
    tokens["unit"] = "px" if platform == "web" else "pt"  # android stays "pt" (dp == pt numerically)

    # normalise numpy types and make sure the document is plain JSON
    text = json.dumps(tokens, indent=2, ensure_ascii=False, default=_json_default)
    tokens = json.loads(text)
    (out_dir / "tokens.json").write_text(text + "\n", encoding="utf-8")

    for fname, content in render_all(tokens).items():
        (out_dir / fname).parent.mkdir(parents=True, exist_ok=True)
        (out_dir / fname).write_text(content, encoding="utf-8")

    from .preview import write_preview
    write_preview(out_dir)

    if fidelity:
        from .fidelity import FidelityError, run_fidelity
        _log("scoring fidelity (headless Chrome)...")
        try:
            tokens["fidelity"] = run_fidelity(out_dir, lines_by_screen)
        except FidelityError as e:
            _log("fidelity skipped: %s" % e)
    return tokens
