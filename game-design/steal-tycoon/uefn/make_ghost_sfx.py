"""Ghost Cloak whoosh, made from noise and sines (no downloads): an airy breath that sweeps up, with a wobbling 'oooh' under it.
python make_ghost_sfx.py -> sfx/Ghost_Cloak.wav"""
import os, wave
import numpy as np
R = 44100; T = 1.1; t = np.arange(int(R * T)) / R; rng = np.random.default_rng(4)
def band(x, f, q):   # state-variable band-pass whose centre f moves
    lo = bp = 0.0; out = np.empty_like(x)
    for i, v in enumerate(x):
        k = 2 * np.sin(np.pi * min(f[i], 9000) / R); lo += k * bp; hi = v - lo - bp / q; bp += k * hi; out[i] = bp
    return out / np.abs(out).max()
air = band(rng.normal(size=t.size), 350 + 2600 * np.sin(np.pi * np.clip(t / 0.8, 0, 1)) ** 2, 2.5) * np.exp(-((t - 0.32) / 0.22) ** 2)
f = 330 + 190 * np.sin(np.pi * np.clip(t / 0.9, 0, 1)) + 14 * np.sin(2 * np.pi * 6.5 * t); ph = 2 * np.pi * np.cumsum(f) / R
ooh = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3.01 * ph)) * np.clip(t / 0.12, 0, 1) * np.exp(-2.6 * t)
x = 0.75 * air + 0.38 * ooh; d = int(R * 0.09); y = x.copy()
for n, g in ((1, .35), (2, .18), (3, .08)): y[n * d:] += g * x[:-n * d]
y *= np.clip((T - t) / 0.15, 0, 1); y = y / np.abs(y).max() * 0.8
with wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sfx', 'Ghost_Cloak.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y * 32767).astype('<i2').tobytes())
print('peak', round(float(np.abs(y).max()), 2), 'loudness', round(float(20 * np.log10(np.sqrt((y ** 2).mean()))), 1), 'dB', 'secs', T)
