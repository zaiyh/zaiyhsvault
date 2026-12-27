"""Class Photo: graded frames + voice + the planned sounds -> a clip. No music yet (not chosen).
usage: clip.py <graded dir> <out.mp4>     frames and voice share one clock: frame n is n / 30 s"""
import glob, os, subprocess, sys, wave
import numpy as np, imageio_ffmpeg
SR, FPS = 48000, 30
# sound, start s, dB, longest s
SFX = [("room_tone", 0, -26, 99), ("click", 0.14, -12, 1), ("click", 0.52, -12, 1), ("click", 0.91, -12, 1), ("click", 1.66, -12, 1), ("click", 1.91, -12, 1), ("click", 2.16, -10, 1),   # each tap as it lands
      
       ("step_2", 2.95, -16, 1), ("step_3", 3.45, -16, 1), ("step_2", 3.95, -16, 1),   # s3: his steps past the board
       ("marker_write", 0.2, -28, 99), ("click", 5.14, -9, 1), ("click", 5.49, -9, 1),
       ("school_hall", 6.57, -22, 1.9), ("tiny_feet", 8.48, -14, 0.5), ("marker_write", 11.14, -12, 1.15)]
def load(p):
    w = wave.open(p); assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (SR, 1, 2), p
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
fr = sorted(glob.glob(os.path.join(sys.argv[1], "[0-9]*.jpg"))); ns = [int(os.path.basename(f)[:-4]) for f in fr]
assert ns == list(range(len(ns))), "frames missing"
n = int(len(fr) / FPS * SR); mix = np.zeros(n, np.float32); v = load("audio/class-photo/narration.wav")[:n]; mix[:len(v)] += v
for name, t, db, most in SFX:
    x = load(f"sfx/{name}.wav"); i = int(t * SR)
    if i >= n: continue
    k = min(n - i, int(most * SR)); x = np.tile(x, k // len(x) + 1)[:k] if most > 5 else x[:k].copy(); x = x.copy()
    f = min(len(x) // 4, 960); x[-f:] *= np.linspace(1, 0, f); mix[i:i + len(x)] += x * 10 ** (db / 20)
pk = float(np.abs(mix).max()); mix *= min(1, 0.95 / pk); wav = sys.argv[2][:-4] + ".wav"
with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
w0 = len(os.path.basename(fr[0])) - 4
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(sys.argv[1], f"%0{w0}d.jpg"), "-i", wav, "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[2]], check=True)
os.remove(wav); print(sys.argv[2], len(fr), "frames, peak before limiting %.2f" % pk)
