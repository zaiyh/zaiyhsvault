"""Voice + music bed + sound effects, mixed to one file that stops dead at the end of speech.

usage: python mix_audio.py <narration.wav> <words.json> <out.wav> [--music music.wav] [--sounds sounds.json] [--bed-db 7] [--sfx-dir sfx]

- words.json comes from align.py (it holds the end of speech); sounds.json comes from build-video.ts.
- Without --music, a plain pad (slow chords of sine partials) is synthesised as a stand-in.
- Sounds are synthesised here: "hit" = a short low thump (the reference has one on about a third of its cuts),
  "whoosh" = a filtered-noise sweep. Any other type is a recording: <sfx dir>/<type>.wav (see sfx_fetch.py).
  A sound with "dur" is a background layer (rain, fire): the file is looped for that long, in step with the
  video's clock so it runs on unbroken across cuts. "gain" is in dB (0 = default level for its kind).
Measured on the reference: bed about 6-8 dB under the voice, no detectable tempo, effectively mono, hard stop."""
import argparse, json, subprocess, wave
import numpy as np, imageio_ffmpeg

SR = 48000
ap = argparse.ArgumentParser()
ap.add_argument("narration"); ap.add_argument("words"); ap.add_argument("out")
ap.add_argument("--music"); ap.add_argument("--sounds"); ap.add_argument("--bed-db", type=float, default=7.0); ap.add_argument("--sfx-dir", default="sfx")
ap.add_argument("--bed-tilt", type=float, default=0.0, help="dB lift for the music above ~350 Hz, so phone speakers (no bass) still play it (zaiyh, 2026-12-12)")
ap.add_argument("--music2-db", type=float, default=0.0, help="extra dB for the second track (its soft intro reads quieter than its average)")
ap.add_argument("--steady-bed", action="store_true", help="the music keeps one level from start to end: no dips under voice or sounds, and loud peaks turn down the sound or the voice, never the music (zaiyh, 2027-01-01: the knock 'cuts off the music and turns it down')")
ap.add_argument("--duck-db", type=float, default=5.0, help="dB the music dips while the voice speaks")
ap.add_argument("--lead", type=float, default=0.0, help="seconds of cold open before the voice (story coldOpen frames / 30)")
ap.add_argument("--music2", help="a second track that takes over from --music at --music2-at seconds (1 s crossfade), from its own start")
ap.add_argument("--music2-at", type=float, default=0.0)
ap.add_argument("--tail", type=float, default=0.0, help="seconds after the last word, matching the story's endHoldFrames / 30: the music plays on under the hold and fades out (0 = hard stop)")
ap.add_argument("--length", type=float, default=0.0, help="the video's length in seconds, when words.json ends before the last word has died away")
ap.add_argument("--stems", help="also write <stems>_voice.wav, _music.wav and _fx.wav as mixed, for scripts/phone_mix_check.py")
a = ap.parse_args()

def load(path, ch=1):
    raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    return x if ch == 1 else x.reshape(-1, ch)
# The mix is STEREO (zaiyh, 2026-12-12, from Old Souls): voice and effects in the centre, music kept in its own stereo
# width, so the two sit apart instead of on top of each other. bed is (n, 2); C() lifts a per-sample gain to both channels.
C = lambda g: np.asarray(g, np.float32)[:, None]

