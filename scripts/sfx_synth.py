"""Makes world sounds the pack does not have, from scratch (numpy only, nothing downloaded).
usage (studio folder): .venv\\Scripts\\python scripts/sfx_synth.py [name ...]     writes sfx/<name>.wav, 30 s loops at 48 kHz stereo

  city_traffic  street bed: low engine rumble, cars passing left/right on a damp road, a far horn now and then
  wasp_buzz     a wasp hovering (3 s); wasp_land: it flies in, lands, stops (1.5 s)
  door_knock    one knuckle knock on a wooden door; chain_rattle: a door chain jumping and settling
  lunch_room    school lunch room bed: room tone, many far voices babbling, kids' giggles, trays and cutlery
"""
import sys, os, wave
import numpy as np

SR = 48000; DUR = 30.0; N = int(SR * DUR)
rng = np.random.default_rng(7)

def band(x, lo, hi):
    """band-pass by FFT mask with soft edges"""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.clip((f - lo * 0.8) / (lo * 0.4 + 1e-9), 0, 1) * np.clip((hi * 1.25 - f) / (hi * 0.5), 0, 1)
    return np.fft.irfft(X * m, len(x))
def env(n, a, r):
    e = np.ones(n); a = min(a, n); r = min(r, n - a)
    e[:a] = np.linspace(0, 1, a); e[n - r:] = np.linspace(1, 0, r) if r else e[n - r:]; return e
def loopable(st, xf=SR):
    """crossfade the tail into the head so the bed loops without a click"""
    st[:xf] = st[:xf] * np.linspace(0, 1, xf)[:, None] + st[-xf:] * np.linspace(1, 0, xf)[:, None]
    return st[:-xf]
def norm(st, peak=0.7): return st * (peak / (np.abs(st).max() + 1e-9))
def add(st, y, at, pan):
    """pan -1 left .. 1 right, equal power"""
    a = int(at * SR); y = y[: max(0, len(st) - a)]
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    st[a:a + len(y), 0] += y * l; st[a:a + len(y), 1] += y * r

def city_traffic():
    n = N + SR; st = np.zeros((n, 2))
    rumble = band(rng.standard_normal(n), 25, 180); rumble /= np.abs(rumble).max()
    st += 0.35 * rumble[:, None] * np.array([1, 0.92])
    t = 0.0
    while t < DUR + 1:
        L = rng.uniform(2.6, 4.2); m = int(L * SR); tt = np.linspace(-1, 1, m)
        swell = np.exp(-(tt * 2.2) ** 2)                                       # loudest as it passes
        engine = band(rng.standard_normal(m), 60, 420) * (1 + 0.3 * np.sin(2 * np.pi * rng.uniform(28, 45) * np.linspace(0, L, m)))
        tyres = band(rng.standard_normal(m), 900, 5000) * 0.55                 # damp road hiss
        car = (engine / (np.abs(engine).max() + 1e-9) + tyres / (np.abs(tyres).max() + 1e-9) * 0.5) * swell * rng.uniform(0.35, 0.8)
        d = rng.choice([-1, 1]); pan_t = np.clip(tt * d * 0.9, -1, 1)
        a = int(t * SR); seg = car[: max(0, n - a)]; p = pan_t[: len(seg)]
        st[a:a + len(seg), 0] += seg * np.cos((p + 1) * np.pi / 4); st[a:a + len(seg), 1] += seg * np.sin((p + 1) * np.pi / 4)
        t += rng.uniform(1.4, 3.6)
    for at in rng.uniform(2, DUR - 2, 3):                                       # far horns
        L = rng.uniform(0.25, 0.6); tt = np.arange(int(L * SR)) / SR; f0 = rng.uniform(330, 420)
        h = sum(np.sin(2 * np.pi * f0 * k * tt) / k for k in range(1, 6)) + 0.6 * sum(np.sin(2 * np.pi * f0 * 1.26 * k * tt) / k for k in range(1, 5))
        h = band(h * env(len(tt), 600, 2400), 250, 2500) * 0.12
        add(st, h, at, rng.uniform(-0.7, 0.7))
    return norm(loopable(st), 0.6)

