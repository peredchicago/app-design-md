from dataclasses import dataclass


@dataclass
class TextLine:
    file: str
    text: str
    box: tuple  # (x, y, w, h) px, tight ink box
    size_pt: float
    cap_px: float
    x_px: float
    weight: int
    fg: str
    bg: str
    baseline_y: float
    left_x: float
    score: float


def read_text(screen) -> list:
    raise NotImplementedError("read_text")


def analyze_typography(screens, lines_by_screen) -> dict:
    raise NotImplementedError("analyze_typography")
