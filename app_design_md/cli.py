"""Command-line interface."""
import argparse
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
    v = sub.add_parser("preview", help="(re)write preview.html for an output folder")
    v.add_argument("folder", help="output folder produced by analyze")
    return p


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
    args = build_parser().parse_args(argv)
    if args.command == "analyze":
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
        out = args.out or str(Path("design-out") / args.name)
        try:
            pipeline.analyze(args.inputs, args.name, args.platform, out, scale=args.scale, note=args.note,
                             font=args.font, font_ratio=args.font_ratio)
        except ValueError as e:
            print("error: %s" % e, file=sys.stderr)
            return 1
        print("done: %s" % out)
        print("files written:")
        for f in ("tokens.json", "DESIGN.md", "DESIGN-swiftui.md", "DESIGN-android.md",
                  "DESIGN-expo.md", "preview.html", "theme"):
            if (Path(out) / f).exists():
                print("  %s" % (Path(out) / f))
        shots = Path(out) / "screens"
        if shots.is_dir():
            print("  %s (%d images)" % (shots, len([p for p in shots.iterdir() if p.is_file()])))
        return 0
    if args.command == "preview":
        from . import preview
        if not Path(args.folder).is_dir():
            print("error: folder not found: %s" % args.folder, file=sys.stderr)
            return 2
        print(preview.write_preview(args.folder))
        return 0
    return 2
