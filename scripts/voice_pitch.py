"""Measure a voice's pitch (median F0 and spread) and brightness, to match a narrator to a reference.
usage: python voice_pitch.py file [file ...]   (audio or video; first 60 s)"""
import sys, subprocess, numpy as np, imageio_ffmpeg
SR, N, HOP = 16000, 800, 320  # 50 ms frames, 20 ms hop

def f0_track(a):
    """Plain YIN per frame; returns voiced F0 values in Hz (60-500)."""
    lo, hi, out = SR // 500, SR // 60, []
    for i in range(0, len(a) - N - hi, HOP):
        x = a[i:i + N + hi]
        if np.sqrt(np.mean(x[:N] ** 2)) < 0.01: continue  # silence
        d = np.array([np.sum((x[:N] - x[t:t + N]) ** 2) for t in range(hi)])
        c = d[1:] * np.arange(1, hi) / np.maximum(np.cumsum(d[1:]), 1e-9)
        t = np.argmax(c[lo:] < 0.15)
        if c[lo + t] < 0.15: out.append(SR / (lo + t + 1))
    return np.array(out)

for f in sys.argv[1:]:
    a = np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", f, "-t", "60", "-vn", "-ac", "1",
                                      "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16) / 32768.0
    f0 = f0_track(a); st = 12 * np.log2(f0 / 100)
    spec = np.abs(np.fft.rfft(a[:len(a) // N * N].reshape(-1, N) * np.hanning(N), axis=1))
    loud = spec.sum(1) > np.percentile(spec.sum(1), 50)
    cent = (spec[loud] @ np.fft.rfftfreq(N, 1 / SR)) / spec[loud].sum(1)
    print(f"{f[-55:]}: F0 median {np.median(f0):.0f} Hz (p10 {np.percentile(f0, 10):.0f}, p90 {np.percentile(f0, 90):.0f}), "
          f"spread {np.std(st):.1f} st, brightness {np.median(cent):.0f} Hz")
