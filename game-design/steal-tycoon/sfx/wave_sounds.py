"""Wave and event sounds, all made here from scratch (no downloads, no rights to clear): python sfx/wave_sounds.py uefn/sfx
Wave_Hit (a giant wave rolling in, 6 s), Event_Start (deep boom + rising siren), Thunder, Meteor_Hit, Rumble (a loop under a wave)."""
import numpy as np, wave, sys
SR = 44100; rng = np.random.default_rng(3); O = sys.argv[1]
T = lambda s: np.arange(int(s * SR)) / SR
def band(n, lo, hi, tilt=0.0):                                     # noise between two pitches
    f = np.fft.rfftfreq(n, 1 / SR); a = np.exp(-(np.maximum(lo - f, 0) / (lo * .25 + 1)) ** 2 - (np.maximum(f - hi, 0) / (hi * .25)) ** 2) * (np.maximum(f, 20) / 200) ** tilt
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * a, n); return x / np.abs(x).max()
def tone(fr): return np.sin(2 * np.pi * np.cumsum(fr) / SR)
def room(x, sec=1.6, wet=.35):
    n = int(sec * SR); ir = band(n, 120, 5000, -.4) * np.exp(-np.arange(n) / SR * 4.2 / sec); L = len(x) + n; y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); return np.pad(x, (0, n)) + wet * y / np.abs(y).max()
def boom(sec=2.6, f0=95, f1=30): t = T(sec); return tone(f1 + (f0 - f1) * np.exp(-t * 7)) * np.exp(-t * 2.1) + .5 * band(len(t), 40, 700, -.6) * np.exp(-t * 9)
def save(name, x, peak=.94, fade=.05):
    x = np.tanh(1.7 * x / np.abs(x).max()); x = x / np.abs(x).max() * peak; n = int(fade * SR)
    if fade: x[-n:] *= np.linspace(1, 0, n)
    w = wave.open(f'{O}/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes()); w.close(); print(name, round(len(x) / SR, 1), 's', 'rms dB', round(20 * np.log10(np.sqrt((x ** 2).mean())), 1))
def at(x, y, s, g=1.0): i = int(s * SR); n = max(len(x), i + len(y)); z = np.zeros(n); z[:len(x)] = x; z[i:i + len(y)] += g * y; return z
# the wave: a riser, the hit, then water-and-energy roar passing by
t = T(6.0); up = np.clip(t / 2.0, 0, 1) ** 2 * np.exp(-np.maximum(t - 2.0, 0) * .75); roar = (.9 * band(len(t), 60, 900, -.5) + .5 * band(len(t), 900, 6000, -.3) * (.6 + .4 * np.sin(2 * np.pi * 5.2 * t))) * up
rise = tone(70 + 420 * np.clip(t / 2, 0, 1) ** 2.2) * np.clip(t / 2, 0, 1) ** 2 * (t < 2.0) * .35
save('Wave_Hit', room(at(roar + rise, boom(3.0, 110, 28), 2.0, 1.5)), fade=.4)
# event start: two deep hits and a rising alarm
t = T(2.4); si = tone(330 * 2 ** (np.clip(t / 2.2, 0, 1) * 1.0) * (1 + .012 * np.sin(2 * np.pi * 7 * t))); si = np.tanh(si * 2.4) * np.sin(np.pi * np.clip(t / 2.4, 0, 1)) ** .6 * .33
save('Event_Start', room(at(at(at(np.zeros(1), boom(2.6, 120, 32), 0, 1.3), si, .25), boom(3.0, 90, 26), 1.9, 1.3)), fade=.4)
# thunder: a sharp crack, then uneven rolls
c = T(.5); cr = band(len(c), 900, 11000, -.1) * np.exp(-c * 16) * (1 + .8 * np.sign(np.sin(2 * np.pi * 31 * c))); r = T(3.6); lum = np.interp(r, np.linspace(0, 3.6, 19), rng.uniform(.25, 1, 19)); roll = band(len(r), 30, 380, -.5) * lum * np.exp(-r * 1.0)
save('Thunder', room(at(at(np.zeros(1), cr, 0, .9), roll, .03, 1.3), 2.0, .3), fade=.5)
# meteor: a falling whistle and a heavy hit with rubble
w = T(.75); fall = (tone(1500 - 1050 * w / .75) * .18 + band(len(w), 500, 3000) * .3) * (w / .75) ** 2; g = T(1.3); rub = sum(np.pad(band(1400, 500, 3500) * np.exp(-np.arange(1400) / 260), (int(p * SR), len(g) - 1400 - int(p * SR))) * v for p, v in zip(rng.uniform(.08, 1.2, 16), rng.uniform(.08, .35, 16)))
save('Meteor_Hit', room(at(at(fall, boom(2.0, 130, 34), .75, 1.6), rub, .8, .8), 1.2, .25), fade=.3)
# the loop under a running wave: 8 s, ends exactly where it starts
n = 8 * SR; t = np.arange(n) / SR; f = np.fft.rfftfreq(n, 1 / SR); amp = np.exp(-(np.maximum(f - 160, 0) / 120) ** 2) * (np.maximum(f, 25) / 60) ** -.6 * (f > 24); ph = rng.uniform(0, 6.283, len(f)); x = np.fft.irfft(amp * np.exp(1j * ph) * rng.rayleigh(1, len(f)), n)
sh = np.exp(-((f - 1500) / 700) ** 2); y = np.fft.irfft(sh * np.exp(1j * rng.uniform(0, 6.283, len(f))), n); x = x / np.abs(x).max() * (.75 + .25 * np.sin(2 * np.pi * t / 4)) + .12 * y / np.abs(y).max() * (.5 + .5 * np.sin(2 * np.pi * t * .5)) ** 2 + .3 * np.sin(2 * np.pi * 55 * t) * (.6 + .4 * np.sin(2 * np.pi * t * .25))
save('Rumble', x, .8, 0)
# weather loops for the event rain (uefn/build_rain.py): 8 s each. band() noise repeats exactly and the drops/crackles wrap round, so the loop has no seam
def specks(n, count, lo, hi, dur, gmin):
    z = np.zeros(n)
    for _ in range(count): k = int(rng.uniform(.4, 1.6) * dur * SR); q = np.arange(k) / SR; b = np.sin(2 * np.pi * rng.uniform(lo, hi) * q + rng.uniform(0, 6)) * np.exp(-q * 5 / dur) * rng.uniform(gmin, 1) ** 3; i = rng.integers(n); z[(i + np.arange(k)) % n] += b
    return z / np.abs(z).max()
n8 = 8 * SR; t8 = np.arange(n8) / SR; slow = lambda k, ph: .5 + .5 * np.sin(2 * np.pi * k * t8 / 8 + ph)   # whole turns per loop
save('Rain_Loop', .55 * band(n8, 900, 9000, -.45) + .3 * band(n8, 150, 700, -.4) + .55 * specks(n8, 2600, 1800, 6500, .012, .2), .8, 0)
save('Fire_Loop', .5 * band(n8, 60, 420, -.6) * (.55 + .45 * slow(3, 0) * slow(5, 1)) + .16 * band(n8, 700, 5000, -.4) + .9 * specks(n8, 170, 900, 5200, .02, .1), .8, 0)
save('Wind_Loop', band(n8, 180, 620, -.3) * (.25 + .75 * slow(1, 0) * slow(2, 1)) + .5 * band(n8, 700, 1500, -.4) * slow(2, 2) * slow(3, .5), .8, 0)
