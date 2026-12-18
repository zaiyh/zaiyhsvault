"""Stricter beast check: a real wall the beast does not know about. Per route link: blocked in the world at 1.1 m AND
2.6 m (a tall thing, not a crate) but the beast's own wall list (Cover > 2.5 m, as Walled in the Verse) says clear ->
he would walk through it. Also route nodes standing on/inside something (floor above 0.6 m, traced from 2.5 m)."""
import json, math, os
from ue import *
gs = {"__file__": os.path.abspath("gen_stops.py")}; src = open("gen_stops.py", encoding="utf-8").read(); exec(compile(src[:src.index("rows=[]")], "gen_stops.py", "exec"), gs)
def tr(a, b, z0, z1=None):
    d = t(LEVEL, "TraceWorld", {"start": {"x": a[0], "y": a[1], "z": z0}, "end": {"x": b[0], "y": b[1], "z": z0 if z1 is None else z1}})[0]
    return d if isinstance(d, (int, float)) and d >= 0 else None
def seg_box(a, b, c, g=60):
    """Slab test of segment a-b (map coords) against cover box c grown by g, like HitBox."""
    t0, t1 = 0.0, 1.0
    for k in (0, 1):
        d = b[k] - a[k]; lo, hi = c[k] - c[2 + k] - g, c[k] + c[2 + k] + g
        if abs(d) < 1e-6:
            if not lo <= a[k] <= hi: return False
        else:
            u, v = sorted(((lo - a[k]) / d, (hi - a[k]) / d)); t0, t1 = max(t0, u), min(t1, v)
            if t0 > t1: return False
    return True
tot = 0
for k, title in gs["ORDER"]:
    d = json.load(open(f"stops/{k}.json")); d["_key"] = k; cx, cy = d["cx"], d["cy"]; W = lambda q: (cx + q[0], cy + q[1])
    cov = [c for c in gs["merged"]([c for c in d["cover"] if c[4] >= 170]) if c[4] > 250]
    P, L = gs["nav"](d); ghost, perch = [], []
    for i, l in enumerate(L):
        for j in l:
            if j < i or any(seg_box(P[i], P[j], c) for c in cov): continue
            a, b = W(P[i]), W(P[j]); n = math.dist(a, b)
            h1 = tr(a, b, 110)
            if h1 is None or h1 > n - 60: continue
            h2 = tr(a, b, 260)
            if h2 is not None and h2 < n - 60: ghost.append((i, j, [round(v) for v in P[i]], [round(v) for v in P[j]]))
    for i, p in enumerate(P):
        f = tr(W(p), W(p), 250, -200)
        if f is not None and 250 - f > 60: perch.append((i, [round(v) for v in p], round(250 - f)))
        elif f == 0: perch.append((i, [round(v) for v in p], "inside"))
    tot += len(ghost) + len(perch)
    print(f"{title:14s} tall walls the beast can't see: {len(ghost)} | nodes on/in objects: {len(perch)}", flush=True)
    if ghost: print("    ghost", ghost[:10], flush=True)
    if perch: print("    perch", perch[:10], flush=True)
print("TOTAL", tot)
