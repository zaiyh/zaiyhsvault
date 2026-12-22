"""Median voice pitch in Hz (autocorrelation on voiced 40 ms frames, 70-350 Hz).
usage: python voice_pitch.py <voice.wav> [start_s end_s]   (optional time range, e.g. one character's line)
Stage 2 wants the Hz before and after VOICE_PITCH_ST written in notes.md (Old Souls ~186 Hz; our +3.5 st reads ~160 Hz)."""
import sys, subprocess
import numpy as np, imageio_ffmpeg

sr = 16000
raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
if len(sys.argv) > 3: a = a[int(float(sys.argv[2]) * sr):int(float(sys.argv[3]) * sr)]
n, hop, lo, hi = 640, 160, sr // 350, sr // 70
f0 = []
for i in range(0, len(a) - n, hop):
    x = a[i:i + n] - a[i:i + n].mean()
    if np.sqrt((x ** 2).mean()) < 0.02: continue          # silence
    c = np.correlate(x, x, "full")[n - 1:]
    k = lo + int(np.argmax(c[lo:hi]))
    if c[k] > 0.5 * c[0]: f0.append(sr / k)               # voiced only
f0 = np.array(f0)
assert len(f0) > 10, "too little voiced speech to measure"
print(f"{sys.argv[1]}: median {np.median(f0):.1f} Hz (10-90%: {np.percentile(f0, 10):.0f}-{np.percentile(f0, 90):.0f} Hz, {len(f0)} voiced frames)")
