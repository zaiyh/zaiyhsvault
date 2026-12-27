"""Class Photo: writes sounds.json (for scripts/mix_audio.py) from the staged action times in studio/V2Shots.lua,
and makes sfx/coat_zip.wav, which the library did not have. usage: make_sounds.py"""
import json, os, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(HERE, "..", "..", "sfx"); SR = 48000
C = dict(s6=8.48, s8=11.14, s9=12.292, s10=13.341, s11=14.103, s12=15.439, s13=16.349, s15=17.866, s16=18.554, s17=19.579, s18=20.374, s20=22.267, s21=23.21,
         s22=24.169, s24=25.655, s25=27.382, s26=28.202, s28=30.722, s30=32.742, s32=35.022, end=37.382)
def zipper(p, d=0.26):   # teeth: short bright ticks that speed up, over a thin scrape
    r = np.random.default_rng(4); n = int(d * SR); x = np.zeros(n + 2400); t = np.arange(480) / SR
    at = np.cumsum(np.linspace(0.0062, 0.0034, 60)); at = at[at < d]
    for k, s in enumerate(at): i = int(s * SR); x[i:i + 480] += r.uniform(.6, 1) * np.exp(-t * 900) * np.sin(2 * np.pi * (2600 + 1900 * s / d) * t + r.uniform(0, 6))
    h = np.diff(r.normal(size=n + 1)) * 0.10; x[:n] += h * np.linspace(.4, 1, n); x[-2880:] *= np.linspace(1, 0, 2880); x *= 0.7 / np.abs(x).max()
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
zipper(os.path.join(SFX, "coat_zip.wav"))
E = []
def s(ty, t, g, **k): E.append({"type": ty, "t": round(t, 3), "gain": g, **k})
s("room_tone", 0, -14, dur=C["s9"]); s("room_tone", C["s21"], -14, dur=round(C["end"] - C["s21"], 3)); s("school_hall", C["s9"], -8, dur=round(C["s21"] - C["s9"], 3))
for t in (.23, .77, 1.3): s("click", t, -12)                                   # s1: his taps along the glass
for t, k in ((2.95, 2), (3.45, 3), (3.95, 2)): s(f"step_{k}", t, -12)          # s3: past the board
for t in (4.85, 5.21): s("click", t, -7)                                       # s4: Miss Hale taps the card
s("tiny_feet", C["s6"], -12, len=0.5, fade=0.1); s("marker_write", C["s8"], -10, len=1.1, fade=0.1)
s("footsteps_hall", C["s9"], -8, len=1.0, fade=0.2); s("whoosh_quick", C["s10"] + 0.1, -16)
for t in (.2, .5, .8): s("click", C["s11"] + t, -10)
s("footsteps_hall", C["s12"], -10, len=0.8, fade=0.2); s("click", C["s13"] + 0.2, -8)
s("whoosh_air", C["s15"], -12); s("footsteps_hall", C["s16"], -12, len=0.9, fade=0.2)
for t in (.0, .9, 1.8): s("heartbeat", C["s16"] + t, -8, len=0.9, fade=0.1)
s("click", C["s18"] + 0.05, -6); s("coat_zip", C["s20"], -2)
for t, k in ((.05, "pop_soft"), (.26, "pop_c"), (.47, "pop_soft")): s(k, C["s21"] + t, -12)
s("marker_write", C["s22"] + 0.05, -10, len=0.14, fade=0.04); s("marker_write", C["s22"] + 0.42, -7, len=0.18, fade=0.04)
s("book_thud", C["s24"] + 1.35, -14)
s("forest_birds", C["s25"], -14, dur=round(C["end"] - C["s25"], 3))
s("step_3", C["s25"] + 0.45, -12); s("footsteps_hall", C["s26"], -16, len=0.7, fade=0.2); s("pop_soft_in", C["s28"] + 0.28, -14)
s("marker_write", C["s30"], -9, len=0.86, fade=0.03); s("step_5", C["s32"] + 0.24, -12)
json.dump(sorted(E, key=lambda e: e["t"]), open(os.path.join(HERE, "sounds.json"), "w"), indent=1); print(len(E), "sounds")