def voice(L, f0, kid):
    """one far voice: a glottal buzz through moving vowel formants, in syllables"""
    m = int(L * SR); t = np.arange(m) / SR
    contour = f0 * (1 + 0.12 * np.sin(2 * np.pi * rng.uniform(0.6, 1.6) * t + rng.uniform(0, 6)) + 0.05 * rng.standard_normal() )
    ph = np.cumsum(contour) / SR; buzz = ((ph % 1) < 0.35).astype(float) - 0.35
    out = np.zeros(m); seg = int(SR * 0.16)
    F = [(730, 1090), (270, 2290), (530, 1840), (300, 870), (660, 1700)]
    for s in range(0, m, seg):
        f1, f2 = F[rng.integers(len(F))]; k = 1.25 if kid else 1.0
        b = buzz[s:s + seg]; e = env(len(b), 400, 1400)
        out[s:s + len(b)] = (band(b, f1 * k * 0.8, f1 * k * 1.2) + 0.6 * band(b, f2 * k * 0.85, f2 * k * 1.15)) * e * (rng.random() > 0.18)
    return out * env(m, 2000, 4000)

def giggle(f0):
    """a short run of 'ha-ha-ha' bursts, rising then falling"""
    k = rng.integers(3, 6); out = []
    for i in range(k):
        L = 0.09; t = np.arange(int(L * SR)) / SR; f = f0 * (1 + 0.15 * np.sin(np.pi * i / k))
        burst = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * rng.standard_normal(len(t))
        burst = band(burst, 400, 3800) * np.hanning(len(t))
        out += [burst, np.zeros(int(0.06 * SR))]
    return np.concatenate(out)

def clink():
    """a fork on a tray: a few inharmonic metal partials ringing out"""
    L = 0.5; t = np.arange(int(L * SR)) / SR; f = rng.uniform(1800, 3200)
    return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, d in [(1, 14), (2.76, 22), (5.4, 35)]) * 0.3

def lunch_room():
    n = N + SR; st = np.zeros((n, 2))
    room = band(rng.standard_normal(n), 80, 900); st += 0.12 * (room / np.abs(room).max())[:, None]
    for _ in range(46):                                                          # the babble
        L = rng.uniform(1.5, 4.5); kid = rng.random() < 0.8
        v = voice(L, rng.uniform(220, 330) if kid else rng.uniform(110, 180), kid)
        add(st, v / (np.abs(v).max() + 1e-9) * rng.uniform(0.08, 0.2), rng.uniform(0, DUR), rng.uniform(-0.9, 0.9))
    for _ in range(9):                                                           # giggles
        g = giggle(rng.uniform(280, 420)); add(st, g / (np.abs(g).max() + 1e-9) * rng.uniform(0.12, 0.22), rng.uniform(0, DUR - 1), rng.uniform(-0.8, 0.8))
    for _ in range(14):                                                          # trays and cutlery
        add(st, clink() * rng.uniform(0.15, 0.35), rng.uniform(0, DUR - 1), rng.uniform(-0.9, 0.9))
    st = band(st[:, 0], 60, 7000)[:, None] * np.array([1, 0]) + band(st[:, 1], 60, 7000)[:, None] * np.array([0, 1])
    return norm(loopable(st), 0.6)

def mono_out(y, peak=0.8):
    y = y / (np.abs(y).max() + 1e-9) * peak; return np.stack([y, y], 1)

