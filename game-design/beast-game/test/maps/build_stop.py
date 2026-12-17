"""Generic stop-map builder: python build_stop.py <name> [shots]   reads stops/spec/<name>.json, builds with stoplib, finish(), one 1024 px sheet.
Spec keys (all coords LOCAL cm, x east away from the train, y north; the train side x < -850 stays clear):
 tile [col,row]; rng int; pal {alias: catalogue-name-substring | "?search words"}
 ground alias                     4x4 tiles over the whole map
 patches [[alias,x0,y0,x1,y1]]     one piece stretched over a rect (paths, yards)
 border {wall, h, post?, trees[]}  walls on N/E/S at 2200, posts every 3rd, trees outside
 houses [{x,y,nx,ny,wall,door?,win?,roof?,h?}]   box of wall modules, door mid-south, flat roof, counts as cover
 place [[kind,alias,x,y,yaw,h|null,cover?,z?]]   one piece centred on x,y standing on z (default 0)
 scatter [[kind,[aliases],n,[x0,y0,x1,y1],h|null,cover?]]   random spots that avoid everything placed so far
 lights [[x,y,z,colour,intensity,size,rhythm?]]  colour: warm red green blue white cold or "(R=..)"
Seeds (16) and bottles (10) are picked automatically on open ground unless the spec gives "seeds"/"bottles"."""
import json, math, os, random, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from stoplib import Stop, label_list, ref, t, LEVEL, XMIN, XMAX, YMAX, WX, WY, HALF
N = sys.argv[1]; S = json.load(open(f"{H}/stops/spec/{N}.json")); R = random.Random(S.get("rng", 1))
# zaiyh 2026-12-17: every map 3x wider and deeper. Specs keep their old 46 m layout; K spreads it out and the fill below adds the rest.
KX, KY = (XMAX - XMIN) / (2050 - XMIN), YMAX / 2050                   # 2.7 deep, 3.6 wide
def X(x): return XMIN + (x - XMIN) * KX
def Y(y): return y * KY
def RECT(x0, y0, x1, y1): return [X(x0), Y(y0), X(x1), Y(y1)]
AREA = [XMIN + 200, -YMAX + 200, XMAX - 200, YMAX - 200]
s = Stop(N, *S["tile"])
CAMS = [(-1150, 0, 190, 4, 0), (3700, -9000, 9000, -50, 90), (4000, 3500, 190, 3, -135), (4000, -3500, 190, 3, 135)]
def clear(x, y, yaw):
    g = s.ground(x, y); dx, dy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    up = t(LEVEL, "TraceWorld", {"start": {"x": s.cx + x, "y": s.cy + y, "z": 200}, "end": {"x": s.cx + x, "y": s.cy + y, "z": 3000}})[0]
    roofed = isinstance(up, (int, float)) and up >= 0
    return g is not None and g <= 50 and not roofed and not s.blocked(x, y, x + 900 * dx, y + 900 * dy, 190)
def sheet():
    cams = []
    for x, y, z, p, w in CAMS:
        if z < 1000: x, y = next(((x + a, y + b) for a, b in ((0, 0), (-250, 0), (0, -250), (0, 250), (-500, -300), (-500, 300), (-800, 0), (-800, -600), (-800, 600)) if clear(x + a, y + b, w)), (x, y))
        cams.append((x, y, z, p, w))
    s.shots(f"{H}/stops/{N}.png", cams, res=512)
if "shots" in sys.argv: sheet(); sys.exit()
from stoplib import label_list, ref, t, LEVEL
_old = label_list(s.pre)                                               # some pieces have a per-island limit: clear the last build first
for a in _old: t(LEVEL, "RemoveFromScene", {"actor": ref(a["actorPath"])})
print("cleared", len(_old))
CAT = json.load(open(f"{H}/stops/cc_paths.json"))
for f in ("_pal_cem.json", "_pal_town.json"): CAT.update({k.replace("PPID_", ""): v[0] for k, v in json.load(open(f"{H}/stops/{f}")).items()})
PAL, BAD = {}, []
def pal(a):
    if a in PAL: return PAL[a]
    q = S["pal"][a]; cands = []
    if not q.startswith("?"): cands = [p for n, p in CAT.items() if q.lower() in n.lower()][:3]
    if not cands: cands = [p for p, _ in s.find(q.lstrip("?"), 6)]
    for p in cands:
        if s._probe(p, 0): PAL[a] = p; return p
    BAD.append(a); PAL[a] = None; return None
