"""Sound cues for Star Gap, placed on shot starts (+ an offset in seconds into the shot) so they follow the cut.
Sounds and rules from sfx/usage.md (pops vary, whooshes on fast moves, no risers/transitions).
Writes projects/star-gap/sounds.json. usage: python projects/star-gap/make_sounds.py out/logs/sg_starts.txt"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
start = {c: int(f) / 30 for c, f in (l.split() for l in open(sys.argv[1], encoding="utf-8-sig") if l.strip())}
# V3b joined shots: a cue on a removed shot stays at its V3 time (on its word); A2/A3 now play inside the one-take A1
v3 = {c: int(f) / 30 for c, f in (l.split() for l in open("projects/star-gap/sg_starts_v3.txt", encoding="utf-8-sig") if l.strip())}
start = {**v3, **start, "A2": 0.65, "A3": 1.0}
# shot, offset s, sound, gain dB, [dur for layers]
CUES = [
    ("A1", 0.0, "night_market", -32, 17.0),   # Upper Town party murmur under the opening
    ("A2", 0.2, "pop_soft_in", -10), ("A3", 0.3, "pop_c", -10), ("A3", 0.6, "horse_whinny", -18),
    ("A8", 0.0, "whoosh_air", -12), ("A9", 0.5, "whoosh_short", -12), ("A10", 0.0, "money", -14),
    ("A12", 0.6, "pop_b", -12), ("A16", 0.0, "whoosh_air", -14),
    ("A20", 0.1, "thud_pile", -16), ("A20", 0.6, "thud_pile", -18),
    ("A24", 0.2, "crunch", -16), ("A24", 0.7, "thud_pile", -18), ("A30", 0.2, "whoosh_quick", -14),
    ("A43", 0.2, "click", -12), ("A47", 0.0, "click", -12), ("A57", 0.0, "pop_soft", -14),
    ("A63", 0.0, "whoosh_air", -12), ("A65", 0.0, "night_market", -30, 9.0), ("A66", 0.0, "crowd_cheer", -24),
    ("A68", 0.0, "whoosh_short", -12), ("A68", 0.6, "money", -14), ("A75", 0.0, "whoosh_air", -12),
    ("A77", 0.3, "pop_b", -12), ("A78", 0.0, "whoosh_quick", -14), ("A79", 0.5, "thud_pile", -14),
    ("A80", 0.0, "whoosh_air", -12), ("A81", 0.2, "pop_soft_in", -8), ("A83", 0.0, "loading_soft", -20),
    ("A94", 0.1, "thud_pile", -10), ("A94", 0.3, "crunch", -14),
    ("A97", 0.0, "click", -14), ("A101b", 0.2, "click", -16), ("A101b", 0.7, "click", -16),
    ("A110", 0.4, "horse_whinny", -20), ("A113", 0.0, "pop_soft", -14),
]
out = []
for c in CUES:
    e = {"type": c[2], "t": round(start[c[0]] + c[1], 2), "gain": c[3]}
    if len(c) > 4: e["dur"] = c[4]
    out.append(e)
json.dump(sorted(out, key=lambda e: e["t"]), open(os.path.join(HERE, "sounds.json"), "w"), indent=1)
print(len(out), "cues")