end = json.load(open(a.words, encoding="utf-8"))["speech_end"] + a.lead + a.tail
n = round(a.length * SR) if a.length else int(end * SR)
voice = np.pad(load(a.narration), (int(round(a.lead * SR)), 0))[:n]; voice = np.pad(voice, (0, n - len(voice)))
if a.music:
    m1 = load(a.music, 2); bed = m1[np.arange(n) % len(m1)]
    if a.music2:   # each track at the same loudness, so the change is the music, not the level
        i0, x = int(a.music2_at * SR), int(1.0 * SR); m2 = load(a.music2, 2)[: max(0, n - i0)]
        # loudness as a phone speaker hears it (nothing under ~350 Hz): a bass-heavy track matched on full-band level
        # all but vanished on zaiyh's phone next to a brighter one
        def rms0(y):
            m = y.mean(1); f = np.fft.rfftfreq(len(m), 1 / SR)
            h = np.fft.irfft(np.fft.rfft(m) / (1 + (350 / np.maximum(f, 1)) ** 4), len(m))
            return float(np.sqrt((h[np.abs(m) > 1e-4] ** 2).mean() + 1e-12))
        bed = bed / rms0(bed[:i0]); m2 = m2 / rms0(m2) * 10 ** (a.music2_db / 20)   # m2 is already cut to the part that plays (its quiet intro), so it is matched on that
        fade = np.ones(n, np.float32); fade[i0:] = 0; fade[max(0, i0 - x):i0] = np.linspace(1, 0, min(x, i0))
        bed *= C(fade); bed[i0:i0 + len(m2)] += m2 * C(np.minimum(1, np.arange(len(m2)) / (0.15 * SR)))
else:
    t = np.arange(n) / SR; bed = np.zeros(n, np.float32)
    chords = [(146.83, 220.0, 293.66, 349.23), (130.81, 196.0, 261.63, 329.63), (116.54, 174.61, 233.08, 293.66), (130.81, 196.0, 246.94, 329.63)]
    for ci, ch in enumerate(chords):
        env = np.clip(1 - np.abs(((t / 5.0 - ci + 0.5) % len(chords)) - 0.5), 0, 1) ** 1.5  # slow cross-fades, no beat
        for f in ch:
            bed += env * (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t + 0.3) + 0.15 * np.sin(2 * np.pi * 3 * f * t))
    bed *= 1 + 0.05 * np.sin(2 * np.pi * 0.2 * t); bed = np.stack([bed, bed], 1)
rms = lambda x: float(np.sqrt((x[np.abs(x) > 1e-4] ** 2).mean() + 1e-12))
voice *= 0.25 / rms(voice)                      # voice to about -12 dBFS RMS while speaking
if a.bed_tilt:   # smooth shelf: 0 dB in the bass, +tilt above ~350 Hz; loudness is set after, so this rebalances, not boosts
    f = np.fft.rfftfreq(len(bed), 1 / SR); g = 10 ** (a.bed_tilt / 20 * (1 / (1 + (350 / np.maximum(f, 1)) ** 2)))
    bed = np.fft.irfft(np.fft.rfft(bed, axis=0) * g[:, None], len(bed), axis=0).astype(np.float32)
bed *= (0.25 / rms(bed)) * 10 ** (-a.bed_db / 20)
bed[: int(0.05 * SR)] *= C(np.linspace(0, 1, int(0.05 * SR)))   # no click at the start; the END is a hard stop on purpose

def hit():
    d = int(0.45 * SR); t = np.arange(d) / SR
    f = 46 + 60 * np.exp(-t / 0.05)                                  # pitch drops from about 105 Hz to 46 Hz
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13)
    click = np.random.default_rng(1).standard_normal(d) * np.exp(-t / 0.006) * 0.25
    click = np.convolve(click, np.ones(24) / 24, mode="same")        # dull the click
    return (body + click) * 0.28

def whoosh():
    d = int(0.8 * SR); t = np.arange(d) / SR
    noise = np.random.default_rng(2).standard_normal(d)
    dark = np.convolve(noise, np.ones(90) / 90, mode="same") * 6; bright = np.convolve(noise, np.ones(10) / 10, mode="same") * 2
    sweep = np.sin(np.pi * t / 0.8) ** 2                             # opens up, then closes
    return (dark * (1 - sweep) + bright * sweep) * np.sin(np.pi * t / 0.8) ** 1.5 * 0.30

