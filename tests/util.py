"""Shared helpers for tests."""
import numpy as np

import synth
from app_design_md.colorutil import delta_e, hex_to_rgb, rgb_to_lab
from app_design_md.screens import load_screens


def write_png(spec, path):
    synth.make_screen(spec).save(path)
    return str(path)


def write_jpeg(spec, path, quality=80):
    synth.save_jpeg(synth.make_screen(spec), path, quality)
    return str(path)


def load_one(spec, folder, name="s.png", jpeg=False, platform="ios"):
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / name
    (write_jpeg if jpeg else write_png)(spec, p)
    return load_screens([str(p)], platform)[0]


def de_hex(a, b):
    la = rgb_to_lab(np.array(hex_to_rgb(a), dtype=np.float64))
    lb = rgb_to_lab(np.array(hex_to_rgb(b), dtype=np.float64))
    return float(delta_e(la, lb))


def num(m):
    """Value of a measurement dict, or the number itself."""
    return m["value"] if isinstance(m, dict) else m
