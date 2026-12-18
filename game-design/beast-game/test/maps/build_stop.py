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
    if q.startswith("/"): cands = [q]                                    # our own Blender meshes, by asset path
    elif not q.startswith("?"): cands = [p for n, p in CAT.items() if q.lower() in n.lower()][:3]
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
    GT = {"grass": "grass", "dirt": "dirt", "conc": "concrete", "road": "asphalt", "snow": "snow"}.get(S["ground"])
    if GT: s.put("Ground", f"/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Ground/SM_Ground_{GT}.SM_Ground_{GT}", 0, 0, 0)   # CC0 photo ground, sharp (zaiyh 2026-12-17)
    else: stretch("Ground", S["ground"], -HALF - 256, -WY - 700, WX + 700, WY + 700, top=4)
for k, (a, *r) in enumerate(S.get("patches", [])): stretch("Path", a, *RECT(*r), top=7 + k % 3)
# ---- station (zaiyh 2026-12-17: every stop has a train station): low platform along the train, arches, flat roof, benches, lamps, signs
def station():
    PP = {o["name"]: o["path"] for o in json.load(open(f"{H}/palette.json"))}
    g = lambda n: next(v for k, v in PP.items() if k.startswith(n))
    FL, AR, RF, BN, SG, HL = map(g, ("BP_GrandStation_Floor_A_B", "BP_GrandStation_Support_Arch_A_A", "BP_GrandStation_Roof_Half_D_A", "BP_Outdoor_Bench_A", "BP_Commerce_HangingSign_A", "BP_LightSource_HangingLightLong"))
    X0, X1, YS, TOP = -1750, -726, 2600, 8                                     # platform: from the train's side to 7 m in front of the maze
    for i in range(2):
        for j in range(10): s.put("Station", FL, X0 + 268 + 512 * i, -YS + 260 + 520 * j, TOP - 12, 0, (512 / 536, 520 / 536, 1))
    kx = (X1 - X0) / 512
    for y in (-2500, -1350, 1350, 2500):                                       # arches across the platform, none where players land (|y| < 900)
        s.put("Station", AR, X0 + 256 * kx, y, 0, 0, (kx, 1, 1.4))
    for i in range(2):
        for j in range(10): s.put("Station", RF, X0 + (256 + 512 * i) * kx / 2, -YS + 520 * (j + 1), 1.4 * 388 + 21, 0, (kx / 2, 520 / 273, 1))
    for y in (-1900, -700, 700, 1900):
        s.put("Station", BN, X1 - 80, y, TOP, 90)                              # benches along the back, facing the train
        s.put("Station", HL, -1240, y, 1.4 * 388, 0, .55)
        s.light(-1240, y, 300, COL["warm"], 2.5, 70)
    for y in (-900, 900): s.put("Station", SG, -1240, y, 360, 90, 1.6)
    OCC.append((X0, -YS, X1 + 150, YS))
