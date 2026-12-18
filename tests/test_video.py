import io
import subprocess

import pytest
from PIL import Image

import synth
from app_design_md import video as video_mod
from app_design_md.video import _scale_filter, extract_keyframes, phash, probe_video, video_warnings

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


def _info(codec="h264", pix_fmt="yuv420p", color_range="tv", color_space="bt709"):
    return {"codec": codec, "pix_fmt": pix_fmt, "color_range": color_range, "color_space": color_space}


def test_scale_filter():
    assert _scale_filter(_info()) == "scale=in_range=tv:out_range=pc:in_color_matrix=bt709"
    assert _scale_filter(_info(color_range="pc", color_space="smpte170m")) == \
        "scale=in_range=pc:out_range=pc:in_color_matrix=bt601"
    assert _scale_filter(_info(pix_fmt="yuvj420p", color_range="", color_space="")) == \
        "scale=in_range=pc:out_range=pc"
    assert _scale_filter(_info(color_range="", color_space="")) == "scale=in_range=tv:out_range=pc"
    assert _scale_filter(_info(color_space="bt2020nc")).endswith(":in_color_matrix=bt2020")
    assert _scale_filter(None) is None


def test_video_warnings():
    w = video_warnings(_info())
    assert len(w) == 2
    assert "H.264" in w[0] and "4:2:0" in w[0] and "yuv420p" in w[0]
    assert "limited colour range (16-235)" in w[1]
    assert video_warnings(_info(pix_fmt="yuv444p", color_range="pc")) == []
    w = video_warnings(_info(codec="hevc", pix_fmt="yuv422p10le", color_range="", color_space=""))
    assert "HEVC" in w[0] and "4:2:2" in w[0]
    assert "not tagged" in w[1]
    assert video_warnings(None) == ["ffprobe not found: colour range and subsampling not checked."]
    assert "ffmpeg not found" in video_warnings(None, ffmpeg_found=False)[0]


BANDS = ["#1ED760", "#2A2A2A", "#FFFFFF", "#000000", "#DA1249", "#0D73EC"]


def _rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


@pytest.mark.parametrize("rng", ["tv", "pc"])
def test_keyframe_colours_h264(tmp_path, rng):
    import numpy as np
    ffmpeg = video_mod.find_ffmpeg()
    if ffmpeg is None or video_mod._find_ffprobe(ffmpeg) is None:
        pytest.skip("ffmpeg/ffprobe not available")
    enc = subprocess.run([ffmpeg, "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
    if "libx264" not in enc:
        pytest.skip("libx264 not available")
    src = Image.new("RGB", (600, 400))
    for i, c in enumerate(BANDS):
        src.paste(_rgb(c), (i * 100, 0, (i + 1) * 100, 400))
    png = tmp_path / "bands.png"
    src.save(png)
    out = tmp_path / ("v_%s.mp4" % rng)
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", "1",
                    "-i", str(png), "-vf", "scale=out_range=%s:out_color_matrix=bt709" % rng,
                    "-color_range", rng, "-colorspace", "bt709", "-color_primaries", "bt709",
                    "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "12",
                    str(out)], check=True)
    assert probe_video(out)["color_range"] == rng
    frames = extract_keyframes(out, tmp_path / "kf")
    arr = np.array(Image.open(frames[0]).convert("RGB")).astype(int)
    for i, c in enumerate(BANDS):
        centre = arr[:, i * 100 + 30:(i + 1) * 100 - 30].reshape(-1, 3)
        med = np.median(centre, axis=0)
        assert np.all(np.abs(med - np.array(_rgb(c))) <= 3), (c, med)
    white = np.median(arr[:, 230:270].reshape(-1, 3), axis=0)
    black = np.median(arr[:, 330:370].reshape(-1, 3), axis=0)
    assert white.min() >= 252 and black.max() <= 3
