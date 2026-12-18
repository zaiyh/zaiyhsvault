"""Room-by-room furnishing for the indoor maps (zaiyh 2026-12-17: "study what a room looks like ... see how horribly you
placed it"). Replaces random pieces at random walls. Each room gets a type for its theme and is laid out by real-room rules
(homesandgardens / apartmenttherapy clearances, hospital headwall layouts): headboard on a solid wall with a nightstand
each side, sofa facing the fireplace with the coffee table ~45 cm in front, beds in a row with IV + monitor beside each and
a privacy curtain between, desks backed to a wall with the chair in front. Doorways keep 1.6 m clear, the hiding place
keeps the north wall middle, 90 cm walkways stay open. Every piece sits on the floor (bottom 0) except wall-hung ones."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
CAL = json.load(open(os.path.join(HERE, "room_cal.json")))
FRONT_BL = (0, -1)                                                       # Blender-built pieces (furniture_kit.py) face -Y in UEFN
FRONT = {"hbed": (1, 0), "gurney": (1, 0), "optable": (1, 0), "trunk": (1, 0), "curtain": (1, 0), "cafbench": (0, 1), "foldtable": (0, 1)}   # default (0, 1): faces +Y at yaw 0
FOOT = {"floorlamp": (50, 50), "rug": None}                              # bounds that are not the body (light radius)
TALL = 100                                                               # pieces this tall count as cover
TYPES = {"mansion": [("bedroom", 5), ("parlor", 4), ("study", 3), ("dining", 2), ("music", 1), ("storage", 2)],
         "hospital": [("patient", 6), ("waiting", 2), ("office", 3), ("operating", 2), ("storage", 2)],
         "ward": [("dorm", 5), ("dayroom", 2), ("treatment", 2), ("office", 1)]}
SMALL = {"mansion": "storage", "hospital": "office", "ward": "cell"}
BIG = {"mansion": "parlor", "hospital": "waiting", "ward": "dayroom"}

def furnish(s, L, cells, kind, rooms, cx, cy, U, th, R, OCC, pal, clutter):
    WALL_IN = 14
    edges, out = L["edges"], L["out"]; NX, NY = len(L["reg"]), len(L["reg"][0])
    count = {}
    def solid(i, j, side):
        n = {"W": (i - 1, j), "E": (i + 1, j), "S": (i, j - 1), "N": (i, j + 1)}[side]
        if not (0 <= n[0] < NX and 0 <= n[1] < NY): return (i, j, side) not in out
        return edges.get(tuple(sorted([(i, j), n]))) in ("W", None, "B")
    for r in rooms:
        cs = cells[r]; i0, j0 = min(c[0] for c in cs), min(c[1] for c in cs); i1, j1 = max(c[0] for c in cs) + 1, max(c[1] for c in cs) + 1
        OCC2 = [o for o in OCC if min(o[2] - o[0], o[3] - o[1]) > 90]       # wall strips (80 deep) are handled by the inset, not as blockers
        X0, X1, Y0, Y1 = cx(i0) + WALL_IN, cx(i1) - WALL_IN, cy(j0) + WALL_IN, cy(j1) - WALL_IN
        busy = []                                                         # rects taken in this room
        def ok(a, b, c, d):
            if a < X0 - 1 or c > X1 + 1 or b < Y0 - 1 or d > Y1 + 1: return False
            return all(c <= p or a >= q2 or d <= p2 or b >= q for p, p2, q, q2 in busy) and all(c <= p or a >= q or d <= p2 or b >= q2 for p, p2, q, q2 in OCC2)
        # sides: (name, inward dx, dy, wall coordinate, cells along it)
        SIDES = {"S": (0, 1, Y0, [(i, j0) for i in range(i0, i1)]), "N": (0, -1, Y1, [(i, j1 - 1) for i in range(i0, i1)]),
                 "W": (1, 0, X0, [(i0, j) for j in range(j0, j1)]), "E": (-1, 0, X1, [(i1 - 1, j) for j in range(j0, j1)])}
        fixed = []                                                        # keep doorways clear 1.6 m into the room
        for sd, (dx, dy, w, cl) in SIDES.items():
            for i, j in cl:
                if not solid(i, j, sd):
                    if dy: fixed.append((cx(i), w - 160 if dy < 0 else w, cx(i + 1), w if dy < 0 else w + 160))
                    else: fixed.append((w - 160 if dx < 0 else w, cy(j), w if dx < 0 else w + 160, cy(j + 1)))
        busy[:] = fixed
        hx = cx((i0 + i1) / 2); busy.append((hx - 170, Y1 - 190, hx + 170, Y1))

        def src(key):
            if key in CAL and key != "rug": return CAL[key]["path"]
            try: return pal(key)
            except KeyError: return None                                  # this theme has no such piece
        def foot(key, yaw):
            if FOOT.get(key): return FOOT[key]
            if key not in CAL or key == "rug":
                b = src(key) and s._probe(src(key), yaw); return (b[3], b[4]) if b else (9999, 9999)
            sx, sy = CAL[key]["size"][:2]; c, sn = abs(math.cos(math.radians(yaw))), abs(math.sin(math.radians(yaw)))
            return sx * c + sy * sn, sx * sn + sy * c
        def yaw_for(key, ix, iy):
            fx, fy = FRONT_BL if CAL.get(key, {}).get("blender") else FRONT.get(key, (0, 1)); return round(math.degrees(math.atan2(iy, ix) - math.atan2(fy, fx))) % 360
        def put(key, x, y, yaw, z=0, pad=0, reserve=True):
            fw, fd = foot(key, yaw); rect = (x - fw / 2 - pad, y - fd / 2 - pad, x + fw / 2 + pad, y + fd / 2 + pad)
            if key == "rug":                                              # rugs go under furniture: only stay inside the room
                if rect[0] < X0 or rect[2] > X1 or rect[1] < Y0 or rect[3] > Y1: return False
            elif not ok(*rect): return False
            path = src(key)
            if not path: return False
            b = s._probe(path, yaw); h = b[5] if b else 0
            a = s.fit("Furniture", path, x, y, z, None, yaw, key not in ("rug",) and h >= TALL)
            if not a: return False
            if reserve and key != "rug": busy.append(rect)
            count[key] = count.get(key, 0) + 1; return True
        def wall_spots(sd):
            """Positions along a side whose wall is solid, as (x, y, along-length)."""
            dx, dy, w, cl = SIDES[sd]; segs = []
            for i, j in cl:
                if solid(i, j, sd):
                    a0, a1 = (cx(i), cx(i + 1)) if dy else (cy(j), cy(j + 1))
                    if segs and abs(segs[-1][1] - a0) < 1: segs[-1][1] = a1
                    else: segs.append([a0, a1])
            return segs
        def against(key, sd, t=.5, gap=0, z=0, pad=0):
            """Back of the piece on side sd's wall, centred at fraction t of the longest solid stretch (t list = try each)."""
            dx, dy, w, cl = SIDES[sd]; yaw = yaw_for(key, dx, dy); fw, fd = foot(key, yaw)
            depth = fd if dy else fw; along = fw if dy else fd
            for a0, a1 in sorted(wall_spots(sd), key=lambda g: g[0] - g[1]):
                if a1 - a0 < along + 20: continue
                for tt in (t if isinstance(t, (list, tuple)) else [t]):
                    m = a0 + along / 2 + 10 + (a1 - a0 - along - 20) * tt
                    off = w + (dx + dy) * (depth / 2 + gap)
                    x, y = (m, off) if dy else (off, m)
                    if put(key, x, y, yaw, z, pad): return (x, y, yaw, dx, dy, along, depth)
            return None
        def row(key, sd, gap=30, n=99, inward=0):
            dx, dy, w, cl = SIDES[sd]; yaw = yaw_for(key, dx, dy); fw, fd = foot(key, yaw); along, depth = (fw, fd) if dy else (fd, fw); got = []
            for a0, a1 in wall_spots(sd):
                k = int((a1 - a0 + gap) // (along + gap))
                for q in range(k):
                    if len(got) >= n: return got
                    m = a0 + (a1 - a0 - (k * along + (k - 1) * gap)) / 2 + along / 2 + q * (along + gap); off = w + (dx + dy) * (depth / 2 + inward)
                    x, y = (m, off) if dy else (off, m)
                    if put(key, x, y, yaw): got.append((x, y, yaw, dx, dy))
            return got
        def corner(key):
            for x, y in R.sample([(X0 + 45, Y0 + 45), (X1 - 45, Y0 + 45), (X0 + 45, Y1 - 45), (X1 - 45, Y1 - 45)], 4):
                if put(key, x, y, R.choice((0, 90, 180, 270))): return True
        def front_of(p, dist, along=0):
            x, y, yaw, dx, dy = p[:5]; return x + dx * dist + (dy and along), y + dy * dist + (dx and along)
        sides = sorted(SIDES, key=lambda sd: -sum(b - a for a, b in wall_spots(sd)))     # longest solid wall first
        W, D = X1 - X0, Y1 - Y0; small = min(W, D) < 500; big = len(cs) >= 9 or kind.get(r) == "hall"
        typ = (R.choice(("waiting", "patient")) if th == "hospital" else R.choice(("dorm", "dorm", "dayroom", "treatment")) if th == "ward" else BIG[th]) if big else SMALL[th] if small and th != "ward" else R.choices(*zip(*TYPES[th]))[0]
        if small and th == "ward": typ = "cell"
        long_side = sides[0]; other = [sd for sd in sides[1:]]
        cen = ((X0 + X1) / 2, (Y0 + Y1) / 2)
        # ---------------- mansion
        if typ == "bedroom":
            b = against("bed", long_side, [.5, .3, .7])
            if b:
                x, y, yaw, dx, dy, along, depth = b
                for sgn in (-1, 1):                                        # nightstands either side of the headboard
                    nx, ny = (x + sgn * (along / 2 + 55), y - dy * (depth / 2 - 40)) if dy else (x - dx * (depth / 2 - 40), y + sgn * (along / 2 + 55))
                    put("nightstand", nx, ny, yaw)
                put("trunk", x + dx * (depth / 2 + 60), y + dy * (depth / 2 + 60), (yaw + 90) % 360)
                put("rug", x + dx * depth * .2, y + dy * depth * .2, yaw, z=0, reserve=False)
            for sd in other:
                if against("wardrobe", sd, [.2, .8, .5]): break
            for sd in other[::-1]:
                if against("dresser", sd, [.5, .3, .7]): break
            corner("floorlamp") if R.random() < .6 else corner("armchair")
        elif typ == "parlor":
            f = against("fireplace", long_side, [.5, .35, .65])
            fx, fy = f[:2] if f else cen
            idx, idy = (f[3], f[4]) if f else (0, 1)
            span = (D if idy else W) - (f[6] if f else 0)
            dist = min(span - 140, 420)                                    # sofa faces the fire across the room
            sx, sy = fx + idx * ((f[6] / 2 if f else 0) + dist), fy + idy * ((f[6] / 2 if f else 0) + dist)
            sk = "covered" if R.random() < .35 else "sofa"
            if put(sk, sx, sy, yaw_for(sk, -idx, -idy)):
                tx, ty = sx - idx * (CAL[sk]["size"][1] / 2 + 45 + 43), sy - idy * (CAL[sk]["size"][1] / 2 + 45 + 43)
                put("rug", tx, ty, yaw_for("sofa", idx, idy), reserve=False); put("coffee", tx, ty, yaw_for("coffee", idx, idy))
                for sgn in (-1, 1):                                        # armchairs either side of the table, turned in
                    ax, ay = (tx + sgn * 190, ty) if idy else (tx, ty + sgn * 190)
                    put("armchair", ax, ay, yaw_for("armchair", -sgn if idy else 0, 0 if idy else -sgn))
                if R.random() < .5: put("floorlamp", sx + (170 if idy else 0), sy + (0 if idy else 170), 0)
            for sd in other:
                against("bookshelf", sd, [.5]) or against("clock", sd, [.5])
            if R.random() < .5: corner("plant")
        elif typ == "dining":
            dy_ = 0 if W >= D else 90
            if put("dining", *cen, dy_):                                      # three chairs down each long side, one at each end, all turned to the table
                ax, ay = (1, 0) if dy_ == 0 else (0, 1); px, py = ay, ax
                for k in (-80, 0, 80):
                    for sg in (-1, 1): put("chair", cen[0] + ax * k + px * sg * 75, cen[1] + ay * k + py * sg * 75, yaw_for("chair", -px * sg, -py * sg), reserve=False)
                for sg in (-1, 1): put("chair", cen[0] + ax * sg * 145, cen[1] + ay * sg * 145, yaw_for("chair", -ax * sg, -ay * sg), reserve=False)
            against("sideboard", long_side, [.5, .3, .7]); against("clock", sides[1], [.2, .8])
            put("rug", *cen, 0 if W >= D else 90, reserve=False)
        elif typ == "study":
            row("bookshelf", sides[0], 20, 2); row("bookshelf", sides[1], 20, 1)
            d = against("desk", sides[2] if len(sides) > 2 else sides[-1], [.5, .3, .7], gap=60)
            if d: put("chair", d[0] + d[3] * (d[6] / 2 + 45), d[1] + d[4] * (d[6] / 2 + 45), yaw_for("chair", -d[3], -d[4]))
            corner("armchair"); corner("floorlamp")
        elif typ == "music":
            put("piano", cen[0], cen[1], R.choice((20, 200, 110, 290)))
            row("chair", long_side, 60, 5); corner("clock"); put("rug", *cen, 0, reserve=False)
        elif typ == "storage":
            for sd, k in zip(sides[:2], R.sample(["trunk", "covered", "wardrobe", "dresser"], 2)): against(k, sd, [.2, .8, .5])     # a few dust-sheeted pieces, not a pile
            corner(R.choice(("boxes", "crate")))
        # ---------------- hospital
        elif typ == "patient":
            beds = row("hbed", long_side, 200, 4)                          # headwall: IV one side, monitor the other, curtain between beds
            for bi, (x, y, yaw, dx, dy) in enumerate(beds):
                ax, ay = (0, 1) if dx else (1, 0); hx_, hy_ = x - dx * 70, y - dy * 70          # near the head end, either side
                for sgn, k in ((-1, "iv"), (1, "monitor")):
                    put(k, hx_ + ax * sgn * 105, hy_ + ay * sgn * 105, yaw)
                if bi < len(beds) - 1: put("curtain", x + ax * 154 + dx * 9, y + ay * 154 + dy * 9, 90 if dx else 0, reserve=False)
                if R.random() < .1: put("gurney", x + dx * 260, y + dy * 260, yaw)
            against("lobbychair", sides[1], [.2, .8])
        elif typ == "waiting":
            rc = against("reception", sides[1], [.5], gap=180)
            for sd in (long_side, sides[2] if len(sides) > 2 else long_side): row("bench", sd, 60, 3)
            against("vending", sides[-1], [.2, .8]); corner("plant")
            for q in range(2 if len(cs) >= 12 else 0):                                             # rows of seats back to back in the middle of a big room
                put("bench", cen[0] + (q - .5) * 400, cen[1], 0); put("bench", cen[0] + (q - .5) * 400, cen[1] + 80, 180)
        elif typ == "office":
            d = against("odesk", long_side, [.5, .3])
            if d: put("ochair", d[0] + d[3] * (d[6] / 2 + 30), d[1] + d[4] * (d[6] / 2 + 30), yaw_for("ochair", -d[3], -d[4]))
            row("filecab", sides[1], 6, 2)
            if R.random() < .4: corner("plant")
        elif typ == "operating":
            put("optable", *cen, 0 if W >= D else 90)
            put("monitor", cen[0] + (160 if W < D else 0), cen[1] + (0 if W < D else 120), 0); put("iv", cen[0] - (160 if W < D else 0), cen[1] - (0 if W < D else 120), 0)
            row("shelves", long_side, 40, 3); against("gurney", sides[1], [.5])
        # ---------------- ward
        elif typ == "cell":
            b = against(R.choice(("pbed", "pbed", "mattress")), long_side, [.5, .25, .75])
            for k, z in (("toilet", 0), ("sink", 45)):
                for sd in sides[1:]:
                    if against(k, sd, [.15, .85], z=z): break
        elif typ == "dorm":
            for sd in sides[:2]: row(R.choice(("pbed", "bunk")), sd, 110, 6)
            for sd in sides[2:]:
                if against("toilet", sd, [.15, .85]): against("sink", sd, [.35, .65], z=45); break
        elif typ == "dayroom":
            for q in (-.5, .5):
                for p in (-.5, .5):                                        # folding table, a bench each side
                    tx, ty = cen[0] + q * 420, cen[1] + p * 380
                    if put("foldtable", tx, ty, 0, pad=10): put("bench", tx, ty - 95, 0, reserve=False); put("bench", tx, ty + 95, 180, reserve=False)
            row("lobbychair", long_side, 40, 4); against("vending", sides[1], [.5])
        elif typ == "treatment":
            put("optable", *cen, 0 if W >= D else 90); put("iv", cen[0] + 140, cen[1] + 100, 0)
            against("gurney", long_side, [.3, .7]); row("filecab", sides[1], 6, 3); against("sink", sides[2] if len(sides) > 2 else long_side, [.5], z=45)
        count["room:" + typ] = count.get("room:" + typ, 0) + 1
        for k in R.sample(clutter, min(len(clutter), 1)):                  # a little mess by the walls, never mid-floor
            sd = R.choice(sides); dx, dy, w, cl = SIDES[sd]; t = R.uniform(.1, .9)
            x, y = ((X0 + (X1 - X0) * t, w + dy * 50) if dy else (w + dx * 50, Y0 + (Y1 - Y0) * t))
            p = pal(k)
            if p:
                b = s._probe(p, 0)
                if b and max(b[3], b[4]) < 200 and ok(x - b[3] / 2, y - b[4] / 2, x + b[3] / 2, y + b[4] / 2):
                    s.fit("Props", p, x, y, 0, None, R.choice((0, 90, 180, 270))); busy.append((x - b[3] / 2, y - b[4] / 2, x + b[3] / 2, y + b[4] / 2))
        OCC.extend(busy)
    print("rooms", {k: v for k, v in sorted(count.items())}, flush=True)
