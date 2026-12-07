"""Checks that nobody touches or passes through anyone else, and that people keep a comfortable gap.
usage: python spacing_check.py projects/<name>/final.json [--allow touch_ok.json] [--gap 1.5] [--touch 0.4] [--prop-gap 0.2]

For every shot it samples frames (start, every 10 frames, end) and builds a footprint on the ground for each actor
from their position, yaw and the pose that is active at that frame (arms out, arms forward, sitting legs, walking
legs). It then measures the clear distance between every pair of footprints, between each actor and each prop block
(`props` effect), and checks actors against crowd areas.
  FAIL  people closer than --touch studs (touching or going through each other), or a body inside a prop
  WARN  people closer than --gap studs (cramped), or an actor standing inside a crowd's area
A prop item with "seatOf": <character> is that character's chair and is not counted against them; untagged props
within 1.6 studs of a sitting actor are taken as their seat.
Added for "kings-taster" after the user's rule: nobody touches, nobody goes through anyone, comfortable spacing."""
import sys, json, math

args = sys.argv[1:]
def opt(name, d):
    if name in args:
        i = args.index(name); v = float(args[i + 1]); del args[i:i + 2]; return v
    return d
GAP, TOUCH, PGAP = opt("--gap", 1.5), opt("--touch", 0.4), opt("--prop-gap", 0.2)
# --allow file.json: {"<shot id>": [["a", "b"], ...]} pairs that must touch because the script says so (the user's only exception)
ALLOW = {}
if "--allow" in args:
    i = args.index("--allow"); ALLOW = json.load(open(args[i + 1], encoding="utf-8")); del args[i:i + 2]
data = json.load(open(args[0], encoding="utf-8"))
shots = data["shots"]["shots"] if isinstance(data["shots"], dict) else data["shots"]
CAST = data["shots"].get("cast", {}) if isinstance(data["shots"], dict) else {}

SIT = {"sit", "sitLap", "sitFloor"}
FORWARD = {"reachForward", "presentPlate", "handOver", "castForward", "handUpQuick", "pointUp", "sitLap"}
OUT = {"shrugOut": 2.7, "wave": 2.5, "armsUp": 2.3, "castUpBoth": 2.4, "cheerLoop": 2.3}
WALK = {"walk": 1.3, "runLeaning": 1.6}

def active_clips(actor, f):
    on = set()
    for c in sorted(actor.get("clips", []), key=lambda c: c["at"]):
        if c["at"] <= f: on.add(c["clip"])
    # clips that end by themselves (pointUp, wave) still count for the whole shot: safe side
    return on

def pos_at(actor, f):
    p = actor.get("path")
    if not p: return actor["pos"]
    p = sorted(p, key=lambda k: k["f"])
    if f <= p[0]["f"]: return p[0]["pos"]
    for a, b in zip(p, p[1:]):
        if a["f"] <= f <= b["f"]:
            t = (f - a["f"]) / max(1e-6, b["f"] - a["f"])
            return [a["pos"][0] + t * (b["pos"][0] - a["pos"][0]), a["pos"][1] + t * (b["pos"][1] - a["pos"][1])]
    return p[-1]["pos"]

def yaw_at(actor, f):
    if "yaw" in actor: return actor["yaw"]
    p = actor.get("path")
    if p and len(p) > 1:
        p = sorted(p, key=lambda k: k["f"]); dx = p[-1]["pos"][0] - p[0]["pos"][0]; dz = p[-1]["pos"][1] - p[0]["pos"][1]
        if abs(dx) + abs(dz) > 1e-6: return math.degrees(math.atan2(dx, dz))
    return 0.0

def rect(cx, cz, x0, x1, z0, z1, yaw):
    a = math.radians(yaw); c, s = math.cos(a), math.sin(a)
    return [(cx + x * c + z * s, cz - x * s + z * c) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]

CUR = []   # the actors of the shot being checked (a rider takes its horse's place: "mount", 2026-12-05 knights)
def footprint(actor, f):
    if actor.get("mount"):   # a rider sits on its horse: the horse's footprint covers both; this one is a point-sized seat
        h = CUR[actor["mount"]["actor"]]; x, z = pos_at(h, f)
        return rect(x, z, -0.01, 0.01, -0.01, 0.01, yaw_at(h, f)), (x, z), False
    d = CAST.get(actor["character"], {})
    if d.get("species") in ("horse", "pig", "dog"):   # animals: a long body, about 1 x 5.4 studs a size for a horse
        sz = d.get("size", 1); hw, hl = (0.95 * sz, 2.8 * sz) if d["species"] == "horse" else (0.7 * sz, 1.4 * sz)
        x, z = pos_at(actor, f)
        return rect(x, z, -hw, hw, -hl, hl, yaw_at(actor, f)), (x, z), False
    on = active_clips(actor, f)
    half = max([2.0] + [OUT[c] for c in on if c in OUT])
    z0, z1 = -0.5, 0.5
    if on & SIT: z1 = 2.0
    if on & FORWARD: z1 = max(z1, 2.2)
    for c in on:
        if c in WALK: z0, z1 = min(z0, -WALK[c]), max(z1, WALK[c])
    if actor.get("ride"):   # a rider and their bike (2026-12-03): the bike reaches from behind the saddle to past the bars
        z0, z1 = min(z0, -1.4), max(z1, 4.3)
    x, z = pos_at(actor, f); k = actor.get("scale", 1)   # a scaled actor (gnomes 0.45, 2026-12-07) has a scaled footprint
    return rect(x, z, -half * k, half * k, z0 * k, z1 * k, yaw_at(actor, f)), (x, z), bool(on & SIT)

