"""Independent pixel checks used to write examples/*/COMPARAISON.md (does not use the analyzer).

  python scripts/pixel_probe.py IMG color X Y            exact hex of one pixel
  python scripts/pixel_probe.py IMG mode X Y W H         most frequent exact hex in a box (+ share)
  python scripts/pixel_probe.py IMG ink X Y W H          pixel farthest from the box's mode (text ink)
  python scripts/pixel_probe.py IMG vext X Y W H         rows/cols where pixels differ from the box mode
"""
import sys
from collections import Counter

from PIL import Image


def main(a):
    img = Image.open(a[0]).convert("RGB")
    op, n = a[1], [int(v) for v in a[2:]]
    hexs = lambda p: "#%02X%02X%02X" % p
    if op == "color":
        print(hexs(img.getpixel((n[0], n[1]))), "@", n[0], n[1])
        return
    x, y, w, h = n
    box = [(i, j, img.getpixel((i, j))) for j in range(y, y + h) for i in range(x, x + w)]
    mode, cnt = Counter(p for _, _, p in box).most_common(1)[0]
    if op == "mode":
        print(hexs(mode), "share %.2f" % (cnt / len(box)))
    elif op == "ink":
        i, j, p = max(box, key=lambda t: sum((u - v) ** 2 for u, v in zip(t[2], mode)))
        print(hexs(p), "@", i, j, "(box mode %s)" % hexs(mode))
    elif op == "vext":
        diff = [(i, j) for i, j, p in box if max(abs(u - v) for u, v in zip(p, mode)) > 40]
        ys = sorted({j for _, j in diff})
        xs = sorted({i for i, _ in diff})
        print("ink rows %d..%d (%d px), cols %d..%d, box mode %s" % (ys[0], ys[-1], ys[-1] - ys[0] + 1,
              xs[0], xs[-1], hexs(mode)) if ys else "no ink")


if __name__ == "__main__":
    main(sys.argv[1:])
