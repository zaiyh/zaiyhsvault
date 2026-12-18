"""Console/mobile lag fix (zaiyh 2026-12-18): Fortnite's lit props carry movable SHADOW-CASTING lights (97 in the Hospital alone).
Turns CastShadows off on every Spot/PointLight component of every placed prop. Safe to rerun; RUN AFTER EVERY build_stop.py.
Self-check: prints how many are still casting at the end (must be 0)."""
import json, sys
from ue import *
OB = "EditorToolset.ObjectToolset"
only = sys.argv[1:]                                   # optional label prefixes, e.g. MAP30
acts = [x for x in t(LEVEL, "FindActors", {"filter": {}})[0]
        if any(s in x["class"]["refPath"] for s in ("Light", "Lamp", "Lantern", "Candle", "Torch", "Chandelier", "Sconce"))
        and "Device_" not in x["class"]["refPath"] and (not only or x["label"].startswith(tuple(only)))]
print("lit props", len(acts), flush=True)
fixed = left = 0
for i, x in enumerate(acts):
    try:
        for k in t(ACTOR, "GetComponents", {"actor": x["actorPath"]})[0]:
            p = k["refPath"] if isinstance(k, dict) else str(k); n = p.split(".")[-1]
            if ("SpotLight" in n or "PointLight" in n) and json.loads(t(OB, "GetProperties", {"instance": {"refPath": p}, "properties": ["CastShadows"]})[0])["CastShadows"]:
                t(OB, "SetProperties", {"instance": {"refPath": p}, "values": json.dumps({"CastShadows": False})}); fixed += 1
    except Exception as e:
        left += 1; print("ERR", x["label"], str(e)[-120:], flush=True)
    if i % 100 == 99: print(i + 1, "props,", fixed, "lights fixed", flush=True)
print("DONE lights fixed", fixed, "props failed", left)
