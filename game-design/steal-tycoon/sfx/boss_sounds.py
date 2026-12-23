"""Boss fight sounds, made here (no credits): Boss_Roar = his own cry slowed down with a sub growl and a big-room echo;
Mini_Grab = a glassy sparkle for picking up a mini universe. .venv python sfx/boss_sounds.py   -> uefn/sfx/*.wav"""
import os, subprocess, wave, imageio_ffmpeg
import numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uefn', 'sfx'); SR = 44100; rng = np.random.default_rng(7)
def load(f): return np.frombuffer(subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.int16) / 32768
def save(n, x):
    x = x / np.abs(x).max() * .92; k = int(.02 * SR); x[-k:] *= np.linspace(1, 0, k); f = wave.open(os.path.join(V, n), 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype(np.int16).tobytes()); f.close(); print(n, round(len(x) / SR, 2), 's, rms', round(float(np.sqrt((x ** 2).mean())), 3))
def slow(x, k): return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)
c = load(os.path.join(V, 'Cry_Spiralord.mp3')); n = int(3.4 * SR); y = np.zeros(n); t = np.arange(n) / SR
for k, g in ((.52, 1.0), (.39, .8), (.66, .45)): s = slow(c, k)[:n]; y[:len(s)] += g * s / max(1e-6, np.abs(s).max())
env = np.clip(t / .12, 0, 1) * np.exp(-np.clip(t - 1.1, 0, None) * 1.7); y += env * (.55 * np.sin(2 * np.pi * (46 - 6 * t) * t + 3 * np.sin(2 * np.pi * 23 * t)))
for d, g in ((.11, .35), (.23, .27), (.41, .2), (.67, .13)): k = int(d * SR); y[k:] += g * y[:-k]
save('Boss_Roar.wav', np.tanh(1.6 * y))
n = int(.75 * SR); t = np.arange(n) / SR; y = np.zeros(n)
for i, f in enumerate((1318.5, 1760, 2217.5, 2637, 3520)): s = np.clip(t - .045 * i, 0, None); y += (t >= .045 * i) * np.exp(-s * 9) * (np.sin(2 * np.pi * f * s) + .35 * np.sin(2 * np.pi * f * 2.76 * s) * np.exp(-s * 12)) * .8 ** i
save('Mini_Grab.wav', y)
