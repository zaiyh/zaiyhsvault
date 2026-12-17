"""save every stop-map (MAP*) and train (TRS_) actor; resumes via saved_maps.txt. Prints one line."""
import os, time
from ue import *
H = os.path.dirname(os.path.abspath(__file__)); F = H + "/saved_maps.txt"
DONE = set(open(F).read().split()) if os.path.exists(F) else set(); log = open(F, "a"); ok = bad = 0
for a in t(LEVEL, "FindActors", {"filter": {"name": "MAP"}})[0] + t(LEVEL, "FindActors", {"filter": {"name": "TRS_"}})[0]:
    p, key = a["actorPath"], a["label"]                                   # labels carry the build run id, so a rebuilt map saves again
    if key in DONE: continue
    for k in range(30):
        try: t(LEVEL, "SaveActor", {"actor": p if isinstance(p, dict) else {"refPath": p}}); ok += 1; log.write(key + "\n"); log.flush(); break
        except Exception as e:
            if "slow task" not in str(e) or k == 29: bad += 1; break
            time.sleep(1)
print("saved", ok, "failed", bad, "already", len(DONE))