def slip_squeak():
    """a sock skidding on a sofa cushion: a short rubbery squeak that slides up in pitch, with a scuff under it"""
    L = 0.32; t = np.arange(int(L * SR)) / SR
    f = 700 + 1100 * (t / L) ** 0.7 + 40 * np.sin(2 * np.pi * 38 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
    e = np.minimum(1, t / 0.015) * np.exp(-((t - 0.12) / 0.16) ** 2)
    scuff = band(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t / 0.08) * 0.4
    return mono_out(tone * e + scuff / (np.abs(scuff).max() + 1e-9) * 0.35)

def soft_thud():
    """landing on someone: a soft low body thump with a cushiony puff, no crack"""
    L = 0.45; t = np.arange(int(L * SR)) / SR
    f = 95 * np.exp(-t / 0.12) + 45
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09)
    puff = band(rng.standard_normal(len(t)), 120, 900) * np.exp(-t / 0.05)
    return mono_out(body + 0.5 * puff / (np.abs(puff).max() + 1e-9), 0.85)

def oof_kid():
    """a cartoony little 'oof': a child's voiced 'oo' that drops in pitch, through o/u formants"""
    L = 0.3; t = np.arange(int(L * SR)) / SR
    f0 = 420 - 160 * (t / L)
    ph = np.cumsum(f0) / SR; buzz = ((ph % 1) < 0.4).astype(float) - 0.4
    v = band(buzz, 330, 520) + 0.7 * band(buzz, 750, 1100) + 0.15 * band(buzz, 2400, 3200)
    breath = band(rng.standard_normal(len(t)), 500, 3000) * 0.08
    e = np.minimum(1, t / 0.012) * np.exp(-((t - 0.06) / 0.13) ** 2)
    return mono_out((v / (np.abs(v).max() + 1e-9) + breath) * e)

def glide(t, pts):
    """piecewise-linear track through (time, value) points"""
    ts, vs = zip(*pts); return np.interp(t, ts, vs)

def formant_voice(t, f0, F, amps, breath=0.08, jitter=0.012):
    """a voiced sound: a glottal pulse train with a little jitter, through three moving formants (resonators run per
    block so the formants can glide), plus some breath noise"""
    f0 = f0 * (1 + jitter * np.convolve(rng.standard_normal(len(t)), np.ones(400) / 400, "same") * 8)
    ph = np.cumsum(f0) / SR; src = np.diff(np.floor(ph), prepend=0) * 1.0                  # one click per period
    src = np.convolve(src, np.exp(-np.arange(80) / 12), "same")                            # soften the clicks
    src += breath * rng.standard_normal(len(t))
    out = np.zeros(len(t)); blk = 480
    for b in range(0, len(t), blk):
        seg = src[max(0, b - 960): b + blk]
        y = np.zeros(len(seg))
        for (Fk, Ak) in zip(F, amps):
            fk = float(Fk[min(b, len(t) - 1)]); bw = 60 + fk * 0.06
            rr = np.exp(-np.pi * bw / SR); th = 2 * np.pi * fk / SR
            a1, a2 = -2 * rr * np.cos(th), rr * rr
            yk = np.zeros(len(seg))
            for i in range(2, len(seg)): yk[i] = seg[i] - a1 * yk[i - 1] - a2 * yk[i - 2]
            y += Ak * yk / (np.abs(yk).max() + 1e-9)
        out[b: b + blk] = y[-min(blk, len(t) - b):]
    return out

def yeah_kid():
    """a happy child's 'yeah!': y-glide into a bright open vowel, pitch jumping up then falling"""
    L = 0.62; t = np.arange(int(L * SR)) / SR
    f0 = glide(t, [(0, 330), (0.1, 420), (0.22, 470), (0.45, 380), (L, 300)])
    F1 = glide(t, [(0, 320), (0.09, 560), (0.25, 760), (L, 700)]); F2 = glide(t, [(0, 2500), (0.09, 2100), (0.25, 1500), (L, 1350)]); F3 = glide(t, [(0, 3300), (L, 2900)])
    v = formant_voice(t, f0, [F1, F2, F3], [1.0, 0.6, 0.25])
    e = np.minimum(1, t / 0.03) * np.clip((L - t) / 0.18, 0, 1)
    return mono_out(band(v * e, 120, 6000))

