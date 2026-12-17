"""python palcheck.py <name>: resolve the spec's palette like build_stop does, print pieces that are very big (w/d > 1300 or h > 900 cm at native size)"""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from stoplib import Stop, t, LEVEL
N = sys.argv[1]; S = json.load(open(f"{H}/stops/spec/{N}.json")); s = Stop(N, *S["tile"]); s.pre = "TMPpal_"
CAT = json.load(open(f"{H}/stops/cc_paths.json"))
for f in ("_pal_cem.json", "_pal_town.json"): CAT.update({k.replace("PPID_", ""): v[0] for k, v in json.load(open(f"{H}/stops/{f}")).items()})
big, bad = [], []
for a, q in S["pal"].items():
    c = [p for n, p in CAT.items() if q.lower() in n.lower()][:3] if not q.startswith("?") else []
    c = c or [p for p, _ in s.find(q.lstrip("?"), 6)]
    sz = next((s.size(p) for p in c if s.size(p)), None)
    if not sz: bad.append(a)
    elif max(sz[:2]) > 1300 or sz[2] > 900: big.append(f"{a}={sz}")
for a in s.probes: t(LEVEL, "RemoveFromScene", {"actor": a})
print(N, "BIG:", " ".join(big), "| NONE:", " ".join(bad))
