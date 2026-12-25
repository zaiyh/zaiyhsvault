"""Soft versions of two library sounds that are hard clicks as recorded (zaiyh, 2026-12-25, Streetlight: "the clicking
sound effect in the beginning was hard"):
  electric_soft  from electric_crackle: 12 sharp clicks a second -> a dull, even fizz (lows and highs off, peaks pressed)
  clock_soft     from clock_tick (10 ticks a second): one muffled tick every half second, as a wall clock ticks
usage (studio folder): .venv\\Scripts\\python.exe scripts/sfx_soft.py"""
import subprocess, wave, numpy as np, imageio_ffmpeg
SR = 48000
def load(k): return np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", f"sfx/{k}.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def band(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 4) / np.sqrt(1 + (f / hi) ** 6), len(x))
def save(k, x, peak):
    x = x * peak / np.abs(x).max()
    with wave.open(f"sfx/{k}.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
    print(f"{k}: {len(x) / SR:.2f} s, peak over average {20 * np.log10(np.abs(x).max() / np.sqrt((x ** 2).mean())):.0f} dB")
x = load("electric_crackle")
for hi in (3000, 2200):                       # twice: soften, even the level out over 60 ms, press what still sticks out
    x = band(x, 300, hi); w = int(.06 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same")); x = x / (e + .3 * np.sqrt((x ** 2).mean()))
    x = np.tanh(x / 1.5)
save("electric_soft", band(x, 300, 2200), .5)
x = load("clock_tick"); d = int(.09 * SR); a = int(.005 * SR); out = np.zeros(4 * SR)
tick = band(x, 200, 1800); n = SR // 10; p = [i * n + int(np.abs(tick[i * n:(i + 1) * n]).argmax()) for i in range(1, 9)]
env = np.r_[np.linspace(0, 1, a), np.exp(-np.arange(d - a) / (.018 * SR))]
for i in range(8): j = p[i % 2]; s = i * SR // 2 + 2000; out[s:s + d] += tick[j - a:j - a + d] * env * (1 if i % 2 else .8)
save("clock_soft", out, .5)
