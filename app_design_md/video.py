"""Key-frame extraction from screen recordings (ffmpeg, OpenCV fallback)."""
import glob
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

SCENE_THRESHOLD = 0.08  # UI screen changes on mostly white apps score only ~0.1; duplicates are removed by phash
SETTLE_SECONDS = 0.4
HAMMING_DUPLICATE = 6
CV_SAMPLE_FPS = 5.0
CV_DIFF_THRESHOLD = 12.0  # mean absolute gray difference (0-255) on 64 px wide frames


def _runs(exe):
    try:
        subprocess.run([exe, "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                       check=False, timeout=30)
        return True
    except (OSError, subprocess.SubprocessError):
        return False


def find_ffmpeg():
    """Path of a working ffmpeg, or None."""
    env = os.environ.get("APP_DESIGN_MD_FFMPEG")
    if env and _runs(env):
        return env
    exe = shutil.which("ffmpeg")
    if exe and _runs(exe):
        return exe
    local = os.environ.get("LOCALAPPDATA")
    if local:
        pattern = os.path.join(glob.escape(local), "Microsoft", "WinGet", "Packages",
                               "*", "*", "bin", "ffmpeg.exe")
        for cand in sorted(glob.glob(pattern)):
            if _runs(cand):
                return cand
    return None


def _gray(img):
    if isinstance(img, Image.Image):
        arr = np.array(img.convert("RGB"))
    else:
        arr = np.asarray(img)
    if arr.ndim == 3:
        if arr.shape[2] == 4:
            arr = arr[:, :, :3]
        arr = cv2.cvtColor(np.ascontiguousarray(arr.astype(np.uint8)), cv2.COLOR_RGB2GRAY)
    return arr.astype(np.uint8)


def phash(img) -> int:
    """64-bit perceptual hash (DCT of a 32x32 gray image, low-frequency 8x8 block)."""
    small = cv2.resize(_gray(img), (32, 32), interpolation=cv2.INTER_AREA).astype(np.float32)
    block = cv2.dct(small)[:8, :8].flatten()
    med = float(np.median(block))
    value = 0
    for b in block:
        value = (value << 1) | int(b > med)
    return value


def _hamming(a, b):
    return bin(a ^ b).count("1")


def _settle(t, t2):
    return t + min(SETTLE_SECONDS, max(0.0, (t2 - t) / 2.0))


def _scenes_ffmpeg(ffmpeg, video):
    cmd = [ffmpeg, "-hide_banner", "-nostats", "-i", str(video), "-an", "-vf",
           "select='eq(n,0)+gt(scene,%s)',showinfo" % SCENE_THRESHOLD, "-f", "null", "-"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    except OSError as e:
        raise ValueError("cannot run ffmpeg on video: %s (%s)" % (video, e)) from e
    err = proc.stderr or ""
    if proc.returncode != 0:
        raise ValueError("cannot read video: %s" % video)
    times = [float(m) for m in re.findall(r"pts_time:\s*([0-9.]+)", err)]
    m = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", err)
    duration = None
    if m:
        duration = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    if not times:
        raise ValueError("cannot read video: %s (no frames)" % video)
    if duration is None or duration < times[-1]:
        duration = times[-1] + 1.0
    return sorted(set(times)), duration


def _find_ffprobe(ffmpeg=None):
    ffmpeg = ffmpeg or find_ffmpeg()
    if ffmpeg:
        folder = os.path.dirname(os.path.abspath(ffmpeg))
        for name in ("ffprobe", "ffprobe.exe"):
            cand = os.path.join(folder, name)
            if os.path.isfile(cand):
                return cand
    return shutil.which("ffprobe")


def probe_video(video, ffmpeg=None):
    """Codec, pix_fmt, color_range, color_space of the first video stream ("" when absent), or None."""
    ffprobe = _find_ffprobe(ffmpeg)
    if not ffprobe:
        return None
    cmd = [ffprobe, "-v", "error", "-select_streams", "v:0", "-show_entries",
           "stream=codec_name,pix_fmt,color_range,color_space", "-of", "json", str(video)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=60)
        if proc.returncode != 0:
            return None
        stream = json.loads(proc.stdout or "{}")["streams"][0]
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, IndexError):
        return None
    return {"codec": str(stream.get("codec_name") or ""),
            "pix_fmt": str(stream.get("pix_fmt") or ""),
            "color_range": str(stream.get("color_range") or ""),
            "color_space": str(stream.get("color_space") or "")}


_MATRIX = {"bt709": "bt709", "bt470bg": "bt601", "smpte170m": "bt601",
           "bt2020nc": "bt2020", "bt2020c": "bt2020"}


def _full_range(info):
    return info["color_range"] in ("pc", "jpeg") or info["pix_fmt"].startswith("yuvj")


def _scale_filter(info):
    """Explicit YUV->RGB conversion for the frame grab (None keeps ffmpeg's implicit defaults)."""
    if not info:
        return None
    f = "scale=in_range=%s:out_range=pc" % ("pc" if _full_range(info) else "tv")
    matrix = _MATRIX.get(info["color_space"])
    if matrix:
        f += ":in_color_matrix=%s" % matrix
    return f


def _subsampling(pix_fmt):
    for tag, name in (("420", "4:2:0"), ("422", "4:2:2"), ("411", "4:1:1"), ("410", "4:1:0")):
        if tag in pix_fmt:
            return name
    if pix_fmt.startswith(("nv12", "nv21", "p010", "p016")):
        return "4:2:0"
    return None


def video_warnings(info, ffmpeg_found=True):
    """Short English sentences about colour accuracy losses for this video."""
    if not ffmpeg_found:
        return ["ffmpeg not found: OpenCV decodes the video; colour range and subsampling not checked."]
    if not info:
        return ["ffprobe not found: colour range and subsampling not checked."]
    out = []
    sub = _subsampling(info["pix_fmt"])
    if sub:
        codec = {"h264": "H.264", "hevc": "HEVC"}.get(info["codec"], info["codec"].upper() or "Video")
        out.append("%s with %s chroma subsampling (%s): colour is stored at lower resolution than brightness, so thin "
                   "text, hairlines and small icons lose colour accuracy; prefer screenshots for "
                   "exact colours." % (codec, sub, info["pix_fmt"]))
    if not _full_range(info):
        if info["color_range"] in ("tv", "mpeg"):
            out.append("limited colour range (16-235) converted to full range (0-255).")
        else:
            out.append("colour range not tagged: assumed limited (16-235), converted to full range (0-255).")
    return out


def _grab_ffmpeg(ffmpeg, video, t, dest, vf=None):
    cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-ss", "%.3f" % t,
           "-i", str(video), "-frames:v", "1"]
    if vf:
        cmd += ["-vf", vf, "-pix_fmt", "rgb24"]
    cmd.append(str(dest))
    subprocess.run(cmd, capture_output=True, check=False)
    return dest.exists()


def _raw_ffmpeg(ffmpeg, video, tmp, vf=None):
    starts, duration = _scenes_ffmpeg(ffmpeg, video)
    out = []
    for i, t in enumerate(starts):
        t2 = starts[i + 1] if i + 1 < len(starts) else duration
        dest = tmp / ("raw_%03d.png" % (i + 1))
        if _grab_ffmpeg(ffmpeg, video, _settle(t, t2), dest, vf):
            out.append(dest)
        elif _grab_ffmpeg(ffmpeg, video, t, dest, vf):
            out.append(dest)
    return out


def _raw_opencv(video, tmp):
    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        raise ValueError("cannot read video: %s" % video)
    fps = cap.get(cv2.CAP_PROP_FPS) or 0.0
    if fps <= 0 or fps > 240:
        fps = 30.0
    step = max(1, int(round(fps / CV_SAMPLE_FPS)))
    samples = []  # (time, small gray, frame bgr)
    idx = 0
    while True:
        ok = cap.grab()
        if not ok:
            break
        if idx % step == 0:
            ok, frame = cap.retrieve()
            if not ok:
                break
            h, w = frame.shape[:2]
            small = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY),
                               (64, max(1, int(round(64.0 * h / w)))), interpolation=cv2.INTER_AREA)
            samples.append((idx / fps, small.astype(np.float32), frame))
        idx += 1
    cap.release()
    if not samples:
        raise ValueError("cannot read video: %s (no frames)" % video)
    # scene starts = first sample + every sample differing from the previous one
    starts = [0]
    for i in range(1, len(samples)):
        if float(np.mean(np.abs(samples[i][1] - samples[i - 1][1]))) > CV_DIFF_THRESHOLD:
            starts.append(i)
    end_time = samples[-1][0] + 1.0 / CV_SAMPLE_FPS
    out = []
    for k, s in enumerate(starts):
        t = samples[s][0]
        t2 = samples[starts[k + 1]][0] if k + 1 < len(starts) else end_time
        target = _settle(t, t2)
        hi = starts[k + 1] if k + 1 < len(starts) else len(samples)
        best = min(range(s, hi), key=lambda j: abs(samples[j][0] - target))
        dest = tmp / ("raw_%03d.png" % (k + 1))
        # not cv2.imwrite: on Windows it writes nothing, silently, when the path has an accent
        Image.fromarray(cv2.cvtColor(samples[best][2], cv2.COLOR_BGR2RGB)).save(dest)
        out.append(dest)
    return out


def extract_keyframes(video_path, out_dir, info=None):
    """Write one settled frame per scene as frame_001.png... and return their paths."""
    video = Path(video_path)
    if not video.is_file():
        raise ValueError("cannot read video: %s (file not found)" % video)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / "_raw_frames"
    tmp.mkdir(exist_ok=True)
    try:
        ffmpeg = find_ffmpeg()
        if ffmpeg:
            if info is None:
                info = probe_video(video, ffmpeg)
            raws = _raw_ffmpeg(ffmpeg, video, tmp, _scale_filter(info))
        else:
            raws = _raw_opencv(video, tmp)
        if not raws:
            raise ValueError("cannot read video: %s (no key frames)" % video)
        kept = []
        hashes = []
        for p in raws:
            with Image.open(p) as im:
                h = phash(im)
            if any(_hamming(h, k) <= HAMMING_DUPLICATE for k in hashes):
                continue
            hashes.append(h)
            kept.append(p)
        result = []
        for i, p in enumerate(kept, 1):
            dest = out_dir / ("frame_%03d.png" % i)
            if dest.exists():
                dest.unlink()
            shutil.move(str(p), str(dest))
            result.append(dest)
        return result
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