def whisper_hi():
    """a breathy whispered 'hi' from inside the glass: an h breath into an 'ai' glide made of shaped noise, with an echo"""
    L = 0.7; t = np.arange(int(L * SR)) / SR
    noise = rng.standard_normal(len(t))
    F1 = glide(t, [(0, 700), (0.12, 760), (0.3, 420), (L, 380)]); F2 = glide(t, [(0, 1200), (0.12, 1300), (0.3, 2200), (L, 2300)])
    out = np.zeros(len(t)); blk = 960
    for b in range(0, len(t), blk):
        seg = noise[b: b + blk]
        for Fk, Ak in ((F1, 1.0), (F2, 0.7)):
            fk = float(Fk[b]); out[b: b + len(seg)] += Ak * band(seg, fk * 0.8, fk * 1.2)
    h = band(noise, 800, 6000) * np.exp(-((t - 0.05) / 0.06) ** 2) * 0.6
    e = np.clip(t / 0.06, 0, 1) * np.clip((0.45 - t) / 0.2, 0, 1)
    y = out * e + h
    y = y + 0.45 * np.roll(y, int(0.09 * SR)) + 0.2 * np.roll(y, int(0.19 * SR))           # echo, as if behind the glass
    return mono_out(band(y, 300, 7000), 0.6)

def glass_shimmer():
    """a bright glassy shimmer: bell partials ringing out with a sparkle of noise"""
    L = 1.0; t = np.arange(int(L * SR)) / SR; y = np.zeros(len(t))
    for f, d, a in [(1568, 2.5, 1), (2093, 3, 0.7), (2637, 3.5, 0.6), (3136, 4.5, 0.5), (4186, 5, 0.35)]:
        y += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * d) * (1 + 0.3 * np.sin(2 * np.pi * 6 * t))
    y += band(rng.standard_normal(len(t)), 5000, 12000) * np.exp(-t * 6) * 0.3
    return mono_out(y * np.minimum(1, t / 0.01), 0.7)

def _swell(t, L, k=3.0):
    """rises slowly then fast, peaking right at the end (the cue), then a 40 ms release so it doesn't click"""
    up = (t / L) ** k; rel = np.clip((L + 0.04 - t) / 0.04, 0, 1); return np.where(t <= L, up, rel)
def _sweep_noise(t, L, lo, hi):
    """noise whose band slides from lo to hi Hz over L seconds, run in blocks"""
    noise = rng.standard_normal(len(t)); out = np.zeros(len(t)); blk = 1200
    for b in range(0, len(t), blk):
        c = min(1.0, t[b] / L); fc = lo * (hi / lo) ** c
        out[b: b + blk] = band(noise[max(0, b - blk): b + blk], fc * 0.6, fc * 1.6)[-len(noise[b: b + blk]):]
    return out
def riser_whoosh(L=1.0):
    """a quick rising whoosh: air sweeping up and getting louder, cut off right on the beat"""
    t = np.arange(int((L + 0.05) * SR)) / SR
    return mono_out(_sweep_noise(t, L, 250, 7000) * _swell(t, L, 2.5), 0.8)
def riser_hook(): return riser_whoosh(0.8)
def riser_tone():
    """a tension riser: two tones a fifth apart climbing two octaves, with an air swell and a faster flutter near the top"""
    L = 1.8; t = np.arange(int((L + 0.05) * SR)) / SR
    f = 110 * 4 ** np.clip(t / L, 0, 1) ** 1.4
    ph = 2 * np.pi * np.cumsum(f) / SR; trem = 1 + 0.35 * np.sin(2 * np.pi * np.cumsum(4 + 14 * np.clip(t / L, 0, 1)) / SR)
    tone = (np.sin(ph) + 0.6 * np.sin(1.5 * ph) + 0.25 * np.sin(2 * ph)) * trem
    air = _sweep_noise(t, L, 400, 9000)
    return mono_out((tone / 2 + air / (np.abs(air).max() + 1e-9) * 0.9) * _swell(t, L, 2.2), 0.8)
