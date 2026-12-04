"""Writes story.json for "cars" (Cars Grow With Their Drivers). One line per shot, with the word it starts on.
usage (studio folder): python3 projects/cars/make_story.py && npx tsx scripts/build-video.ts projects/cars

Engine pieces added for this video: actor `drive` {kind kidCar|kidRacer|kidTruck, color, color2, len, scale (keys = it grows),
legs, cargo, lights}; objects `grow` keys and `cargo`; things sofa, floorLamp, pizzaBoxes, suitcase, bags, tvBox, plant, boxes;
set `bridge`, cityStreet `market`; racerJacket, mullet, highPony, stethoscope, sash; vfx `leaves`; fluid poses (actor smooth),
idle breathing, crowd standing life, rack focus (cine.dof.pulls).
zaiyh's asks for this one: more focus and animation in the background, everything more fluid (reference short x48U5y6fg5Q):
every shot has moving background life (walkers, passing cars, particles), a moving camera, and focus on the subject.
Colour journey: bright day (the world) -> warm lamp evening (Grandma) -> blue night with warm market bulbs and lamps
(the market and the jam) -> morning bedroom -> golden late afternoon (the coda).
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
shots, TOUCH, CUES = [], {}, []
L = lambda i, j: fr(j) - fr(i)                      # local frame of word j in a shot starting on word i

# ---------------------------------------------------------------- looks
DAY_FOG = {"fog": {"color": "#d8e2ee", "density": 0.005}}
GOLD_KEY = {"lights": {"hemi": {"sky": "#a8a8d8", "ground": "#6a4a38", "intensity": 1.15}, "key": {"color": "#ffb878", "intensity": 3.4, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
# a warmer night than video 4 (its arc score was flat): warm hemisphere ground bounce and a peach key
NIGHT_WARM = {"lights": {"hemi": {"sky": "#4a5a88", "ground": "#3a2418", "intensity": 0.75}, "key": {"color": "#ffd0a0", "intensity": 1.3, "from": [-0.45, 0.7, 0.55], "shadow": True}}}
SCENES = {
    "park":     dict(set="park", look="DAY_FAIR", lookOverrides=DAY_FOG),
    "street":   dict(set="cityStreet", look="DAY_FAIR", lookOverrides=DAY_FOG),
    "bridgeD":  dict(set="bridge", look="DAY_FAIR", lookOverrides=DAY_FOG),
    "living":   dict(set="livingRoom", setParams={"night": True}, look="INTERIOR_CANDLE"),
    "market":   dict(set="cityStreet", setParams={"night": True, "market": True}, look="NIGHT_MOODY", lookOverrides=NIGHT_WARM),
    "bridgeN":  dict(set="bridge", setParams={"night": True}, look="NIGHT_MOODY", lookOverrides=NIGHT_WARM),
    "bedroomN": dict(set="bedroom", setParams={"night": True}, look="INTERIOR_CANDLE"),
    "bedroom":  dict(set="bedroom", look="INTERIOR_SUNBEAM"),
    "streetG":  dict(set="cityStreet", look="GOLDEN_HOUR", lookOverrides=GOLD_KEY),
    "bridgeG":  dict(set="bridge", look="GOLDEN_HOUR", lookOverrides=GOLD_KEY),
}
LAMP = lambda x, y, z, i=30, c="#ffb468": {"kind": "point", "pos": [x, y, z], "color": c, "intensity": i, "flicker": 0.08}
FACEKEY = lambda x, z, i=150, c="#ffe2c0": {"kind": "spot", "pos": [x + 3, 8.5, z + 9], "target": [x, 4.4, z], "color": c, "intensity": i, "angle": 18, "penumbra": 0.7}
LIGHTS = {"living": [LAMP(-6, 6.5, -6, 34), LAMP(7.5, 7.5, -9, 26), FACEKEY(0, -2, 120)],
          "market": [LAMP(-8, 9, -1, 40, "#ffc070"), LAMP(9, 9, -2, 34, "#ffb070"), FACEKEY(0, 0, 130, "#ffd6a8")],
          "bridgeN": [LAMP(-6, 8, 3, 36, "#ffc070"), LAMP(8, 8, -6, 30, "#ffb070"), FACEKEY(0, 0, 130, "#ffd6a8")],
          "bedroomN": [LAMP(-4.6, 4, -12, 30), FACEKEY(0, -4, 110)]}

# ---------------------------------------------------------------- cars and people
CARS = {"me": dict(kind="kidCar", color="#e8403a", color2="#f2f2ee", scale=0.45, legs=100),
        "dex": dict(kind="kidRacer", color="#7ad83a", color2="#1a1a1a", len=20, scale=1.15),
        "dad": dict(kind="kidTruck", color="#3a7ac8", color2="#f2f2ee", scale=1.4),
        "grandma": dict(kind="kidCar", color="#e8c84a", color2="#a83a5a", scale=1.2),
        "busdriver": dict(kind="kidTruck", color="#f2b818", color2="#1a1a1a", scale=1.5, len=14),
        "mayor": dict(kind="kidCar", color="#2a2a3a", color2="#c8202a", scale=1.3)}
KCOL = ["#2a8ae8", "#f2c42a", "#4ab86a", "#e84a6a", "#f2f2f2", "#2a2a2e", "#e8742a", "#7ad8c8", "#c84ac8", "#8a5a3a", "#f26ab8", "#3a6a3a"]
for i, c in enumerate(KCOL): CARS[f"k{i}"] = dict(kind=("kidRacer", "kidTruck", "kidCar")[i % 3], color=c, color2="#f2f2ee", scale=1.0)
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "grin": "catSmile", "catSmile": "grin", "cheeky": "smug", "proud": "dotSmile", "thinking": "suspicious", "suspicious": "thinking",
        "determined": "deadpan", "surprised": "shocked", "shocked": "surprised", "gloomy": "pout", "pout": "gloomy", "awkward": "sweatSmile", "sweatSmile": "awkward", "hollowShock": "scream", "scream": "hollowShock",
        "embarrassed": "awkward", "starstruck": "bigHappy", "wink": "grin", "mouthSmall": "blank", "eyesClosedTalk": "dotSmile", "angryTalk": "angryFrown", "angryFrown": "angryTalk", "dizzy": "hollowShock"}
MOODS = {"calm": ["happyArcs", "dotSmile", "grin", "neutralTalk", "catSmile", "thinking", "smug", "proud", "mouthSmall"],
         "laugh": ["laugh", "bigHappy", "cheeky", "grin", "wink", "catSmile", "eyesClosedTalk", "smug", "squeeze"],
         "worried": ["worried", "nervous", "shocked", "surprised", "awkward", "holdingTears", "sweatSmile", "mouthSmall", "suspicious", "hollowShock"],
         "angry": ["angryFrown", "angryTalk", "fuming", "pout", "suspicious", "shocked", "worried", "nervous"],
         "relief": ["bigHappy", "starstruck", "proud", "happyArcs", "grin", "crying", "dotSmile", "inLove", "catSmile"]}
def FACES_BG(i, mood, dur=90):
    m = MOODS[mood]; k = (i * 7 + len(shots) * 3) % len(m); step = 22 + (i * 13) % 19; off = (i * 11) % 9
    out = [{"f": 0, "v": m[k]}]
    for n in range(1, 6):
        if off + n * step < dur: out.append({"f": off + n * step, "v": m[(k + n * (2 + i % 3)) % len(m)]})
    return out

def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), drive=False, path=None, item=None, bg=None, **kw):
    a = {"character": ch, "pos": [x, z]}
    if yaw is not None and (not path or kw.pop("keepyaw", False)): a["yaw"] = yaw
    if bg: a["faces"] = FACES_BG(*bg)
    else: a["faces"] = [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]
    if path:
        a["path"] = [{"f": f, "pos": [px, pz]} for f, px, pz in path]; a["pos"] = [path[0][1], path[0][2]]
    if drive:
        a["drive"] = {**CARS[ch], **(drive if isinstance(drive, dict) else {})}
    if item: a["prop"] = "item"; a["item"] = item
    cl = list(clips)
    if cl: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in cl]
    a.update(kw); return a
def DRIVE(ch, x0, z0, x1, z1, f1=60, f0=0, hold=None, **kw):
    """driving from (x0, z0) at local frame f0 to (x1, z1) at f1 (then sitting still in the car)"""
    p = [(f0, x0, z0), (f1, x1, z1)]
    if hold: p.append((hold, x1, z1))
    return A(ch, x0, z0, None, drive=kw.pop("drive", True), path=p, **kw)
def PARKED(ch, x, z, yaw=0, **kw): return A(ch, x, z, yaw, drive=kw.pop("drive", True), **kw)

# ---------------------------------------------------------------- camera: push-ins everywhere, arcs, whips on new subjects
def cam(target, frm, push=0.22, whip=None, shake=None, fov=47, rise=0, roll=None, hh=0.35, to=None, track=None, arc=0):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.12) if near else push) for i in range(3)]; p1[1] += rise
    t1 = list(t)
    if track: p1 = [p1[0] + track[0], p1[1], p1[2] + track[1]]; t1 = [t[0] + track[0], t[1], t[2] + track[1]]
    if arc:   # orbit round the target by `arc` degrees (the reference's slow orbits)
        dx, dz = p1[0] - t1[0], p1[2] - t1[2]; c, s = math.cos(math.radians(arc)), math.sin(math.radians(arc))
        p1 = [t1[0] + dx * c + dz * s, p1[1], t1[2] - dx * s + dz * c]
    elif not to and not track: p1[0] += 0.8 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 5, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t1, "ease": "easeInOutSine" if not whip else "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if roll: c["roll"] = roll
    if hh: c["handheld"] = {"ampDeg": hh}
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.4, dist=8.0, h=4.8, ty=4.6, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=6, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def low(x, z, side=2.5, dist=11, h=1.3, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def at_f(a, f):
    p = a.get("path")
    if not p: return a["pos"]
    for k0, k1 in zip(p, p[1:]):
        if f <= k1["f"]:
            u = max(0, min(1, (f - k0["f"]) / max(1e-6, k1["f"] - k0["f"]))); return [k0["pos"][0] + u * (k1["pos"][0] - k0["pos"][0]), k0["pos"][1] + u * (k1["pos"][1] - k0["pos"][1])]
    return p[-1]["pos"]
def TRK(a, d, side=3, dist=12, h=4.2, ty=3.6, lead=0.25, fov=47, hh=0.35, **kw):
    """a camera that travels with a driver, aiming a little ahead of them"""
    (x0, z0), (x1, z1) = at_f(a, 0), at_f(a, d)
    dx, dz = x1 - x0, z1 - z0
    t0 = [x0 + dx * lead, ty, z0 + dz * lead]; t1 = [x1 + dx * lead * 0.3, ty, z1 + dz * lead * 0.3]
    c = {"fov": fov, "keys": [{"u": 0, "pos": [t0[0] + side, h, t0[2] + dist], "target": t0}, {"u": 1, "pos": [t1[0] + side * 0.8, h, t1[2] + dist * 0.85], "target": t1, "ease": "linear"}]}
    if hh: c["handheld"] = {"ampDeg": hh}
    c.update(kw); return c
def PASSBY(a, d, cx, cz, h=2.2, ty=2.2, fov=46):
    """the camera waits by the road, swings to meet the car and whips after it as it zooms past (video 4's fix)"""
    (x0, z0), (xm, zm), (x1, z1) = at_f(a, 0), at_f(a, d * 0.55), at_f(a, d)
    return {"fov": fov, "keys": [{"u": 0, "pos": [cx, h, cz], "target": [x0, ty, z0]}, {"u": 0.55, "pos": [cx - 0.4, h + 0.1, cz], "target": [xm, ty, zm], "ease": "easeInOutSine"},
                                 {"u": 1, "pos": [cx - 0.8, h + 0.4, cz], "target": [x1 + (x1 - xm) * 0.4, ty, z1 + (z1 - zm) * 0.4], "ease": "easeOutCubic"}], "handheld": {"ampDeg": 0.5}}
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]
DOF = lambda t=0, ap=0.0012, pulls=None: {"dof": {"target": t, "aperture": ap, **({"pulls": pulls} if pulls else {})}}

