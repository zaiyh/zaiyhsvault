"""Fixes what beast_check2 finds, from the real world collision, into stops/<map>_probe.json (read by gen_stops.nav):
- a route node standing on/in an object is moved to the nearest clear floor (8 directions x 2-8 m, line of sight kept);
- a route link through a tall wall the beast's wall list misses is cut, unless that would split the route graph."""
import json, math, os
from ue import *
gs = {"__file__": os.path.abspath("gen_stops.py")}; src = open("gen_stops.py", encoding="utf-8").read(); exec(compile(src[:src.index("rows=[]")], "gen_stops.py", "exec"), gs)
b2 = {}; s2 = open("beast_check2.py", encoding="utf-8").read(); exec(compile(s2[:s2.index("tot = 0")], "b2", "exec"), b2)
tr, seg_box = b2["tr"], b2["seg_box"]
def clear(w):
    f = tr(w, w, 250, -200); return f is not None and 250 - f <= 60
def linked(L, cut):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for j in L[i]:
            if j not in seen and (min(i, j), max(i, j)) not in cut: seen.add(j); st.append(j)
    return len(seen) == len(L)
ONLY = __import__("sys").argv[1:]
for k, title in gs["ORDER"]:
    if ONLY and k not in ONLY: continue
    pf = f"stops/{k}_probe.json"
    if os.path.exists(pf): os.remove(pf)                                   # probe the map as built, not as last fixed
    d = json.load(open(f"stops/{k}.json")); d["_key"] = k; cx, cy = d["cx"], d["cy"]; W = lambda q: (cx + q[0], cy + q[1])
    cov = [c for c in gs["merged"]([c for c in d["cover"] if c[4] >= 170]) if c[4] > 250]
    P, L = gs["nav"](d); move, cut, stuck = {}, set(), []
    for i, p in enumerate(P):
        if clear(W(p)): continue
        got = None
        for r in (200, 350, 500, 650, 800, 1000, 1200, 1500):                # wider ring last: a node deep inside a big object (nest 103)
            for a in range(0, 360, 45 if r <= 800 else 22):
                q = (p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a)))
                if abs(q[1]) < 7500 and -2200 < q[0] < 7800 and clear(W(q)) and not any(gs["inside"](q[0], q[1], c, 120) for c in cov): got = q; break
            if got: break
        if got: move[i] = [round(got[0]), round(got[1])]; P[i] = list(got)
        else: stuck.append(i)
    for i, l in enumerate(L):
        for j in l:
            if j < i or any(seg_box(P[i], P[j], c) for c in cov): continue
            a, b = W(P[i]), W(P[j]); n = math.dist(a, b); h1 = tr(a, b, 110)
            if h1 is None or h1 > n - 60: continue
            h2 = tr(a, b, 260)
            if h2 is not None and h2 < n - 60 and linked(L, cut | {(i, j)}): cut.add((i, j))
    json.dump({"move": move, "cut": sorted(cut)}, open(pf, "w"))
    print(f"{title:14s} nodes moved {len(move)} could not move {len(stuck)} {stuck} | links cut {len(cut)}", flush=True)