def riser_hit():
    """a short reverse-cymbal swell slamming into a deep boom (the boom lands 0.8 s in)"""
    L = 0.8; t = np.arange(int(1.6 * SR)) / SR
    cym = band(rng.standard_normal(len(t)), 3000, 12000) * np.where(t <= L, (t / L) ** 3, 0)
    tb = np.clip(t - L, 0, None); fb = 40 + 70 * np.exp(-tb / 0.06)
    boom = np.sin(2 * np.pi * np.cumsum(fb) / SR) * np.exp(-tb / 0.35) * (t >= L)
    punch = band(rng.standard_normal(len(t)), 60, 600) * np.exp(-tb / 0.04) * (t >= L) * 0.6
    return mono_out(cym * 0.7 + boom + punch, 0.85)
def riser_soft():
    """a soft, warm riser for the ending: a glassy shimmer swelling up gently"""
    L = 1.6; t = np.arange(int((L + 0.05) * SR)) / SR; y = np.zeros(len(t))
    for f, a in [(523, 1), (659, 0.7), (784, 0.6), (1047, 0.4)]:
        y += a * np.sin(2 * np.pi * f * (1 + 0.12 * (t / L)) * t + rng.uniform(0, 6)) * (1 + 0.4 * np.sin(2 * np.pi * (3 + 8 * t / L) * t))
    y += band(rng.standard_normal(len(t)), 4000, 11000) * 0.3
    return mono_out(y * _swell(t, L, 2.0), 0.6)

def _wings(L, f0, vol):
    """a wasp's wings: a thin saw at about 230 beats a second that never holds one pitch. f0, vol: one value per sample"""
    n = int(L * SR); drift = lambda per_s: np.interp(np.arange(n), np.arange(per_s * 4) * SR / per_s, rng.standard_normal(per_s * 4))   # covers 4 s
    ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.035 * drift(20))) / SR
    y = sum(np.sin(k * ph + k * k) * k ** -0.75 for k in range(1, 18))
    y = y * (1 + 0.25 * drift(40))
    y = band(y + 0.5 * rng.standard_normal(n) * (np.sin(ph) > 0.3), 180, 5200)
    return y / np.abs(y).max() * vol
def wasp_buzz():
    """a wasp hanging in the air nearby, 3 s, swelling as it circles"""
    t = np.arange(3 * SR) / SR
    return mono_out(_wings(3, 228 + 14 * np.sin(2 * np.pi * 0.9 * t), (0.62 + 0.38 * np.sin(2 * np.pi * 0.9 * t + 1)) * np.minimum(1, np.minimum(t, 3 - t) / 0.15)), 0.6)
def wasp_land():
    """a wasp flies in past the ear (0.92 s), lands and stops dead, then two short angry flutters while it sits"""
    t = np.arange(int(1.5 * SR)) / SR; T = 0.92
    fly = np.where(t < T, 0.12 + 0.88 * (t / T) ** 2.2, np.exp(-(t - T) / 0.012)); sit = sum(np.exp(-((t - a) / 0.045) ** 4) for a in (1.12, 1.31))
    return mono_out(_wings(1.5, np.where(t < T, 255 - 45 * (t / T) ** 3, 262), fly + 0.4 * sit), 0.7)

def door_knock():
    """one knuckle knock on a heavy wooden door: a dull contact, then the panel's own short notes (mid notes too, so a phone plays it)"""
    L = 0.5; t = np.arange(int(L * SR)) / SR
    y = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t / d) for f, a, d, p in ((118, .4, .085, 0), (197, .65, .075, .4), (372, 1.0, .065, 1.1), (561, .9, .045, .2), (884, .5, .028, .9), (1430, .22, .014, 0)))
    tap = band(rng.standard_normal(len(t)), 500, 3200) * np.exp(-t / .004); room = band(rng.standard_normal(len(t)), 150, 900) * np.exp(-t / .09) * np.minimum(1, t / .012)
    return mono_out((y * np.minimum(1, t / .0012) + .7 * tap / np.abs(tap).max() + .16 * room / np.abs(room).max()) * np.minimum(1, (L - t) / .05), 0.85)
