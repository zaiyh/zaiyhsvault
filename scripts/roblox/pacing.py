"""Measure shot pacing vs narration in Old Souls videos (and ours). usage: python pacing.py out.json video1 [video2 ...]"""
import json, subprocess, sys
import numpy as np, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 64, 112


def frames(path):
    p = subprocess.run([FF, "-v", "error", "-i", path, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W).astype(np.float32)


def fps(path):
    err = subprocess.run([FF, "-i", path], capture_output=True, text=True).stderr
    import re
    return float(re.search(r"([\d.]+) fps", err).group(1))


def cuts(f, rate):
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    med = np.median(d)
    out = [0]
    for i in range(1, len(d)):
        if d[i] > max(18, 6 * med):
            # skip a one-frame flash: frame i+2 looks like frame i again
            if i + 2 < len(f) and np.abs(f[i + 2] - f[i]).mean() < 0.5 * d[i]:
                continue
            if (i + 1 - out[-1]) / rate >= 0.2:  # one cut per transition
                out.append(i + 1)
    return [c / rate for c in out], len(f) / rate


def words(path):
    from faster_whisper import WhisperModel
    pcm = subprocess.run([FF, "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a, word_timestamps=True, vad_filter=False)
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]


res = {}
for v in sys.argv[2:]:
    r = fps(v)
    c, dur = cuts(frames(v), r)
    res[v] = {"fps": r, "dur": dur, "cuts": c, "words": words(v)}
    print(v, f"{len(c)} shots, {dur:.1f}s, {len(res[v]['words'])} words", flush=True)
json.dump(res, open(sys.argv[1], "w"))
