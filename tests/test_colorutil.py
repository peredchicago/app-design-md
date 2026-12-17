import numpy as np

from app_design_md.colorutil import delta_e, hex_to_rgb, rgb_to_hex, rgb_to_lab


def test_hex_roundtrip():
    assert hex_to_rgb("#AABBCC") == (170, 187, 204)
    assert rgb_to_hex((170, 187, 204)) == "#AABBCC"
    assert rgb_to_hex((0, 0, 0)) == "#000000"


def test_white_lab_and_zero_delta():
    lab = rgb_to_lab(hex_to_rgb("#FFFFFF"))
    assert abs(lab[0] - 100) < 0.05
    assert abs(lab[1]) < 0.05 and abs(lab[2]) < 0.05
    assert float(delta_e(lab, lab)) == 0.0


def test_array_input_shape():
    arr = np.zeros((4, 5, 3), dtype=np.uint8)
    assert rgb_to_lab(arr).shape == (4, 5, 3)


def test_ciede2000_sharma_reference():
    d = delta_e(np.array([50, 2.6772, -79.7751]), np.array([50, 0, -82.7485]))
    assert abs(float(d) - 2.0425) < 0.001


def test_delta_e_broadcast():
    a = np.array([[50, 2.6772, -79.7751], [50, 0, -82.7485]])
    d = delta_e(a, np.array([50, 0, -82.7485]))
    assert d.shape == (2,)
    assert abs(d[0] - 2.0425) < 0.001 and d[1] == 0
