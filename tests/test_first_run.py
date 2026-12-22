"""What a first-time user hits: unexpanded globs, odd app names, accents, wrong folders, dead URLs.

Written with unittest only and without OCR, so it also runs where the dev extras are missing.
"""
import io
import json
import os
import struct
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

import numpy as np

from app_design_md import capture, pipeline, video
from app_design_md.cli import main


class FirstRun(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(tmp.name)
        self.tmp = Path(tmp.name)

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = main(list(args))
        return rc, out.getvalue(), err.getvalue()

    def analyze(self, *args):
        """Run `analyze` with the measuring part replaced; returns (exit code, stderr, mock)."""
        with mock.patch.object(pipeline, "analyze") as m:
            rc, _, err = self.run_cli("analyze", *args)
        return rc, err, m

    # ---- globs: cmd.exe and PowerShell pass shots/*.png as is

    def test_glob_expanded_when_the_shell_does_not(self):
        shots = self.tmp / "my shots é"
        shots.mkdir()
        for n in ("b.png", "a.png", "[1].png"):
            (shots / n).write_bytes(b"x")
        rc, err, m = self.analyze("my shots é/*.png", "--name", "x")
        self.assertEqual((rc, err), (0, ""))
        self.assertEqual([Path(p).name for p in m.call_args[0][0]], ["[1].png", "a.png", "b.png"])
        # an existing file whose name looks like a pattern is taken literally
        rc, _, m = self.analyze("my shots é/[1].png", "--name", "x")
        self.assertEqual((rc, m.call_args[0][0]), (0, ["my shots é/[1].png"]))

    def test_glob_without_match(self):
        rc, err, _ = self.analyze("nope/*.png", "--name", "x")
        self.assertEqual(rc, 2)
        self.assertIn("error: input not found: nope/*.png", err)

    # ---- app names that are not folder names

    def test_default_folder_from_app_name(self):
        (self.tmp / "a.png").write_bytes(b"x")
        for name, folder in (("Acme", "Acme"), ("Café Noir", "Café Noir"), ("Uber: Rides", "Uber- Rides"),
                             ("AC/DC", "AC-DC"), ("/abs", "-abs"), ("..", "app"), ("What?", "What-")):
            rc, _, m = self.analyze("a.png", "--name", name)
            self.assertEqual(rc, 0)
            self.assertEqual(m.call_args[0][1], name)  # the app keeps its real name
            out = Path(m.call_args[0][3])
            self.assertEqual(out, Path("design-out") / folder)
            out.mkdir(parents=True)
            self.assertIn(folder, os.listdir("design-out"))

    # ---- user mistakes: one line, no traceback

    def test_preview_folder_without_tokens(self):
        rc, _, err = self.run_cli("preview", str(self.tmp))
        self.assertEqual(rc, 2)
        self.assertIn("error: tokens.json not found", err)

    def test_out_is_a_file(self):
        (self.tmp / "a.png").write_bytes(b"x")
        (self.tmp / "taken").write_text("x")
        rc, _, err = self.run_cli("analyze", "a.png", "--name", "x", "--out", "taken")
        self.assertEqual(rc, 1)
        self.assertIn("error: ", err)
        self.assertIn("taken", err)

    def test_fidelity_with_missing_screens(self):
        (self.tmp / "tokens.json").write_text(json.dumps({"screens": [{"path": "screens/gone.png"}]}))
        with mock.patch("app_design_md.fidelity.find_chrome", return_value="chrome"):
            rc, _, err = self.run_cli("fidelity", str(self.tmp))
        self.assertEqual(rc, 2)
        self.assertIn("gone.png", err)

    # ---- output piped on Windows is cp1252: a path outside it must not crash a finished run

    def test_piped_output_outside_the_code_page(self):
        (self.tmp / "a.png").write_bytes(b"x")
        raw = io.BytesIO()
        out = io.TextIOWrapper(raw, encoding="cp1252")
        with mock.patch.object(pipeline, "analyze"), mock.patch.object(sys, "stdout", out):
            self.assertEqual(main(["analyze", "a.png", "--name", "日本"]), 0)
            out.flush()
        self.assertIn(b"done: design-out", raw.getvalue())

    # ---- video without ffmpeg, output folder with an accent

    def test_opencv_frames_in_accented_folder(self):
        class Cap:  # two seconds of one red (BGR) screen
            def __init__(self, path):
                self.n = 0

            def isOpened(self):
                return True

            def get(self, prop):
                return 30.0

            def grab(self):
                self.n += 1
                return self.n <= 60

            def retrieve(self):
                return True, np.full((80, 40, 3), (0, 0, 255), np.uint8)

            def release(self):
                pass

        (self.tmp / "v.mp4").write_bytes(b"x")
        with mock.patch.object(video, "find_ffmpeg", return_value=None), \
                mock.patch.object(video.cv2, "VideoCapture", Cap):
            frames = video.extract_keyframes(self.tmp / "v.mp4", self.tmp / "Café 日本")
        self.assertEqual(len(frames), 1)
        with video.Image.open(frames[0]) as im:
            self.assertEqual(im.convert("RGB").getpixel((5, 5)), (255, 0, 0))

    # ---- capture: Chrome's own error page is not a screenshot of the site

    def test_capture_unreachable_page(self):
        png = b"\x89PNG\r\n\x1a\n" + b"\0" * 8 + struct.pack(">II", 1170, 2532)

        class Cdp:
            events = []

            def __init__(self, nav):
                self.nav = nav

            def call(self, method, **params):
                if method == "Page.navigate":
                    return self.nav
                return {"data": capture.base64.b64encode(png).decode()}

            def wait_event(self, name, timeout):
                return True

            def sleep(self, s):
                pass

        shot = {"url": "https://nope.invalid", "out": str(self.tmp / "s.png")}
        with redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, "ERR_NAME_NOT_RESOLVED"):
                capture.shoot(Cdp({"frameId": "1", "errorText": "net::ERR_NAME_NOT_RESOLVED"}), shot)
            self.assertFalse((self.tmp / "s.png").exists())
            capture.shoot(Cdp({"frameId": "1"}), shot)
        self.assertTrue((self.tmp / "s.png").exists())


if __name__ == "__main__":
    unittest.main()
