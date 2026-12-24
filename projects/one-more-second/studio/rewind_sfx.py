# The rewind sound for the button (zaiyh 2026-12-24: "an otherworldly sound, not just a rewind from a record player").
# Three takes built from scratch plus the vault's own sounds, no tape or vinyl in any of them:
#   A "inhale"  : the room is sucked inward (reverse-reverb crystal swell, sub-bass rising, tight snap)
#   B "choir"   : a reversed breath-choir bending upward with a fluttering shimmer, snap
#   C "shatter" : time stutters backwards in grains that speed up and rise, glass shimmer, snap
# usage: python rewind_sfx.py   -> audio/one-more-second/sfx_rewind_{A,B,C}.wav (48 kHz stereo, 1.5 s)
import os, wave
import numpy as np
ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "..")
SR, D = 48000, 1.5
rng = np.random.default_rng(11)
t = np.arange(int(SR * D)) / SR
u = t / D


def load(name):
    w = wave.open(os.path.join(ROOT, "sfx", name)); n, ch, sr, sw = w.getnframes(), w.getnchannels(), w.getframerate(), w.getsampwidth()
    a = np.frombuffer(w.readframes(n), dtype={1: np.uint8, 2: np.int16, 4: np.int32}[sw]).astype(np.float64)
    a = (a - 128) / 128 if sw == 1 else a / float(2 ** (8 * sw - 1))
    a = a.reshape(-1, ch).mean(1)
    return np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)


def fit(a, n=len(t)):
    return a[:n] if len(a) >= n else np.pad(a, (0, n - len(a)))


def reverb(a, secs=0.9):
    k = rng.standard_normal(int(SR * secs)) * np.exp(-np.arange(int(SR * secs)) / (SR * secs / 5))
    return np.fft.irfft(np.fft.rfft(a, len(a) + len(k)) * np.fft.rfft(k, len(a) + len(k)))[:len(a) + len(k)]


def bend(a, r0, r1):
    """play `a` with the speed gliding from r0 to r1 (pitch rises when r1 > r0)"""
    pos = np.cumsum(np.linspace(r0, r1, len(t)))
    return np.interp(pos, np.arange(len(a)), a, right=0.0)


def norm(a, peak=0.9):
    return a / (np.abs(a).max() + 1e-9) * peak


def sub(f0, f1):
    ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** u) / SR
    return np.sin(ph) * u ** 2.2


def snap(at=0.94):
    """the catch at the end: everything cuts to a dry tick"""
    i = int(len(t) * at); e = np.zeros(len(t)); n = int(SR * 0.02)
    e[i:i + n] = rng.standard_normal(n) * np.exp(-np.arange(n) / (SR * 0.003))
    gate = np.ones(len(t)); gate[i:] = np.exp(-np.arange(len(t) - i) / (SR * 0.006))
    return e, gate


def stereo(a, rate=5.0):
    pan = 0.5 + 0.35 * np.sin(2 * np.pi * rate * u ** 2 * D)   # swirls faster toward the end
    return np.stack([a * np.sqrt(1 - pan), a * np.sqrt(pan)], 1)


def save(name, a):
    e, gate = snap()
    a = norm(a) * gate + e * 0.22
    a = stereo(norm(a, 0.89))
    p = os.path.join(ROOT, "audio", "one-more-second", name)
    w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    print(name, f"{len(a) / SR:.2f} s", f"peak {np.abs(a).max():.2f}", f"rms {np.sqrt((a ** 2).mean()):.3f}")


crystal, drone, air = load("crystal_crack.wav"), load("dark_drone.wav"), load("whoosh_air.wav")

# A: reverse-reverb swell of the crystal (the tail comes first and rushes INTO the hit), pitched up as it goes
sw = norm(fit(reverb(fit(crystal, int(SR * 0.6)), 1.1)[::-1], int(SR * 2.2)))
A = bend(sw, 0.75, 1.9) * u ** 1.4 + 0.9 * sub(34, 95) + 0.35 * bend(norm(fit(air[::-1], int(SR * 2.5))), 0.8, 2.2) * u ** 2
save("sfx_rewind_A.wav", A)

# B: breath-choir of detuned partials with moving vowel peaks, flutter that speeds up, all bending upward
f = 110 * (2.4 ** u ** 1.6)
ch = sum(np.sin(2 * np.pi * np.cumsum(f * h * (1 + d)) / SR + ph) / h ** 0.8
         for h in (1, 2, 3, 4, 5, 6.01, 8.02) for d, ph in ((-0.006, 0.0), (0.0, 1.3), (0.007, 2.1)))
breath = np.convolve(rng.standard_normal(len(t)), np.ones(24) / 24, "same")
flut = 0.6 + 0.4 * np.sin(2 * np.pi * np.cumsum(6 + 26 * u ** 2) / SR)
B = norm(ch) * flut * u ** 1.3 + 0.5 * norm(breath) * u ** 2 * flut + 0.7 * sub(40, 80) \
    + 0.3 * bend(sw, 1.0, 2.6) * u ** 2
save("sfx_rewind_B.wav", B)

# C: the drone cut into grains played BACKWARDS in order, each shorter and higher than the last
src = norm(fit(drone, int(SR * 3.0))); out = np.zeros(len(t)); pos = 0; g = 0
while pos < len(t) - 200:
    k = pos / len(t); n = int(SR * (0.11 * (1 - k) + 0.012)); rate = 0.8 + 2.6 * k ** 1.5
    a0 = int((1 - k) * (len(src) - n * rate - 2)); idx = a0 + np.arange(n) * rate
    grain = np.interp(idx, np.arange(len(src)), src)[::-1] * np.hanning(n)
    out[pos:pos + n] += fit(grain, min(n, len(t) - pos)); pos += int(n * 0.72); g += 1
shim = sum(np.sin(2 * np.pi * fr * (1 + 0.5 * u ** 2) * t + i) for i, fr in enumerate((1760, 2637, 3520, 4186))) \
    * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(9 + 40 * u) / SR)) * u ** 2.5
C = norm(out) * (0.4 + 0.6 * u) + 0.22 * norm(shim) + 0.8 * sub(30, 110) + 0.3 * bend(sw, 0.9, 2.2) * u ** 1.8
save("sfx_rewind_C.wav", C)
