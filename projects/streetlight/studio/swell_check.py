"""Find build-ups (risers) and hard clicks in the effects and the music, by measurement, not by file name
(zaiyh, 2026-12-25: "I don't care for the risers you added. The clicking sound effect in the beginning was hard").
A build-up = the level over 350 Hz climbs 6 dB or more over 0.5 to 6 s without falling back. A click = a jump of 12 dB or
more inside 10 ms, listed with its peak against the voice's average level.
usage: .venv\\Scripts\\python.exe projects/streetlight/studio/swell_check.py [stem prefix] [picture.png]"""
import sys, wave, json, numpy as np
P = sys.argv[1] if len(sys.argv) > 1 else "out/streetlight/mix/stem"
def load(name):
    w = wave.open(f"{P}_{name}.wav"); r = w.getframerate()
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).mean(1) / 32768, r
db = lambda v: 20 * np.log10(np.maximum(v, 1e-6))
cues = json.load(open("projects/streetlight/sounds.json", encoding="utf8"))
near = lambda a, b: ", ".join(f"{c['type']}@{c['t']}" for c in cues if a - .1 <= c["t"] <= b + .02 or (c.get("dur") and c["t"] < b and c["t"] + c["dur"] > a))
def hp(x, r, f0=350):
    f = np.fft.rfftfreq(len(x), 1 / r); return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (f0 / np.maximum(f, 1)) ** 8), len(x))
X = {}
for name in ("voice", "fx", "music"):
    x, r = load(name); X[name] = hp(x, r)
v = X["voice"]; ve = np.sqrt((v[:len(v) // 480 * 480].reshape(-1, 480) ** 2).mean(1)); ref = db(np.sqrt((ve[ve > ve.max() * .05] ** 2).mean()))
print(f"voice average {ref:.1f} dB")
for name in ("fx", "music"):
    x = X[name]; n = r // 20; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); e = db(np.convolve(e, np.ones(5) / 5, "same"))
    i = 0; print(f"--- {name}: build-ups")
    while i < len(e) - 10:
        j = i; top = e[i]
        while j + 1 < len(e) and e[j + 1] >= top - 1.0 and j - i < 120: j += 1; top = max(top, e[j])
        k = i + int(np.argmax(e[i:j + 1]))
        if k - i >= 10 and e[k] - e[i] >= 6 and e[k] > ref - 32:
            print(f"{i / 20:6.2f}-{k / 20:6.2f}s +{e[k] - e[i]:.0f} dB to {e[k] - ref:.0f} vs voice   {near(i / 20, k / 20) if name == 'fx' else ''}"); i = k
        else: i += 1
x = X["fx"]; n = r // 200; p = db(np.abs(x[:len(x) // n * n]).reshape(-1, n).max(1)); print("--- fx: hard clicks (peak vs voice average)")
last = -1
for i in range(4, len(p)):
    if p[i] - np.median(p[i - 4:i]) >= 12 and p[i] > ref - 12 and i - last > 10:
        last = i; print(f"{i / 200:6.2f}s {p[i:i + 4].max() - ref:+.0f} dB   {near(i / 200 - .15, i / 200)}")
if len(sys.argv) > 2:      # spectrograms, effects over music: time across, 60 Hz to 16 kHz up
    from PIL import Image
    rows = []
    for name in ("fx", "music"):
        y = load(name)[0]; W = 1400; at = np.linspace(0, len(y) - 4096, W).astype(int)
        S = db(np.abs(np.fft.rfft(np.stack([y[i:i + 4096] for i in at]) * np.hanning(4096), axis=1)) / 1024)
        b = (np.geomspace(16000, 60, 330) * 4096 / r).astype(int); rows.append(np.clip((S[:, b].T + 85) / 60, 0, 1)); rows.append(np.ones((8, W)))
    Image.fromarray((np.vstack(rows) * 255).astype(np.uint8)).save(sys.argv[2])
