"""Cuts six single footsteps out of sfx/footsteps_hall.wav (CC0, RutgerMuller) into sfx/step_1.wav .. step_6.wav, so a
character's steps can be placed one by one on the frames the feet land (Streetlight 2026-12-25: a boy running on
cobbles at 3 steps a second; the 12.5 s loop walks at 1.5 a second and cannot be sped up in the mixer).
The six are the clean, loud ones (sharp attack, quiet before, over 90% of their energy above 350 Hz, so a phone plays
them); each is 0.27 s with the stairwell's tail faded out. Also writes their rows into sfx/credits.json.
usage (studio folder): .venv\\Scripts\\python.exe scripts/sfx_steps.py"""
import json, os, wave
import numpy as np

SRC, ONSETS, PRE, LEN, FADE = "sfx/footsteps_hall.wav", [7.19, 7.87, 8.53, 9.15, 10.65, 11.41], 0.012, 0.27, 0.14
w = wave.open(SRC); sr = w.getframerate(); assert w.getnchannels() == 1 and w.getsampwidth() == 2
a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
credits = json.load(open("sfx/credits.json", encoding="utf-8-sig"))
for k, t in enumerate(ONSETS, 1):
    i = int((t - PRE) * sr); seg = a[i:i + int(LEN * sr)].copy()
    fi, fo = int(0.002 * sr), int(FADE * sr); seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo) ** 2
    seg *= 0.9 / np.abs(seg).max()
    with wave.open(f"sfx/step_{k}.wav", "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes((seg * 32767).astype(np.int16).tobytes())
    credits[f"step_{k}"] = {"title": f"one footstep cut from footsteps_hall at {t} s", "creator": "RutgerMuller (cut in the studio)",
                            "licence": "CC0 1.0 (public domain)", "page": credits["footsteps_hall"]["page"], "kind": "oneshot",
                            "seconds": LEN, "what": "one hard-sole footstep", "where": "one per footfall, on the frame the foot lands; vary 1-6, never the same one twice in a row; the step lands 12 ms into the file"}
    print(f"sfx/step_{k}.wav  {LEN} s, peak at {np.abs(seg).argmax() / sr * 1000:.0f} ms")
json.dump(credits, open("sfx/credits.json", "w", encoding="utf-8", newline="\r\n"), indent=1, ensure_ascii=False)
