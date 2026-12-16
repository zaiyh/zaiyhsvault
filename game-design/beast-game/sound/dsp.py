"""numpy sound toolkit for make_sounds.py. Mono arrays are (n,), stereo (n,2). circ/wrap = treat the buffer as a circle (loops)."""
import json, wave, zlib
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; SFX = HERE.parents[2] / "sfx"
SR = 48000; TAU = 2 * np.pi
CREDITS = json.loads((SFX / "credits.json").read_text(encoding="utf8"))
USED = {}; NOW = [""]                                       # sound -> recordings used

def N(s): return int(round(s * SR))
def T(s): return np.arange(N(s)) / SR
def rng(k): return np.random.default_rng(zlib.crc32(str(k).encode()))
def src(name, a=0.0, b=None):
    assert CREDITS[name]["licence"].startswith("CC0"), name  # published commercial game: CC0 recordings only
    USED.setdefault(NOW[0], set()).add(name)
    with wave.open(str(SFX / (name + ".wav"))) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2") / 32768
    x = x[N(a):N(b) if b else None].copy()
    x -= x.mean(); return fade(x / (np.abs(x).max() + 1e-9), .002, .01)
def speed(x, r):                                            # varispeed; r may be a (start, end) glide
    r0, r1 = r if isinstance(r, tuple) else (r, r); n = int(len(x) / ((r0 + r1) / 2))
    return np.interp(np.cumsum(np.linspace(r0, r1, n)), np.arange(len(x)), x, right=0)
def fit(x, n): y = np.zeros(n); x = x[:n]; y[:len(x)] = x; return y
def fade(x, i=.003, o=.01):
    x = x.copy(); s = (slice(None),) + (None,) * (x.ndim - 1); i, o = N(i), N(o)
    if i: x[:i] *= np.sin(np.linspace(0, np.pi / 2, i))[s] ** 2
    if o: x[-o:] *= np.cos(np.linspace(0, np.pi / 2, o))[s] ** 2
    return x
def env(n, *pts):                                           # breakpoints (seconds, level)
    return np.interp(np.arange(n) / SR, [p[0] for p in pts], [p[1] for p in pts])
def spec(x, g, circ=False):                                 # multiply the spectrum by g(freq)
    n = len(x); m = n if circ else n + SR // 4
    X = np.fft.rfft(x, m, axis=0); h = g(np.fft.rfftfreq(m, 1 / SR))
    return np.fft.irfft(X * (h if x.ndim == 1 else h[:, None]), m, axis=0)[:n]
def bp(x, lo=0, hi=0, o=4, circ=False):
    def g(f):
        h = np.ones_like(f)
        if lo: h = h / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * o))
        if hi: h = h / np.sqrt(1 + (f / hi) ** (2 * o))
        return h
    return spec(x, g, circ)
def lows(x, hz, g, circ=False):                             # low shelf: everything under hz scaled by g
    return spec(x, lambda f: (g + (f / hz) ** 2) / (1 + (f / hz) ** 2), circ)
def formant(x, peaks, floor=.03):                           # peaks: (hz, width, gain)
    return spec(x, lambda f: floor / (1 + f / 4000) + sum(g / (1 + ((f - c) / w) ** 2) for c, w, g in peaks))
def sat(x, d): return np.tanh(x * d) / np.tanh(d)
def unit(x): return x / (np.abs(x).max() + 1e-9)
def noise(n, k, lo=0, hi=0, o=4, circ=False): return unit(bp(rng(k).standard_normal(n), lo, hi, o, circ))
def wander(n, k, hz): return noise(n, k, 0, hz, 2)          # slow random curve, -1..1
def st(x, pan=0.0):
    if x.ndim == 2: return x
    a = (pan + 1) * np.pi / 4; return np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.1892
def put(buf, x, t=0, g=1.0, pan=0.0, wrap=False):
    x = st(x, pan) * g; i = N(t)
    if wrap: np.add.at(buf, (i + np.arange(len(x))) % len(buf), x)
    else: x = x[:max(0, len(buf) - i)]; buf[i:i + len(x)] += x
def ir(t60, k, dark=5000, pre=.012):                        # stereo room: decaying noise whose highs die first
    n = N(t60 * 1.1); r = rng(("ir", k)); t = np.arange(n) / SR; h = np.zeros((n, 2))
    for lo, hi, s in ((60, 300, 1.15), (300, 1200, 1.0), (1200, 4000, .7), (4000, 12000, .4)):
        for c in (0, 1): h[:, c] += bp(r.standard_normal(n), lo, hi, 3) * 10 ** (-3 * t / (t60 * s)) / (1 + (lo / dark) ** 2)
    for _ in range(14): h[N(r.uniform(.004, .07)), r.integers(2)] += r.uniform(.5, 1.6) * r.choice((-1, 1))
    h = np.pad(h, ((N(pre), 0), (0, 0))); return h / np.sqrt((h ** 2).sum(0))