# ---------------------------------------------------------------- effects, dressing, crowds (background life in every shot)
def OBJ(*items): return {"type": "objects", "items": [dict(i) for i in items]}
def CAR(kind, x0, x1, z, f1=60, color=None, lights=False, f0=0, **kw):
    it = {"kind": kind, "pos": [x0, 0, z], "keys": [{"f": f0, "pos": [x0, z]}, {"f": f1, "pos": [x1, z]}], "lights": lights, **kw}
    if color: it["color"] = color
    return it
def PARK_CAR(kind, x, z, yaw=90, color=None, lights=False, **kw): return {"kind": kind, "pos": [x, 0, z], "yaw": yaw, "lights": lights, **({"color": color} if color else {}), **kw}
def crowd(area, n, facing=0, mood="calm", seed=1, **kw): return {"palette": "town", "count": n, "area": list(area), "facing": facing, "mood": mood, "seed": seed, **kw}
def FAR_WALKERS(seed=1, mood="calm"): return [crowd([-34, -26, 34, -21.5], 16, 0, mood, seed, walk=0.6, walkDir=90, bothWays=True)]
def NEAR_STANDERS(seed=1, mood="calm", z=(-6, -2)): return crowd([-26, z[0], 26, z[1]], 14, 0, mood, seed, walk=0.3, walkDir=90, bothWays=True)
def STREET_TRAFFIC(f1=90, night=False, z=(-8, -14)):
    """toy cars of every size driving both ways behind the actors, plus two parked ones near the camera side"""
    return OBJ(CAR("kidCar", -40, 40, z[0], f1, "#3a8ae8", night, scale=1.3), CAR("kidTruck", 38, -38, z[1], f1, "#e8742a", night, scale=1.6),
               CAR("kidRacer", -60, 30, z[1] - 1.5, f1, "#c84ac8", night, scale=1.1), PARK_CAR("kidCar", -18, -6.5, 90, "#4ab86a", night, scale=1.2), PARK_CAR("kidTruck", 21, -6.8, -90, "#f2c42a", night, scale=1.4))