COL = {"warm": "(R=1.0,G=0.6,B=0.25,A=1.0)", "red": "(R=1.0,G=0.15,B=0.1,A=1.0)", "green": "(R=0.35,G=1.0,B=0.4,A=1.0)", "blue": "(R=0.3,G=0.5,B=1.0,A=1.0)", "white": "(R=1.0,G=0.95,B=0.85,A=1.0)", "cold": "(R=0.6,G=0.8,B=1.0,A=1.0)"}
OCC = [(-2304, -1100, -850, 1100)]                                        # train lane
def free(x, y, r): return all(not (a - r < x < c + r and b - r < y < d + r) for a, b, c, d in OCC)
def fitted(kind, a, x, y, yaw=0, h=None, cover=False, z=0):
    p = pal(a)
    if not p: return None
    b = s._probe(p, yaw)
    if not b: return None
    k = (h / b[5]) if h and b[5] > 1 else 1
    if max(b[3], b[4]) * k > 2500: BAD.append(a + " too big"); return None      # search sometimes finds whole forts or giant trees
    act = s.fit(kind, p, x, y, z, h, yaw, cover)
    if act and b[3] * k < 1500 and b[4] * k < 1500: OCC.append((x - b[3] * k / 2, y - b[4] * k / 2, x + b[3] * k / 2, y + b[4] * k / 2))
    return act
def stretch(kind, a, x0, y0, x1, y1, top=0):
    p = pal(a)
    if not p: return
    b = s._probe(p, 0); nx, ny = math.ceil((x1 - x0) / (b[3] * 2)), math.ceil((y1 - y0) / (b[4] * 2))   # tile, never stretch past 2x (stretching smears the texture)
    kx, ky = (x1 - x0) / nx / b[3], (y1 - y0) / ny / b[4]
    for i in range(nx):
        for j in range(ny): s.put(kind, p, x0 + (i + .5) * b[3] * kx - b[0] * kx, y0 + (j + .5) * b[4] * ky - b[1] * ky, top - (b[2] + b[5]), 0, (kx, ky, 1))
# ---- ground
if "ground" in S:
    stretch("Ground", S["ground"], -HALF - 256, -WY - 700, WX + 700, WY + 700, top=4)
for k, (a, *r) in enumerate(S.get("patches", [])): stretch("Path", a, *RECT(*r), top=7 + k % 3)
# ---- border
B = S.get("border")
if B:
    p = pal(B["wall"]); b = s._probe(p, 0); along_x = b[3] >= b[4]; k = B["h"] / b[5]; w = max(b[3], b[4]) * k * .86
    for side in ("N", "S", "E"):
        lo, hi = (-HALF, WX) if side != "E" else (-WY, WY)
        for i in range(math.ceil((hi - lo) / w) + 1):
            c = lo + w * (i + .5)
            if c - w / 2 > hi: break
            x, y, yaw = (c, WY, 0 if along_x else 90) if side == "N" else (c, -WY, 0 if along_x else 90) if side == "S" else (WX, c, 90 if along_x else 0)
            fitted("Border", B["wall"], x, y, yaw, B["h"])
            if B.get("post") and i % 3 == 0: fitted("Border", B["post"], x - (w / 2 if side != "E" else 0), y - (w / 2 if side == "E" else 0), 0, B["h"] * 1.15)
    for i in range(-15, 16):                                            # same lines finish() checks: back every gap with one more piece
        ey, ex = i * WY / 15.5, XMIN + (i + 15) * (WX - XMIN) / 30.5
        for side, ln, at in (("E", (WX - 500, ey, WX + 300, ey), (WX + 40, ey, 90 if along_x else 0)), ("N", (ex, WY - 500, ex, WY + 300), (ex, WY + 40, 0 if along_x else 90)), ("S", (ex, -WY + 500, ex, -WY - 300), (ex, -WY - 40, 0 if along_x else 90))):
            if not s.blocked(*ln, z=120): fitted("Border", B["wall"], *at, B["h"])
    T = B.get("trees", [])
    for i, c in enumerate(range(-6000, 6001, 900)):                      # a dark tree line outside the walls, then fog
        for x, y in ((c + 3000, WY + 260), (c + 3300, -WY - 260), (WX + 260, c + 150)):
            if T and pal(T[i % len(T)]) and x < WX + 400: s.fit("Trees", pal(T[i % len(T)]), x, y, -15, 1000 + 150 * (i % 3), R.choice((0, 90, 180, 270)))
