from app_design_md.measure import measured, not_measured, source


def test_source():
    assert source("a.png", 1.0, 2, 3, 4) == {"file": "a.png", "box": [1, 2, 3, 4]}


def test_measured():
    srcs = [source("a.png", i, 0, 1, 1) for i in range(12)]
    m = measured(16, "pt", srcs, 12, 3, 0.8349, kind="x")
    assert m["value"] == 16 and m["unit"] == "pt" and m["occurrences"] == 12
    assert m["screens"] == 3 and m["confidence"] == 0.83 and len(m["sources"]) == 8
    assert m["kind"] == "x"


def test_not_measured():
    assert not_measured("why") == {"value": None, "status": "not measured", "reason": "why"}