LEAVES = lambda: {"type": "leaves", "area": [-18, 0, -16, 18, 14, 12], "count": 55}
PETALS = lambda: {"type": "leaves", "kind": "petal", "area": [-16, 0, -14, 16, 12, 10], "count": 45}
DUST = lambda c="#ffe8c0": {"type": "motes", "area": [-10, 1, -10, 10, 10, 8], "count": 140, "color": c, "size": 0.08}
EMBERS_WARM = lambda: {"type": "motes", "area": [-14, 1, -12, 14, 12, 10], "count": 170, "color": "#ffc888", "size": 0.11}
JAM = lambda lights=True: OBJ(PARK_CAR("kidTruck", -13, -11.5, 90, "#3a7ac8", lights, scale=2.0, cargo=[{"kind": "sofa", "on": "trunk"}, {"kind": "floorLamp", "on": "trunk", "pos": [1.6, 0, -0.4]}]),
                              PARK_CAR("kidRacer", 9, -5.8, -80, "#7ad83a", lights, scale=1.6, len=14, cargo=[{"kind": "tvBox", "on": "trunk"}]),
                              PARK_CAR("kidCar", -8, -5.5, 100, "#e84a6a", lights, scale=1.8, cargo=[{"kind": "pizzaBoxes", "on": "trunk", "scale": 1.4}, {"kind": "bags", "on": "hood"}]),
                              PARK_CAR("kidCar", 2, -11.8, 95, "#4ab8c8", lights, scale=2.0, cargo=[{"kind": "plant", "on": "hood"}]),
                              PARK_CAR("kidTruck", 17, -11.5, -95, "#f2b818", lights, scale=2.2, len=14, cargo=[{"kind": "boxes", "on": "trunk"}, {"kind": "plant", "on": "hood"}]),
                              PARK_CAR("kidCar", -25, -6, 80, "#c84ac8", lights, scale=1.7, cargo=[{"kind": "suitcase", "on": "trunk"}]),
                              PARK_CAR("kidTruck", 26, -6, -85, "#e8742a", lights, scale=1.7, cargo=[{"kind": "bags", "on": "trunk"}]))
MARKET_CARS = lambda: OBJ(PARK_CAR("kidTruck", -15, -8, 90, "#3a7ac8", True, scale=1.6, cargo=[{"kind": "sofa", "on": "trunk", "scale": 0.8}]),
                          PARK_CAR("kidCar", 14, -8.5, -90, "#e84a6a", True, scale=1.4, cargo=[{"kind": "pizzaBoxes", "on": "trunk"}, {"kind": "floorLamp", "on": "trunk", "pos": [1.2, 0, 0]}]),
                          CAR("kidRacer", -50, 40, -14, 110, "#c84ac8", True, scale=1.3, cargo=[{"kind": "bags", "on": "trunk"}]))

# ---------------------------------------------------------------- the shot writer
AMBIENCE = {"street": ("city_traffic", -16), "streetG": ("city_traffic", -18), "market": ("night_market", -16), "bridgeN": ("engine_idle", -18), "bridgeD": ("city_traffic", -18),
            "bridgeG": ("city_traffic", -20), "park": ("forest_birds", -14)}
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    lst = POPS if kind == "pop" else WHOOSH; v = lst[_k[kind] % len(lst)]; _k[kind] += 1; return v
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, talk=(), touch=None, lights=None, **over):
    for a in actors:                                   # faces must be alive: a second expression on anyone left on one
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
    if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    lt = (lights if lights is not None else []) + LIGHTS.get(scene, [])
    if lt: s["lights"] = lt
    if vfx: s["vfx"] = list(vfx)
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    amb = AMBIENCE.get(scene)
    if amb: sx.append({"type": amb[0], "at": 0, "dur": "shot", "gain": amb[1]})
    if sx: s["sfx"] = sx
    if scene.startswith("bridge") and actors:          # keep the camera on the deck, inside the near railing (z 9.6)
        for k in camera["keys"]:
            if k["pos"][2] > 9.2: k["pos"][2] = 9.2
    if "cine" not in over and actors: over["cine"] = DOF(0)   # focus on the subject in every shot unless told otherwise
    s.update(over)
    if touch: TOUCH[s["id"]] = touch
    shots.append(s); CUES.append(cue)
    return s
NEXT = [0, 9, 16, 27, 32, 36, 42, 47, 51, 56, 65, 67, 76, 78, 86, 90, 95, 100, 105, 110, 114, 115, 116, 119, 124, 132, 139, 146, 148, 149, 150,
        154, 155, 161, 163, 167, 172, 177, 183, 189, 194, 197, 200, 201, 208, 214, 223, 229, 235]
def D(cue):
    i = NEXT.index(cue); return (fr(NEXT[i + 1]) if i + 1 < len(NEXT) else round(WT[-1]["end"] * 30) + 32) - fr(cue)

# ================================================================ 1. the world (0-55)
d = D(0)   # hook: the shoebox car with me in it, knees up, coming at a low camera between full-size toy cars
H = DRIVE("me", -1, -12, -1, 1.5, d + 8, face="determined", faces=[(4, "deadpan"), (12, "grin")])
S("hook", 0, "street", [H], low(-1, 2, side=2.4, dist=8.5, h=1.0, ty=2.6, push=0.18),
  vfx=[OBJ(CAR("kidTruck", 8, 8, -18, d, "#e8742a", scale=1.6, f0=0, keys=[{"f": 0, "pos": [7, -24]}, {"f": d + 8, "pos": [7, 4]}]), PARK_CAR("kidCar", -9, -3, 10, "#3a8ae8", scale=1.4)), STREET_TRAFFIC(), LEAVES()],
  crowds=FAR_WALKERS(1), sfx=[{"type": "car_horn", "word": 15, "gain": -10}])
