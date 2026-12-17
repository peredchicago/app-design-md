import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "bench_primer.py"
spec = importlib.util.spec_from_file_location("bench_primer", SCRIPT)
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)


def test_parse_css_with_var():
    css = "  --a: #112233; /** c */\n  --b: var(--a);\n  --w: 0.0625rem;\n"
    v = bench.parse_css(css)
    assert v == {"a": "#112233", "b": "var(--a)", "w": "0.0625rem"}
    assert bench.resolve("b", v) == "#112233"
    assert bench.resolve("missing", v) is None
    assert bench.to_px(v["w"]) == 1.0


def test_generate(tmp_path):
    out = tmp_path / "BENCH.md"
    summary = bench.generate(out)
    text = out.read_text(encoding="utf-8")
    assert summary.startswith("Colours: ")
    assert "## Colours (light)" in text and "## Colours (dark)" in text
    rows = [ln for ln in text.splitlines()
            if ln.startswith("| ") and "Verdict" not in ln and "---" not in ln]
    colour = [ln for ln in rows if ln.startswith(("| fgColor", "| bgColor", "| borderColor"))]
    assert len(colour) >= 12
    for ln in rows:
        assert "PASS" in ln or "FAIL" in ln or "not benchmarked" in ln, ln