station()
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
# ---- maze layer (zaiyh 2026-12-17: no open fields; horror maps hide what is ahead)
# A braided maze over the map: 14 m yards walled off with solid pieces taller than a player. Every wall run has a
# doorway placed off-centre (blind corners, no straight sightline through two yards), dead ends get a second way out
# (never cornered), and 30% of the walls are left out so there are loops and a few bigger yards.
def maze():
    al = S.get("maze") or (S["houses"][0]["wall"] if S.get("houses") else (B or {}).get("wall"))
    alts = [pal(a) for a in al if pal(a)] if isinstance(al, list) else []        # a list: walls built from mixed pieces (car stacks)
    if alts: al = al[0]
    p = pal(al) if al else None
    if not p: print("no maze wall"); return
    b = s._probe(p, 0); along_x = b[3] >= b[4]; h = S.get("maze_h", 420); k = h / b[5]; w = max(b[3], b[4]) * k * .97
    if w > 900: k *= 900 / w; w = 900                                        # long pieces (containers) shrink to fit the runs
    C, x0 = 1100, XMIN + 1100                                                 # cell size; leave 11 m of open ground in front of the train
    nx, ny = int((XMAX - x0) // C), int(2 * YMAX // C); y0 = -ny * C / 2
    seen, walls, st = {(0, ny // 2)}, set(), [(0, ny // 2)]
    for i in range(nx):
        for j in range(ny):
            if i + 1 < nx: walls.add(((i, j), (i + 1, j)))
            if j + 1 < ny: walls.add(((i, j), (i, j + 1)))
    while st:                                                                 # depth-first maze, then braid
        c = st[-1]; nb = [(c[0] + dx, c[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= c[0] + dx < nx and 0 <= c[1] + dy < ny and (c[0] + dx, c[1] + dy) not in seen]
        if not nb: st.pop(); continue
        n = R.choice(nb); seen.add(n); st.append(n); walls.discard((min(c, n), max(c, n)))
    for wl in list(walls):
        if R.random() < .08: walls.discard(wl)
    deg = lambda c: 4 - sum(1 for wl in walls if c in wl) - (c[0] in (0, nx - 1)) - (c[1] in (0, ny - 1))
    for i in range(nx):
        for j in range(ny):
            if deg((i, j)) < 2:
                for wl in [wl for wl in walls if (i, j) in wl]: walls.discard(wl); break
    n = 0
    for (a1, a2) in walls:
        vert = a1[1] == a2[1]                                                 # cells side by side along x: the wall runs along y
        if vert: X0, Y0 = x0 + (a1[0] + 1) * C, y0 + a1[1] * C
        else: X0, Y0 = x0 + a1[0] * C, y0 + (a1[1] + 1) * C
        gw = 380; lo = gw if R.random() < .5 else 0; span = C - gw            # doorway at one end of the wall: a blind corner, rest solid
        gc = gw / 2 if lo else C - gw / 2; DOORS[(a1, a2)] = (X0, Y0 + gc) if vert else (X0 + gc, Y0)
        m = max(1, math.ceil(span / (w * .92)))
        for q in range(m):
            c0 = lo + (q + .5) * span / m
            x, y = (X0, Y0 + c0) if vert else (X0 + c0, Y0)
            yaw = (90 if along_x else 0) if vert else (0 if along_x else 90)
            if alts: pp, yy, hh = R.choice(alts), yaw + R.choice((0, 180)) + R.choice((-4, 0, 4)), h * R.choice((.9, 1, 1))   # stacks never line up exactly
            else: pp, yy, hh = p, yaw, h
            if s.fit("Maze", pp, x, y, 0, hh, yy, True): n += 1
            OCC.append((x - (60 if vert else w / 2), y - (w / 2 if vert else 60), x + (60 if vert else w / 2), y + (w / 2 if vert else 60)))
    print("maze", nx, "x", ny, "yards,", len(walls), "walls,", n, "pieces", flush=True)
    grid_nav(nx, ny, x0, y0, C, DOORS)
def grid_nav(nx, ny, x0, y0, C, doors, solid=(), outer=None):
    """Route graph for the beast (Verse plans a path on it): yard centres, the doorway in every wall, an open ring round the
    maze (front strip by the train, north and south lanes). Pairs with no wall are joined directly, solid pairs not at all.
    outer None: every edge yard opens onto the ring (outdoor maze); else only the entrances in outer {(i, j, side): (x, y)}."""
    P, E = s.nav
    def node(x, y): P.append([round(x), round(y)]); return len(P) - 1
    def link(a, b): E.append([a, b])
    cell = {(i, j): node(x0 + (i + .5) * C, y0 + (j + .5) * C) for i in range(nx) for j in range(ny)}
    for i in range(nx):
        for j in range(ny):
            for n2 in ((i + 1, j), (i, j + 1)):
                if n2 not in cell or ((i, j), n2) in solid: continue
                d = doors.get(((i, j), n2))
                if d: k = node(*d); link(cell[(i, j)], k); link(k, cell[n2])
                else: link(cell[(i, j)], cell[n2])
    front = [node(x0 - 550, y0 + (j + .5) * C) for j in range(ny)]
    for j in range(ny): j and link(front[j - 1], front[j])
    lanes = {}
    for sg, jj, f in ((-1, 0, front[0]), (1, ny - 1, front[-1])):
        lane = lanes[sg] = [node(x0 + (i + .5) * C, sg * (YMAX - 150)) for i in range(nx)]
        link(f, lane[0])
        for i in range(nx): i and link(lane[i - 1], lane[i])
    if outer is None:
        for j in range(ny): link(front[j], cell[(0, j)])
        for sg, jj in ((-1, 0), (1, ny - 1)):
            for i in range(nx): link(lanes[sg][i], cell[(i, jj)])
    else:
        for (i, j, side), d in outer.items():
            k = node(*d); link(k, cell[(i, j)])
            link(k, front[j] if side == "W" else lanes[-1][i] if side == "S" else lanes[1][i] if side == "N" else lanes[1][-1])
# ---- indoor maps (zaiyh 2026-12-17: 4-5 maps are one big building), laid out like Lethal Company / Resident Evil
# (indoor_layout.py, MAP-DESIGN.md): main hall from the entrance foyer, jogging cross corridors with partitions, wing
# corridors closing loops, rooms off them, a 20 m hall, a mini maze, a dead-end closet and a bricked door at the foyer,
# fire exits far away. Photo floors, 7 m ceiling (the beast is 6.5 m), main hall lit, side corridors mostly dark.
def building():
    from indoor_layout import layout
    I = S["indoor"]; th = I["theme"]; K = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Indoor/SM_In_"
    WALL, DOOR, FLOOR = (f"{K}{th}_{p}.SM_In_{th}_{p}" for p in ("Wall", "Door", "Floor"))
    U, x0 = 400, -100
    NX, NY = int((XMAX - 300 - x0) // U), int((2 * YMAX - 600) // U); y0 = -NY * U / 2
    L = layout(NX, NY, R); reg, kind = L["reg"], L["kind"]
    cx = lambda u: x0 + u * U; cy = lambda v: y0 + v * U
    for i in range(NX):                                                          # the bricked room can't be entered: no seeds/bottles in it (ward seed, 2026-12-17)
        for j in range(NY):
            if reg[i][j] == L["brick"]: OCC.append((cx(i) - 50, cy(j) - 50, cx(i + 1) + 50, cy(j + 1) + 50))
    for i in range(0, NX, 2):
        for j in range(0, NY, 2):
            a, b = min(2, NX - i), min(2, NY - j); s.put("Floor", FLOOR, cx(i + a / 2), cy(j + b / 2), 6, 0, (a, b, 1))
    for i in range(0, NX, 4):
        for j in range(0, NY, 4):
            a, b = min(4, NX - i), min(4, NY - j); s.put("Roof", FLOOR, cx(i + a / 2), cy(j + b / 2), 720, 0, (a, b, 1))
    def piece(path, x, y, vert, solid):
        s.put("House", path, x, y, 0, 90 if vert else 0, 1)
        segs = [(0, 200)] if solid else [(-180, 20), (170, 30)]                  # a doorway's two jambs are cover, its opening is not
        for o, h in segs:
            px, py = (x, y + o) if vert else (x + o, y)
            s.cover.append([round(px), round(py), 12 if vert else h, h if vert else 12, 700])
            OCC.append((px - (40 if vert else h), py - (h if vert else 40), px + (40 if vert else h), py + (h if vert else 40)))
    def edge_at(a, b):
        return (cx(b[0]), cy(a[1] + .5), True) if a[1] == b[1] else (cx(a[0] + .5), cy(b[1]), False)
    for (a, b), v in L["edges"].items():
        if v == "O": continue
        x, y, vert = edge_at(a, b)
        piece(DOOR if v in "DB" else WALL, x, y, vert, v == "W")
        if v == "B":                                                            # bricked: a doorway with a wall right behind it
            side = 1 if reg[b[0]][b[1]] == L["brick"] else -1
            piece(WALL, x + (25 * side if vert else 0), y + (0 if vert else 25 * side), vert, True)
    for i in range(NX):
        for j in range(NY):
            for side, (ok, x, y, vert) in (("W", (i == 0, cx(0), cy(j + .5), True)), ("E", (i == NX - 1, cx(NX), cy(j + .5), True)),
                                           ("S", (j == 0, cx(i + .5), cy(0), False)), ("N", (j == NY - 1, cx(i + .5), cy(NY), False))):
                if ok: piece(DOOR if (i, j, side) in L["out"] else WALL, x, y, vert, (i, j, side) not in L["out"])
    P, Lk = L["nav"]; base = len(s.nav[0])
    s.nav[0].extend([round(cx(u)), round(cy(v))] for u, v in P); s.nav[1].extend([a + base, b + base] for a, b in Lk)
    cells = {}
    for i in range(NX):
        for j in range(NY): cells.setdefault(reg[i][j], []).append((i, j))
    rooms = [r for r, k in kind.items() if k in ("room", "hall") and r in cells]
    def north_solid(r, i0, i1, j1):
        """The hiding place stands against the room's north wall, middle: that wall must be solid, not a doorway or a fire exit."""
        mid = (i0 + i1) / 2; cols = [i for i in range(i0, i1) if abs(i + .5 - mid) < 1]
        return all(L["edges"].get(((i, j1 - 1), (i, j1))) == "W" if j1 < NY else (i, NY - 1, "N") not in L["out"] for i in cols)
    for r in rooms:                                                             # hiding places go inside the rooms
        cs = cells[r]; i0, j0, i1, j1 = min(c[0] for c in cs), min(c[1] for c in cs), max(c[0] for c in cs) + 1, max(c[1] for c in cs) + 1
        if not north_solid(r, i0, i1, j1): continue
        s.houses.append([round(cx((i0 + i1) / 2)), round(cy((j0 + j1) / 2)), round((i1 - i0) * U / 2 - 30), round((j1 - j0) * U / 2 - 30)])
    R.shuffle(s.houses)
    lit = 0
    for r, cs in cells.items():                                                 # light: main hall and foyer bright, side corridors patchy, a third of the rooms
        k = kind.get(r)
        if k == "foyer" or (k == "corridor" and len(cs) == 2 * (NX - 2)):
            pts = cs[::6]
        elif k == "corridor": pts = [c for c in cs[::5] if R.random() < .45]
        elif k in ("room", "hall") and R.random() < .35: pts = [cs[len(cs) // 2]]
        else: pts = []
        for i, j in pts:
            s.light(cx(i + .5), cy(j + .5), 560, COL.get(R.choice(I["lights"]), COL["warm"]), 2.0, 50, R.choice(("Constant", "Constant", "Flicker", "ShortCircuit"))); lit += 1
    from rooms import furnish                                                  # real-room layouts per room type (zaiyh 2026-12-17)
    mess = [a for a in ("books", "boxes", "papers", "debris", "bucket", "candles", "trash", "crate", "lantern") if a in S["pal"] and pal(a)]
    furnish(s, L, cells, kind, rooms, cx, cy, U, th, R, OCC, pal, mess)
    clut = [a for a in I.get("corridor", []) if pal(a)]; put = 0                # clutter along the corridor walls: cover, and corners to peer round
    cor = [c for r, cs in cells.items() if kind.get(r) == "corridor" for c in cs]
    for i, j in R.sample(cor, min(len(cor), 140)):
        if put >= len(cor) // 2 or not clut: break
        horiz = (i + 1, j) in cor or (i - 1, j) in cor; sd = R.choice((-1, 1))
        x, y = cx(i + .5) + (0 if horiz else sd * 140), cy(j + .5) + (sd * 140 if horiz else 0)
        if free(x, y, 90) and fitted("Clutter", R.choice(clut), x, y, (90 if horiz else 0) + (180 if sd < 0 else 0), None, True, 6): put += 1
    print("building", th, NX, "x", NY, "units,", len(rooms), "rooms,", sum(v == "D" for v in L["edges"].values()), "doorways,", lit, "lights,", len(P), "route nodes", flush=True)
DOORS = {}
building() if S.get("indoor") else maze()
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
    if rest and rest[0] and S.get("dup", True):                         # big landmarks twice more over the bigger map
        for _ in range(2):
            p = spot(400)
            if p: fitted(kind, a, *p, R.choice((0, 90, 180, 270)), h, True)
TR = [a for a in (B or {}).get("trees", []) if pal(a)]
for _ in range(S.get("clumps", 14) if TR else 0):                                        # tree clumps: tall cover the beast has to walk round
    p = spot(500)
    if not p: break
    for j in range(R.randint(3, 6)):
        x, y = p[0] + R.uniform(-500, 500), p[1] + R.uniform(-500, 500)
        if free(x, y, 120) and fitted("Trees", R.choice(TR), x, y, R.choice((0, 90, 180, 270)), R.uniform(900, 1400), True): pass
for kind, al, n, rect, h, *rest in ([] if S.get("indoor") else S.get("scatter", [])):          # never street lamps inside the building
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
def deep(n, taken):
    """Risk by depth (Lethal Company): spots farther from the train are likelier, so the best haul is the longest walk back."""
    got = []
    for p in spots(n * 3, taken):
        if len(got) < n and R.random() < .2 + .8 * (p[0] - XMIN) / (XMAX - XMIN): got.append(p)
    return got + spots(n - len(got), taken + got) if len(got) < n else got
for k, n in (("seeds", 24), ("bottles", 14)):
    for p in [[X(a), Y(b)] for a, b in S[k]] if S.get(k) else deep(n, s.seeds) if k == "seeds" else spots(n, s.seeds): getattr(s, k[:-1])(*p)
if BAD: print("unresolved pieces:", BAD)
s.finish(); sheet()