S("shoebox", 9, "street", [PARKED("me", 0, 0, 25, face="deadpan", faces=[(12, "pout")])], close(0.4, 0, side=-1.6, dist=7.0, h=3.6, ty=3.0, arc=10),
  vfx=[OBJ({"kind": "boxes", "pos": [3.8, 0, -1.5], "yaw": 20, "color": "#c8a070"}), STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(2), pop=15)
d = D(16)  # every kid gets a toy car at five: little kids in tiny cars buzzing round the park path
KIDS5 = [DRIVE(f"k{k}", x0, z0, x1, z1, d + 10, bg=(k, "calm", d), drive={"scale": 0.55, "legs": 95}) for k, x0, z0, x1, z1 in ((0, -12, 2, 2, 4), (4, 10, -4, -4, -2), (7, -6, -22, 3, -11))]
S("age5", 16, "park", KIDS5, wide(-1, 0, side=4, dist=18, h=6, ty=2.5, push=0.22, whip=-6), vfx=[PETALS()], crowds=[crowd([-24, -32, 24, -27], 12, 0, "calm", 3, walk=0.5, walkDir=90, bothWays=True)])
R = DRIVE("k3", -34, 1, 26, 1, D(27) + 4, face="grin", drive={"scale": 0.8})
S("racers", 27, "park", [R], PASSBY(R, D(27), 3.5, 7.5), vfx=[PETALS()], sfx=[{"type": "car_pass", "at": int(D(27) * 0.2), "gain": -6}], cine=DOF(0, 0.0009))
d = D(32)
S("trucks", 32, "park", [PARKED("k5", 0, 0, 20, face="laugh", faces=[(34, "angryTalk")], drive={"scale": 0.85}, talk=[[L(32, 34), d]], talkStyle="shout"),
                         A("k9", 7, -4, -40, bg=(9, "laugh", d)), A("k10", -7, -5, 35, bg=(10, "laugh", d))],
  med(0, 0, side=-3, dist=12, h=3.4, ty=3.2, arc=-12), vfx=[PETALS()], sfx=[{"type": "car_horn", "word": 34, "gain": -6}])
d = D(36)  # by ten you can ride inside: kids in full-size toy cars down the street, a parade
TEN = [DRIVE(f"k{k}", x0, 2.5 + 7 * n, x0 + 44, 2.5 + 7 * n, d + 20, bg=(k, "calm", d)) for n, (k, x0) in enumerate(((6, -36), (8, -50), (1, -42)))]
S("ten", 36, "street", TEN, wide(-2, 6, side=-5, dist=22, h=6.5, ty=3, push=0.2), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(3), pop=41)
d = D(42)  # the one rule: the bridge, wide, cars flowing over it
S("rule", 42, "bridgeD", [], wide(0, -3, side=14, dist=40, h=14, ty=4, push=0.15, arc=8),
  vfx=[OBJ(CAR("kidTruck", -70, 50, -7, d + 20, "#e8742a", scale=1.5), CAR("kidCar", 60, -60, 1, d + 20, "#3a8ae8", scale=1.3), CAR("kidRacer", -90, 30, 1, d + 20, "#c84ac8", scale=1.1))],
  sfx=[{"type": "transition", "at": 0}])
d = D(47)
S("never", 47, "bridgeD", [A("mayor", 0, 1.5, 0, "angryFrown", faces=[(48, "angryTalk")], clips=[("pointUp", 47)], talk=[[L(47, 48), d]], talkStyle="shout")],
  low(0, 1.5, side=-2, dist=7.6, h=1.6, ty=5.0, push=0.12), vfx=[OBJ(CAR("kidCar", 40, -40, -4.5, d + 6, "#3a8ae8", scale=1.3))], pop=50, sfx=[{"type": "click", "word": 50}])
S("weird", 51, "street", [A("me", 0, 0, 10, "suspicious", faces=[(54, "thinking")])], close(0, 0, side=1.0, dist=7.4, push=0.1, ty=4.85), vfx=[STREET_TRAFFIC(), LEAVES()],
  crowds=FAR_WALKERS(4), cine=DOF(0, 0.0018), sfx=[{"type": "riser", "word": 56, "lead": 1.84, "gain": -4}])
d = D(56)  # Dad's car grows with every bag
DD = DRIVE("dad", -14, 1, 4, 1, d + 4, face="grin", faces=[(61, "starstruck")], drive={"scale": [{"f": 0, "v": 1.0}, {"f": d - 10, "v": 1.9}], "cargo": [{"kind": "bags", "on": "trunk", "scale": 0.8}, {"kind": "tvBox", "on": "hood", "scale": 0.7}]})
S("dad", 56, "street", [DD], TRK(DD, d, side=4, dist=17, h=5.5, ty=4.4), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(5), sfx=[{"type": "loading_soft", "at": 6, "gain": -6}])

# ================================================================ 2. me, Dex, Grandma (65-104)
S("eleven", 65, "street", [A("me", 2.4, 0, -20, "deadpan"), ], med(0.5, 0, side=-2.5, dist=11, ty=3.4, h=3.8, arc=12),
  vfx=[OBJ({"kind": "kidCar", "pos": [-1.4, 0, 0.3], "yaw": 30, "scale": 0.45, "color": "#e8403a", "color2": "#f2f2ee"}), STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(6), pop=66)
d = D(67)
KN = DRIVE("me", -12, 1, 6, 1, d + 6, face="deadpan", faces=[(71, "awkward")], drive={"legs": 122})
S("knees", 67, "street", [KN], TRK(KN, d, side=-2.5, dist=8.5, h=3.0, ty=2.6), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(7))
S("beep", 76, "street", [PARKED("me", 0, 0, 0, face="grin", faces=[(77, "catSmile")], drive={"lights": True})], low(0, 1, side=0.6, dist=6.5, h=1.2, ty=2.8, push=0.12, shake=IMPACT(2, 0.4)),
  vfx=[STREET_TRAFFIC()], sfx=[{"type": "car_horn", "word": 76, "gain": -4}, {"type": "car_horn", "word": 77, "gain": -6}], cine=DOF(0, 0.0016))
d = D(78)  # Dex's car is as long as a bus: it slides past the camera for ages
DX = DRIVE("dex", -46, 2, 24, 2, d + 6, face="smug", faces=[(83, "cheeky")])
S("dexcar", 78, "street", [DX], PASSBY(DX, d, 4, 9.5, h=2.6, ty=2.8), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(8), sfx=[{"type": "car_pass", "at": int(d * 0.2), "gain": -4}])
d = D(86)
S("calls", 86, "street", [PARKED("dex", 3, -1, -90, face="cheeky", faces=[(88, "laugh")], clips=[("castForward", 87)], talk=[[0, L(86, 89) + 8]]),
                          PARKED("me", -6, 3.5, 70, face="pout", faces=[(89, "gloomy")])],
  med(-1.5, 1, side=-3, dist=16, ty=3.6, h=4.6, arc=8), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(9), pop=89, cine=DOF(0, 0.001, [{"f": L(86, 89), "target": 1}]))
d = D(90)  # now everyone: the class in the park, laughing at the shoebox car
LAUGH = [A(f"k{k}", x, z, yaw, bg=(k, "laugh", d)) for k, x, z, yaw in ((0, -10, -3, 30), (2, -5, -6.5, 15), (5, 5, -6.5, -15), (8, 10, -3, -30), (11, 0, -10, 0))]
S("everyone", 90, "park", [PARKED("me", 0, 2.5, 0, face="gloomy", faces=[(92, "holdingTears")], faceFx=[{"type": "gloom", "f": 6}])] + LAUGH,
  med(0, 0, side=0, dist=15, h=6.5, ty=3.6, push=0.25), vfx=[PETALS()], sfx=[{"type": "kids_laugh", "at": 0, "gain": -8}], cine=DOF(0, 0.0009))
LIV = lambda: [A("grandma", -3.0, -1, 30, "dotSmile", item={"kind": "suitcase", "scale": 0.45, "color": "#a83a5a"}, clips=[("presentPlate", -1)]), A("me", 3.8, 0.5, -40, "happyArcs")]
S("always", 95, "living", LIV(), med(0.4, -0.5, side=-2, dist=12.5, ty=4.0, arc=10), vfx=[DUST()], sfx=[{"type": "transition", "at": 0}])
S("quote", 100, "living", [A("grandma", -2.6, -1, 30, "eyesClosedTalk", faces=[(103, "wink"), (104, "dotSmile")], item={"kind": "suitcase", "scale": 0.45, "color": "#a83a5a"}, clips=[("presentPlate", -1)], talk=[[0, L(100, 104) + 10]])],
  close(-2.6, -1, side=2.2, dist=7.6, push=0.08), vfx=[DUST()], cine=DOF(0, 0.0022))

# ================================================================ 3. the Night Market and the jam (105-162)
d = D(105)
S("market", 105, "market", [DRIVE("k6", -30, 3, 30, 3, d + 30, bg=(6, "calm", d), drive={"lights": True, "scale": 1.2})],
  wide(0, -6, side=-6, dist=26, h=9, ty=5, push=0.2, whip=8), vfx=[MARKET_CARS(), EMBERS_WARM()], crowds=[NEAR_STANDERS(10, "calm", (-20, -16)), crowd([-30, -6, 30, -3], 16, 0, "laugh", 11, walk=0.5, walkDir=90, bothWays=True)],
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "at": 0, "gain": -16}])
d = D(110)
S("filled", 110, "market", [A("dad", -3, 1, 40, "grin", clips=[("presentPlate", -1)], item={"kind": "tvBox", "scale": 0.45}), A("k2", 5, -1, -30, bg=(2, "laugh", d), item={"kind": "bags", "scale": 0.5}, clips=[("presentPlate", -1)])],
  med(0.5, 0, side=3, dist=13, ty=3.8, arc=-10), vfx=[MARKET_CARS(), EMBERS_WARM()], crowds=[NEAR_STANDERS(12, "laugh", (-9, -5))])
