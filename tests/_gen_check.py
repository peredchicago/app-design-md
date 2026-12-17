import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import synth  # noqa: E402
from PIL import Image  # noqa: E402

out = HERE / "_out"
out.mkdir(exist_ok=True)
for n in ("LIGHT", "DARK", "PHOTO"):
    im = synth.make_screen(getattr(synth, "TRUTH_" + n))
    im.save(out / ("truth_%s.png" % n.lower()))
    print(n, im.size)
print("reopened", Image.open(out / "truth_light.png").size)
