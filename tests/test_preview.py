import json
import re
import struct
import zlib

from app_design_md.preview import write_index, write_preview
from test_render import tokens


def _png(path):
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    raw = b"\x00\xff\xff\xff"
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def make_app(folder, name="demo"):
    t = tokens()
    t["app"] = name
    t["generator"] = "app-design-md 0.1.0"
    t["screens"][0].update({"path": "screens/a.png", "mode": "light"})
    (folder / "screens").mkdir(parents=True)
    _png(folder / "screens" / "a.png")
    (folder / "tokens.json").write_text(json.dumps(t), encoding="utf-8")
    return t


def test_write_preview(tmp_path):
    t = make_app(tmp_path)
    out = write_preview(tmp_path)
    assert out == tmp_path / "preview.html" and out.is_file()
    page = out.read_text(encoding="utf-8")
    for c in t["colors"]["palette"]:
        assert c["hex"] in page
    assert not re.findall(r"(?:src|href)=\"https?://", page)
    assert not re.findall(r"<link\b|@import|url\(", page)
    m = re.search(r"<script type=\"application/json\" id=\"data\">(.*?)</script>", page, re.S)
    data = json.loads(m.group(1))
    assert data["screens"][0]["file"] == "a.png"
    assert "accent" in data["measures"] and "margin_horizontal" in data["measures"]
    assert data["measures"]["margin_horizontal"]["kind"] == "margin"
    assert "src=\"screens/a.png\"" in page
    assert "Not measured" in page and "no tab bar visible" in page


def test_write_preview_needs_tokens(tmp_path):
    import pytest
    with pytest.raises(FileNotFoundError):
        write_preview(tmp_path)


def test_write_index(tmp_path):
    ex = tmp_path / "examples"
    make_app(ex / "zeta", "Zeta")
    make_app(ex / "alpha", "Alpha")
    (ex / "alpha" / "SOURCES.md").write_text("x", encoding="utf-8")
    out = write_index(ex, tmp_path / "docs" / "index.html")
    page = out.read_text(encoding="utf-8")
    assert page.count("class=\"app\"") == 2
    assert page.index("Alpha") < page.index("Zeta")
    assert "../examples/alpha/preview.html" in page and "../examples/zeta/preview.html" in page
    assert "../examples/alpha/SOURCES.md" in page and "../examples/zeta/SOURCES.md" not in page
    assert "../README.md" in page