def CARGO_SHOT(id, cue, kind, face, extra=(), pop=True):
    d = D(cue)
    car = {"kind": "kidTruck", "pos": [0, 0, -1], "yaw": 70, "scale": 1.5, "color": "#3a7ac8", "lights": True, "cargo": [dict(c) for c in extra]}
    drop = {"kind": kind, "pos": [-0.6, 0, -1], "keys": [{"f": 0, "pos": [-0.6, 9, -1.6]}, {"f": 7, "pos": [-0.6, 3.0, -1.6]}], "scale": 1.3 if kind != "sofa" else 1.15}
    S(id, cue, "market", [A("dad", 4.0, 3.2, -40, face, clips=[("armsUp", 2)])], cam([1.6, 3.8, 0], [-2.5, 6.0, 13.5], push=0.12, shake=IMPACT(7, 0.35), arc=6),
      vfx=[OBJ(car, drop), EMBERS_WARM()], crowds=[NEAR_STANDERS(13 + cue, "laugh", (-14, -10))], pop=cue if pop else None, sfx=[{"type": "thud_pile", "at": 7, "gain": -8}], cine=DOF([0, 3.6, -1], 0.0012))
CARGO_SHOT("pizza", 114, "pizzaBoxes", "grin")
CARGO_SHOT("lamps", 115, "floorLamp", "starstruck", [{"kind": "pizzaBoxes", "on": "trunk", "pos": [0.8, 0, 0]}])
CARGO_SHOT("sofa", 116, "sofa", "bigHappy", [{"kind": "pizzaBoxes", "on": "trunk", "pos": [1.4, 0, 0.6]}, {"kind": "floorLamp", "on": "trunk", "pos": [1.6, 0, -0.6]}])
d = D(119)  # the cars grew and grew: every car on the market street swells, the crowd stares up
GROW = lambda s0, s1: [{"f": 0, "v": s0}, {"f": d - 8, "v": s1}]
S("grew", 119, "market", [A("me", 0, 6, 180, "surprised", faces=[(121, "shocked")], look=[0, -0.04])],
  low(0, 6, side=-2, dist=9, h=1.2, ty=5.5, push=0.1, rise=1.2),
  vfx=[OBJ({"kind": "kidTruck", "pos": [-9, 0, -4], "yaw": 80, "color": "#3a7ac8", "lights": True, "grow": GROW(1.4, 2.8), "cargo": [{"kind": "sofa", "on": "trunk"}]},
           {"kind": "kidCar", "pos": [9, 0, -3], "yaw": -100, "color": "#e84a6a", "lights": True, "grow": GROW(1.2, 2.6), "cargo": [{"kind": "pizzaBoxes", "on": "trunk"}]}), EMBERS_WARM()],
  crowds=[NEAR_STANDERS(20, "worried", (-14, -10))], sfx=[{"type": "loading_anim", "at": 0, "gain": -6}], cine=DOF(0, 0.0012))