fx = np.zeros(n, np.float32); front = np.zeros(n, np.float32); count = 0   # front: cues with "front": true, story sounds that are not turned down under the voice
if a.sounds:   # "bed" events: from t the music goes to `level` dB (-99 = off) over `fade` seconds and stays there
    env = np.ones(n, np.float32); cur = 1.0
    for s in sorted((s for s in json.load(open(a.sounds, encoding="utf-8")) if s["type"] == "bed"), key=lambda s: s["t"]):
        i0 = min(n, int(s["t"] * SR)); tgt = 0.0 if s["level"] <= -90 else 10 ** (s["level"] / 20); f = max(1, int(s.get("fade", 0.02) * SR))
        env[i0:] = tgt; r = env[i0:i0 + f]; r[:] = np.linspace(cur, tgt, f)[: len(r)]; cur = tgt
    bed *= C(env)
if a.sounds:
    import os
    make = {"hit": hit, "whoosh": whoosh}; files = {}
    def clip(kind):
        if kind not in files:
            path = os.path.join(a.sfx_dir, kind + ".wav")
            if not os.path.exists(path): raise SystemExit(f"sound '{kind}': no such built-in sound and no file {path}")
            files[kind] = load(path)
        return files[kind]
    ONE_SHOT_PEAK, LAYER_RMS = 0.30, 0.25 * 10 ** (-16 / 20)        # one-shots peak a little under the voice; layers sit 16 dB under it
    for s in json.load(open(a.sounds, encoding="utf-8")):
        if s["type"] == "bed": continue
        i0 = int(s["t"] * SR); g = 10 ** (s.get("gain", 0) / 20)
        if i0 >= n: continue                                         # nothing sounds after the dead stop
        if s["type"] in make: w = make[s["type"]]() * g
        elif s.get("dur"):                                           # background layer, looped in step with the clock
            c = clip(s["type"]); d = int(s["dur"] * SR); idx = (i0 + np.arange(d)) % len(c)
            w = c[idx] * (LAYER_RMS / rms(c)) * g
            f = min(d // 2, int(0.04 * SR)); w[:f] *= np.linspace(0, 1, f); w[-f:] *= np.linspace(1, 0, f)
        else:
            c = clip(s["type"])
            if s.get("from") or s.get("len"):                        # only a part of the recording: "from" seconds in, "len" seconds long
                j = int(s.get("from", 0) * SR); c = c[j:j + int(s["len"] * SR)] if s.get("len") else c[j:]
            w = c * (ONE_SHOT_PEAK / max(1e-6, np.abs(c).max())) * g
            fi, fo = min(len(w) // 4, int(0.003 * SR)), min(len(w) // 2, int(s.get("fade", 0.025) * SR))   # no click where a clip starts or is cut off; "fade" = a longer fade-out, in seconds
            w = w.copy(); w[:fi] *= np.linspace(0, 1, fi); w[len(w) - fo:] *= np.linspace(1, 0, fo)
        w = w[: n - i0]; (front if s.get("front") else fx)[i0:i0 + len(w)] += w; count += 1
        if s.get("duck") and not a.steady_bed:                                            # "duck": dB to dip the bed under this sound (soft sounds like a whisper)
            d = len(w); r = min(d // 2, int(0.08 * SR)); dip = np.full(d, 10 ** (-abs(s["duck"]) / 20), np.float32)
            dip[:r] = np.linspace(1, dip[0], r); dip[-r:] = np.linspace(dip[0], 1, r); bed[i0:i0 + d] *= C(dip[: len(bed) - i0])
def limit(x, ceiling, smooth=0.03, under=None):
    """Smooth look-ahead limiter: turns the level down around a peak instead of bending the wave (which crackles).
    Gain is worked out per 1 ms block: hold the lowest needed gain over 2*smooth, then average over smooth, so the dip
    is already complete when the peak arrives and eases back up over ~smooth seconds. under: a sound that keeps its level; x gets the room it leaves."""
    B = SR // 1000; m = -(-len(x) // B)
    pk = np.pad(np.abs(x) if x.ndim == 1 else np.abs(x).max(1), (0, m * B - len(x))).reshape(m, B).max(1)   # stereo: the louder channel
    if under is not None: ceiling = np.maximum(0.05, ceiling - np.pad(np.abs(under).max(1), (0, m * B - len(x))).reshape(m, B).max(1))
    need = np.minimum(1.0, ceiling / np.maximum(pk, 1e-9))
    W = max(1, int(smooth * 1000)); held = np.lib.stride_tricks.sliding_window_view(np.pad(need, (W, W), constant_values=1.0), 2 * W + 1).min(1)
    cs = np.cumsum(np.pad(held, (W // 2 + 1, W // 2), constant_values=1.0)); avg = (cs[W:] - cs[:-W]) / W
    g = np.interp(np.arange(len(x)) / B, np.arange(m) + 0.5, avg[:m]).astype(np.float32)
    g = np.minimum(g, 1.0); return x * (g if x.ndim == 1 else g[:, None])

if a.tail > 0:                                        # the music plays on under the end hold and fades to nothing
    k = int(a.tail * SR); bed[n - k:] *= C(np.linspace(1, 0, k) ** 1.5)
fx = limit(fx, 0.45)                                  # loud or stacked effects are turned down, not squashed into distortion
# effects dip 6 dB while the voice speaks (zaiyh, 2026-12-10: a crash buried "touched it, it"): fast in (20 ms), slow out
# (150 ms), so hits still land full in the gaps between words but never cover one
B_ = SR // 200; m_ = len(voice) // B_
act = (np.sqrt((voice[:m_ * B_].reshape(m_, B_) ** 2).mean(1)) > 0.25 * 10 ** (-16 / 20)).astype(np.float32)   # speaking: within 16 dB of the voice level
g_ = np.empty(m_, np.float32); cur = 1.0
for i, v in enumerate(act):
    tgt = 0.5 if v else 1.0; cur += (tgt - cur) * (0.4 if tgt < cur else 0.033); g_[i] = cur
fx *= np.interp(np.arange(n) / B_, np.arange(m_) + 0.5, g_).astype(np.float32)
# the music dips too (5 dB) and comes back slowly (0.6 s), so the soft end of a word ("Extraordinary.") is not drowned
gb = np.empty(m_, np.float32); cur = 1.0
for i, v in enumerate(act):
    tgt = 10 ** (-a.duck_db / 20) if v and not a.steady_bed else 1.0; cur += (tgt - cur) * (0.3 if tgt < cur else 0.008); gb[i] = cur
bed *= C(np.interp(np.arange(n) / B_, np.arange(m_) + 0.5, gb))
fx += limit(front, 0.6)
if a.steady_bed:                                      # the music is laid down first and never touched; voice and sounds together fit in the room above it
    both = voice + fx; g = limit(both, 0.80, 0.05, bed) / np.where(np.abs(both) < 1e-6, 1e-6, both); g = np.where(np.abs(both) < 1e-6, 1, g); voice, fx = voice * g, fx * g
if a.stems:   # the three parts exactly as mixed (before the last limiter), so one can be measured against another
    for name, part in (("voice", C(voice) + 0 * bed), ("music", bed), ("fx", C(fx) + 0 * bed)):
        with wave.open(f"{a.stems}_{name}.wav", "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(part, -1, 1) * 32767).astype(np.int16).tobytes())
mix = C(voice) + bed + C(fx)
if not a.steady_bed: mix = limit(mix, 0.84, smooth=0.05)                   # ceiling 0.84 (-1.5 dBFS; AAC adds ~0.6 dB): 0.97 hit 0 dBFS (ChatGPT, v7)
assert np.abs(mix).max() <= 0.86, np.abs(mix).max()   # self-check: the limiter held the ceiling
with wave.open(a.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print(f"wrote {a.out}: {n / SR:.2f} s, bed {a.bed_db} dB under the voice, {count} sounds, {'music file' if a.music else 'synthesised pad'}")
