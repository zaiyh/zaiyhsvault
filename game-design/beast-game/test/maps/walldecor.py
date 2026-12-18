"""Wall details for the indoor maps (zaiyh 2026-12-17: "fill the walls", hospital things in the hospital, asylum things in
the ward). python walldecor.py <map>. Every 4 m cell: trace to its walls at 1.7 m and 4.5 m (same distance = a real wall,
not furniture in front), pick one, hang a theme piece flush on it facing into the room. Safe to rerun (removes its own)."""
import json, math, random, sys, time
from ue import *
from stoplib import Stop, ref
K = sys.argv[1]; S = json.load(open(f"stops/spec/{K}.json")); CAL = json.load(open("walldecor_cal.json")); R = random.Random(7)
# name part, bottom z, weight, scale, facing axis ("y" = mesh front is +Y, "x" = +X)
SET = {"mansion": [("Mansion_Art_Painting_03", 130, 5, 2.2, "y"), ("OrnateFrame_D", 120, 5, 1.7, "y"), ("ArmSconce_A_Manor", 190, 4, 1.0, "y"),
                   ("Manor_Curtains_B", 6, 2, .8, "y"), ("WildWest_Mirror", 110, 2, 1.8, "y"), ("CobWebs01", 470, 3, 1.0, "y")],
       "hospital": [("Suburban_MedicineCabinet_01", 120, 3, 1.0, "y"), ("LightBeam_WallMountedExtinguisher", 80, 2, 1.0, "y"), ("Prison_Bathroom_Sink", 6, 2, 1.0, "y"),
                    ("Apollo_AirDuct_Grate", 430, 2, .8, "y"), ("Wall_Pipes_04", 160, 2, .75, "y"), ("Tinfoil_ElectricalBox_04", 90, 2, 1.0, "y"),
                    ("WarningSignHorizontal", 170, 3, 2.0, "y"), ("Lawn_Light_HotelInterior", 230, 3, 1.0, "y")],
       "ward": [("Port_Wall_Chains_A", 170, 4, .45, "x"), ("NeonCity_Artemis_PPR_Window_A", 100, 2, .7, "y"), ("Prison_Bathroom_Sink", 6, 2, 1.0, "y"),
                ("Apollo_AirDuct_Grate", 430, 2, .8, "y"), ("Wall_Pipes_04", 160, 2, .75, "y"), ("WarningSignVertical", 140, 3, 2.0, "y"),
                ("Tinfoil_ElectricalBox_04", 90, 1, 1.0, "y"), ("CobWebs01", 470, 3, 1.0, "y"), ("Lawn_Light_HotelInterior", 230, 2, 1.0, "y")]}[S["indoor"]["theme"]]
col, row = S["tile"]; s = Stop(K, col, row)
for a in t(LEVEL, "FindActors", {"filter": {"name": f"{s.pre}"}})[0]:
    if "_Decor_" in a["label"]: t(LEVEL, "RemoveFromScene", {"actor": ref(a["actorPath"])})
def hit(x, y, z, dx, dy, L=260):
    d = t(LEVEL, "TraceWorld", {"start": {"x": x, "y": y, "z": z}, "end": {"x": x + dx * L, "y": y + dy * L, "z": z}})[0]
    return d if isinstance(d, (int, float)) and d >= 0 else None
U, x0, NX, NY = 400, -100, 18, 35; y0 = -NY * U / 2; n = 0; skip = 0
W = [w for *_, w, _, _ in SET]
for i in range(NX):
    for j in range(NY):
        if R.random() > .7: continue
        cx, cy = s.cx + x0 + (i + .5) * U, s.cy + y0 + (j + .5) * U; dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]; R.shuffle(dirs)
        for dx, dy in dirs:
            a, b = hit(cx, cy, 170, dx, dy), hit(cx, cy, 450, dx, dy)
            if a is None or b is None or abs(a - b) > 15: continue            # no wall, or furniture/locker in front of it
            name, bz, _, sc, ax = R.choices(SET, weights=W)[0]
            yaw = math.degrees(math.atan2(-dy, -dx)) if ax == "x" else math.degrees(math.atan2(dx, -dy))
            wx, wy = cx + dx * a, cy + dy * a
            lamp = name in ("ArmSconce_A_Manor", "Lawn_Light_HotelInterior")       # their bounds include the light: pivot (= back plate) on the wall
            act = s._add("Decor", CAL[name]["path"], wx - s.cx - dx * (2 if lamp else 30), wy - s.cy - dy * (2 if lamp else 30), bz, yaw, sc)
            if not act: break
            if lamp: n += 1; break
            bb = t(ACTOR, "GetActorBounds", {"actor": act})[0]; mn, mx = bb["min"], bb["max"]
            back = (mx["x"] if dx > 0 else mn["x"] if dx < 0 else mx["y"] if dy > 0 else mn["y"])
            wall = wx if dx else wy; push = (wall - back) - 2 * (dx + dy)            # back face 2 cm off the wall
            tr = t(ACTOR, "GetActorTransform", {"actor": act})[0]["translation"]
            t(ACTOR, "SetActorTransform", {"actor": act, "translation": {"x": tr["x"] + (push if dx else 0), "y": tr["y"] + (push if dy else 0), "z": tr["z"] + (bz - mn["z"])}, "bWorldSpace": True})
            n += 1; break
print(K, "wall pieces", n, flush=True)
