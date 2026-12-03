"""Writes story.json for "umbrella" (Your Umbrella Picks You). One line per shot, with the word it starts on.
usage (studio folder): python3 projects/umbrella/make_story.py && npx tsx scripts/build-video.ts projects/umbrella

Engine pieces added for this video: actor prop "umbrella" {size, color, color2, trim, shaft, open, flip, lean},
actor `lift` [{f, y}] and `roll`, effects "wind" and "skyUmbrellas", clips holdUmbrella / holdTiny / hangOn /
hangBoth / pullDown / braceWind. Colour journey: blue day -> slate storm -> golden hour after the storm.
Touching is allowed only where the script needs it (TOUCH below): the boot grabs, the chain and the heap.
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
shots = []
TOUCH = []          # shot ids where the script makes characters touch

# ---------------------------------------------------------------- looks
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.4, "cloudScale": 1.3, "cloudSeed": 5}
DAY = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004},
       "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95}, "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}},
       "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.4, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.02, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0.15}}}
STORM_SKY = {"top": "#3a4658", "horizon": "#8a96a8", "gradientHeight": 0.55, "haze": "#9aa4b2", "hazeHeight": 0.08, "cloudLight": "#b8c0cc", "cloudDark": "#4a5262", "cloudCover": 0.85, "cloudScale": 1.1, "cloudSeed": 9}
STORM = {"sky": STORM_SKY, "fog": {"color": "#8e98a8", "density": 0.006},
         "lights": {"hemi": {"sky": "#b8c4d8", "ground": "#5a5650", "intensity": 1.25}, "key": {"color": "#dfe8ff", "intensity": 2.2, "from": [0.4, 0.7, 0.6], "shadow": True}},
         "post": {"toneMapping": "none", "exposure": 0.96, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.94}, "ao": {"radius": 1.4, "intensity": 1.1}, "grade": {"saturation": 0.92, "contrast": 1.08, "lift": [0, 0.01, 0.02], "gain": [0.96, 0.99, 1.05], "gamma": 1, "vignette": 0.3}}}
HOME_L = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.4}, "key": {"color": "#ffe6c0", "intensity": 2.2, "from": [0.5, 0.6, 0.7], "shadow": True}}}

KITCHEN = {"chairs": [], "table": None}
SCENES = {
    "street": dict(set="fireStreet", setParams={"flames": False, "houses": {"lit": 0.15}}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [2, 0, -8], "extent": 40}),
    "plaza":  dict(set="tabletPlaza", look="DAY_COOL", lookOverrides={"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004}, "lights": DAY["lights"], "post": DAY["post"]}, shadow={"focus": [0, 0, -4], "extent": 34}),
    "home":   dict(set="kitchen", setParams=KITCHEN, look="INTERIOR_NEUTRAL", lookOverrides=HOME_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "aerial": dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={"sky": STORM_SKY, "fog": {"color": "#8e98a8", "density": 0.0014}, "lights": STORM["lights"], "post": STORM["post"]}, shadow={"focus": [0, 0, -600], "extent": 700}),
    "storm":  dict(set="fireStreet", setParams={"flames": False, "houses": {"lit": 0.5}}, look="DAY_SUN", lookOverrides=STORM, shadow={"focus": [2, 0, -8], "extent": 40}),
    # golden hour with the low sun in front of the faces (the look's own key comes from behind and left faces dark)
    "gold":   dict(set="fireStreet", setParams={"flames": False, "houses": {"lit": 0.3}}, look="GOLDEN_HOUR", shadow={"focus": [2, 0, -8], "extent": 40},
                   lookOverrides={"lights": {"hemi": {"sky": "#a8a8d8", "ground": "#6a4a38", "intensity": 1.15}, "key": {"color": "#ffb878", "intensity": 3.4, "from": [-0.75, 0.32, 0.58], "shadow": True}}}),
}

# ---------------------------------------------------------------- umbrellas (canopy radius in studs)
U = {
    "teacup": {"size": 0.55, "color": "#f2a0b8", "color2": "#f2efe8", "shaft": 1.3},
    "bo":     {"size": 4.2, "color": "#e8742a", "color2": "#24305e", "trim": "#f2efe8"},
    "tent":   {"size": 3.6, "color": "#d8343a", "color2": "#f2efe8"},
    "normal": {"size": 2.0, "color": "#3a5ab8"},
    "gran":   {"size": 2.2, "color": "#6a3a5a", "color2": "#8a5a7a"},
    "baker":  {"size": 2.6, "color": "#e8dcc0", "color2": "#b8903a"},
    "guard":  {"size": 2.8, "color": "#7a1c24", "color2": "#e8b830"},
}
HOLD = {"teacup": "holdTiny"}

# ---------------------------------------------------------------- actors
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), umb=None, **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    cl = list(clips)
    if umb:
        a["prop"] = "umbrella"; a["umbrella"] = {**U[umb], **kw.pop("u", {})}
        if not any(c[0] in ("hangOn", "pullDown", "hangBoth") for c in cl): cl = [(HOLD.get(umb, "holdUmbrella"), -10)] + cl
    if cl: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in cl]
    a.update(kw); return a
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown", "hollowShock": "scream", "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan", "mouthSmall": "blank", "eyesClosedTalk": "dotSmile"}

# ---------------------------------------------------------------- camera
def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, rise=0, roll=None, hh=0.3, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.08) if near else push) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.6 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t, "ease": "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    if roll: c["roll"] = roll
    if hh: c["handheld"] = {"ampDeg": hh}
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.4, dist=8.0, h=4.8, ty=4.6, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=6, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def low(x, z, side=2.5, dist=10, h=1.2, ty=6.5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
IMPACT = lambda f=0, a=0.6: [{"f0": f, "f1": f + 10, "ampDeg": [a, a], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=50, a=0.4: [{"f0": f, "f1": f + n, "ampDeg": [0.05, a], "mode": "alt", "bursts": 2}]
GUST = lambda f=0, n=90, a=0.25: [{"f0": f, "f1": f + n, "ampDeg": [a, a * 0.6], "mode": "random"}]

# ---------------------------------------------------------------- effects, dressing, crowds
def RAIN(n=1200, op=0.28, slant=0): return {"type": "rain", "count": n, "opacity": op, "width": 0.022}
def WIND(dir_=(1, 0), speed=1.6, n=90, leaves=40, op=0.32, centre=(0, 6, -4)): return {"type": "wind", "dir": list(dir_), "speed": speed, "streaks": n, "leaves": leaves, "opacity": op, "centre": list(centre)}
def SKY(n=14, centre=(0, 24, -30), box=(70, 16, 30), people=True, drift=(0.06, 0), sizes=(1.6, 3.6), scale=1): return {"type": "skyUmbrellas", "count": n, "centre": list(centre), "box": list(box), "people": people, "drift": list(drift), "sizes": list(sizes), "scale": scale}
def DRESS(*items): return {"type": "dress", "items": [dict(i) for i in items]}
STREET_DRESS = DRESS({"kind": "barrel", "pos": [-8.4, 0, -3]}, {"kind": "crates", "pos": [-8.6, 0, -9], "yaw": 15, "n": 3}, {"kind": "plant", "pos": [-8.6, 0, -15], "size": 1.3},
                     {"kind": "sack", "pos": [-8.2, 0, -5.4], "yaw": 30}, {"kind": "barrel", "pos": [-8.5, 0, -22], "h": 1.8, "r": 0.75}, {"kind": "bench", "pos": [12, 0, -14], "yaw": -90},
                     {"kind": "poster", "pos": [-16.9, 4.5, -7], "w": 1.8, "h": 2.4, "color": "#c8a070", "yaw": 90})
HOME_DRESS = DRESS({"kind": "shelf", "pos": [-9.5, 0, -10.4], "w": 4, "h": 6, "boards": 4}, {"kind": "shelf", "pos": [4.5, 0, -10.4], "w": 4, "h": 5.5, "boards": 4, "seed": 3},
                   {"kind": "rug", "pos": [-3, 0, -3], "w": 7, "d": 6, "color": "#7a3a4a", "border": "#d8b060"}, {"kind": "plant", "pos": [8, 0, -8], "size": 1.3},
                   {"kind": "candles", "pos": [4.5, 3.2, -10.2], "n": 3}, {"kind": "poster", "pos": [-1, 6.2, -10.9], "w": 2.0, "h": 2.6, "color": "#b89870"},
                   {"kind": "pot", "pos": [-12.5, 0, -6], "r": 0.8}, {"kind": "firewood", "pos": [10, 0, -5], "yaw": 70})
PLAZA_DRESS = DRESS({"kind": "crates", "pos": [-12, 0, -8], "yaw": 20, "n": 3}, {"kind": "barrel", "pos": [12, 0, -8]}, {"kind": "bench", "pos": [9, 0, -2], "yaw": -90},
                    {"kind": "plant", "pos": [-9, 0, -11], "size": 1.4})
DRESSES = {"street": STREET_DRESS, "storm": STREET_DRESS, "gold": STREET_DRESS, "home": HOME_DRESS, "plaza": PLAZA_DRESS}
def crowd(area, n, pal="town", facing=0, cheer=0.0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}
def TOWNSFOLK(seed=1, mood="calm", walk=0.4, near=True):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True)
    c = [crowd([-7, -60, 14, -18], 26, "town", 0, 0, seed, **w), crowd([-7, -120, 14, -62], 18, "town", 0, 0, seed + 3, **w)]
    if near: c.append(crowd([9, -14, 15, -6], 5, "town", -40, 0, seed + 5, mood=mood))
    return c
def KIDS(seed=1, mood="cheer", cheer=0.3, area=(-14, -22, 14, -12)): return [crowd(area, 22, "town", 0, cheer, seed, mood=mood)]

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    lst = POPS if kind == "pop" else WHOOSH; v = lst[_k[kind] % len(lst)]; _k[kind] += 1; return v
def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, dress=True, talk=(), touch=False, **over):
    for a in actors:                                   # faces must be alive: add a second expression on anyone left on one
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR: a["faces"].append({"f": 14 + 7 * (len(shots) % 3), "v": PAIR[a["faces"][0]["v"]]})
    if talk and actors: actors[0]["talk"] = list(talk) if talk is not True else True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    v = list(vfx) + ([DRESSES[scene]] if dress and scene in DRESSES else [])
    if v: s["vfx"] = v
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    if any(e["type"] == "rain" for e in v) and not any(x["type"].startswith("rain") for x in sx): sx.append({"type": "rain_heavy" if scene == "storm" else "rain_light", "at": 0, "dur": "shot", "gain": -4})
    if sx: s["sfx"] = sx
    s.update(over)
    if touch: TOUCH.append(s["id"])
    shots.append(s)
    return s
L = lambda i, j: fr(j) - fr(i)      # local frame of word j in a shot starting at word i

# ================================================================ 1. the hook and the world (0-47)
S("hook", 0, "street", [A("me", 1, -2, -8, "deadpan", faces=[(2, "blank")], umb="teacup"), A("bo", 6.5, -11, -20, "smug", umb="bo")],
  close(1, -2, side=0.6, dist=7.4, ty=4.5, h=4.6, push=0.06), vfx=[RAIN(1000, 0.22)],
  cine={"dof": {"target": 0, "aperture": 0.0022}}, crowds=TOWNSFOLK(1, near=False))
S("arrive", 3, "plaza", [A("brave", 0, -2, 0, "bigHappy", faces=[(5, "laugh")], clips=[("armsUp", 4)])],
  low(0, -2, side=2, dist=11, h=1.4, ty=7.5), vfx=[SKY(3, centre=(0, 16, -3), box=(8, 2, 3), people=False, drift=(0, -0.09, 0), sizes=(3.2, 3.6))],
  crowds=KIDS(2, cheer=0.4), pop=5, sfx=[{"type": "transition", "at": 0}])
S("birthday", 7, "home", [A("me", -5, -3, 25, "bigHappy", faces=[(11, "blank")]), A("grandma", 0.8, -3.5, -30, "dotSmile", clips=[("cheerLoop", 8)])],
  med(-3, -3.5, side=1.5, dist=13, ty=4.0), vfx=[{"type": "props", "items": [
      {"shape": "box", "pos": [-3, 1.3, 0.8], "size": [5, 0.3, 2.6], "color": "#a87a48"}, {"shape": "box", "pos": [-3, 0.6, 0.8], "size": [4.4, 1.2, 2.0], "color": "#7a5632"},
      {"shape": "cyl", "pos": [-3, 1.8, 0.8], "size": [0.8, 0.7], "color": "#f2e6d8"}, {"shape": "cyl", "pos": [-3, 2.2, 0.8], "size": [0.82, 0.1], "color": "#e86a8a"}]}], pop=9)
S("teacup", 11, "home", [A("me", -4, -3, 20, "blank", faces=[(15, "deadpan")], umb="teacup", u={"open": [{"f": 0, "v": 0}, {"f": 12, "v": 1}]})],
  close(-4, -3, side=-1.0, dist=7.8), pop=18, sfx=[{"type": "bell_pop", "word": 17}])
S("bigger", 19, "plaza", [A("shy", -6, -3, 15, "worried", umb="normal"), A("me", 0, -1.5, 0, "deadpan", umb="teacup"), A("brave", 6.5, -4, -15, "bigHappy", umb="tent")],
  cam([0, 5.2, -3], [0.5, 6.5, 22], push=0.2), crowds=KIDS(3, mood="calm", cheer=0), pop=22)
S("braver", 25, "plaza", [A("brave", 0, -3, 0, "smug", faces=[(26, "laugh")], umb="tent")], low(0, -3, side=-2, dist=10, h=1.0, ty=7), crowds=KIDS(4, cheer=0.3))
S("circus", 29, "street", [A("brave", 2, -6, -10, "bigHappy", umb="tent", u={"lean": [{"f": 0, "v": 0}, {"f": 30, "v": 4}]}), A("brave", -4, -14, 20, "laugh", umb="tent", u={"color": "#2a9a6a"})],
  med(0, -8, side=-3, dist=14, whip=-9), vfx=[RAIN(900, 0.2)], crowds=TOWNSFOLK(2), sfx=[{"type": "transition", "at": 0}])
S("shy", 36, "street", [A("shy", 3, -5, -10, "nervous", faces=[(39, "mouthSmall")], umb="normal", look=[0.03, 0.03])], med(3, -5, side=2.5, dist=11, whip=9), vfx=[RAIN(900, 0.2)], crowds=TOWNSFOLK(3))
S("gotthis", 41, "street", [A("me", 1, -4, 0, "deadpan", faces=[(42, "blank")], umb="teacup", u={"open": [{"f": 0, "v": 0.3}, {"f": 5, "v": 1}]})],
  med(1, -4, side=1.5, dist=12, push=0.22), vfx=[RAIN(1000, 0.22)], crowds=TOWNSFOLK(4), pop=43)
S("nose", 44, "street", [A("me", 1, -4, -5, "deadpan", faces=[(47, "mouthSmall")], umb="teacup", look=[0, -0.03])], close(1, -4, side=0.4, dist=6.8, ty=4.5, h=4.5, push=0.05),
  vfx=[RAIN(1300, 0.25)], cine={"dof": {"target": 0, "aperture": 0.0025}}, sfx=[{"type": "drip", "word": 46}])

# ================================================================ 2. the rule, the odd detail, the cost (48-104)
S("rule", 48, "plaza", [A("grandma", -3.5, 2, 20, "neutralTalk", faces=[(52, "angryFrown")], clips=[("pointUp", 50)])],
  wide(0, -6, side=4, dist=24, h=4.5, ty=7, push=0.2), crowds=KIDS(5, mood="calm", cheer=0, area=(-14, -24, 14, -16)), sfx=[{"type": "click", "word": 51}])
S("greatwind", 53, "aerial", [], {"fov": 47, "keys": [{"u": 0, "pos": [40, 180, 120], "target": [0, 0, -300]}, {"u": 1, "pos": [30, 160, 60], "target": [0, 0, -320], "ease": "linear"}], "shake": RUMBLE(10, 40, 0.15)},
  vfx=[WIND((1, 0), 4, 160, 0, 0.35, (0, 120, 40))], sfx=[{"type": "riser_fear", "at": 0, "gain": -6}])
S("bothhands", 58, "plaza", [A("guard", -2.5, -3, 10, "worried", faces=[(61, "grittedAngry")], umb="guard", clips=[("braceWind", 59)], u={"lean": [{"f": 0, "v": 0}, {"f": 20, "v": -10}, {"f": 40, "v": 6}]}),
                             A("shy", 3.5, -4.5, -10, "nervous", umb="normal", clips=[("braceWind", 60)])],
  med(0.5, -3.5, side=2, dist=13, push=0.22), vfx=[WIND((1, 0), 1.2, 60, 25, 0.25)], crowds=KIDS(6, mood="worried", cheer=0))
S("weird", 63, "plaza", [A("me", 0, -2, 0, "blank", faces=[(66, "deadpan")], umb="teacup", look=[0, 0])], close(0, -2, side=-1.2, dist=8.0), pop=66)
S("storm", 68, "storm", [A("shy", -3, -8, 15, "worried", umb="normal", clips=[("braceWind", -5)], u={"lean": [{"f": 0, "v": -14}, {"f": 10, "v": 12}, {"f": 20, "v": -16}, {"f": 30, "v": 10}]}),
                          A("brave", 4, -12, -10, "nervous", umb="tent", clips=[("braceWind", -5)], u={"lean": [{"f": 0, "v": 10}, {"f": 12, "v": -14}, {"f": 24, "v": 16}]})],
  wide(0, -10, side=3, dist=22, h=5, ty=5, shake=GUST(0, 40, 0.2)), vfx=[RAIN(2200, 0.32), WIND((1, 0.2), 1.6, 70, 30, 0.28)], crowds=TOWNSFOLK(5, mood="worried", walk=0.6), sfx=[{"type": "thunder", "at": 2, "gain": -6}])
S("nowobble", 71, "storm", [A("me", 1, -3, -5, "deadpan", faces=[(75, "smug")], umb="teacup", clips=[("braceWind", -5)])],
  close(1, -3, side=0.8, dist=7.2, ty=4.6, h=4.6, push=0.05), vfx=[RAIN(2200, 0.32), WIND((1, 0.2), 1.6, 70, 30, 0.28)], cine={"dof": {"target": 0, "aperture": 0.0025}}, pop=75)
S("biggest", 76, "street", [A("bo", 0, -4, 0, "smug", faces=[(79, "laugh")], umb="bo")], low(0, -4, side=3, dist=12, h=0.8, ty=8, whip=-9),
  crowds=TOWNSFOLK(6, mood="calm"), sfx=[{"type": "riser", "word": 79, "lead": 1.84}])
S("calls", 83, "street", [A("bo", 1.5, -6, 20, "smug", faces=[(86, "laugh")], umb="bo", talk=True), A("me", -4, 0, 160, "deadpan", umb="teacup")],
  cam([1.5, 4.6, -6], [-5.5, 5.2, 4.5], push=0.08, fov=42), cine={"dof": {"target": 0, "aperture": 0.0022}}, crowds=TOWNSFOLK(7, near=False))
S("everyone", 87, "plaza", [A("me", 0, 1, 0, "blank", faces=[(91, "deadpan")], umb="teacup")],
  med(0, 1, side=-2.5, dist=13, push=0.2), crowds=[crowd((-14, -14, 14, -4), 26, "town", 0, 0.6, 7, mood="cheer")], sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}], pop=91)
S("grandma", 92, "home", [A("grandma", -4, -4, 25, "dotSmile", faces=[(95, "eyesClosedTalk")], umb="gran", u={"open": 0}, look=[0.03, 0.02])],
  med(-4, -4, side=2.5, dist=11.5, push=0.2), sfx=[{"type": "transition", "at": 0}],
  lights=[{"kind": "spot", "pos": [-26, 17, -5.5], "target": [-6, 0, -3], "color": "#fff0d0", "intensity": 2200, "distance": 0, "angle": 12, "penumbra": 0.4, "gobo": "window"}])
S("catch", 97, "home", [A("grandma", -4, -4, 25, "neutralTalk", faces=[(103, "dotSmile")], talk=[97, 104], umb="gran", u={"open": 0})],
  close(-4, -4, side=1.2, dist=8.0), cine={"dof": {"target": 0, "aperture": 0.0022}},
  lights=[{"kind": "spot", "pos": [4, 7, 4], "target": [-4, 4.6, -4], "color": "#ffd2a0", "intensity": 140, "angle": 10, "penumbra": 0.8}])

# ================================================================ 3. the Great Wind (105-148)
S("came", 105, "storm", [], wide(0, -12, side=5, dist=30, h=2.0, ty=9, shake=RUMBLE(0, 40, 0.45)),
  vfx=[RAIN(2600, 0.34), WIND((1, 0.1), 2.4, 140, 60, 0.38, (0, 7, -10))], crowds=TOWNSFOLK(8, mood="panic", walk=0.7), sfx=[{"type": "thunder", "at": 0}, {"type": "transition", "at": 0}])
S("opened", 110, "storm", [A("bo", 0, -4, -5, "smug", faces=[(113, "laugh")], umb="bo", u={"open": [{"f": 0, "v": 0}, {"f": L(110, 113) + 8, "v": 1}]})],
  med(0, -4, side=2.5, dist=13, push=0.2), vfx=[RAIN(2000, 0.3), WIND((1, 0.1), 1.6, 70, 30, 0.28)], crowds=TOWNSFOLK(9, mood="worried"), sfx=[{"type": "whoosh_quick", "word": 113}])
S("whoosh", 115, "storm", [A("bo", 0, -4, -5, "hollowShock", umb="bo", u={"lean": [{"f": 0, "v": 0}, {"f": 8, "v": -22}]}, clips=[("hangOn", 2)],
                            lift=[{"f": 0, "y": 0}, {"f": 6, "y": 0.5}, {"f": 24, "y": 3.5}])],
  med(0, -4, side=2, dist=13, ty=5, push=0.1, shake=IMPACT(0, 0.8)), vfx=[RAIN(2400, 0.32), WIND((1, 0.1), 3.4, 160, 60, 0.45)], sfx=[{"type": "whoosh_air", "at": 0}])
S("uphewent", 116, "storm", [A("bo", 0, -4, -5, "scream", umb="bo", u={"lean": -15}, clips=[("hangOn", -10)], lift=[{"f": 0, "y": 3}, {"f": 40, "y": 13}])],
  cam([0, 9, -4], [3, 1.0, 9], push=0.0, rise=0, fov=55, to=[3, 1.0, 9]), vfx=[RAIN(2400, 0.3), WIND((1, 0.1), 2.6, 120, 40, 0.38, (0, 10, -4))])
S("rooftops", 119, "storm", [A("bo", -20, -10, 70, "scream", umb="bo", u={"lean": -15}, clips=[("hangOn", -10)], path=[{"f": 0, "pos": [-8, -10]}, {"f": 50, "pos": [-28, -10]}], lift=[{"f": 0, "y": 16}, {"f": 50, "y": 19}])],
  cam([-18, 14, -10], [4, 22, 14], push=0.1, fov=50), vfx=[WIND((-1, 0), 2.0, 120, 30, 0.35, (-12, 16, -10)), RAIN(1500, 0.25)], sfx=[{"type": "whoosh_short", "at": 2}])
# the chain: Bo up top; the baker's hands at Bo's boots; the guards' hands at the baker's boots
BO_Y, GAP = 8.0, 6.2
S("bakergrab", 122, "storm", [A("bo", 0, -5, 0, "scream", umb="bo", u={"lean": -12}, clips=[("hangOn", -10)], lift=[{"f": 0, "y": BO_Y}]),
                              A("baker", 0.2, -4.8, 0, "grittedAngry", faces=[(124, "hollowShock")], clips=[("hangBoth", -10)], lift=[{"f": 0, "y": BO_Y - GAP - 0.5}, {"f": L(122, 124) + 4, "y": BO_Y - GAP}])],
  cam([0, 6, -5], [3, 3, 11], push=0.15), vfx=[WIND((1, 0.1), 2.0, 90, 30, 0.3, (0, 8, -5)), RAIN(1800, 0.28)], touch=True, sfx=[{"type": "pop_c", "word": 124}])
S("upbaker", 127, "storm", [A("bo", 0, -5, 0, "scream", umb="bo", u={"lean": -12}, clips=[("hangOn", -10)], lift=[{"f": 0, "y": BO_Y}, {"f": 40, "y": BO_Y + 8}]),
                            A("baker", 0.2, -4.8, 0, "scream", clips=[("hangBoth", -10)], lift=[{"f": 0, "y": BO_Y - GAP}, {"f": 40, "y": BO_Y - GAP + 8}])],
  low(0, -5, side=2, dist=12, h=1.0, ty=9), vfx=[WIND((1, 0.1), 2.0, 90, 30, 0.3, (0, 10, -5)), RAIN(1800, 0.28)], crowds=TOWNSFOLK(10, mood="panic", near=False), touch=True)
S("guardsgrab", 131, "storm", [A("baker", 0.2, -4.8, 0, "scream", clips=[("hangBoth", -10)], lift=[{"f": 0, "y": 2 * GAP}]),
                               A("guard", -2.2, -4.6, 0, "grittedAngry", clips=[("hangBoth", -10)], lift=[{"f": 0, "y": GAP - 0.5}, {"f": L(131, 133) + 4, "y": GAP}]),
                               A("guard2", 2.4, -4.6, 0, "grittedAngry", faces=[(134, "hollowShock")], clips=[("hangBoth", -10)], lift=[{"f": 0, "y": GAP - 0.5}, {"f": L(131, 133) + 4, "y": GAP}])],
  cam([0, 9, -5], [3, 5, 13], push=0.15), vfx=[WIND((1, 0.1), 2.0, 90, 30, 0.3, (0, 9, -5)), RAIN(1800, 0.28)], touch=True, sfx=[{"type": "pop_b", "word": 133}])
S("upguards", 136, "storm", [A("bo", 0, -5, 0, "scream", umb="bo", u={"lean": -12}, clips=[("hangOn", -10)], lift=[{"f": 0, "y": 3 * GAP}, {"f": 40, "y": 3 * GAP + 10}]),
                             A("baker", 0.2, -4.8, 0, "scream", clips=[("hangBoth", -10)], lift=[{"f": 0, "y": 2 * GAP}, {"f": 40, "y": 2 * GAP + 10}]),
                             A("guard", -2.2, -4.6, 0, "scream", clips=[("hangBoth", -10)], lift=[{"f": 0, "y": GAP}, {"f": 40, "y": GAP + 10}]),
                             A("guard2", 2.4, -4.6, 0, "hollowShock", clips=[("hangBoth", -10)], lift=[{"f": 0, "y": GAP}, {"f": 40, "y": GAP + 10}])],
  cam([0, 14, -5], [4, 1.0, 16], push=0.1, fov=55), vfx=[WIND((1, 0.1), 2.0, 90, 30, 0.3, (0, 14, -5)), RAIN(1800, 0.28)], touch=True)
S("skyfull", 140, "storm", [A("shy", 6, -6, -20, "hollowShock", umb="normal", clips=[("hangOn", -10)], lift=[{"f": 0, "y": 9}, {"f": 80, "y": 14}], u={"lean": 10}),
                            A("brave", -7, -14, 15, "scream", umb="tent", clips=[("hangOn", -10)], lift=[{"f": 0, "y": 14}, {"f": 80, "y": 19}], u={"lean": -12})],
  cam([0, 16, -10], [3, 1.2, 18], push=0.12, fov=58, rise=1.5), vfx=[SKY(22, (0, 26, -30), (80, 18, 40)), WIND((1, 0.1), 2.2, 120, 40, 0.32, (0, 14, -10)), RAIN(1500, 0.25)],
  crowds=[], sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -8}, {"type": "riser_burst", "word": 148, "lead": 2.31}])

# ================================================================ 4. the reframe and the act (149-201)
S("down", 149, "storm", [A("me", 3, -6, 0, "blank", umb="teacup")], cam([3, 0, -6], [3.5, 34, 2], push=0.15, fov=45),
  vfx=[RAIN(2400, 0.3), WIND((1, 0.1), 1.8, 90, 50, 0.3), SKY(10, (0, 30, -6), (50, 6, 30), sizes=(1.4, 2.4))], sfx=[{"type": "transition", "at": 0}])
S("standing", 154, "storm", [A("me", 1, -3, -5, "deadpan", faces=[(158, "blank")], umb="teacup", clips=[("braceWind", -5)])],
  med(1, -3, side=-2, dist=12, push=0.22), vfx=[RAIN(2400, 0.3), WIND((1, 0.1), 2.0, 100, 50, 0.32)])
S("me", 160, "storm", [A("me", 1, -3, -5, "deadpan", umb="teacup", look=[0, 0])], close(1, -3, side=0, dist=6.8, ty=4.6, h=4.6, push=0.04),
  vfx=[RAIN(2400, 0.3), WIND((1, 0.1), 2.0, 80, 40, 0.3)], cine={"dof": {"target": 0, "aperture": 0.003}}, sfx=[{"type": "camera_shutter", "at": 0}])
S("didnt", 161, "storm", [A("me", 1, -3, -5, "blank", faces=[(165, "smug")], umb="teacup"), A("bo", -6, -18, 20, "scream", umb="bo", u={"lean": [{"f": 0, "v": -20}, {"f": 15, "v": 15}, {"f": 30, "v": -20}]}, clips=[("hangOn", -10)], lift=[{"f": 0, "y": 6}, {"f": 60, "y": 9}])],
  cam([0.2, 5.2, -3], [3, 5.4, 4.5], push=0.05, fov=40), vfx=[RAIN(2400, 0.3), WIND((1, 0.1), 2.0, 90, 40, 0.3)], cine={"dof": {"target": [0.2, 5.4, -2.4], "aperture": 0.003}})
S("memory", 166, "gold", [A("grandma", -1, -3, 10, "neutralTalk", faces=[(169, "dotSmile")], talk=[166, 169], umb="gran", u={"open": 0})],
  close(-1, -3, side=1.0, dist=8.0), cine={"dof": {"target": 0, "aperture": 0.0022}, "vignette": 0.7}, sfx=[{"type": "transition", "at": 0}])
S("understood", 170, "storm", [A("me", 1, -3, -5, "blank", faces=[(173, "bigHappy")], umb="teacup")], close(1, -3, side=-0.8, dist=7.4, push=0.06),
  vfx=[RAIN(2000, 0.28), WIND((1, 0.1), 2.0, 80, 40, 0.3)], cine={"dof": {"target": 0, "aperture": 0.0025}}, pop=173)
S("ran", 174, "storm", [A("me", 6, 4, None, "grittedAngry", umb="teacup", clips=[("runLeaning", -100)], path=[{"f": 0, "pos": [6, 4]}, {"f": L(174, 177), "pos": [0.6, -3.2]}])],
  cam([3, 4, 0], [9, 4.5, 10], to=[5, 4.5, 6], push=0), vfx=[RAIN(2000, 0.28), WIND((1, 0.1), 2.0, 80, 40, 0.3)], sfx=[{"type": "whoosh_quick", "word": 175}])
# the chain hangs low now: the lowest guard's boots at about 6.2, where the narrator's raised hands reach
CH = 6.2
def CHAIN(y0, keys=None, face="scream"):
    k = keys or [{"f": 0, "y": 0}]
    up = lambda base: [{"f": q["f"], "y": base + q["y"]} for q in k]
    return [A("bo", 0, -5, 0, face, umb="bo", u={"lean": -12}, clips=[("hangOn", -10)], lift=up(y0 + 2 * GAP)),
            A("baker", 0.2, -4.8, 0, face, clips=[("hangBoth", -10)], lift=up(y0 + GAP)),
            A("guard", -2.2, -4.6, 0, "grittedAngry", clips=[("hangBoth", -10)], lift=up(y0)),
            A("guard2", 2.4, -4.6, 0, "hollowShock", clips=[("hangBoth", -10)], lift=up(y0))]
ME_PULL = lambda face="grittedAngry", faces=(): A("me", -2.2, -2.6, 180, face, faces=faces, clips=[("pullDown", -10)], umb="teacup")
S("grabbed", 177, "storm", [ME_PULL("grittedAngry")] + CHAIN(CH), cam([-1, 6, -4], [4, 2.5, 9], push=0.15, fov=50), vfx=[RAIN(1800, 0.26), WIND((1, 0.1), 2.0, 80, 30, 0.3, (0, 8, -4))], touch=True, sfx=[{"type": "click", "word": 181}])
S("pulled", 182, "storm", [ME_PULL("grittedAngry")] + CHAIN(CH), close(-2.2, -2.6, side=1.5, dist=-7.5, ty=5.2, h=3.6, push=0.05), touch=True, vfx=[RAIN(1800, 0.26)], camera_shake=None)
S("nothing", 184, "storm", [ME_PULL("blank")] + CHAIN(CH, face="hollowShock"), wide(0, -4, side=0, dist=26, h=5, ty=8, push=0.05, hh=0),
  vfx=[RAIN(1800, 0.26), WIND((1, 0.1), 2.0, 80, 30, 0.3, (0, 8, -4))], touch=True, sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
S("harder", 185, "storm", [ME_PULL("grittedAngry", faces=[(187, "scream")])] + CHAIN(CH), close(-2.2, -2.6, side=-1.2, dist=-7.2, ty=5.2, h=3.4, push=0.05, shake=RUMBLE(L(185, 187), 30, 0.5)),
  vfx=[RAIN(1800, 0.26)], touch=True, sfx=[{"type": "riser", "word": 188, "lead": 1.84}])
STEP = lambda a, b: [{"f": 0, "y": a}, {"f": 8, "y": b}]
S("down1", 188, "storm", [ME_PULL("grittedAngry")] + CHAIN(CH, STEP(0, -1.2)), cam([0, 8, -4], [5, 2, 12], push=0.1, fov=52, shake=IMPACT(8, 0.5)), vfx=[RAIN(1600, 0.25)], touch=True, sfx=[{"type": "pop_b", "at": 8}])
S("down2", 189, "storm", [ME_PULL("grittedAngry")] + CHAIN(CH - 1.2, STEP(0, -1.2)), cam([0, 7, -4], [-4, 2, 12], push=0.1, fov=52, shake=IMPACT(8, 0.5)), vfx=[RAIN(1600, 0.25)], touch=True, sfx=[{"type": "pop_c", "word": 189}])
S("down3", 190, "storm", [ME_PULL("grittedAngry", faces=[(190, "scream")])] + CHAIN(CH - 2.4, STEP(0, -1.5)), low(0, -4, side=3, dist=11, h=1.0, ty=7, shake=IMPACT(8, 0.7)), vfx=[RAIN(1600, 0.25)], touch=True, sfx=[{"type": "pop_soft_in", "word": 190}])
# the heap: two guards lying on their sides, the baker on top of them, Bo upside down on the very top
# the heap: the guards and the baker slumped on the ground, Bo upside down, balanced head-first on the baker's head
HEAP = [A("guard", -2.4, -4.2, 15, "hollowShock", clips=[("sitFloor", -10)]), A("guard2", 2.4, -4.4, -15, "hollowShock", clips=[("sitFloor", -10)]),
        A("baker", 0, -6.4, 0, "blank", clips=[("sitFloor", -10)])]
BO_TOP = 3.66 + 5.2     # the seated baker's head top + Bo's height: Bo's feet point at the sky
S("heap", 191, "storm", [A("me", -6, -1, 30, "blank", faces=[(195, "deadpan")], umb="teacup")] + HEAP + [A("bo", 0, -6.4, 0, "hollowShock", roll=180, lift=[{"f": 0, "y": BO_TOP}], umb="bo", u={"open": 1, "lean": 0})],
  cam([0, 4.2, -5.5], [3, 5.2, 12], push=0.18, shake=IMPACT(0, 0.9)), vfx=[RAIN(1300, 0.22), {"type": "steam", "pos": [0, 0.5, -5], "count": 8, "spread": 5, "rise": 3, "size": 5, "period": 60, "color": "#b8b4ae"}], touch=True,
  sfx=[{"type": "splash", "at": 0}, {"type": "transition", "at": 0}])
S("upsidedown", 196, "storm", HEAP + [A("bo", 0, -6.4, 0, "hollowShock", faces=[(200, "mouthSmall")], roll=180, lift=[{"f": 0, "y": BO_TOP}], umb="bo", u={"open": 1})],
  cam([0, 5.0, -6.4], [1.4, 5.6, 4.0], push=0.06, fov=46, roll=-6), vfx=[RAIN(1000, 0.2)], touch=True, pop=200)

# ================================================================ 5. after the storm and the coda (202-237)
S("folded", 202, "gold", [A("bo", 1, -4, 0, "nervous", faces=[(206, "worried")], umb="bo", u={"open": [{"f": 0, "v": 1}, {"f": L(202, 204) + 2, "v": 1}, {"f": L(202, 204) + 22, "v": 0}]})],
  med(1, -4, side=2.5, dist=12, push=0.2), crowds=TOWNSFOLK(11, mood="calm", walk=0.3), sfx=[{"type": "transition", "at": 0}, {"type": "whoosh_quick", "word": 204}])
S("smallone", 208, "gold", [A("bo", 2, -5, -25, "nervous", faces=[(213, "mouthSmall")], umb="bo", u={"open": 0}, talk=[208, 215]), A("me", -3.6, -0.6, 140, "deadpan", umb="teacup")],
  cam([2, 4.6, -5], [-4.5, 5.0, 4], push=0.08, fov=42), cine={"dof": {"target": 0, "aperture": 0.0022}}, crowds=TOWNSFOLK(12, near=False), pop=214)
S("nobody", 216, "gold", [A("me", 0, -2, 0, "smug", faces=[(220, "dotSmile")], umb="teacup"), A("shy", -5, -6, 20, "bigHappy", umb="teacup", u={"color": "#9ad0f2"}), A("brave", 5, -6.5, -20, "laugh", umb="teacup", u={"color": "#f2d04a"})],
  med(0, -3, side=-2, dist=13, push=0.22), crowds=TOWNSFOLK(13, mood="cheer", walk=0.3), pop=220)
S("behind", 221, "gold", [A("me", 0, 2, 0, "deadpan", faces=[(228, "smug")], umb="teacup", clips=[("braceWind", 223)]),
                          A("grandma", -3.6, -3, 0, "dotSmile", clips=[("braceWind", 224)]), A("bo", 3.6, -3.2, 0, "nervous", clips=[("braceWind", 224)]),
                          A("baker", -5.5, -8, 0, "worried", clips=[("braceWind", 225)]), A("guard", 0, -8.5, 0, "worried", clips=[("braceWind", 225)]), A("guard2", 5.5, -8.2, 0, "nervous", clips=[("braceWind", 225)])],
  cam([0, 4.6, -3], [1.5, 5.2, 18], push=0.2), vfx=[WIND((1, 0), 1.6, 70, 40, 0.28)], crowds=[crowd((-12, -22, 12, -12), 26, "town", 0, 0, 14, mood="worried")], pop=228)
S("punch", 231, "gold", [A("me", 0, 2, 0, "deadpan", faces=[(235, "mouthSmall")], umb="teacup", clips=[("braceWind", -5)], look=[0, -0.03])],
  close(0, 2, side=0.3, dist=6.9, ty=4.5, h=4.5, push=0.05), vfx=[WIND((1, 0), 1.4, 50, 30, 0.25)], cine={"dof": {"target": 0, "aperture": 0.0025}}, sfx=[{"type": "pop_soft", "word": 236}])

# ---------------------------------------------------------------- write
for s in shots: s.pop("camera_shake", None)
story = {"audio": "audio/umbrella.wav", "names": ["Bo", "Grandma", "Teacup", "Great", "Wind"], "sfx": ["Whoosh."], "endHoldFrames": 20, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
json.dump(TOUCH, open(os.path.join(HERE, "touch_ok.json"), "w"))
print(f"wrote story.json: {len(shots)} shots; touching allowed in {len(TOUCH)}")
