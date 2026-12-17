import pytest
from PIL import Image

from app_design_md.screens import detect_scale, load_screens


@pytest.mark.parametrize("w,exp", [(1170, (3, 390)), (1179, (3, 393)), (1290, (3, 430)),
                                   (828, (2, 414)), (750, (2, 375))])
def test_ios_scale(w, exp):
    s, wpt, conf = detect_scale(w, "ios")
    assert (s, wpt) == exp and conf == 0.95


def test_ios_unknown_width():
    s, wpt, conf = detect_scale(1000, "ios")
    assert wpt == 390.0 and conf == 0.3 and abs(s - 1000 / 390) < 1e-9


def test_android_scale():
    assert detect_scale(1080, "android")[0] == 2.625
    assert detect_scale(1440, "android")[0] == 3.5


def test_web_scale():
    assert detect_scale(1170, "web") == (3, 390.0, 0.8)
    assert detect_scale(750, "web") == (2, 375.0, 0.8)
    s, wpt, conf = detect_scale(1080, "web")  # 360@3 (or ~411@2.625): ambiguous, lower confidence
    assert conf == 0.6 and s == 3 and abs(wpt - 360) < 1e-9
    s, wpt, conf = detect_scale(1000, "web")
    assert conf == 0.3 and wpt == 390.0 and abs(s - 1000 / 390) < 1e-9


def test_forced_scale_and_load(tmp_path):
    p = tmp_path / "a.png"
    Image.new("RGBA", (1000, 2000), (0, 0, 0, 0)).save(p)
    s = load_screens([str(p)], "ios", scale=2.5)[0]
    assert s.scale == 2.5 and s.width_pt == 400 and s.scale_confidence == 1.0
    assert s.file == "a.png" and s.rgb.shape == (2000, 1000, 3)
    assert tuple(s.rgb[0, 0]) == (255, 255, 255)  # alpha flattened on white


def test_unreadable(tmp_path):
    p = tmp_path / "bad.png"
    p.write_bytes(b"not an image")
    with pytest.raises(ValueError, match="bad.png"):
        load_screens([str(p)], "ios")
