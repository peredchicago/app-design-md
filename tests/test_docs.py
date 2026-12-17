"""docs/ is a self-contained GitHub Pages site: relative links that resolve, data read from tokens."""
import importlib.util
import json
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAGES = ["index.html", "bench.html", "accuracy.html", "fidelity.html"]


@pytest.fixture(scope="module")
def built():
    spec = importlib.util.spec_from_file_location("build_docs", ROOT / "scripts" / "build_docs.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.build()
    return mod


class _Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.refs.append(v)


def _refs(name):
    p = _Refs()
    p.feed((DOCS / name).read_text(encoding="utf8"))
    return p.refs


@pytest.mark.parametrize("name", PAGES)
def test_links_are_relative_and_resolve(built, name):
    refs = _refs(name)
    assert refs
    for r in refs:
        if r.startswith(("http://", "https://", "#")):
            continue
        assert "../" not in r and not r.startswith("/"), r
        target = r.split("#")[0].split("?")[0]
        assert (DOCS / target).is_file(), r


def test_index_lists_every_example(built):
    page = (DOCS / "index.html").read_text(encoding="utf8")
    for d in sorted((ROOT / "examples").iterdir()):
        if (d / "tokens.json").is_file():
            assert json.loads((d / "tokens.json").read_text(encoding="utf8"))["app"] in page
            assert (DOCS / "examples" / d.name / "preview.html").is_file()
    assert (DOCS / ".nojekyll").is_file()


def test_loop_hexes_come_from_tokens(built):
    page = (DOCS / "index.html").read_text(encoding="utf8")
    start = page.index('<div class="loop">')
    loop = page[start:page.index("</section>", start)]
    hexes = set(re.findall(r"#[0-9A-Fa-f]{6}\b", loop))
    assert len(hexes) >= 3
    tokens = (ROOT / "examples" / "github" / "tokens.json").read_text(encoding="utf8").upper()
    for h in hexes:
        assert h.upper() in tokens, h


@pytest.mark.parametrize("name", ["bench.html", "accuracy.html"])
def test_report_pages_have_a_table(built, name):
    assert "<table" in (DOCS / name).read_text(encoding="utf8")