# ---- houses
def house(hs):
    wp = pal(hs["wall"]); b = s._probe(wp, 0); along_x = b[3] >= b[4]; hh = hs.get("h", b[5]); k = hh / b[5]; w = max(b[3], b[4]) * k
    nx, ny, x0, y0 = hs["nx"], hs["ny"], hs["x"] - hs["nx"] * w / 2, hs["y"] - hs["ny"] * w / 2
    for i in range(nx):
        for side, y in (("S", y0), ("N", y0 + ny * w)):
            a = hs.get("door", hs["wall"]) if side == "S" and i == nx // 2 else hs.get("win", hs["wall"]) if i % 2 else hs["wall"]
            s.fit("House", pal(a), x0 + (i + .5) * w, y, 0, hh, (0 if along_x else 90) + (180 if side == "N" else 0))
    for j in range(ny):
        for side, x in (("W", x0), ("E", x0 + nx * w)):
            a = hs.get("win", hs["wall"]) if j % 2 else hs["wall"]
            s.fit("House", pal(a), x, y0 + (j + .5) * w, 0, hh, (90 if along_x else 0) + (180 if side == "E" else 0))
    if hs.get("roof"): stretch("Roof", hs["roof"], x0 - 30, y0 - 30, x0 + nx * w + 30, y0 + ny * w + 30, hh + 25)
    OCC.append((x0 - 60, y0 - 60, x0 + nx * w + 60, y0 + ny * w + 60)); s.cover.append([round(hs["x"]), round(hs["y"]), round(nx * w / 2), round(ny * w / 2), round(hh)])
    s.houses.append([round(hs["x"]), round(hs["y"]), round(nx * w / 2), round(ny * w / 2)])
def spot(r, tries=400):
    for _ in range(tries):
        x, y = R.uniform(AREA[0] + 400, AREA[2]), R.uniform(AREA[1], AREA[3])
        if free(x, y, r): return x, y
HS = S.get("houses", [])
for hs in HS: house(dict(hs, x=X(hs["x"]), y=Y(hs["y"])))
for i in range(max(3, 3 * len(HS)) if HS else 0):                       # more buildings to run into and hide in
    hs = dict(HS[i % len(HS)]); hs["nx"] = max(2, hs["nx"] + R.choice((-1, 0, 1))); hs["ny"] = max(2, hs["ny"] + R.choice((-1, 0, 1)))
    p = spot(900)
    if p: house(dict(hs, x=p[0], y=p[1]))
# ---- single pieces, then scatter
for kind, a, x, y, yaw, h, *rest in S.get("place", []):
    fitted(kind, a, X(x), Y(y), yaw, h, bool(rest and rest[0]), rest[1] if len(rest) > 1 else 0)
    if rest and rest[0]:                                                # big landmarks twice more over the bigger map
        for _ in range(2):
            p = spot(400)
            if p: fitted(kind, a, *p, R.choice((0, 90, 180, 270)), h, True)
TR = [a for a in (B or {}).get("trees", []) if pal(a)]
for _ in range(14 if TR else 0):                                        # tree clumps: tall cover the beast has to walk round
    p = spot(500)
    if not p: break
    for j in range(R.randint(3, 6)):
        x, y = p[0] + R.uniform(-500, 500), p[1] + R.uniform(-500, 500)
        if free(x, y, 120) and fitted("Trees", R.choice(TR), x, y, R.choice((0, 90, 180, 270)), R.uniform(900, 1400), True): pass
for kind, al, n, rect, h, *rest in S.get("scatter", []):
    n = n * 7; x0, y0, x1, y1 = RECT(*rect); x0, y0, x1, y1 = max(x0, AREA[0]), max(y0, AREA[1]), min(x1, AREA[2]), min(y1, AREA[3])
    put = 0
    for _ in range(n * 30):
        if put >= n: break
        x, y = R.uniform(x0, x1), R.uniform(y0, y1)
        ok = [a for a in al if pal(a)]
        if not ok: break
        if free(x, y, 120) and fitted(kind, R.choice(ok), x, y, R.choice((0, 90, 180, 270)) + R.randint(-12, 12), h * R.uniform(.85, 1.15) if h else None, bool(rest and rest[0])): put += 1
for x, y, z, c, i, sz, *rh in S.get("lights", []):
    s.light(X(x), Y(y), z, COL.get(c, c), i, sz, rh[0] if rh else "Constant")
    p = spot(200)                                                       # pools of light spread over the big map
    if p: s.light(*p, z, COL.get(c, c), i, sz, rh[0] if rh else "Constant")
# ---- pick-ups on open ground
def spots(n, taken, gap=260):
    got = []
    for _ in range(n * 80):
        if len(got) >= n: break
        x, y = round(R.uniform(XMIN + 250, XMAX - 100)), round(R.uniform(-YMAX + 100, YMAX - 100))
        if not free(x, y, 70) or any(math.hypot(x - u, y - v) < gap for u, v in got + taken): continue
        g = s.ground(x, y)
        if g is not None and g <= 50: got.append([x, y])
    return got if len(got) >= n or gap < 150 else got + spots(n - len(got), taken + got, gap - 60)
for k, n in (("seeds", 24), ("bottles", 14)):
    for p in [[X(a), Y(b)] for a, b in S[k]] if S.get(k) else spots(n, s.seeds): getattr(s, k[:-1])(*p)
if BAD: print("unresolved pieces:", BAD)
s.finish(); sheet()
