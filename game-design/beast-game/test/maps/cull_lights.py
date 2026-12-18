"""Console/mobile lag pass 2 (2026-12-18): on the packed indoor maps, a lamp within 4 m of another lamp keeps its mesh (it still
glows) but its light component is hidden, so the GPU lights each spot once. Safe to rerun; RUN AFTER build_stop.py + perf_fix.py.
python cull_lights.py [folders...]  (default: hospital mansion ward)"""
import json, math, sys, re
from ue import *
OB = "EditorToolset.ObjectToolset"
maps = sys.argv[1:] or ["hospital", "mansion", "ward"]
lit = [x for x in t(LEVEL, "FindActors", {"filter": {}})[0]
       if re.search("Light|Lamp|Lantern|Candle|Torch|Chandelier|Sconce", x["class"]["refPath"].split(".")[-1]) and "Device_" not in x["class"]["refPath"]
       and any((x.get("folderPath") or "").startswith(f"Stops/{m}") for m in maps)]
c = lambda x: ((x["bounds"]["min"]["x"] + x["bounds"]["max"]["x"]) / 2, (x["bounds"]["min"]["y"] + x["bounds"]["max"]["y"]) / 2, x["bounds"]["max"]["z"])
lit.sort(key=lambda x: x["label"]); kept = []; off = on = 0
for x in lit:
    p = c(x); spare = any(math.dist(p[:2], q[:2]) < 400 and abs(p[2] - q[2]) < 350 for q in kept)   # same floor only
    if not spare: kept.append(p)
    for k in t(ACTOR, "GetComponents", {"actor": x["actorPath"]})[0]:
        r = k["refPath"] if isinstance(k, dict) else str(k); n = r.split(".")[-1]
        if ("SpotLight" in n or "PointLight" in n) and "Native" not in n:
            t(OB, "SetProperties", {"instance": {"refPath": r}, "values": json.dumps({"bVisible": not spare})})
            if spare: off += 1
            else: on += 1
print("lit props", len(lit), "lights kept", on, "lights hidden", off)
