"""Seed reachability: each seed spot must stand on open floor (nothing over it from 2.5 m down, floor within 60 cm of the ground) and see a
beast route node within 8 m at 1.1 m (player chest height) that is linked to the route graph. Prints the bad ones."""
import json, math, os, sys
from ue import *
gs = {"__file__": os.path.abspath("gen_stops.py")}; src = open("gen_stops.py", encoding="utf-8").read(); exec(compile(src[:src.index("rows=[]")], "gen_stops.py", "exec"), gs)
b2 = {}; s2 = open("beast_check2.py", encoding="utf-8").read(); exec(compile(s2[:s2.index("tot = 0")], "b2", "exec"), b2); tr = b2["tr"]
for k in sys.argv[1:]:
    d = json.load(open(f"stops/{k}.json")); d["_key"] = k; cx, cy = d["cx"], d["cy"]; W = lambda q: (cx + q[0], cy + q[1]); P, L = gs["nav"](d)
    bad = []
    for i, s in enumerate(d["seeds"]):
        f = tr(W(s), W(s), 250, -200); floor = None if f is None else 250 - f
        near = [j for j, p in enumerate(P) if math.dist(p, s) < 800 and L[j] and (lambda h: h is None or h > math.dist(p, s) - 40)(tr(W(s), W(p), 110))]
        if floor is None or floor > 60 or not near: bad.append((i, [round(v) for v in s[:2]], None if floor is None else round(floor), len(near)))
    print(k, "seeds", len(d["seeds"]), "bad", bad, flush=True)
    json.dump([b[1] for b in bad], open(f"stops/{k}_seeddrop.json", "w"))   # gen_stops.py leaves these out
