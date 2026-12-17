import json

from app_design_md.audit import audit, extract_claims, measured_index, render_audit_md
from app_design_md.cli import main


def _m(value, unit, occ=5, screens=2, file="shot.png"):
    return {"value": value, "unit": unit, "occurrences": occ, "screens": screens, "confidence": 0.9,
            "sources": [{"file": file, "box": [1, 2, 30, 40]}]}


def test_bare_roles_are_labelled_with_the_primary_mode():
    # dark-only capture: tokens.json has a bare "roles" block that holds the dark values
    tokens = {"unit": "px", "screens": [{"file": "a.png", "mode": "dark"}],
              "colors": {"roles": {"background": _m("#121212", "hex")}}}
    assert [e["label"] for e in measured_index(tokens)["color"]] == ["background (dark)"]


TOKENS = {
    "app": "Demo", "unit": "px",
    "colors": {
        "palette": [{"hex": "#59636E", "role": "text_secondary", "occurrences": 5, "screens": 2,
                     "sources": [{"file": "shot.png", "box": [1, 2, 30, 40]}]}],
        "roles": {"text_secondary": dict(_m("#59636E", "hex", 37, 3, "demo_a.png"), role="text_secondary"),
                  "text_tertiary": {"value": None, "status": "not measured", "reason": "x"}},
        "roles_dark": {"accent": _m("#0969DA", "hex")},
    },
    "typography": {"scale": [{"role": "body", "size_pt": _m(17, "px", 44, 4, "demo_b.png")}], "other_sizes": []},
    "spacing": {"margin_horizontal": _m(16.0, "px"), "radii": [{"value": "full", "unit": "capsule"}],
                "list_row_height": {"value": None, "status": "not measured", "reason": "x"}},
    "components": [],
}


def _claims(tmp_path, text, name="claims.md"):
    p = tmp_path / name
    p.write_text(text, encoding="utf-8")
    return extract_claims(p)


def _row(rows, kind, value):
    return next(r for r in rows if r["kind"] == kind and r["value"] == value)


def test_measured_index_skips_not_measured_and_pill():
    idx = measured_index(TOKENS)
    assert {c["value"] for c in idx["color"]} == {"#59636E", "#0969DA"}
    assert idx["radius"] == []
    assert [c["value"] for c in idx["type"]] == [17.0]
    assert [c["value"] for c in idx["spacing"]] == [16.0]
    assert "text_secondary (light)" in {c["label"] for c in idx["color"]}


def test_color_verdicts(tmp_path):
    claims = _claims(tmp_path, "- Muted: `#59636E`\n- Near: `#626C78`\n- Far: `#FF0000`\n")
    rows = audit(claims, TOKENS)
    exact = _row(rows, "color", "#59636E")
    assert exact["verdict"] == "match" and exact["gap"] < 0.01
    near = _row(rows, "color", "#626C78")
    assert near["verdict"] == "close" and 2 <= near["gap"] < 5
    far = _row(rows, "color", "#FF0000")
    assert far["verdict"] == "differs" and far["gap"] >= 5


def test_size_match_and_not_measured_radius(tmp_path):
    claims = _claims(tmp_path, "Body font size: 17pt\nCard corner radius: 12px\nScreen margin: 18 px\n")
    rows = audit(claims, TOKENS)
    assert _row(rows, "type", 17.0)["verdict"] == "match"
    assert _row(rows, "radius", 12.0)["verdict"] == "not measured"
    assert _row(rows, "radius", 12.0)["nearest"] is None
    assert _row(rows, "spacing", 18.0)["verdict"] == "close"


def test_kotlin_swift_css_parsing(tmp_path):
    kt = _claims(tmp_path, "val Accent = Color(0xFF0969DA)\nval Half = Color(0x800969DA)\n", "t.kt")
    assert [c["value"] for c in kt] == ["#0969DA", "#0969DA"]
    assert kt[1]["note"] and "alpha" in kt[1]["note"]
    sw = _claims(tmp_path, "static let accent = Color(hex: 0x0969DA)\n", "t.swift")
    assert sw[0]["value"] == "#0969DA"
    css = _claims(tmp_path, ".card { padding: 12px; border-radius: 8px; color: #abc; }\n"
                            ".x { line-height: 20px; } .y { width: 30px; }\n", "t.css")
    got = {(c["kind"], c["value"]) for c in css}
    assert ("spacing", 12.0) in got and ("radius", 8.0) in got and ("color", "#AABBCC") in got
    assert css.unclassified == 2  # line-height and width are not classified


def test_alpha_hex_dropped(tmp_path):
    c = _claims(tmp_path, "overlay #0969DA80\n")
    assert c[0]["value"] == "#0969DA" and "alpha 80" in c[0]["note"]


def test_dtcg_json(tmp_path):
    p = tmp_path / "tokens.json"
    p.write_text(json.dumps({
        "color": {"$type": "color", "brand": {"$value": "#0969DA"}},
        "size": {"font": {"body": {"$type": "fontSize", "$value": "17px"}},
                 "radius": {"card": {"$type": "dimension", "$value": "8px"}},
                 "spacing": {"md": {"$type": "dimension", "$value": "16px"}}},
    }, indent=2), encoding="utf-8")
    got = {(c["kind"], c["value"]) for c in extract_claims(p)}
    assert got == {("color", "#0969DA"), ("type", 17.0), ("radius", 8.0), ("spacing", 16.0)}


def test_duplicates_collapse(tmp_path):
    claims = _claims(tmp_path, "a #59636E\nb #59636E\n")
    rows = audit(claims, TOKENS)
    assert len(rows) == 1 and rows[0]["lines"] == [1, 2]


def test_report_has_provenance(tmp_path):
    claims = _claims(tmp_path, "- Muted: `#5A646F`\n- Body size: 17 pt\n- Radius: 6 px\n")
    md = render_audit_md(audit(claims, TOKENS), tmp_path / "claims.md", TOKENS, tmp_path)
    assert "37 occ · 3 screens · demo_a.png (1,2,30,40)" in md
    assert "44 occ · 4 screens · demo_b.png" in md
    assert "text_secondary (light)" in md
    assert "not measured" in md and "Unclassified" in md


def test_cli(tmp_path, capsys):
    d = tmp_path / "an"
    d.mkdir()
    (d / "tokens.json").write_text(json.dumps(TOKENS), encoding="utf-8")
    f = tmp_path / "claims.md"
    f.write_text("- Muted: `#59636E`\n- Body size: 17 pt\n", encoding="utf-8")
    assert main(["audit", str(f), "--against", str(d)]) == 0
    out = capsys.readouterr().out
    assert "match 2" in out and (d / "AUDIT.md").is_file()
    assert main(["audit", str(f), "--against", str(d), "--out", str(tmp_path / "o" / "r.md")]) == 0
    assert (tmp_path / "o" / "r.md").is_file()
    assert main(["audit", str(f), "--against", str(tmp_path / "missing")]) == 2
    assert "error:" in capsys.readouterr().err
    assert main(["audit", str(tmp_path / "nope.md"), "--against", str(d)]) == 2
    empty = tmp_path / "empty"
    empty.mkdir()
    assert main(["audit", str(f), "--against", str(empty)]) == 2
