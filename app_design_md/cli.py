"""Command-line interface."""
import argparse
import glob
import re
import sys
from pathlib import Path

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".webm"}

EPILOG = """example:
  app-design-md analyze shots/*.png --name myapp --platform ios --out ./design-out/myapp
  app-design-md preview ./design-out/myapp
"""


def build_parser():
    p = argparse.ArgumentParser(
        prog="app-design-md",
        description="Measure the design system of a mobile app from screenshots "
                    "or a screen recording and write DESIGN.md files.",
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser(
        "analyze", help="analyze screenshots / videos",
        description="Analyze screenshots or videos and write tokens.json, "
                    "DESIGN*.md and preview.html.",
        epilog=EPILOG, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("inputs", nargs="+",
                   help="images (png jpg jpeg webp bmp) or videos (mp4 mov m4v webm)")
    a.add_argument("--name", required=True, help="app name")
    a.add_argument("--platform", choices=["ios", "android", "web"], default="ios",
                   help="source platform (default: ios)")
    a.add_argument("--out", default=None,
                   help="output folder (default: ./design-out/<name>)")
    a.add_argument("--scale", type=float, default=None,
                   help="force the pixel density (e.g. 3 for @3x) instead of detecting it")
    a.add_argument("--font", default=None, metavar="NAME",
                   help="font as rendered in the capture (SF Pro, Roboto, Segoe UI, Arial, Inter); "
                        "default: the platform font, assumed")
    a.add_argument("--font-ratio", type=float, default=None, metavar="FLOAT",
                   help="cap height / font size of the rendered font (0.5 to 0.9), for a font "
                        "not in the list")
    a.add_argument("--note", default=None,
                   help='source note printed under the title, e.g. "Mobile website, not the native app"')
    a.add_argument("--no-fidelity", action="store_true",
                   help="skip the fidelity score (re-rendering each screen from the tokens with Chrome)")
    v = sub.add_parser("preview", help="(re)write preview.html for an output folder")
    v.add_argument("folder", help="output folder produced by analyze")
    f = sub.add_parser(
        "fidelity", help="score how well tokens.json reproduces the screenshots (needs Chrome)",
        description="Render a tokens-only reconstruction of each screenshot with headless Chrome and "
                    "score it; writes FIDELITY.md and a fidelity block in tokens.json.")
    f.add_argument("folder", metavar="DIR", help="output folder produced by analyze")
    u = sub.add_parser(
        "audit", help="check the claims of a design file against what was measured",
        description="Extract the colours, type sizes, radii and spacing claimed by a design file "
                    "(Markdown, Swift, Kotlin, CSS, TS/JS, JSON tokens) and compare each with the "
                    "nearest value measured in an analysis folder (tokens.json).")
    u.add_argument("file", help="design file to audit")
    u.add_argument("--against", required=True, metavar="DIR",
                   help="analysis folder containing tokens.json")
    u.add_argument("--out", default=None, metavar="PATH",
                   help="report path (default: <DIR>/AUDIT.md)")
    c = sub.add_parser(
        "capture", help="capture a web page as an iPhone screenshot (needs Chrome)",
        description="Capture a public web page as a 1170x2532 iPhone screenshot with headless "
                    "Chrome (needs: pip install 'app-design-md[capture]'). Writes a metadata "
                    "JSON next to each PNG.")
    c.add_argument("url", nargs="?", help="page URL (omit with --batch)")
    c.add_argument("--out", default=None, metavar="PATH.png",
                   help="output PNG (default: ./captures/<host>.png, <host>-dark.png with --dark)")
    c.add_argument("--dark", action="store_true", help="emulate prefers-color-scheme: dark")
    c.add_argument("--click", default=None, metavar="TEXTS",
                   help='click the first visible button/link whose text is one of these, '
                        '"|"-separated (e.g. "Accept|OK" to dismiss a cookie banner)')
    c.add_argument("--scroll", type=int, default=None, metavar="PX", help="scroll down PX before the shot")
    c.add_argument("--wait-ms", type=int, default=6000, metavar="MS",
                   help="wait after load, in ms (default: 6000)")
    c.add_argument("--batch", default=None, metavar="shots.json",
                   help='JSON list of {"url", "out"?, "dark"?, "click"?, "scroll"?, "wait_ms"?}')
    return p


def _expand_globs(inputs):
    """cmd.exe and PowerShell pass shots/*.png as is: expand the patterns the shell left."""
    out = []
    for i in inputs:
        out += [i] if Path(i).exists() else sorted(glob.glob(i)) or [i]
    return out


def _folder_name(name):
    """App name as a single folder name: no separator, nothing Windows refuses (`Uber: Rides`)."""
    return re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "-", name).rstrip(" .") or "app"


def _check_inputs(inputs):
    for i in inputs:
        path = Path(i)
        if not path.exists():
            print("error: input not found: %s" % i, file=sys.stderr)
            return 2
        ext = path.suffix.lower()
        if ext not in IMAGE_EXT and ext not in VIDEO_EXT:
            print("error: unsupported file type: %s (supported: %s)"
                  % (i, ", ".join(sorted(IMAGE_EXT | VIDEO_EXT))), file=sys.stderr)
            return 2
    return 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):  # piped output on Windows is cp1252: never crash on a path
        sys.stdout.reconfigure(errors="backslashreplace")
    args = build_parser().parse_args(argv)
    if args.command == "analyze":
        args.inputs = _expand_globs(args.inputs)
        rc = _check_inputs(args.inputs)
        if rc:
            return rc
        from . import pipeline
        from .typography import font_metrics
        try:
            font_metrics(args.platform, args.font, args.font_ratio)
        except ValueError as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        out = args.out or str(Path("design-out") / _folder_name(args.name))
        try:
            pipeline.analyze(args.inputs, args.name, args.platform, out, scale=args.scale, note=args.note,
                             font=args.font, font_ratio=args.font_ratio,
                             fidelity=not args.no_fidelity)
        except (OSError, ValueError) as e:
            print("error: %s" % e, file=sys.stderr)
            return 1
        print("done: %s" % out)
        print("files written:")
        for f in ("tokens.json", "DESIGN.md", "DESIGN-swiftui.md", "DESIGN-android.md",
                  "DESIGN-expo.md", "PROMPT.md", "specimen.html", "preview.html", "FIDELITY.md", "theme"):
            if (Path(out) / f).exists():
                print("  %s" % (Path(out) / f))
        shots = Path(out) / "screens"
        if shots.is_dir():
            print("  %s (%d images)" % (shots, len([p for p in shots.iterdir() if p.is_file()])))
        return 0
    if args.command == "fidelity":
        from . import fidelity
        folder = Path(args.folder)
        if not (folder / "tokens.json").is_file():
            print("error: tokens.json not found in %s" % args.folder, file=sys.stderr)
            return 2
        try:
            res = fidelity.run_fidelity(folder)
        except (fidelity.FidelityError, OSError, ValueError) as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        print("fidelity score: %s / 100 (colour %s, coverage %s, SSIM %s, geometry %s)" % (
            res["score"], res["colour_score"], res["coverage"], res["ssim"], res["geometry_score"]))
        print(folder / "FIDELITY.md")
        return 0
    if args.command == "audit":
        from . import audit
        try:
            out_path, rows = audit.run_audit(args.file, args.against, args.out)
        except (OSError, ValueError) as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        counts = audit.verdict_counts(rows)
        print(out_path)
        print("verdicts: " + ", ".join("%s %d" % (k, counts[k]) for k in ("match", "close", "differs", "not measured")))
        return 0
    if args.command == "preview":
        from . import preview
        if not Path(args.folder).is_dir():
            print("error: folder not found: %s" % args.folder, file=sys.stderr)
            return 2
        try:
            print(preview.write_preview(args.folder))
        except (OSError, ValueError) as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        return 0
    if args.command == "capture":
        from . import capture
        try:
            shots = capture.shots_from_args(args.url, args.out, args.dark, args.click,
                                            args.scroll, args.wait_ms, args.batch)
            written = capture.run(shots)
        except capture.CaptureError as e:
            print("error: %s" % e, file=sys.stderr)
            return 2
        for p in written:
            print(p)
        return 0 if written else 1
    return 2
