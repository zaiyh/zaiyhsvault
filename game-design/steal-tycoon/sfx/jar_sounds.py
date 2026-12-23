"""Mystery Jar sounds, made here (no credits): Jar_Rattle = the lid clattering on glass, faster and louder for 2.5 s; Jar_Burst = glass smash, a wet splat
and a rising chime. .venv python sfx/jar_sounds.py   -> uefn/sfx/*.wav"""
import os, wave
import numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uefn', 'sfx'); SR = 44100; rng = np.random.default_rng(3)
def save(n, x):
    x = x / np.abs(x).max() * .92; k = int(.03 * SR); x[-k:] *= np.linspace(1, 0, k); f = wave.open(os.path.join(V, n), 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype('<i2').tobytes()); f.close(); print(n, round(len(x) / SR, 2), 's, loudness', round(float(np.sqrt((x ** 2).mean())), 3))
def ping(y, at, f, dur, g):                                            # one struck piece of glass or metal: a few out-of-tune partials
    i = int(at * SR); n = min(int(dur * 5 * SR), len(y) - i); t = np.arange(max(n, 0)) / SR
    for m, a in ((1, 1), (2.76, .5), (5.4, .25)): y[i:i + len(t)] += g * a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / dur * (1 + .5 * m))
y = np.zeros(int(2.5 * SR)); t = 0.0
while t < 2.42: a = t / 2.5; ping(y, t, rng.uniform(900, 1500), .035, .3 + a); ping(y, t, rng.uniform(260, 380), .03, .5 * (.3 + a)); t += (.17 - .115 * a) * rng.uniform(.8, 1.2)
s = np.arange(len(y)) / SR; y += .5 * (s / 2.5) ** 2 * np.sin(2 * np.pi * np.cumsum(70 + 130 * (s / 2.5) ** 2) / SR) * (1 + .5 * np.sin(2 * np.pi * 14 * s)); save('Jar_Rattle.wav', np.tanh(1.3 * y))
n = int(1.6 * SR); y = np.zeros(n); s = np.arange(n) / SR; w = rng.standard_normal(n); hiss = np.diff(w, prepend=0)
y += 1.1 * hiss * np.exp(-s / .05); low = np.convolve(w, np.ones(160) / 160, 'same'); y += 9 * low * np.exp(-((s - .05) / .07) ** 2) + .9 * np.sin(2 * np.pi * (95 - 60 * s) * s) * np.exp(-s / .09)   # crack, splat, thump
for _ in range(46): ping(y, abs(rng.normal(.02, .22)), rng.uniform(2200, 6500), rng.uniform(.02, .07), rng.uniform(.06, .3))                                                                       # falling pieces
for i, f in enumerate((784, 988, 1175, 1568, 1976)): ping(y, .16 + .07 * i, f, .22, .34)
save('Jar_Burst.wav', np.tanh(1.2 * y))
