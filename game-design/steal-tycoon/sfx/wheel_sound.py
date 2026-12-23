"""Wheel_Spin.wav for the Lucky Wheel: one tick per wedge, slowing down exactly like SpinWheel in monster_lab_game.verse (0.35 s wind-up, then a cubic
ease-out over SpinSeconds = 6), then a bright win chord. Made here with numpy, so there are no rights to clear. python sfx/wheel_sound.py"""
import numpy as np, wave
SR = 48000; WIND, SPIN, TURN = .35, 6.0, 1980.0; N = int(SR * (WIND + SPIN + 2.6)); out = np.zeros(N); rng = np.random.default_rng(3)
def add(at, x): i = int(at * SR); x = x[:max(0, N - i)]; out[i:i + len(x)] += x
def env(n, d): return np.exp(-np.arange(n) / SR / d)
n = int(.05 * SR); tt = np.arange(n) / SR
ticks = [WIND + SPIN * (1 - (1 - a / TURN) ** (1 / 3)) for a in np.arange(22.5, TURN, 45.0)]
for k, t in enumerate(ticks):
    slow = k / len(ticks); f = 1500 + 500 * (k % 2) * .3 + 300 * slow
    add(t, (np.sin(2 * np.pi * f * tt) * env(n, .006) * .5 + rng.normal(0, 1, n) * env(n, .0018) * .35 + np.sin(2 * np.pi * 320 * tt) * env(n, .012) * .45) * (.45 + .55 * slow))
m = int(WIND * SR); add(0, np.sin(2 * np.pi * np.cumsum(np.linspace(260, 150, m)) / SR) * np.hanning(m) * .3)
end = WIND + SPIN + .05
for i, f in enumerate((523.25, 659.25, 783.99, 1046.5, 1318.5)):
    q = int(2.2 * SR); t = np.arange(q) / SR; add(end + i * .07, (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .15 * np.sin(6 * np.pi * f * t)) * env(q, .55) * np.minimum(1, t / .004) * .26)
out = np.tanh(out * 1.1); out *= .89 / np.abs(out).max()
with wave.open('uefn/sfx/Wheel_Spin.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())
print('ticks', len(ticks), 'last at', round(ticks[-1], 2), 'long', round(N / SR, 2))