def chain_rattle():
    """a short door chain jumping and settling: small links clinking, each quieter than the last"""
    L = 0.7; n = int(L * SR); y = np.zeros(n); r = np.random.default_rng(11)
    for i, at in enumerate(np.cumsum(r.uniform(.018, .062, 13))):
        k = int(at * SR); t = np.arange(n - k) / SR; f0 = r.uniform(1900, 3300)
        y[k:] += .86 ** i * sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t / d) for m, a, d in ((1, 1, .03), (1.52, .6, .022), (2.31, .35, .013)))
    return mono_out(y * np.minimum(1, np.arange(n)[::-1] / (.06 * SR)), 0.6)

def save(path, st):
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def steam_train():
    """a steam engine coming closer, 10 s: four-beat chuffs getting faster and louder over a low rumble, wheels clicking on the joints"""
    L = 10; t = np.arange(L * SR) / SR; near = 0.25 + 0.75 * (t / L) ** 1.5; rate = 3.6 + 2.6 * t / L; ph = np.cumsum(rate) / SR
    beat = ph % 1; acc = np.where(np.floor(ph) % 4 == 0, 1.0, 0.68); puff = np.exp(-beat / 0.2) * np.minimum(1, beat / 0.05) * acc
    n = lambda lo, hi: (lambda x: x / x.std())(band(rng.standard_normal(len(t)), lo, hi))
    click = np.exp(-((ph * 0.5) % 1) / 0.02) + 0.7 * np.exp(-((ph * 0.5 - 0.16) % 1) / 0.02)
    return mono_out((n(180, 1900) * puff + 0.28 * n(45, 220) * (0.7 + 0.3 * puff) + 0.3 * n(1400, 4200) * click) * near * np.minimum(1, np.minimum(t, L - t) / 0.2), 0.8)
def steam_whistle():
    """one long blast of a steam whistle, 1.5 s: a four-note chime that scoops up to pitch, with breath in it, and sags as the steam goes"""
    L = 1.5; t = np.arange(int(L * SR)) / SR; f = 1 - 0.16 * np.exp(-t / 0.035) - 0.07 * np.clip((t - 1.1) / 0.4, 0, 1) ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(a * (np.sin(k * ph + i) + 0.3 * np.sin(2 * k * ph) + 0.12 * np.sin(3 * k * ph)) for i, (k, a) in enumerate(((311, 1), (370, .9), (466, .85), (622, .6))))
    air = band(rng.standard_normal(len(t)), 700, 5200); env = np.minimum(1, t / 0.05) * np.clip((L - t) / 0.35, 0, 1) ** 1.5
    return mono_out((y + 0.9 * air / air.std()) * env, 0.8)

MAKERS = {"city_traffic": city_traffic, "lunch_room": lunch_room, "slip_squeak": slip_squeak, "soft_thud": soft_thud, "oof_kid": oof_kid,
          "yeah_kid": yeah_kid, "whisper_hi": whisper_hi, "glass_shimmer": glass_shimmer,
          "riser_whoosh": riser_whoosh, "riser_hook": riser_hook, "riser_tone": riser_tone, "riser_hit": riser_hit, "riser_soft": riser_soft,
          "wasp_buzz": wasp_buzz, "wasp_land": wasp_land, "door_knock": door_knock, "chain_rattle": chain_rattle,
          "steam_train": steam_train, "steam_whistle": steam_whistle}
# yeah_kid and whisper_hi in sfx/ are now real CC0 recordings (see sfx/credits.json); name them explicitly to remake the synthesized ones
if __name__ == "__main__":
    os.makedirs("sfx", exist_ok=True)
    for name in sys.argv[1:] or [m for m in MAKERS if m not in ("yeah_kid", "whisper_hi")]:
        st = MAKERS[name](); save(os.path.join("sfx", f"{name}.wav"), st)
        print(f"wrote sfx/{name}.wav: {len(st) / SR:.1f} s")