d = D(124)  # the jam on the bridge, wide and high
S("jam", 124, "bridgeN", [], wide(-2, -6, side=10, dist=34, h=16, ty=3, push=0.18, arc=-8), vfx=[JAM(), EMBERS_WARM()],
  sfx=[{"type": "transition", "at": 0}, {"type": "car_horn", "at": 18, "gain": -12}, {"type": "car_horn", "at": 40, "gain": -14}])
d = D(132)  # Dex's little sister, feverish, at the window
S("fever", 132, "bedroomN", [A("sis", 0.5, -6, 10, "sleepy", faces=[(138, "holdingTears")], faceFx=[{"type": "sweat"}, {"type": "blush"}], idle=True), A("dex", -5, -3, 40, "worried")],
  med(-1, -5, side=2, dist=12, ty=4.0, arc=8), vfx=[DUST("#ffd8b0")], sfx=[{"type": "transition", "at": 0}], cine=DOF(0, 0.0016))
d = D(139)  # the doctor on the far side of the jam, bag in hand
S("doctor", 139, "bridgeN", [A("doctor", 0, 1.5, 0, "worried", faces=[(144, "nervous")], item={"kind": "suitcase", "scale": 0.4, "color": "#e8e8e8"}, clips=[("presentPlate", -1)])],
  med(0, 1.5, side=-2.5, dist=7.6, ty=4.2, h=4.4, arc=10), vfx=[JAM(), EMBERS_WARM()])
S("honked", 146, "bridgeN", [PARKED("dex", 0, 0, 90, face="angryTalk", faces=[(147, "fuming")], drive={"lights": True})], close(0.5, 0, side=2.5, dist=8, h=4.4, ty=3.4, push=0.1),
  vfx=[JAM()], sfx=[{"type": "car_horn", "word": 147, "gain": -4}])
S("honk", 148, "bridgeN", [PARKED("dex", 0, 0, 90, face="scream", drive={"lights": True})], low(2.5, 0, side=1, dist=7, h=1.4, ty=3.0, push=0.15, shake=IMPACT(0, 0.9)),
  vfx=[JAM()], sfx=[{"type": "car_horn", "at": 0}])
