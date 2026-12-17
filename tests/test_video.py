import io
import subprocess

import pytest
from PIL import Image

import synth
from app_design_md import video as video_mod
from app_design_md.video import extract_keyframes, phash

W, H = 584, 1266  # even width required by yuv420p (585 is odd)


def bits(a, b):
    return bin(a ^ b).count("1")


@pytest.fixture(scope="module")
def video(tmp_path_factory):
    ffmpeg = video_mod.find_ffmpeg()
    if ffmpeg is None:
        pytest.skip("ffmpeg not available")
    d = tmp_path_factory.mktemp("vid")
    specs = [synth.TRUTH_LIGHT, synth.TRUTH_DARK, synth.TRUTH_PHOTO, synth.TRUTH_LIGHT]
    cmd = [ffmpeg, "-y", "-loglevel", "error"]
    for i, s in enumerate(specs):
        p = d / ("f%d.png" % i)
        synth.make_screen(s).resize((W, H), Image.LANCZOS).save(p)
        cmd += ["-loop", "1", "-framerate", "30", "-t", "1.5", "-i", str(p)]
    out = d / "v.mp4"
    cmd += ["-filter_complex", "concat=n=4:v=1:a=0,format=yuv420p", "-r", "30",
            "-c:v", "libx264", str(out)]
    subprocess.run(cmd, check=True)
    return out, d


def test_keyframes(video):
    out, d = video
    frames = extract_keyframes(out, d / "kf")
    assert len(frames) == 3


def test_phash():
    a = synth.make_screen(synth.TRUTH_LIGHT)
    b = synth.make_screen(synth.TRUTH_DARK)
    buf = io.BytesIO()
    a.save(buf, "JPEG", quality=80)
    aj = Image.open(io.BytesIO(buf.getvalue()))
    assert bits(phash(a), phash(aj)) <= 4
    assert bits(phash(a), phash(b)) >= 10


def test_keyframes_on_similar_white_screens(tmp_path):
    """Real UI changes between mostly white screens score only ~0.1 in ffmpeg's scene metric."""
    from pathlib import Path
    ffmpeg = video_mod.find_ffmpeg()
    if ffmpeg is None:
        pytest.skip("ffmpeg not available")
    shots = Path(__file__).resolve().parents[1] / "examples" / "github" / "screens"
    names = ["github_repo", "github_issues", "github_explore", "github_repo"]
    cmd = [ffmpeg, "-y", "-loglevel", "error"]
    for n in names:
        cmd += ["-loop", "1", "-framerate", "30", "-t", "1.5", "-i", str(shots / (n + ".png"))]
    out = tmp_path / "gh.mp4"
    cmd += ["-filter_complex", "concat=n=4:v=1:a=0,scale=584:1264,format=yuv420p", "-r", "30",
            "-c:v", "libx264", str(out)]
    subprocess.run(cmd, check=True)
    assert len(extract_keyframes(out, tmp_path / "kf")) == 3