def axes(poly):
    for i in range(len(poly)):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % len(poly)]
        yield (-(z1 - z0), x1 - x0)

def overlap(a, b):
    for ax in list(axes(a)) + list(axes(b)):
        pa = [p[0] * ax[0] + p[1] * ax[1] for p in a]; pb = [p[0] * ax[0] + p[1] * ax[1] for p in b]
        if max(pa) < min(pb) or max(pb) < min(pa): return False
    return True

def seg_dist(p, a, b):
    ax, az = b[0] - a[0], b[1] - a[1]; L = ax * ax + az * az
    t = 0 if L == 0 else max(0, min(1, ((p[0] - a[0]) * ax + (p[1] - a[1]) * az) / L))
    return math.hypot(p[0] - a[0] - t * ax, p[1] - a[1] - t * az)

def dist(a, b):
    if overlap(a, b): return 0.0
    d = 1e9
    for P, Q in ((a, b), (b, a)):
        for p in P:
            for i in range(len(Q)): d = min(d, seg_dist(p, Q[i], Q[(i + 1) % len(Q)]))
    return d

def prop_polys(shot, f=0):
    out = []
    for v in shot.get("vfx", []) or []:
        if v.get("type") != "props": continue
        dx = dz = 0.0
        if isinstance(v.get("follow"), int) and v["follow"] < len(shot.get("actors", [])):   # props carried along by an actor
            a = shot["actors"][v["follow"]]; px, pz = pos_at(a, f - v.get("lag", 0)); dx, dz = px - a["pos"][0], pz - a["pos"][1]
        for it in v.get("items", []):
            x, y, z = it["pos"]; x += dx; z += dz
            if it.get("shape") == "cyl":
                r, h = it["size"][0], it["size"][1]
                poly = [(x + r * math.cos(t * math.pi / 4), z + r * math.sin(t * math.pi / 4)) for t in range(8)]
            else:
                w, h, d = it["size"]
                poly = rect(x, z, -w / 2, w / 2, -d / 2, d / 2, it.get("rotY", 0))
            bottom, top = y - h / 2, y + h / 2
            if top < 0.15 or bottom > 5.3: continue  # flat on the floor or above everyone's head
            out.append((poly, (x, z), top, it.get("seatOf")))
    return out

fails = warns = 0
for si, shot in enumerate(shots):
    actors = shot.get("actors", []); CUR[:] = actors
    n = shot["frames"]; frames = sorted(set(list(range(0, n, 10)) + [n - 1]))
    worst = {}
    for f in frames:
        props = prop_polys(shot, f)
        fps = [footprint(a, f) for a in actors]
        for i in range(len(actors)):
            for j in range(i + 1, len(actors)):
                mi, mj = actors[i].get("mount", {}).get("actor"), actors[j].get("mount", {}).get("actor")
                if mi == j or mj == i or (mi is not None and mi == mj): continue   # a rider and its own horse
                if mi is not None: d = dist(fps[mi][0], fps[j][0]) if mi != j else 9
                elif mj is not None: d = dist(fps[i][0], fps[mj][0])
                else: d = None
                if d is not None:
                    k = ("person", i, j)
                    if k not in worst or d < worst[k][0]: worst[k] = (d, f)
                    continue
                d = dist(fps[i][0], fps[j][0]); k = ("person", i, j)
                if k not in worst or d < worst[k][0]: worst[k] = (d, f)
            for pi, (poly, c, top, seat_of) in enumerate(props):
                if seat_of is not None and seat_of == actors[i]["character"]: continue  # their own chair
                if seat_of is None and fps[i][2] and math.hypot(c[0] - fps[i][1][0], c[1] - fps[i][1][1]) < 1.6: continue  # own seat
                d = dist(fps[i][0], poly); k = ("prop", i, pi)
                if k not in worst or d < worst[k][0]: worst[k] = (d, f)
        for i, a in enumerate(actors):
            x, z = fps[i][1]
            for cr in shot.get("crowds", []) or []:
                x0, z0, x1, z1 = cr["area"]
                if x0 - 2 < x < x1 + 2 and z0 - 0.5 < z < z1 + 0.5:
                    worst[("crowd", i, id(cr))] = (0, f)
    for (kind, i, j), (d, f) in sorted(worst.items(), key=lambda kv: kv[1][0]):
        name = actors[i]["character"]
        if kind == "person":
            other = actors[j]["character"]
            if [name, other] in ALLOW.get(shot["id"], []) or [other, name] in ALLOW.get(shot["id"], []):
                print(f"  ok    shot {si} {shot['id']}: {name} and {other} touch, as the script requires (allowed)"); continue
            if d < TOUCH: print(f"  FAIL  shot {si} {shot['id']}: {name} and {other} touch or overlap (gap {d:.2f} at frame {f})"); fails += 1
            elif d < GAP - 0.01: print(f"  WARN  shot {si} {shot['id']}: {name} and {other} are cramped (gap {d:.2f} at frame {f})"); warns += 1
        elif kind == "prop":
            if d < PGAP and [name, "props"] not in ALLOW.get(shot["id"], []):
                c = prop_polys(shot, f)[j][1]
                print(f"  FAIL  shot {si} {shot['id']}: {name} goes into prop #{j} at ({c[0]:.1f}, {c[1]:.1f}) (gap {d:.2f} at frame {f})"); fails += 1
        else:
            print(f"  WARN  shot {si} {shot['id']}: {name} stands inside a crowd area"); warns += 1
print(f"spacing: {len(shots)} shots, {fails} FAIL, {warns} WARN (touch < {TOUCH}, comfortable >= {GAP} studs)")
sys.exit(1 if fails else 0)
