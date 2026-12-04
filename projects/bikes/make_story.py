"""Writes story.json for "bikes" (Bikes Remember Every Ride). One line per shot, with the word it starts on.
usage (studio folder): python3 projects/bikes/make_story.py && npx tsx scripts/build-video.ts projects/bikes

Engine pieces added for this video: actor `ride` {kind, color, pedal, lean} (a rider on a bike, pedalling with the
distance), gear `helmet`, torso `cardigan` and `windbreaker`, object `map`, clips noHands / handOver.
Colour journey: bright day (the world) -> warm lamp evening (Grandpa) -> grey fog -> blue night with warm windows
(the rescue) -> golden late afternoon (the coda).
Background people: classmates k0..k11 are full characters with their own clothes, faces that change on their own
clock (FACES_BG), and their own bike colours. Far crowds use the crowd system (each member has its own faces too).
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
shots, TOUCH, CUES = [], {}, []
L = lambda i, j: fr(j) - fr(i)                      # local frame of word j in a shot starting on word i

# ---------------------------------------------------------------- looks
FOG_L = {"sky": {"top": "#8e98a6", "horizon": "#c4cad2", "gradientHeight": 0.5, "haze": "#c8ccd2", "hazeHeight": 0.2, "cloudLight": "#d8dce2", "cloudDark": "#9aa2ae", "cloudCover": 0.95, "cloudScale": 1.2, "cloudSeed": 4},
         "fog": {"color": "#a8b0bc", "density": 0.017},
         "lights": {"hemi": {"sky": "#d8dee8", "ground": "#6a6e66", "intensity": 1.25}, "key": {"color": "#e8eef8", "intensity": 1.8, "from": [0.4, 0.7, 0.6], "shadow": True}},
         "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.2, "radius": 0.6, "threshold": 0.94}, "ao": {"radius": 1.4, "intensity": 0.9}, "grade": {"saturation": 0.82, "contrast": 1.02, "lift": [0.01, 0.015, 0.025], "gain": [0.97, 0.99, 1.03], "gamma": 1, "vignette": 0.3}}}
DAY_FOG = {"fog": {"color": "#d8e2ee", "density": 0.006}}
GOLD_KEY = {"lights": {"hemi": {"sky": "#a8a8d8", "ground": "#6a4a38", "intensity": 1.15}, "key": {"color": "#ffb878", "intensity": 3.4, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
NIGHT_COOL = {"lights": {"key": {"color": "#c8d8ff", "intensity": 1.2, "from": [0.3, 0.8, 0.5], "shadow": True}}}

SCENES = {
    "street":   dict(set="cityStreet", look="DAY_FAIR", lookOverrides=DAY_FOG),
    "streetN":  dict(set="cityStreet", setParams={"night": True}, look="NIGHT_MOODY"),
    "streetG":  dict(set="cityStreet", look="GOLDEN_HOUR", lookOverrides=GOLD_KEY),
    "library":  dict(set="library", look="INTERIOR_NEUTRAL"),
    "libraryN": dict(set="library", setParams={"night": True}, look="INTERIOR_CANDLE"),
    "beach":    dict(set="beach", look="DAY_FAIR", lookOverrides=DAY_FOG),
    "beachG":   dict(set="beach", look="GOLDEN_HOUR", lookOverrides=GOLD_KEY),
    "forest":   dict(set="forestPath", look="DAY_FAIR", lookOverrides=DAY_FOG),
    "fog":      dict(set="forestPath", look="DAY_FAIR", lookOverrides=FOG_L),
    "class":    dict(set="classroom", look="INTERIOR_NEUTRAL"),
    "living":   dict(set="livingRoom", setParams={"night": True}, look="INTERIOR_CANDLE"),
    "parkG":    dict(set="park", look="GOLDEN_HOUR", lookOverrides=GOLD_KEY),
}
LAMP = lambda x, y, z, i=30, c="#ffb468": {"kind": "point", "pos": [x, y, z], "color": c, "intensity": i, "flicker": 0.08}
FACEKEY = lambda x, z, i=150, c="#ffe2c0": {"kind": "spot", "pos": [x + 3, 8.5, z + 9], "target": [x, 4.4, z], "color": c, "intensity": i, "angle": 18, "penumbra": 0.7}
LIGHTS = {"living": [LAMP(-6, 6.5, -6, 34), LAMP(7.5, 7.5, -9, 26), FACEKEY(0, -2, 120)],
          "libraryN": [LAMP(0, 7.5, 1, 36), {"kind": "spot", "pos": [2, 10, 12], "target": [0, 3.6, -2], "color": "#ffe2c0", "intensity": 320, "angle": 22, "penumbra": 0.7}],
          "streetN": [LAMP(-8, 9, -1, 40, "#ffc070"), LAMP(9, 9, -2, 34, "#ffc070"), FACEKEY(0, 0, 110, "#ffd6a8")],
          "class": [], "library": []}

# ---------------------------------------------------------------- bikes and people
BIKE = {"me": ("bike", "#d8343a"), "jax": ("bmx", "#e8742a"), "grandpa": ("cruiser", "#5a9ac8"), "pell": ("bike", "#2a7a5a"),
        "twin1": ("bike", "#7a4ac8"), "twin2": ("bike", "#9a6ad8"), "bookworm": ("cruiser", "#c84a6a"), "mom": ("cruiser", "#c8a078")}
KCOL = ["#2a8ae8", "#f2c42a", "#4ab86a", "#e84a6a", "#f2f2f2", "#2a2a2e", "#e8742a", "#7ad8c8", "#c84ac8", "#8a5a3a", "#f26ab8", "#3a6a3a"]
for i, c in enumerate(KCOL): BIKE[f"k{i}"] = ("bmx" if i % 4 == 1 else "bike", c)
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "grin": "catSmile", "catSmile": "grin", "cheeky": "smug", "proud": "dotSmile", "thinking": "suspicious", "suspicious": "thinking",
        "determined": "deadpan", "surprised": "shocked", "shocked": "surprised", "gloomy": "pout", "pout": "gloomy", "awkward": "sweatSmile", "sweatSmile": "awkward", "hollowShock": "scream", "scream": "hollowShock",
        "embarrassed": "awkward", "starstruck": "bigHappy", "wink": "grin", "mouthSmall": "blank", "eyesClosedTalk": "dotSmile", "angryTalk": "angryFrown", "angryFrown": "angryTalk", "dizzy": "hollowShock"}
# background faces: every classmate cycles their own three faces from the mood, on their own clock
MOODS = {"calm": ["happyArcs", "dotSmile", "grin", "neutralTalk", "catSmile", "thinking", "smug", "proud", "mouthSmall"],
         "laugh": ["laugh", "bigHappy", "cheeky", "grin", "wink", "catSmile", "eyesClosedTalk", "smug", "squeeze"],
         "worried": ["worried", "nervous", "shocked", "surprised", "awkward", "holdingTears", "sweatSmile", "mouthSmall", "suspicious", "hollowShock"],
         "relief": ["bigHappy", "starstruck", "proud", "happyArcs", "grin", "crying", "dotSmile", "inLove", "catSmile"]}
def FACES_BG(i, mood, dur=90):
    m = MOODS[mood]; k = (i * 7 + len(shots) * 3) % len(m); step = 22 + (i * 13) % 19; off = (i * 11) % 9
    out = [{"f": 0, "v": m[k]}]
    for n in range(1, 6):
        if off + n * step < dur: out.append({"f": off + n * step, "v": m[(k + n * (2 + i % 3)) % len(m)]})
    return out

def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), ride=False, path=None, item=None, bg=None, **kw):
    a = {"character": ch, "pos": [x, z]}
    if yaw is not None and not path: a["yaw"] = yaw
    if bg: a["faces"] = FACES_BG(*bg)
    else: a["faces"] = [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]
    if path:
        a["path"] = [{"f": f, "pos": [px, pz]} for f, px, pz in path]; a["pos"] = [path[0][1], path[0][2]]
    if ride:
        kind, col = BIKE[ch]; a["ride"] = {"kind": kind, "color": col, **(ride if isinstance(ride, dict) else {})}
    if item: a["prop"] = "item"; a["item"] = item
    cl = list(clips)
    if cl: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in cl]
    a.update(kw); return a
def RIDE(ch, x0, z0, x1, z1, f1=60, f0=0, hold=None, **kw):
    """riding from (x0, z0) at local frame f0 to (x1, z1) at f1 (then standing still on the bike)"""
    p = [(f0, x0, z0), (f1, x1, z1)]
    if hold: p.append((hold, x1, z1))
    return A(ch, x0, z0, None, ride=kw.pop("ride", True), path=p, **kw)
def PARKED(ch, x, z, yaw=0, **kw): return A(ch, x, z, yaw, ride=kw.pop("ride", {"pedal": False}), **kw)

# ---------------------------------------------------------------- camera (as in umbrella: push-ins everywhere, whips on new subjects)
def cam(target, frm, push=0.22, whip=None, shake=None, fov=47, rise=0, roll=None, hh=0.3, to=None, track=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.1) if near else push) for i in range(3)]; p1[1] += rise
    t1 = list(t)
    if track: p1 = [p1[0] + track[0], p1[1], p1[2] + track[1]]; t1 = [t[0] + track[0], t[1], t[2] + track[1]]
    if not to and not track: p1[0] += 0.6 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t1, "ease": "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if roll: c["roll"] = roll
    if hh: c["handheld"] = {"ampDeg": hh}
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.4, dist=8.0, h=4.8, ty=4.6, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=6, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def low(x, z, side=2.5, dist=11, h=1.3, ty=4.6, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def at_f(a, f):
    p = a.get("path")
    if not p: return a["pos"]
    for k0, k1 in zip(p, p[1:]):
        if f <= k1["f"]:
            u = max(0, min(1, (f - k0["f"]) / max(1e-6, k1["f"] - k0["f"]))); return [k0["pos"][0] + u * (k1["pos"][0] - k0["pos"][0]), k0["pos"][1] + u * (k1["pos"][1] - k0["pos"][1])]
    return p[-1]["pos"]
def TRK(a, d, side=3, dist=12, h=4.2, ty=3.6, lead=0.25, fov=47, hh=0.3, **kw):
    """a camera that travels with a rider: aims a little ahead of them from the first frame to the last"""
    (x0, z0), (x1, z1) = at_f(a, 0), at_f(a, d)
    dx, dz = x1 - x0, z1 - z0
    t0 = [x0 + dx * lead, ty, z0 + dz * lead]; t1 = [x1 + dx * lead * 0.3, ty, z1 + dz * lead * 0.3]
    c = {"fov": fov, "keys": [{"u": 0, "pos": [t0[0] + side, h, t0[2] + dist], "target": t0}, {"u": 1, "pos": [t1[0] + side * 0.8, h, t1[2] + dist * 0.85], "target": t1, "ease": "linear"}]}
    if hh: c["handheld"] = {"ampDeg": hh}
    c.update(kw); return c
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]

# ---------------------------------------------------------------- effects, dressing, crowds
def MIST(op=0.3, area=(-30, -60, 30, 14), layers=4, h=5): return {"type": "mist", "area": list(area), "layers": layers, "height": h, "color": "#c8ccd4", "opacity": op}
def OBJ(*items): return {"type": "objects", "items": [dict(i) for i in items]}
def CAR(kind, x0, x1, z, f1=60, color=None, lights=False, f0=0):
    it = {"kind": kind, "pos": [x0, 0, z], "keys": [{"f": f0, "pos": [x0, z]}, {"f": f1, "pos": [x1, z]}], "lights": lights}
    if color: it["color"] = color
    return it
def PARK_CAR(kind, x, z, yaw=90, color=None, lights=False): return {"kind": kind, "pos": [x, 0, z], "yaw": yaw, "lights": lights, **({"color": color} if color else {})}
PASTRY = OBJ({"kind": "table", "pos": [5.5, 0, -1.2], "color": "#8a5a3a", "color2": "#e84a6a"}, {"kind": "donut", "pos": [3.4, 2.85, -1.4]}, {"kind": "cake", "pos": [5.2, 2.85, -1.2]},
             {"kind": "cupcake", "pos": [6.8, 2.85, -0.8]}, {"kind": "pancakes", "pos": [7.8, 2.85, -1.6]}, {"kind": "milkshake", "pos": [4.3, 2.85, -0.6]})
def crowd(area, n, facing=0, mood="calm", seed=1, **kw): return {"palette": "town", "count": n, "area": list(area), "facing": facing, "mood": mood, "seed": seed, **kw}
def FAR_WALKERS(seed=1, mood="calm"): return [crowd([-34, -26, 34, -21.5], 16, 0, mood, seed, walk=0.6, walkDir=90, bothWays=True)]
def STREET_CARS(f1=90, night=False):
    return OBJ(CAR("taxi", -40, 40, -8, f1, lights=night), CAR("hatchback", 36, -36, -14, f1, lights=night), PARK_CAR("sedan", -18, -6.5, 90, "#3a6ac8", night), PARK_CAR("van", 20, -6.6, -90, None, night))

# ---------------------------------------------------------------- the shot writer
AMBIENCE = {"street": ("city_traffic", -16), "streetG": ("city_traffic", -18), "streetN": ("city_traffic", -20), "beach": ("waves", -12), "beachG": ("waves", -12),
            "forest": ("forest_birds", -10), "fog": ("forest_birds", -22)}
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
    amb = AMBIENCE.get(scene)                          # the world's sound under every shot of a place
    if amb: sx.append({"type": amb[0], "at": 0, "dur": "shot", "gain": amb[1]})
    if sx: s["sfx"] = sx
    s.update(over)
    if touch: TOUCH[s["id"]] = touch
    shots.append(s); CUES.append(cue)
    return s
def D(cue):
    """frames in the shot that starts on word `cue` (to the next cue in NEXT)"""
    i = NEXT.index(cue); return (fr(NEXT[i + 1]) if i + 1 < len(NEXT) else round(WT[-1]["end"] * 30) + 32) - fr(cue)
NEXT = [0, 8, 13, 20, 26, 31, 38, 46, 49, 54, 59, 65, 71, 79, 85, 89, 93, 98, 103, 110, 116, 118, 122, 125, 129, 136, 137, 144, 145, 152, 155,
        161, 165, 172, 178, 182, 184, 190, 195, 201, 205, 207, 209, 215, 220, 226, 231, 237, 245]

# ================================================================ 1. the world (0-53): bikes that ride themselves
d = D(0)   # hook: a riderless bike rolls past the narrator, both coming at the camera
S("hook", 0, "street", [RIDE("me", -1.5, -9, -1.5, 3, d + 10, face="happyArcs", faces=[(4, "grin")])],
  low(-1, 2, side=2.2, dist=9, h=1.2, ty=4.0, push=0.18), vfx=[OBJ({"kind": "cruiser", "pos": [4.5, 0, -16], "color": "#f2c42a", "keys": [{"f": 0, "pos": [4.5, -16]}, {"f": d + 10, "pos": [4.5, 6]}]}), STREET_CARS()],
  crowds=FAR_WALKERS(1), sfx=[{"type": "bike_bell", "at": 2, "gain": -4}])
d = D(8)   # everywhere: kids and grown-ups riding both ways, one bike with no rider at all
S("anywhere", 8, "street", [RIDE("k0", -22, 3, 14, 3, d + 30, bg=(0, "calm", d)), RIDE("k3", 22, 9, -10, 9, d + 25, bg=(3, "calm", d)), RIDE("bookworm", -30, 15, 4, 15, d + 30, face="dotSmile")],
  wide(-2, 7, side=3, dist=17, h=6, ty=3.2, push=0.2, whip=-6), vfx=[OBJ({"kind": "bmx", "pos": [26, 0, -1], "keys": [{"f": 0, "pos": [26, -1]}, {"f": d + 20, "pos": [-8, -1]}]}), STREET_CARS()], crowds=FAR_WALKERS(2))
d = D(13)  # mine: around the block, from straight above
S("block", 13, "street", [RIDE("me", -6, 2, 6, 2, d, face="deadpan", faces=[(16, "blank")]), PARKED("k1", -14, 8, 30, bg=(1, "calm", d)), PARKED("k4", 13, 9, -30, bg=(4, "calm", d))],
  cam([0, 0, 3], [0.01, 17, 3.5], push=0.25, fov=50, hh=0.15), vfx=[STREET_CARS()], pop=15)
d = D(20)  # Grandpa's bike takes him: no hands, reading the paper... coasting with his arms down
GP = RIDE("grandpa", -16, 1, -4, 1, d + 6, hold=d + 40, ride={"pedal": False}, face="dotSmile", faces=[(24, "happyArcs")], clips=[("noHands", -1)])
S("grandpa", 20, "street", [GP], TRK(GP, d, side=3, dist=11), vfx=[PASTRY, STREET_CARS()], crowds=FAR_WALKERS(3))
S("bakery", 26, "street", [PARKED("grandpa", -4, 1, 90, face="starstruck", faces=[(28, "grin")], clips=[("noHands", -1)])],
  cam([2.5, 3.6, -0.5], [-1.5, 4.6, 8], push=0.12, fov=44), vfx=[PASTRY], pop=27, cine={"dof": {"target": [5, 3, -1], "aperture": 0.0018}})
d = D(31)  # bookworm bikes go straight to the library: riding up the reading-room runner
S("library", 31, "library", [RIDE("bookworm", 0, -12, 0, 1, d, hold=d + 30, face="happyArcs", faces=[(35, "starstruck")]),
                             A("k6", -9, 5, 30, bg=(6, "calm", d), clips=[("presentPlate", -1)], item={"kind": "sandwich"}), A("k9", 9.5, 5.5, -40, bg=(9, "calm", d))],
  cam([0, 3.5, -3], [3, 4.4, 13], push=0.25, whip=6), pop=36)
JB = RIDE("jax", -12, 2, 2, 2, D(38) + 10, face="cheeky", faces=[(42, "smug")])
S("beach", 38, "beach", [JB], TRK(JB, D(38), side=2, dist=10, h=1.2, ty=4.2), vfx=[OBJ({"kind": "iceCreamTruck", "pos": [14, 0, -10], "yaw": -70})],
  crowds=[crowd([-18, -16, -6, -10], 5, 20, "calm", 4), crowd([8, -18, 20, -12], 5, -20, "calm", 5)], sfx=[{"type": "transition", "at": 0}])
JC = RIDE("jax", 12, 2, -4, 2, D(46) + 8, face="smug")
S("city", 46, "street", [JC], TRK(JC, D(46), side=-3, dist=11),
  vfx=[OBJ(CAR("sportsCar", 40, -40, -8, 40, "#d8202a"), PARK_CAR("police", -16, -6.5)), STREET_CARS()], crowds=FAR_WALKERS(6))
MTN = {"type": "props", "items": [{"shape": "box", "size": [16, 6, 14], "pos": [0, 3, -4], "color": "#7a7a80"}, {"shape": "box", "size": [11, 5, 10], "pos": [0.5, 8.5, -4.5], "color": "#8a8a90"},
                                  {"shape": "box", "size": [7, 2.2, 7], "pos": [0, 12.1, -4], "color": "#9a9aa2"}, {"shape": "box", "size": [7.4, 0.6, 7.4], "pos": [0, 13.4, -4], "color": "#f2f4f8"}]}
S("mountain", 49, "forest", [PARKED("jax", 0, -4, 20, face="proud", faces=[(51, "smug")], lift=[{"f": 0, "y": 13.7}], clips=[("armsUp", 9)])],
  cam([0, 15.5, -4], [3, 5, 11], push=0.2, fov=46), vfx=[MTN], pop=52)

# ================================================================ 2. the clue, the rule, the cost, the keepsake (54-109)
S("weird", 54, "street", [PARKED("grandpa", 0, 0, 10, face="suspicious", faces=[(57, "thinking")])], close(0, 0, side=1.0, dist=7.6, push=0.1, ty=4.85), vfx=[STREET_CARS()],
  cine={"dof": {"target": 0, "aperture": 0.0022}}, sfx=[{"type": "riser", "word": 59, "lead": 1.84}])
GD = RIDE("grandpa", -10, 1, -2, 1, D(59) + 10, face="neutralTalk", faces=[(63, "dotSmile")], talk=[[L(59, 62), L(59, 64) + 12]])
S("dentist", 59, "street", [GD], TRK(GD, D(59), side=2.5, dist=10, h=4.6, ty=4.0), vfx=[STREET_CARS()], crowds=FAR_WALKERS(7))
S("again", 65, "street", [PARKED("grandpa", -4, 1, 90, face="blank", faces=[(68, "deadpan")], clips=[("presentPlate", 67)], item={"kind": "donut"})],
  cam([0, 3.8, -0.5], [-6, 4.6, 7], push=0.12, fov=44, whip=-5), vfx=[PASTRY], pop=69)
d = D(71)  # Mom at the corner: arm out, the stop sign of mothers
S("mom", 71, "street", [A("mom", 3.5, -1, -40, "angryFrown", faces=[(75, "suspicious")], clips=[("reachForward", 74)]), PARKED("me", -5, 1, 60, face="mouthSmall", faces=[(77, "pout")])],
  med(-0.5, 0, side=-2, dist=13, ty=4.0), vfx=[STREET_CARS()], crowds=FAR_WALKERS(8), pop=76)
d = D(79)
MB = RIDE("me", 10, 2, -10, 2, d, face="dotSmile", faces=[(82, "happyArcs")])
S("aroundblock", 79, "street", [MB, PARKED("k5", -16, 9, 40, bg=(5, "calm", d)), A("k10", 15, 10, -30, bg=(10, "calm", d))],
  TRK(MB, d, side=-2, dist=12), vfx=[STREET_CARS()], crowds=FAR_WALKERS(9))
d = D(85)  # 2,000 times: the same corner, the same hydrant, a fast ride past a still camera at dusk
S("2000", 85, "street", [RIDE("me", -26, 3, 26, 3, d, face="deadpan")], wide(0, 2, side=0, dist=20, h=4, ty=3, push=0.05, hh=0),
  vfx=[STREET_CARS(d)], sfx=[{"type": "clock_tick", "at": 0, "gain": -4}, {"type": "whoosh_quick", "at": 10}])
d = D(89)  # classroom: Jax points
CLASS_BG = lambda mood, d, xs=((-5.5, -4), (5.5, -4), (-4.5, 2.5), (5, 3)), ks=(0, 3, 6, 10): [A(f"k{k}", x, z, 0, bg=(k, mood, d)) for (x, z), k in zip(xs, ks)]
S("jax", 89, "class", [A("jax", 1.5, -6, -15, "cheeky", faces=[(91, "laugh")], clips=[("castForward", 90)], talk=[[L(89, 90), L(89, 92) + 6]]), A("me", -3, 3, 160, "gloomy")] + CLASS_BG("laugh", d, ((-6, -8), (6, -8)), (0, 3)),
  cam([0.5, 4.6, -6], [-2.8, 5.4, 4.5], push=0.1, fov=44), cine={"dof": {"target": 0, "aperture": 0.0022}}, pop=92, sfx=[{"type": "kids_laugh", "word": 92, "gain": -10}])
d = D(93)
S("everyone", 93, "class", [A("me", 0, 4, 0, "gloomy", faces=[(96, "holdingTears")], faceFx=[{"type": "gloom", "f": 6}])] + CLASS_BG("laugh", d, ((-5.5, -5), (5.5, -5), (-3.3, -10.5), (3.3, -10.5), (0, -6)), (0, 3, 6, 10, 2)) + [A("jax", -5.5, -0.5, 20, "laugh")],
  med(0, -1, side=0, dist=16, h=5.5, ty=4.2, push=0.25), crowds=[], sfx=[{"type": "kids_laugh", "at": 0, "gain": -8}])
LIV = lambda: [A("grandpa", -3.0, -1, 30, "dotSmile", item={"kind": "milkshake", "color": "#8a5a3a"}, clips=[("presentPlate", -1)]), A("me", 3.8, 0.5, -40, "happyArcs")]
S("always", 98, "living", LIV(), med(0.4, -0.5, side=-2, dist=12.5, ty=4.0), sfx=[{"type": "transition", "at": 0}])
S("quote", 103, "living", [A("grandpa", -2.6, -1, 30, "eyesClosedTalk", faces=[(107, "wink"), (109, "dotSmile")], item={"kind": "milkshake", "color": "#8a5a3a"}, clips=[("presentPlate", -1)], talk=[[0, L(103, 109) + 10]])],
  close(-2.6, -1, side=2.2, dist=7.6, push=0.08), cine={"dof": {"target": 0, "aperture": 0.0024}})

# ================================================================ 3. the trip and the fog (110-160)
d = D(110)  # the class rides into the forest in a line, Miss Pell in front
LINE = lambda d, z0=-14, z1=10, ks=(): [RIDE("pell", 0, z0, 0, z1, d + 10, face="bigHappy")] + [RIDE(f"k{k}", (1 - 2 * (n % 2)) * 3.4, z0 - 8.5 * (n + 1), (1 - 2 * (n % 2)) * 3.4, z1 - 8.5 * (n + 1), d + 10, bg=(k, "calm", d)) for n, k in enumerate(ks)]
S("trip", 110, "forest", LINE(d, ks=(0, 2, 4)), cam([0, 3.5, -4], [5, 3.2, 16], push=0.2, whip=7, fov=50), sfx=[{"type": "transition", "at": 0}])
S("forest", 116, "forest", [RIDE("me", 0, -8, 0, 4, D(116) + 6, face="happyArcs"), RIDE("twin1", -3.4, -24, -3.4, -10, D(116) + 6, face="grin"), RIDE("twin2", 3.4, -26, 3.4, -12, D(116) + 6, face="dotSmile")],
  low(0, -1, side=2.4, dist=10.5, h=1.4, ty=4.2, push=0.15))
d = D(118)  # the fog rolls in: the forest greys out around a stopped class
STOPPED = lambda mood, d, extra=(): [PARKED("pell", 0, -2, 0, face="worried"), PARKED("me", -6, 6, 15, face="worried"), PARKED("jax", 6.5, 6, -15, face="nervous"),
                                    PARKED("k2", -6.5, -9, 10, bg=(2, mood, d)), PARKED("k4", 6.5, -9.5, -10, bg=(4, mood, d))] + list(extra)
S("fog", 118, "fog", STOPPED("worried", d), wide(0, -2, side=5, dist=26, h=9, ty=3, push=0.18), vfx=[MIST(0.24)], sfx=[{"type": "riser_fear", "word": 129, "lead": 7.15, "gain": -6}])
S("yelled", 122, "fog", [PARKED("pell", 0, -2, 0, face="shocked", faces=[(124, "angryTalk")], talk=[[L(122, 124), D(122)]], talkStyle="shout")],
  close(0, -2, side=1.2, dist=7.7, push=0.1), vfx=[MIST(0.26)], cine={"dof": {"target": 0, "aperture": 0.0024}})
S("takeushome", 125, "fog", [PARKED("pell", 0, -2, 0, face="angryTalk", clips=[("pointUp", 125)], talk=[[0, L(125, 128) + 10]], talkStyle="shout")] + STOPPED("worried", D(125))[1:],
  low(0, -2, side=-3, dist=12, h=1.3, ty=5.5), vfx=[MIST(0.3)])
d = D(129)  # her bike takes her: off into the fog at speed
S("herbike", 129, "fog", [RIDE("pell", 0, -2, 0, -40, d, face="hollowShock", faces=[(132, "scream")], ride={"lean": 26})] + STOPPED("worried", d)[1:3],
  med(0, 0, side=3, dist=13, ty=3.8, push=0.12), vfx=[MIST(0.3)], sfx=[{"type": "whoosh_air", "at": 4}])
d = D(136)  # Honk! Miss Pell rides out into city traffic at dusk
S("honk", 136, "streetN", [RIDE("pell", -8, -11, 0, -11, 12, hold=d + 20, face="scream", faces=[(136, "hollowShock")])],
  cam([1, 3.4, -11], [7, 4.4, 3], push=0.15, fov=52, shake=IMPACT(2, 0.8)), vfx=[OBJ(CAR("taxi", 24, 7.5, -11, 14, lights=True), PARK_CAR("van", 20, -6.6, -90, None, True))],
  crowds=FAR_WALKERS(10, "worried"), sfx=[{"type": "car_horn", "at": 0}, {"type": "car_horn", "at": 9, "gain": -3}])
d = D(137)
S("jaxbike", 137, "fog", [RIDE("jax", 6.5, 6, 30, -40, d, face="hollowShock", faces=[(140, "scream")], ride={"lean": 28})] + [STOPPED("worried", d)[1]],
  med(3, 2, side=-3, dist=12, ty=3.8, whip=5), vfx=[MIST(0.3)])
d = D(144)  # Splash: Jax sits in the sea, the BMX beside him
S("splash", 144, "beachG", [A("jax", 0, -25, 0, "hollowShock", faces=[(144, "crying")], clips=[("sitFloor", -1)], lift=[{"f": 0, "y": -0.6}], faceFx=[{"type": "stream", "f": 8}])],
  cam([0, 3, -25], [3, 4.5, -13], push=0.15, shake=IMPACT(0, 0.9)), vfx=[OBJ({"kind": "bmx", "pos": [4.2, -0.4, -24], "yaw": 70, "color": "#e8742a"}),
  {"type": "steam", "pos": [0, 0.5, -25], "count": 10, "spread": 4, "rise": 3, "size": 4, "period": 50, "color": "#e8f2f8"}], sfx=[{"type": "splash", "at": 0}])
d = D(145)
S("twins", 145, "libraryN", [PARKED("twin1", -3.4, -2, 8, face="surprised", faces=[(149, "awkward")]), PARKED("twin2", 3.4, -2, -8, face="thinking", faces=[(150, "sweatSmile")])],
  med(0, -2, side=2, dist=19, ty=3.8, h=5, whip=-3, fov=50), sfx=[{"type": "transition", "at": 0}])
CLOSED = {"type": "props", "items": [{"shape": "box", "size": [3.2, 1.2, 0.1], "pos": [0, 6.2, -7], "color": "#c8343a"}]}
S("closed", 152, "libraryN", [PARKED("twin1", -3.4, -2, 8, face="gloomy", faceFx=[{"type": "gloom", "f": 4}]), PARKED("twin2", 3.4, -2, -8, face="pout")],
  med(0, -2, side=0.5, dist=17, ty=4.0, h=4.8, push=0.15, fov=48), sfx=[{"type": "click", "word": 153}], cine={"exposure": 0.8})
d = D(155)  # every bike knew too many places: riderless bikes scatter into the fog
SCATTER = OBJ(*[{"kind": k, "pos": [x0, 0, z0], "color": c, "keys": [{"f": 0, "pos": [x0, z0]}, {"f": d, "pos": [x1, z1]}]} for k, c, x0, z0, x1, z1 in
                (("bike", "#2a8ae8", -2, -4, -30, -30), ("bmx", "#f2c42a", 2, -4, 30, -26), ("cruiser", "#7ad8c8", 0, -6, 4, -60), ("bike", "#c84ac8", -4, -2, -34, 6), ("bike", "#3a6a3a", 4, -2, 34, 10))])
S("toomany", 155, "fog", [PARKED("me", 0, 6, 0, face="worried", faces=[(158, "thinking")]), A("k2", -7, 9, 20, bg=(2, "worried", d)), A("k5", 7, 9.5, -20, bg=(5, "worried", d)), A("k7", -4, 15, 10, bg=(7, "worried", d))],
  cam([0, 3, -4], [0, 16, 22], push=0.12, fov=50), vfx=[SCATTER, MIST(0.26)], sfx=[{"type": "whoosh_air", "at": 2}, {"type": "whoosh_short", "at": 14}])

# ================================================================ 4. the reframe and the ride home (161-219)
S("understood", 161, "fog", [PARKED("me", 0, 0, 0, face="blank", faces=[(163, "thinking"), (164, "surprised")])], close(0, 0, side=-0.8, dist=7.2, push=0.12), vfx=[MIST(0.24)],
  cine={"dof": {"target": 0, "aperture": 0.0026}}, pop=164)
S("knowsbest", 165, "living", [A("grandpa", -2.6, -1, 30, "eyesClosedTalk", faces=[(169, "wink")], item={"kind": "milkshake", "color": "#8a5a3a"}, clips=[("presentPlate", -1)])],
  close(-2.6, -1, side=-1.5, dist=7.6, push=0.1), cine={"dof": {"target": 0, "aperture": 0.0024}, "saturation": 0.7}, sfx=[{"type": "camera_shutter", "at": 0, "gain": -4}])
S("onlyone", 172, "fog", [PARKED("me", 0, 0, 0, face="thinking", faces=[(175, "determined")], look=[0, 0.04])], low(0.5, 1.5, side=2.2, dist=6.5, h=1.0, ty=2.6, push=0.1), vfx=[MIST(0.24)])
S("bike", 178, "fog", [PARKED("me", 0, 0, 0, face="determined", faces=[(181, "angryTalk")], talk=[[0, L(178, 179)], [L(178, 181), L(178, 181) + 8]])], close(0, 0, side=1.0, dist=7.0, push=0.25, ty=4.7), vfx=[MIST(0.3)], cine={"dof": {"target": 0, "aperture": 0.0026}})
S("dingding", 182, "fog", [RIDE("me", 0, 0, 0, -14, D(182) + 6, face="determined", faces=[(183, "grin")])], low(0, 2, side=-2.5, dist=8, h=1.0, ty=3.0, push=0.15, shake=IMPACT(0, 0.4)),
  vfx=[MIST(0.24)], sfx=[{"type": "bike_bell", "at": 0}, {"type": "bike_bell", "word": 183}])
d = D(184)  # through the fog, fast, the camera racing alongside
TF = RIDE("me", 0, 16, 0, -40, d, face="determined", ride={"lean": 28})
S("throughfog", 184, "fog", [TF] + [A(f"k{k}", x, z, 0, bg=(k, "worried", d)) for k, x, z in ((7, -8, 6), (11, 8, -4))],
  TRK(TF, d, side=7.5, dist=6, h=3.8, ty=3.6, lead=0.1, fov=52, hh=0.5), vfx=[MIST(0.3)], sfx=[{"type": "whoosh_air", "at": 0}])
d = D(190)  # and stopped at my front door (night, warm windows)
S("door", 190, "streetN", [RIDE("me", -14, -21, -2, -21, 18, hold=d + 20, face="determined", faces=[(193, "starstruck")])],
  cam([-2, 3.6, -21], [7, 4.2, -14], push=0.15, fov=46), cine={"exposure": 0.85, "bloom": 0.25}, crowds=[], sfx=[{"type": "transition", "at": 0}, {"type": "pop_b", "word": 193}])
S("knewforest", 195, "streetN", [PARKED("me", -2, -21, 90, face="thinking", faces=[(199, "determined")], look=[0.03, 0])], close(-2, -21, side=4.5, dist=6.2, push=0.1),
  cine={"dof": {"target": 0, "aperture": 0.0024}, "exposure": 0.85, "bloom": 0.25}, pop=199)
S("back1", 201, "fog", [RIDE("me", 0, 0, 0, -20, D(201) + 4, face="determined")], cam([0, 3.5, -6], [-4, 3.6, 10], push=0.3, whip=-7), vfx=[MIST(0.3)])
FOLLOW = lambda who, d, mood="relief", z0=-18, z1=10: [RIDE("me", 0, z0, 0, z1, d + 6, face="grin")] + [RIDE(w, 0, z0 - 8.5 * (n + 1), 0, z1 - 8.5 * (n + 1), d + 6, **({"bg": (int(w[1:]), mood, d)} if w.startswith("k") else {"face": "bigHappy"})) for n, w in enumerate(who)]
S("back2", 205, "fog", FOLLOW(["k2"], D(205)), cam([0, 3.4, -2], [5.5, 3.0, 10], push=0.2, whip=6), vfx=[MIST(0.26)], sfx=[{"type": "bike_bell", "at": 3, "gain": -8}])
S("back3", 207, "fog", FOLLOW(["twin1", "twin2"], D(207)), cam([0, 3.4, -4], [-5.5, 3.0, 10], push=0.2, whip=-6), vfx=[MIST(0.26)], sfx=[{"type": "bike_bell", "at": 3, "gain": -8}])
d = D(209)  # thirty kids: the whole class home on the night street, every face different
HOMEKIDS = [PARKED(f"k{k}", x, z, yaw, bg=(k, "relief", d)) for k, x, z, yaw in ((0, -14, -1, 20), (1, -7.5, -2, 10), (2, 0, -1.5, 0), (3, 7.5, -2, -10), (4, 14, -1, -20),
                                                                             (5, -11, 7, 15), (6, -3.5, 7.5, 5), (8, 3.5, 7.5, -5), (9, 11, 7, -15))]
S("thirty", 209, "streetN", HOMEKIDS, wide(0, 2, side=4, dist=24, h=12, ty=3, push=0.22), crowds=[crowd([-26, -22, 26, -18], 18, 0, "relief", 13)],
  sfx=[{"type": "crowd_cheer", "at": 6, "gain": -10}], pop=212)
JD = RIDE("jax", 0, -10, 0, 2, D(215) + 8, face="embarrassed", faces=[(218, "awkward")], faceFx=[{"type": "sweat"}, {"type": "stream", "f": 10}])
S("dripping", 215, "fog", [JD], TRK(JD, D(215), side=2.6, dist=10, h=4.6, ty=4.2), vfx=[MIST(0.24)], sfx=[{"type": "drip", "word": 219}])

# ================================================================ 5. Mom, the map, the coda (220-247)
S("mom2", 220, "streetN", [A("mom", 0, -1, 0, "worried", faces=[(223, "holdingTears"), (225, "proud")])], med(0, -1, side=-2, dist=12, ty=4.1), crowds=FAR_WALKERS(14, "relief"))
S("map", 226, "streetN", [A("mom", 3.2, -1.5, -55, "proud", faces=[(229, "dotSmile")], clips=[("handOver", 226)], item={"kind": "map", "scale": 1.3}), PARKED("me", -4.8, 1.5, 70, face="surprised", faces=[(229, "starstruck")])],
  cam([-0.8, 4.0, 0], [-1.5, 5.0, 16], push=0.15, fov=50), cine={"exposure": 0.85, "bloom": 0.25}, pop=228)
M31 = RIDE("me", -14, 2, 8, 2, D(231) + 8, face="bigHappy", faces=[(235, "grin")])
S("31places", 231, "beachG", [M31], TRK(M31, D(231), side=-2, dist=11),
  vfx=[OBJ({"kind": "iceCreamTruck", "pos": [16, 0, -10], "yaw": -70})], crowds=[crowd([-20, -16, -8, -10], 5, 20, "calm", 15)], sfx=[{"type": "transition", "at": 0}, {"type": "money", "word": 234, "gain": -6}])
d = D(237)
S("jaxarrives", 237, "streetG", [RIDE("jax", 18, 2, 5.8, 2, d - 6, hold=d + 10, face="awkward", faces=[(242, "grin")]), PARKED("me", -3.4, 2, 0, face="dotSmile")],
  med(1.5, 2, side=2.5, dist=19, ty=3.8, h=5, push=0.2, fov=50), crowds=FAR_WALKERS(16), sfx=[{"type": "bike_bell", "word": 241, "gain": -6}])
S("driveway", 245, "streetG", [PARKED("me", -3.4, 2, 0, face="smug", faces=[(246, "catSmile")]), PARKED("jax", 3.4, 2, 0, face="grin")],
  med(0, 2, side=0.4, dist=17, ty=4.0, h=4.8, push=0.15, fov=48), cine={"dof": {"target": 0, "aperture": 0.0016}}, pop=246)

# ---------------------------------------------------------------- re-cut (2026-12-04, zaiyh): the Mirror template
# Faster read (scripts/speed_up_voice.py, words.json re-timed), Warrior SFX risers on the hook and every hype moment
# (lead = the clip's loudest point from sfx/warrior_risers/peaks.json, so the peak lands on the cue word), a louder hook
# riser with a small shake, kid "hi" and "yeah!" reactions, and small pop-out punches (shake + pop) on big reveals.
SHOT = {sh["id"].split("_", 1)[1]: sh for sh in shots}
def add_sfx(name, *items): SHOT[name].setdefault("sfx", []).extend(items)
def punch(name, word, a=0.35, sound="pop_b"):
    sh = SHOT[name]; f = L(sh["cue"], word)
    sh["camera"].setdefault("shake", []).extend(IMPACT(f, a)); add_sfx(name, {"type": sound, "word": word})
for sh in shots:                                       # the old synthesized risers make way for the Warrior ones
    if "sfx" in sh: sh["sfx"] = [x for x in sh["sfx"] if x["type"] not in ("riser", "riser_fear")]
WR = "warrior_risers/"
add_sfx("hook", {"type": WR + "riser_05", "at": 0, "gain": 10},                       # the hook: peaks 1.4 s in
        {"type": WR + "riser_04", "word": 54, "lead": 2.09, "gain": 6},               # "But here's the weird part."
        {"type": WR + "riser_10", "word": 118, "lead": 2.0, "gain": 6},               # "The fog rolled in."
        {"type": WR + "riser_02", "word": 125, "lead": 0.73, "gain": 6},              # "Bikes, take us home!"
        {"type": WR + "riser_11", "word": 164, "lead": 0.83, "gain": 5},              # "That's when I understood."
        {"type": WR + "riser_08", "word": 181, "lead": 1.74, "gain": 6},              # "Home."
        {"type": WR + "riser_15", "word": 182, "lead": 0.61, "gain": 6},              # "Ding ding." - the hype peak
        {"type": WR + "riser_13", "word": 209, "lead": 2.67, "gain": 5},              # "Thirty kids"
        {"type": WR + "riser_09", "word": 246, "lead": 1.37, "gain": 4})              # "My driveway." - softer ending
SHOT["hook"]["camera"].setdefault("shake", []).extend(IMPACT(41, 0.3))                 # small shake on the hook riser's peak
add_sfx("dingding", {"type": "yeah_kid", "word": 183, "gain": -2})                     # Loopy: "Yeah!"
add_sfx("31places", {"type": "yeah_kid", "word": 235, "gain": -3})
add_sfx("jaxarrives", {"type": "whisper_hi", "word": 239, "gain": 7, "duck": 9})       # Jax, sheepish: "hi"
punch("mountain", 53); punch("door", 193, 0.3, "pop_c"); punch("map", 230, 0.3, "pop_soft_in"); punch("31places", 235, 0.35, "pop_c")

# ---------------------------------------------------------------- write
assert CUES == NEXT, [c for c in CUES if c not in NEXT] + [c for c in NEXT if c not in CUES]
story = {"audio": "audio/bikes.wav", "names": ["Grandpa", "Jax", "Loopy", "Miss", "Pell", "Mom"], "sfx": ["Honk!", "Splash.", "Ding", "ding."], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"))
print(f"wrote story.json: {len(shots)} shots; touching allowed in {len(TOUCH)}")
