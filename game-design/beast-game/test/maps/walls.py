"""Invisible walls (zaiyh 2026-12-17): replaces the Barrier devices, which came out 304 m wide and overlapped every stop and
the lobby. 21 m tall hidden wall pieces (indoor kit wall, which has box collision) round every stop and the lobby station.
Safe to rerun: removes the old Barrier devices and old invisible walls first."""
import json, glob, os
from ue import *
OB = "EditorToolset.ObjectToolset"; W = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Indoor/SM_In_ward_Wall.SM_In_ward_Wall"
ref = lambda p: p if isinstance(p, dict) else {"refPath": p}
for q in ("_Barrier_", "InvisWall_"):
    for a in t(LEVEL, "FindActors", {"filter": {"name": q}})[0]: t(LEVEL, "RemoveFromScene", {"actor": ref(a["actorPath"])})
n = [0]; LEN, SX, SZ = 2000, 5, 3          # piece 4 m x 7 m scaled to 20 m x 21 m
def run(x0, y0, x1, y1, tag):
    """A straight line of hidden pieces from (x0,y0) to (x1,y1)."""
    import math
    L = math.hypot(x1 - x0, y1 - y0); k = max(1, math.ceil(L / LEN)); yaw = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for i in range(k):
        f = (i + .5) / k; n[0] += 1
        a, _ = t(LEVEL, "AddToSceneFromAsset", {"assetPath": W, "name": f"InvisWall_{tag}_{n[0]}", "xform": xf(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, -100, yaw, (L / k / 400 + .05, 1, SZ))})
        t(LEVEL, "SetActorFolder", {"actor": a, "folderPath": "InvisibleWalls"})
        t(OB, "SetProperties", {"instance": a, "values": json.dumps({"bHidden": True})})
HALF, WX, WY = 2304, 7850, 7600
ORDER = ("farm", "gas_station", "camp", "main_street", "mansion", "snow_yard", "mine", "hospital", "cemetery", "scrapyard", "carnival", "ward", "nest")
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stops", "*.json"))):
    d = json.load(open(f)); m = os.path.basename(f)[:-5]
    if "cx" not in d or m not in ORDER: continue
    cx, cy = d["cx"], d["cy"]
    X0, X1, Y = cx - HALF - 150, cx + WX + 150, WY + 150
    run(X1, cy - Y, X1, cy + Y, m); run(X0, cy + Y, X1, cy + Y, m); run(X0, cy - Y, X1, cy - Y, m); run(X0, cy - Y, X0, cy + Y, m)
run(-11400, -3175, -6850, -3175, "lobby"); run(-11400, 3175, -6850, 3175, "lobby"); run(-11400, -3175, -11400, 3175, "lobby"); run(-6850, -3175, -6850, 3175, "lobby")
w = t(LEVEL, "FindActors", {"filter": {"name": "InvisWall_"}})[0]
print("invisible walls", len(w), "barriers left", len(t(LEVEL, "FindActors", {"filter": {"name": "_Barrier_"}})[0]))
print("hidden check", t(OB, "GetProperties", {"instance": ref(w[0]["actorPath"]), "properties": ["bHidden"]})[0])
