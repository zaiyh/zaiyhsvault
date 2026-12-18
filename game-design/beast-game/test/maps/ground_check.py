"""Every prop on every stop map: if there is a gap under it, drop it onto what is under it (zaiyh 2026-12-17: props floating).
Wall, floor, ground and light pieces are left alone. Prints the props with nothing under them at all."""
from ue import *
from stoplib import GROUNDED, ref
ONLY = __import__("sys").argv[1:]
acts = t(LEVEL, "FindActors", {"filter": {"name": "MAP"}})[0]
moved, none, seen = 0, [], 0
for a in acts:
    lab = a["label"]; kind = lab.split("_")[2] if lab.count("_") >= 3 else ""
    if kind in GROUNDED or kind in ("Maze", "Decor", "Light", "Roof") or (ONLY and lab[:5] not in ONLY): continue
    seen += 1; r = ref(a["actorPath"]); b = t(ACTOR, "GetActorBounds", {"actor": r})[0]; mn, mx = b["min"], b["max"]
    if mn["z"] < 12: continue
    best = None
    for dx, dy in ((0, 0), (.3, .3), (-.3, -.3)):
        px, py = (mn["x"] + mx["x"]) / 2 + dx * (mx["x"] - mn["x"]), (mn["y"] + mx["y"]) / 2 + dy * (mx["y"] - mn["y"])
        d = t(LEVEL, "TraceWorld", {"start": {"x": px, "y": py, "z": mn["z"] - 1}, "end": {"x": px, "y": py, "z": mn["z"] - 3000}})[0]
        if isinstance(d, (int, float)) and d >= 0: best = d if best is None else min(best, d)
    if best is None: none.append(lab); continue
    if best > 4:
        tr = t(ACTOR, "GetActorTransform", {"actor": r})[0]["translation"]
        t(ACTOR, "SetActorTransform", {"actor": r, "translation": {"x": tr["x"], "y": tr["y"], "z": tr["z"] - best - 1}, "bWorldSpace": True}); moved += 1
print("props checked", seen, "dropped to the ground", moved, "nothing under", len(none), none[:20], flush=True)
