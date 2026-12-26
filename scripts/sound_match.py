"""Does a finished video's sound still match the mix it was made from? Finds the short glitches a bad AAC encode adds.
usage: .venv/Scripts/python.exe scripts/sound_match.py <mix.wav> <video.mp4> [more videos]
FAIL when any 0.1 s differs from the mix by more than -18 dBFS (clean encodes: about -25; ffmpeg's own aac: -2 to -8)."""
import os
import subprocess
import sys

import imageio_ffmpeg
import numpy as np

FF, LIMIT = imageio_ffmpeg.get_ffmpeg_exe(), -18.0


def read(path):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-vn", "-f", "f32le", "-ac", "2", "-ar", "48000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


mix, bad = read(sys.argv[1]), False
for path in sys.argv[2:]:
    snd = read(path)
    n = min(len(mix), len(snd)) // 4800 * 4800
    db = 20 * np.log10(np.maximum(np.abs(mix[:n] - snd[:n]).max(1).reshape(-1, 4800).max(1), 1e-9))
    worst = [(round(float(k) * 0.1, 1), round(float(db[k]), 1)) for k in np.argsort(db)[::-1][:4]]
    fail = db.max() > LIMIT or abs(len(mix) - len(snd)) > 4800
    bad |= bool(fail)
    print("FAIL" if fail else "PASS", path, "worst (second, dB):", worst)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "roblox"))
import checklog
checklog.record("sound_match", not bad, os.path.basename(sys.argv[2]), " ".join(sys.argv[2:]))
sys.exit(bad)