def rev(x, h, wet=.3, circ=False, dry=1.0):
    x = st(x); n = len(x); m = n if circ else n + len(h); hh = np.zeros((m, 2)); np.add.at(hh, np.arange(len(h)) % m, h)
    return x * dry + wet * np.fft.irfft(np.fft.rfft(x, m, axis=0) * np.fft.rfft(hh, m, axis=0), m, axis=0)[:n]
def glot(f0, k, jit=.04, shim=.25, sharp=6):                # throat: one sharp pulse per cycle, uneven in time and strength
    r = rng(("g", k)); ph = np.cumsum(f0 * (1 + wander(len(f0), (k, "w"), 14) * jit)) / SR; c = ph.astype(int); fr = ph - c
    a = 1 + r.uniform(-shim, shim, c.max() + 2); a[::2] *= 1 - shim * .8     # every other pulse weaker = growly octave-down
    y = np.exp(-sharp * fr) * (1 - np.exp(-60 * fr)) * a[c]; return unit(y - y.mean())
def throat(dur, f0pts, k, forms, rough=32, nz=.25, jit=.06):
    n = N(dur); g = glot(env(n, *f0pts), k, jit, .35)
    am = .6 + .4 * np.sin(TAU * np.cumsum(rough * (1 + .3 * wander(n, (k, "r"), 6))) / SR)
    return unit(formant(g * am + nz * noise(n, (k, "n"), 150, 7000, 2) * np.clip(g + .4, 0, 1), forms))
def drop(f0, f1, tau, dur, dec):                            # falling sine: kicks, thuds, sub hits
    t = T(dur); return np.sin(TAU * np.cumsum(f1 + (f0 - f1) * np.exp(-t / tau)) / SR) * np.exp(-t / dec)
def modes(fs, dur, k, dec=.2, tilt=.6):                     # struck object: fs = (hz, gain)
    t = T(dur); r = rng(k); f0 = fs[0][0]
    return unit(sum(g * np.sin(TAU * f * t + r.uniform(0, 1)) * np.exp(-t / (dec * (f0 / f) ** tilt)) for f, g in fs if f < 20000))
def saw(f, dur, k=0, voices=3, det=.006, top=9000):
    t = T(dur); y = np.zeros(len(t)); r = rng(("saw", k))
    for v in range(voices):
        ff = f * (1 + det * (v - (voices - 1) / 2)); ph = r.uniform(0, 1)
        for h in range(1, max(2, int(top / ff) + 1)): y += np.sin(TAU * h * (ff * t + ph)) / h
    return y / voices
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def db(v): return 20 * np.log10(v + 1e-12)

def kw(f):                                                  # BS.1770 K-weighting magnitude at 48 kHz
    z = np.exp(-1j * TAU * f / SR)
    def bq(b, a): return np.abs((b[0] + b[1] * z + b[2] * z * z) / (1 + a[0] * z + a[1] * z * z))
    return bq((1.53512485958697, -2.69169618940638, 1.19839281085285), (-1.69065929318241, .73248077421585)) * bq((1, -2, 1), (-1.99004745483398, .99007225036621))
def lufs(x):
    y = spec(x if x.ndim == 2 else x[:, None], kw, True); w = N(.4); c = np.vstack([np.zeros(y.shape[1]), np.cumsum(y ** 2, 0)])
    p = ((c[w:] - c[:-w]) / w)[::N(.1)].sum(1); L = lambda q: -.691 + 10 * np.log10(q + 1e-12)
    p = p[L(p) > -70]; return L(p[L(p) > L(p.mean()) - 10].mean())
def limit(x, ceil, circ):                                   # look-ahead peak limiter (held minimum, smoothed: never overshoots)
    pk = np.abs(x).max(1) if x.ndim == 2 else np.abs(x); g = np.minimum(1, ceil / np.maximum(pk, 1e-9)); w = N(.006)
    q = np.pad(g, 2 * w, mode="wrap" if circ else "edge")
    m = np.lib.stride_tricks.sliding_window_view(q, 2 * w + 1).min(1)         # len n + 2w
    s = np.convolve(m, np.hanning(2 * w + 3)[1:-1] / np.hanning(2 * w + 3).sum(), "valid")
    return x * (s if x.ndim == 1 else s[:, None])
def write(path, x, circ):
    r = rng(("dither", path.name)); q = np.round(x * 32767 + r.uniform(-.5, .5, x.shape) + r.uniform(-.5, .5, x.shape))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1 if x.ndim == 1 else 2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.clip(q, -32768, 32767).astype("<i2").tobytes())