S("nothing", 149, "bridgeN", [], wide(0, -6, side=0, dist=30, h=6, ty=4, push=0.06, hh=0.15), vfx=[JAM(), EMBERS_WARM()], sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
d = D(150)  # the bus driver pushes a stuck car (hands on the car: the script needs it)
S("pushed", 150, "bridgeN", [A("busdriver", -2.2, 3.3, 180, "fuming", faces=[(152, "angryTalk")], clips=[("reachForward", 150)],
                             path=[(0, -2.2, 3.6), (d, -2.2, 3.1)])],
  med(-2, 2, side=7, dist=7, ty=3.6, arc=-10),
  vfx=[OBJ(PARK_CAR("kidCar", -2.2, -1.2, 90, "#e84a6a", True, scale=2.0, cargo=[{"kind": "pizzaBoxes", "on": "trunk"}])), JAM(), EMBERS_WARM()], touch=["busdriver", "car"])
S("crunch", 154, "bridgeN", [], cam([3, 2.2, -3], [0, 7.5, 9.2], push=0.15, shake=IMPACT(0, 1.0), fov=54),
  vfx=[OBJ(PARK_CAR("kidCar", -3.5, -3, 90, "#e84a6a", True, scale=1.6), PARK_CAR("kidTruck", 9.5, -3.2, -90, "#f2b818", True, scale=1.6)), EMBERS_WARM()], sfx=[{"type": "crunch", "at": 0}])
d = D(155)
S("mayor", 155, "bridgeN", [A("mayor", 0, 1.5, 0, "angryTalk", faces=[(158, "fuming")], clips=[("armsUp", 157)], talk=[[L(155, 157), d]], talkStyle="shout")],
  low(0, 1.5, side=-1.5, dist=7.6, h=1.6, ty=5.0, push=0.12), vfx=[JAM(), EMBERS_WARM()])
d = D(161)  # everyone bumped: all the big cars lurch back into each other
BUMP = lambda kind, x, z, yaw, col, sc: {"kind": kind, "pos": [x, 0, z], "yaw": yaw, "color": col, "scale": sc, "lights": True,
                                         "keys": [{"f": 0, "pos": [x, z], "yaw": yaw}, {"f": 8, "pos": [x - 1.4, z], "yaw": yaw}, {"f": 12, "pos": [x - 1.0, z], "yaw": yaw}]}
S("bumped", 161, "bridgeN", [], wide(0, -6, side=6, dist=26, h=9, ty=3, push=0.1, shake=IMPACT(8, 0.7)),
  vfx=[OBJ(BUMP("kidTruck", -10, -5, 90, "#3a7ac8", 2.6), BUMP("kidRacer", 10, -4, 90, "#7ad83a", 2.2), BUMP("kidCar", 0, -11, 90, "#e84a6a", 2.8), BUMP("kidTruck", 22, -10, 90, "#f2b818", 3.0)), EMBERS_WARM()],
  sfx=[{"type": "crunch", "at": 8, "gain": -4}, {"type": "crowd_panic", "at": 6, "gain": -14}])

# ================================================================ 4. the reframe and the drive (163-207)
S("understood", 163, "bridgeN", [PARKED("me", 0, 2, 20, face="blank", faces=[(164, "thinking"), (166, "surprised")], drive={"lights": True})],
  close(0, 2, side=-0.8, dist=7.2, h=3.4, ty=3.2, push=0.12), vfx=[JAM(), EMBERS_WARM()], cine=DOF(0, 0.0024), pop=166)
S("knowsbest", 167, "living", [A("grandma", -2.6, -1, 30, "eyesClosedTalk", faces=[(170, "wink")], item={"kind": "suitcase", "scale": 0.45, "color": "#a83a5a"}, clips=[("presentPlate", -1)])],
  close(-2.6, -1, side=-1.5, dist=7.6, push=0.1), vfx=[DUST()], cine={**DOF(0, 0.0024), "saturation": 0.7}, sfx=[{"type": "camera_shutter", "at": 0, "gain": -4}])
S("dontgrow", 172, "bridgeN", [], cam([-10, 6, -5], [-2, 3.0, 8], push=0.2, arc=-14), vfx=[JAM(), EMBERS_WARM()])
S("carry", 177, "bridgeN", [], cam([-1, 5.5, -10], [3, 7.0, 0], push=0.25, rise=2), vfx=[JAM(), EMBERS_WARM()], cine=DOF([-1, 6, -10], 0.0014), pop=182)
S("onlyme", 183, "bridgeN", [PARKED("me", 0, 2, 10, face="thinking", faces=[(186, "determined")], drive={"lights": True})], low(0.5, 2, side=-2, dist=7, h=1.0, ty=2.8, push=0.12),
  vfx=[JAM(), EMBERS_WARM()], sfx=[{"type": "riser_burst", "word": 189, "lead": 2.31, "gain": -4}])
d = D(189)  # under a truck: a giant truck parked across, the shoebox car rolls right under its belly
UT = DRIVE("me", -8, 7, -8, -14, d + 6, face="determined", drive={"lights": True})
S("under", 189, "bridgeN", [UT], low(-6, 1, side=3, dist=9, h=0.9, ty=2.2, push=0.1),
  vfx=[OBJ(PARK_CAR("kidTruck", -8, -3, 90, "#3a7ac8", True, scale=5.6)), EMBERS_WARM()], sfx=[{"type": "whoosh_quick", "at": 4}])
d = D(194)  # over a sofa: up the sofa that fell off a roof and down the other side
OV = DRIVE("me", -9, 2, 9, 2, d + 4, face="grin", drive={"lights": True}, lift=[{"f": 0, "y": 0}, {"f": int(d * 0.4), "y": 2.2}, {"f": int(d * 0.6), "y": 2.2}, {"f": int(d * 0.85), "y": 0}])
S("oversofa", 194, "bridgeN", [OV], TRK(OV, d, side=-1, dist=10, h=3.2, ty=3.0), vfx=[OBJ({"kind": "sofa", "pos": [0, 0, 2], "yaw": 90, "scale": 1.3, "color": "#c86a4a"}), JAM(), EMBERS_WARM()],
  sfx=[{"type": "whoosh_quick", "at": int(d * 0.4)}], touch=["me", "sofa"])
d = D(197)  # between the wheels: weaving between giant tyres, camera racing alongside
BW = A("me", 0, 0, None, drive={"lights": True}, face="determined", faces=[(199, "grin")], path=[(0, -14, 1), (int(d * 0.33), -6, 3), (int(d * 0.66), 2, 0), (d + 4, 10, 2)])
S("wheels", 197, "bridgeN", [BW], TRK(BW, d, side=-2.5, dist=9.5, h=4.2, ty=3.6, lead=0.2, hh=0.6),
  vfx=[OBJ(PARK_CAR("kidTruck", -5, -9, 90, "#3a7ac8", True, scale=2.4), PARK_CAR("kidTruck", 10, -9, 90, "#f2b818", True, scale=2.4), PARK_CAR("kidCar", 24, -4, 90, "#4ab8c8", True, scale=1.6)), EMBERS_WARM()], sfx=[{"type": "whoosh_short", "at": 6}])
d = D(200)  # Zoom! Past the camera
ZM = DRIVE("me", -34, 1, 26, 1, d + 4, face="grin", drive={"lights": True})
S("zoom", 200, "bridgeN", [ZM], PASSBY(ZM, d, 3.5, 6.5, h=2.0, ty=2.0), vfx=[JAM(), EMBERS_WARM()], sfx=[{"type": "car_pass", "at": int(d * 0.1), "gain": -4}], cine=DOF(0, 0.0009))
d = D(201)  # the doctor rides back sitting on my trunk (on the car, not on me: the script needs her on it)
P1 = [(0, -16, 2), (d + 6, 8, 2)]
S("roof", 201, "bridgeN", [A("me", 0, 0, None, drive={"lights": True}, face="grin", faces=[(205, "catSmile")], path=P1),
                           A("doctor", 0, 0, 270, "dizzy", keepyaw=True, faces=[(206, "awkward")], clips=[("sit", -1)], path=[(f, x - 1.7, z) for f, x, z in P1], lift=[{"f": 0, "y": -0.55}],
                             item={"kind": "suitcase", "scale": 0.4, "color": "#e8e8e8"})],
  TRK({"path": [{"f": f, "pos": [x, z]} for f, x, z in P1]}, d, side=2.5, dist=9, h=3.2, ty=2.6), vfx=[JAM(), EMBERS_WARM()], touch=["doctor", "car"], pop=207, cine=DOF(0, 0.0012))

# ================================================================ 5. the coda (208-243)
d = D(208)
S("fine", 208, "bedroom", [A("sis", 0.5, -6, 10, "bigHappy", faces=[(213, "starstruck")]), A("dex", -5.2, -3, 40, "crying", faces=[(212, "bigHappy")], faceFx=[{"type": "tears"}]), A("doctor", 6, -3, -40, "proud")],
  med(0.3, -4.5, side=2, dist=14, ty=4.0, arc=-10), vfx=[DUST("#fff0d0")], sfx=[{"type": "transition", "at": 0}], cine=DOF(0, 0.0012))
d = D(214)  # Dex opens his trunk and hands it all out: his car shrinks as it empties
S("giveaway", 214, "streetG", [A("dex", 1.5, 1, -60, "proud", faces=[(220, "grin")], clips=[("handOver", 216), ("handOver", 220)], item={"kind": "pizzaBoxes", "scale": 0.4}),
                               A("k4", -4.5, 3, 60, bg=(4, "relief", d)), A("k9", -2, 6.5, 40, bg=(9, "relief", d), item={"kind": "plant", "scale": 0.4}, clips=[("presentPlate", -1)])],
  med(0, 1, side=-3, dist=15, ty=3.8, arc=12),
  vfx=[OBJ({"kind": "kidRacer", "pos": [7.5, 0, -2], "yaw": -90, "color": "#7ad83a", "color2": "#1a1a1a", "len": 20, "grow": [{"f": 0, "v": 1.15}, {"f": d, "v": 0.6}], "cargo": [{"kind": "tvBox", "on": "trunk"}]}), STREET_TRAFFIC(), LEAVES()],
  crowds=FAR_WALKERS(14, "relief"), sfx=[{"type": "money", "word": 220, "gain": -8}], cine=DOF(0, 0.001))
d = D(223)  # now the whole town packs light: little cars, one small bag each, everywhere
LIGHT = [DRIVE(f"k{k}", x0, z, x0 + dx, z, d + 20, bg=(k, "relief", d), drive={"scale": 0.7, "cargo": [{"kind": "bags", "on": "trunk", "scale": 0.4}]}) for k, x0, dx, z in
         ((0, -30, 40, 3), (6, 30, -40, 8), (11, -40, 44, 13))]
S("light", 223, "streetG", LIGHT, wide(0, 6, side=-4, dist=24, h=7, ty=3, push=0.2, arc=6), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(15, "relief"))
d = D(229)
S("clearer", 229, "bridgeG", [], wide(0, -3, side=-14, dist=40, h=12, ty=4, push=0.15, arc=-8),
  vfx=[OBJ(CAR("kidCar", -60, 60, -7, d + 20, "#3a8ae8", scale=0.8), CAR("kidRacer", 60, -60, 1, d + 20, "#c84ac8", scale=0.7), CAR("kidCar", -80, 40, 1, d + 20, "#4ab86a", scale=0.7)), PETALS()],
  sfx=[{"type": "transition", "at": 0}])
d = D(235)  # the last line: Dex now drives his own shoebox car, beside mine
S("faster", 235, "streetG", [PARKED("dex", 3.6, 1, 0, face="smug", faces=[(241, "cheeky")], drive={"kind": "kidRacer", "scale": 0.45, "legs": 100, "len": 9}, talk=[[0, L(235, 243) + 6]]),
                             PARKED("me", -3.6, 1, 0, face="dotSmile", faces=[(242, "deadpan")])],
  med(0, 1, side=0.4, dist=15, ty=3.0, h=3.6, push=0.15, fov=46), vfx=[STREET_TRAFFIC(), LEAVES()], crowds=FAR_WALKERS(16, "calm"), pop=243, cine=DOF(0, 0.0008))

# ---------------------------------------------------------------- re-cut (2026-12-04, zaiyh): the Mirror template
# "Redo the car video with the same pacing as the mirror": faster read (scripts/speed_up_voice.py 1.12, pauses 0.18 s,
# about 206 words a minute; words_v1.json is the original read), Warrior SFX risers on the hook and every hype moment
# (lead = the clip's loudest point from sfx/warrior_risers/peaks.json, so the peak lands on the cue word), a louder hook
# riser with a small shake, kid "hi" and "yeah!" reactions, and small pop-out punches (shake + pop) on the big reveals.
SHOT = {sh["id"].split("_", 1)[1]: sh for sh in shots}
def add_sfx(name, *items): SHOT[name].setdefault("sfx", []).extend(items)
def punch(name, word, a=0.35, sound="pop_b"):
    sh = SHOT[name]; f = L(sh["cue"], word)
    sh["camera"].setdefault("shake", []).extend(IMPACT(f, a)); add_sfx(name, {"type": sound, "word": word})
for sh in shots:                                       # the old synthesized risers make way for the Warrior ones
    if "sfx" in sh: sh["sfx"] = [x for x in sh["sfx"] if x["type"] not in ("riser", "riser_fear", "riser_burst")]
WR = "warrior_risers/"
add_sfx("hook", {"type": WR + "riser_05", "at": 0, "gain": 10},                       # the hook: peaks 1.4 s in
        {"type": WR + "riser_04", "word": 54, "lead": 2.09, "gain": 6},               # "But here's the weird part."
        {"type": WR + "riser_10", "word": 108, "lead": 2.0, "gain": 6},               # "Then came the Night Market."
        {"type": WR + "riser_02", "word": 148, "lead": 0.73, "gain": 5},              # "Honk!"
        {"type": WR + "riser_11", "word": 166, "lead": 0.83, "gain": 5},              # "That's when I understood."
        {"type": WR + "riser_08", "word": 188, "lead": 1.74, "gain": 6},              # "And I only ever carry me."
        {"type": WR + "riser_15", "word": 200, "lead": 0.61, "gain": 6},              # "Zoom!" - the hype peak
        {"type": WR + "riser_13", "word": 222, "lead": 2.67, "gain": 5},              # "...gave everything away."
        {"type": WR + "riser_09", "word": 243, "lead": 1.37, "gain": 4})              # "...faster than mine." - softer ending
SHOT["hook"]["camera"].setdefault("shake", []).extend(IMPACT(41, 0.3))                 # small shake on the hook riser's peak
add_sfx("roof", {"type": "yeah_kid", "word": 207, "gain": -2})                         # the doctor on my roof: "Yeah!"
add_sfx("fine", {"type": "yeah_kid", "word": 213, "gain": -3})                         # Dex's sister is fine
add_sfx("giveaway", {"type": "whisper_hi", "word": 215, "gain": 7, "duck": 9})         # Dex, sheepish: "hi"
punch("shoebox", 15, 0.3, "pop_c"); punch("dexcar", 85); punch("sofa", 118, 0.3, "pop_c")
punch("zoom", 200, 0.4, "pop_c"); punch("fine", 213, 0.3, "pop_soft_in")
# template rule: no bare walls behind anyone indoors. Dex's sister's bedroom showed a plain grey-blue wall behind her:
# warm wallpaper and three framed pictures on the back wall either side of the window (the posters stay on the right).
def _pic(x, y, w, h, frame, art, z=-13.86):
    items = [{"shape": "box", "pos": [x, y, z], "size": [w, h, 0.16], "color": frame}]
    for (ax, ay, aw, ah, c) in art: items.append({"shape": "box", "pos": [x + ax * w, y + ay * h, z + 0.12], "size": [aw * w, ah * h, 0.06], "color": c})
    return items
BED_ART = {"type": "props", "items": _pic(-6.2, 9.2, 3.0, 2.2, "#6a4228", [(0, 0.08, 0.86, 0.6, "#9cc4e0"), (0, -0.3, 0.86, 0.22, "#5a9a4a"), (0.22, 0.2, 0.16, 0.2, "#f2d24a")])
                                     + _pic(-10.4, 9.6, 1.8, 2.4, "#8a5a4a", [(0, 0, 0.8, 0.84, "#e8c8a0"), (0, -0.05, 0.4, 0.4, "#c86a4a")])
                                     + _pic(5.0, 8.8, 2.0, 1.6, "#3a3a44", [(0, 0, 0.84, 0.8, "#d8a0b8"), (-0.15, -0.1, 0.3, 0.4, "#7a5aa0"), (0.18, 0.05, 0.3, 0.5, "#4a7aa0")])}
for name in ("fever", "fine"):
    SHOT[name]["setParams"] = {**SHOT[name].get("setParams", {}), "wall": "#f2d8c4", "accent": "#e8a8b8"}
    SHOT[name].setdefault("vfx", []).append(BED_ART)

# ---------------------------------------------------------------- write
assert CUES == NEXT, ([c for c in CUES if c not in NEXT], [c for c in NEXT if c not in CUES])
story = {"audio": "audio/cars.wav", "names": ["Grandma", "Dex", "Shoebox", "Dad"], "sfx": ["Honk!", "Crunch.", "Zoom!", "Beep", "beep."], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"))
print(f"wrote story.json: {len(shots)} shots; touching allowed in {len(TOUCH)}")
