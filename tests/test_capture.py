"""capture command: error paths and naming, never launching Chrome."""
import sys
import types

import pytest

from app_design_md import capture
from app_design_md.cli import main


def test_help_lists_capture(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--help"])
    assert e.value.code == 0
    assert "capture" in capsys.readouterr().out


def test_capture_help(capsys):
    with pytest.raises(SystemExit) as e:
        main(["capture", "--help"])
    assert e.value.code == 0
    out = capsys.readouterr().out
    for flag in ("--out", "--dark", "--click", "--scroll", "--wait-ms", "--batch"):
        assert flag in out


def test_missing_chrome(monkeypatch, capsys):
    monkeypatch.setenv("CHROME", "/nonexistent/chrome")
    monkeypatch.setattr(capture, "find_chrome", lambda: None)
    monkeypatch.setitem(sys.modules, "websocket", types.ModuleType("websocket"))
    assert main(["capture", "https://example.com"]) == 2
    assert "Chrome or Chromium not found; install it or set CHROME=/path/to/chrome" \
        in capsys.readouterr().err


def test_find_chrome_ignores_bad_env(monkeypatch):
    monkeypatch.setenv("CHROME", "/nonexistent/chrome")
    assert capture.find_chrome() != "/nonexistent/chrome"


def test_find_chrome_env_wins(monkeypatch, tmp_path):
    exe = tmp_path / "mychrome"
    exe.write_text("x")
    monkeypatch.setenv("CHROME", str(exe))
    assert capture.find_chrome() == str(exe)


def test_missing_websocket(monkeypatch, capsys):
    monkeypatch.setattr(capture, "find_chrome", lambda: "/fake/chrome")
    monkeypatch.setitem(sys.modules, "websocket", None)
    assert main(["capture", "https://example.com"]) == 2
    assert "capture needs websocket-client: pip install 'app-design-md[capture]'" \
        in capsys.readouterr().err


def test_default_out_naming():
    assert capture.default_out("https://github.com/explore").replace("\\", "/") \
        == "captures/github.com.png"
    assert capture.default_out("https://m.spotify.com/", dark=True).replace("\\", "/") \
        == "captures/m.spotify.com-dark.png"


def test_shots_from_args_defaults():
    (s,) = capture.shots_from_args("https://example.com", dark=True, click="OK", scroll=300)
    assert s["out"].replace("\\", "/") == "captures/example.com-dark.png"
    assert s["dark"] is True and s["click"] == "OK" and s["scroll"] == 300 and s["wait_ms"] == 6000
    (s,) = capture.shots_from_args("https://example.com", out="x/y.png")
    assert s["out"] == "x/y.png"


def test_batch_file(tmp_path):
    f = tmp_path / "shots.json"
    f.write_text('[{"url": "https://a.test"}, {"url": "https://b.test", "out": "b.png", "dark": true}]')
    shots = capture.shots_from_args(None, batch=str(f))
    assert shots[0]["out"].replace("\\", "/") == "captures/a.test.png"
    assert shots[1]["out"] == "b.png"


def test_bad_batch(tmp_path, capsys):
    assert main(["capture", "--batch", str(tmp_path / "nope.json")]) == 2
    assert "cannot read batch file" in capsys.readouterr().err
    f = tmp_path / "bad.json"
    f.write_text('{"url": "x"}')
    assert main(["capture", "--batch", str(f)]) == 2


def test_no_url(capsys):
    assert main(["capture"]) == 2
    assert "give a URL" in capsys.readouterr().err
