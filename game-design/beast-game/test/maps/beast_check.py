"""Beast check on every stop map against the REAL world collision (zaiyh 2026-12-17: check all maps work with the beast).
Per map: route links blocked by a wall at beast height, route nodes inside a wall / outside the invisible walls / with no
floor, seeds and hides with no floor or with no route node in clear sight. Prints a line per map and the bad points."""
import json, math, sys
from ue import *
sys.argv = [sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("gs", "gen_stops.py")
src = open("gen_stops.py", encoding="utf-8").read(); src = src[:src.index("rows=[]")]
gs = {"__file__": __import__("os").path.abspath("gen_stops.py")}; exec(compile(src, "gen_stops.py", "exec"), gs)
ORDER, KINDS = gs["ORDER"], gs["KINDS"]
HALF, WX, WY, Z = 2304, 7850, 7600, 110
def hit(a, b, z=Z):
    d = t(LEVEL, "TraceWorld", {"start": {"x": a[0], "y": a[1], "z": z}, "end": {"x": b[0], "y": b[1], "z": z}})[0]
    return d if isinstance(d, (int, float)) and d >= 0 else None
def floor(p):
    d = t(LEVEL, "TraceWorld", {"start": {"x": p[0], "y": p[1], "z": 400}, "end": {"x": p[0], "y": p[1], "z": -300}})[0]
    return 400 - d if isinstance(d, (int, float)) and d >= 0 else None
tot = 0
for k, title in ORDER:
    d = json.load(open(f"stops/{k}.json")); cx, cy = d["cx"], d["cy"]; W = lambda q: (cx + q[0], cy + q[1])
    P, L = gs["nav"](d); bad = {"link": [], "nofloor": [], "outside": [], "seed": [], "hide": []}
    for i, p in enumerate(P):
        if not (-HALF - 100 < p[0] < WX + 100 and abs(p[1]) < WY + 100): bad["outside"].append(i)
        f = floor(W(p))
        if f is None or f > 60: bad["nofloor"].append((i, f))
    for i, l in enumerate(L):
        for j in l:
            if j < i: continue
            a, b = W(P[i]), W(P[j]); n = math.dist(a, b); h = hit(a, b)
            if h is not None and h < n - 60: bad["link"].append((i, j, round(h), round(n)))
    hs = gs["hides"](d, KINDS[k])
    for kind, pts in (("seed", d["seeds"]), ("hide", [(h[0], h[1]) for h in hs])):
        for q in pts:
            near = sorted(range(len(P)), key=lambda i: math.dist(P[i], q))[:4]
            if not any((lambda h, n: h is None or h > n - 40)(hit(W(P[i]), W(q)), math.dist(P[i], q)) for i in near): bad[kind].append(tuple(q))
    n = sum(len(v) for v in bad.values()); tot += n
    print(f"{title:14s} nodes {len(P)} links {sum(map(len, L))//2} | blocked links {len(bad['link'])} no-floor nodes {len(bad['nofloor'])} outside {len(bad['outside'])} | seeds cut off {len(bad['seed'])}/{len(d['seeds'])} hides cut off {len(bad['hide'])}/{len(hs)}", flush=True)
    for kk, v in bad.items():
        if v: print("   ", kk, v[:12], flush=True)
print("TOTAL problems", tot)
