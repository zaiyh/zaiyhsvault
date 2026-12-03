"""Writes story.json for "lanterns" (Chimney, the smoke lantern and the bee swarm). One line per shot, with the word it
starts on. Word indices count the words of script.txt from 0 (as scripts/align.py does), so no words.json is needed to
run this; check the cues against words.json once the narration is recorded.
usage: python projects/lanterns/make_story.py   (from the studio folder)

Uses the lanterns engine pieces (set fairSquare, look DAY_FAIR, effects bees / smoke / lantern, actor prop "lantern",
crowd palette "town"; see engine_pieces.md). Still GUESS:
  - the cat, cake, buckets, honey drips and the old-stories keeper are `props` blocks / a guessed character
  - guards' torches are the orange `flame` effect at an estimated hand position
  - Otto "falls flat": there is no lying-down pose, so he is framed from high above, half hidden by bees
  - no bee or buzzing sound exists in sfx/ (it would need scripts/sfx_fetch.py, which downloads)
"""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)          # frame of a word (shot-local = fr(word) - fr(cue))
WORDS = [w for w in open(os.path.join(HERE, "script.txt"), encoding="utf-8").read().split() if any(c.isalnum() for c in w)]
shots = []
# Sound lives in sound_plan.json (scripts/sound_plan.py), kept by the sound thread. The sfx this file would put on
# shots are kept below as notes of what is on screen, but left out of story.json unless SHOT_SFX is True.
SHOT_SFX = False

# ---------------------------------------------------------------- looks (lessons: blue sky + haze by day, warm late-afternoon coda)
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.35, "cloudScale": 1.3, "cloudSeed": 5}
DAY = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004},
       "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95}, "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}},
       "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.4, "intensity": 1}, "grade": {"saturation": 1, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
NIGHT = {"post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.35, "radius": 0.8, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 0.97, 0.95], "gamma": 1, "vignette": 0}},
         "lights": {"hemi": {"sky": "#9a6a60", "ground": "#3a2018", "intensity": 1.5}, "key": {"color": "#ffd8c0", "intensity": 2.6, "from": [0.35, 0.6, 0.8], "shadow": True}}}
DUSK = {"sky": {"top": "#7f5f96", "horizon": "#e8a0a0", "gradientHeight": 0.55, "haze": "#eab0a8", "hazeHeight": 0.06, "cloudLight": "#f6c8c0", "cloudDark": "#8f6488", "cloudCover": 0.5, "cloudScale": 1.2, "cloudSeed": 4},
        "lights": {"hemi": {"sky": "#c79ab4", "ground": "#4a2a30", "intensity": 1.0}, "key": {"color": "#ffc4a4", "intensity": 2.2, "from": [0.4, 0.5, 0.8], "shadow": True}}}
LATE = {"sky": BLUE_SKY, "fog": {"color": "#e8d6c4", "density": 0.004},
        "lights": {"hemi": {"sky": "#e8cdb8", "ground": "#9a7a68", "intensity": 1.3}, "key": {"color": "#ffe2c0", "intensity": 3.0, "from": [0.5, 0.42, 0.7], "shadow": True}},
        "post": {"toneMapping": "none", "exposure": 0.95, "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.95}, "ao": {"radius": 1.2, "intensity": 1.0}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 0.99, 0.93], "gamma": 1, "vignette": 0}}}
DAY_SQ = {**DAY, "lights": {"hemi": {"sky": "#e4eaff", "ground": "#b0a89c", "intensity": 1.6}, "key": {"color": "#fff0d8", "intensity": 3.6, "from": [0.45, 0.7, 0.6], "shadow": True}}}   # the courtyard walls shade the square: more fill
HOME_L = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.6}, "key": {"color": "#ffe6c0", "intensity": 2.4, "from": [0.5, 0.6, 0.7], "shadow": True}}}

SQ = {"carpet": None, "stone": "#b08a70", "stoneDark": "#7e5e4c", "floor": "#c0a890", "floorDark": "#8e7664", "mortar": "#5e4a3e"}   # lighter sandstone than the default red: the square read as night by day
SCENES = {
    "aerial":  dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides={"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.0012}}, shadow={"focus": [0, 0, -600], "extent": 700}),
    "home":    dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=HOME_L, shadow={"focus": [-4, 3, -3], "extent": 26}),
    "bakers":  dict(set="fireStreet", setParams={"houses": {"lit": 0.2}}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [0, 0, -10], "extent": 44}),
    "fishers": dict(set="waterStreet", setParams={}, look="DAY_SUN", lookOverrides=DAY, shadow={"focus": [2, 0, -10], "extent": 44}),
    "school":  dict(set="tabletPlaza", look="DAY_COOL", lookOverrides={"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004}, "lights": DAY["lights"]}, shadow={"focus": [0, 0, -4], "extent": 30}),
    "square":  dict(set="fairSquare", setParams={}, look="DAY_FAIR", shadow={"focus": [0, 0, -12], "extent": 60}),
    "squareN": dict(set="fairSquare", setParams={"fair": False, "hum": True, "houses": {"lit": 0.6}}, look="NIGHT_EMBER", lookOverrides=NIGHT, shadow={"focus": [0, 0, -12], "extent": 60}),
    "squareD": dict(set="fairSquare", setParams={"fair": False, "glow": 2.2}, look="DUSK_MAGENTA", lookOverrides=DUSK, shadow={"focus": [0, 0, -12], "extent": 60}),
    "late":    dict(set="fairSquare", setParams={"hook": "smoke", "smokeAmount": 0.4}, look="DAY_FAIR", lookOverrides=LATE, shadow={"focus": [0, 0, -12], "extent": 60}),
}

# ---------------------------------------------------------------- props (GUESS: block stand-ins)
def box(pos, size, color, **kw): return dict(shape="box", pos=list(pos), size=list(size), color=color, **kw)
def cyl(pos, r, h, color, r2=None, **kw): return dict(shape="cyl", pos=list(pos), size=[r, h] + ([r2] if r2 is not None else []), color=color, **kw)
def props(*items): return {"type": "props", "items": [dict(i) for i in items]}

GLOW = {"red": "#ff5a3a", "blue": "#4aa8ff", "gold": "#ffc83a", "smoke": "#6e6e74", "off": "#3a3634"}
def LANTERN(x, y, z, kind="gold", s=1.0):
    """a box lantern: base, glowing (or smoky) core, four corner posts, cap and ring"""
    c = GLOW[kind]; g = 0 if kind in ("smoke", "off") else 1.4
    it = [box([x, y - 0.55 * s, z], [0.9 * s, 0.15 * s, 0.9 * s], "#2a2622"), box([x, y, z], [0.62 * s, 0.9 * s, 0.62 * s], c, glow=g),
          box([x, y + 0.55 * s, z], [1.0 * s, 0.18 * s, 1.0 * s], "#2a2622"), cyl([x, y + 0.78 * s, z], 0.22 * s, 0.25 * s, "#2a2622")]
    for dx in (-0.4, 0.4):
        for dz in (-0.4, 0.4): it.append(box([x + dx * s, y, z + dz * s], [0.1 * s, 0.95 * s, 0.1 * s], "#2a2622"))
    return it
def hand(x, z, yaw, up=False):
    """GUESS: where a character's right hand is (arm down, or raised by handUpQuick/armsUp), on the ground plane"""
    lx, lz = -1.45, (0.9 if up else 0.15)
    a = math.radians(yaw or 0)
    return x + lx * math.cos(a) + lz * math.sin(a), z - lx * math.sin(a) + lz * math.cos(a)
def held(x, z, yaw, kind, up=False):
    """marker: the actor standing at (x, z) carries a lantern (prop "lantern"); S() moves it onto the actor"""
    return [{"_held": [x, z], "flame": "none" if kind == "off" else kind}]
def smoke(x, y, z, n=10, size=2.6, op=0.42, spread=1.4, rise=4.5, **kw):
    """free smoke (the `smoke` effect); op ~ how thick (amount)"""
    return {"type": "smoke", "pos": [x, y, z], "amount": round(min(1.0, op * 0.8), 2), "size": size, "spread": spread, "rise": round(rise * 0.4, 2), **kw}
def chim_fx(x, z, yaw, follow=None, big=False, up=False, amount=None):
    """Chimney's smoke lantern: the actor prop trails its own smoke (0.35 sleepy trail, 0.6 thick)"""
    return [{"type": "_chim", "smoke": amount if amount is not None else (0.6 if big else 0.35)}]
def flame_at(x, y, z, size=0.6, light=4): return {"type": "flame", "pos": [x, y, z], "size": size, "light": light}
def BEES(c, n=500, box_=(14, 9, 14), buzz=2.2, from_=None, centre_keys=None, **kw):
    """the `bees` effect: a cloud of size box_ (full widths) round c. 1500 reads as thousands"""
    v = {"type": "bees", "count": min(4000, int(n)), "centre": centre_keys or list(c), "radius": [round(b / 2, 1) for b in box_], "buzz": buzz, **kw}
    if from_: v["from"] = from_
    return v
def SLEEPING(x0, z0, x1, z1, n=70, seed=3):
    """bees already asleep on the cobbles in this rectangle (returns an effect, not props items)"""
    cx, cz, r = (x0 + x1) / 2, (z0 + z1) / 2, max(abs(x1 - x0), abs(z1 - z0)) / 2
    return {"type": "bees", "count": int(n * 4), "asleep": True, "sleepFrom": [cx, cz], "sleepRadius": r, "centre": [cx, 2, cz], "radius": [r, 1, r]}
def CAT(x, z, asleep=False, yaw=0):
    y = 0.35 if asleep else 0.55
    return [box([x, y, z], [1.5, 0.7 if asleep else 0.8, 0.7], "#7c7672", rotY=yaw), box([x + 0.85, y + (0.05 if asleep else 0.45), z], [0.7, 0.62, 0.66], "#7c7672", rotY=yaw),
            box([x + 0.75, y + (0.45 if asleep else 0.9), z - 0.2], [0.16, 0.22, 0.16], "#5e5854"), box([x + 0.75, y + (0.45 if asleep else 0.9), z + 0.2], [0.16, 0.22, 0.16], "#5e5854"),
            box([x - 0.95, y + 0.2, z], [0.8, 0.18, 0.18], "#5e5854", rotY=yaw, rotZ=0 if asleep else 35)]
def CAKE(x, y, z): return [cyl([x, y + 0.35, z], 0.9, 0.7, "#f2e6d8"), cyl([x, y + 0.75, z], 0.92, 0.1, "#e86a8a")] + [cyl([x + dx, y + 1.05, z], 0.06, 0.5, "#f4ecd8") for dx in (-0.4, 0, 0.4)]
TABLE = lambda x, z: [box([x, 2.6, z], [5, 0.3, 2.6], "#a87a48"), box([x - 2.2, 1.25, z], [0.3, 2.5, 0.3], "#7a5632"), box([x + 2.2, 1.25, z], [0.3, 2.5, 0.3], "#7a5632")]

# the gate tower: a stone tower standing on the courtyard wall above the gate (wall top y = 20, wall face z = -22)
TS, TR = "#7a5048", "#6a2622"
def TOWER(split=False, hook_lantern=False):
    return []   # the gate tower is part of the fairSquare set now (setParams crackAt / roofOpen / hook)
def _OLD_TOWER(split=False, hook_lantern=False):
    it = [box([0, 27, -23.5], [10, 14, 7], TS), box([0, 20.4, -19.8], [11, 0.8, 0.6], "#5a3430"),
          box([-2.5, 27.5, -19.95], [1.4, 2.6, 0.2], "#1e1210"), box([2.5, 27.5, -19.95], [1.4, 2.6, 0.2], "#1e1210"),
          box([0, 33.6, -21.6], [0.3, 1.4, 3.4], "#2a2622"), box([0, 33.0, -19.9], [0.3, 0.3, 0.9], "#2a2622")]   # the hook, under the roof
    if not split: it += [box([-2.6, 36.2, -23.5], [6.4, 0.6, 8.4], TR, rotZ=35), box([2.6, 36.2, -23.5], [6.4, 0.6, 8.4], TR, rotZ=-35)]
    else: it += [box([-4.4, 35.0, -23.5], [6.4, 0.6, 8.4], TR, rotZ=72), box([4.6, 35.4, -23.5], [6.4, 0.6, 8.4], TR, rotZ=-64),
                 box([0, 34.4, -23.5], [3.0, 0.4, 5.0], "#c8901c"), box([-1.2, 34.6, -24.5], [1.6, 0.6, 1.6], "#e0a82a")]   # comb inside
    if hook_lantern: it += LANTERN(0, 31.6, -19.9, "smoke", 1.3)
    return it
def STALL(x, z, col, rot=0, goods="#e8b83a"):
    return [box([x, 1.3, z], [4.2, 2.6, 2.2], "#7a5a3c", rotY=rot), box([x, 2.75, z], [4.4, 0.3, 2.4], "#c9a878", rotY=rot),
            box([x - 2, 3.6, z - 1], [0.25, 7.2, 0.25], "#5a4030"), box([x + 2, 3.6, z - 1], [0.25, 7.2, 0.25], "#5a4030"),
            box([x, 7.3, z - 0.2], [5.2, 0.35, 3.4], col, rotX=14, rotY=rot), cyl([x - 1, 3.1, z], 0.55, 0.4, "#c87a3a"), cyl([x + 0.7, 3.1, z], 0.55, 0.4, goods)]
def STRING(x0, x1, z, y=10.5, n=12, seed=0):
    """a string of lanterns across the square"""
    it = [box([(x0 + x1) / 2, y + 0.9, z], [x1 - x0, 0.08, 0.08], "#3a2a22")]
    cols = ["red", "blue", "gold"]
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        it += LANTERN(x, y, z, cols[(k + seed) % 3], 0.6)
    return it
FAIR = []   # the set has its own stalls and lantern strings
_OLD_FAIR = STALL(-17, -12, "#c8382c", 15) + STALL(17, -13, "#2f6fae", -15, "#4aa8ff") + STALL(-19, 2, "#e8b83a", 25) + STALL(19, 3, "#c8382c", -25) + \
       STRING(-26, 26, -6, 11, 14) + STRING(-26, 26, 6, 10, 14, 1) + STRING(-26, 26, -16, 12.5, 12, 2)
SCHOOL = [box([-9, 0.9, -10], [5, 1.8, 2], "#8a6a48"), box([9, 0.9, -12], [5, 1.8, 2], "#8a6a48"), box([-9, 1.95, -10], [5.2, 0.15, 2.2], "#c9a878"),
          box([9, 1.95, -12], [5.2, 0.15, 2.2], "#c9a878"), box([0, 6.5, -27.6], [9, 4.5, 0.3], "#2e4a3a"), box([0, 6.5, -27.4], [8.4, 3.9, 0.2], "#36584a")]
HOME = [box([-10.5, 3.2, -10], [5, 6.4, 1.4], "#8a5a3a"), box([-10.5, 4.3, -9.25], [4.6, 0.15, 0.2], "#5a3a26"), box([3, 1.6, -9.8], [3.4, 3.2, 2], "#3a3a40"),
        box([-2, 0.03, -4], [11, 0.06, 7], "#9a3a34"), box([-2, 0.045, -4], [9.6, 0.06, 5.6], "#c8a46a"), box([8.5, 4.6, -10.6], [4.2, 0.2, 0.9], "#6a4a30")] + \
       LANTERN(7.4, 5.4, -10.6, "red", 0.6) + LANTERN(9.6, 5.4, -10.6, "blue", 0.6)
DRESS = {"school": SCHOOL, "home": HOME}

# ---------------------------------------------------------------- actors
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in clips]
    a.update(kw); return a
HELD = lambda clip: (clip, -10)
TALKERS = {"neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried", "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "eyesClosedTalk", "blank"}
PAIR = {"neutralTalk": "smug", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous", "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs",
        "dotSmile": "happyArcs", "happyArcs": "dotSmile", "angryFrown": "angryTalk", "angryTalk": "angryFrown", "hollowShock": "blank", "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan"}

# ---------------------------------------------------------------- camera (push-ins 15-25 %, close-ups at most 8 %)
def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, rise=0, pan=None, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.08) if near else push) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.8 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": pan if pan else t, "ease": "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=8, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=50, a=0.5: [{"f0": f, "f1": f + n, "ampDeg": [0.04, a], "mode": "alt", "bursts": 2}]
HUM = lambda n=60: [{"f0": 0, "f1": n, "ampDeg": [0.06, 0.08], "mode": "random"}]

# ---------------------------------------------------------------- crowds
def crowd(area, n, pal="fire", facing=0, cheer=0.0, seed=1, **kw): return {"palette": pal, "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, **kw}
def FAIRGOERS(seed=1, mood="cheer", cheer=0.35, walk=0.4, run=False, near=True):
    """three bands at different depths in the square, a lane clear at x -3..3 near the camera"""
    w = dict(mood=mood, walk=walk, walkDir=90, bothWays=True, run=run)
    c = [crowd([-15, -30, 15, -12], 46, "fire", 0, cheer, seed, **w), crowd([-15, -30, 15, -12], 34, "water", 0, cheer, seed + 3, **w)]
    if near: c += [crowd([-14, -8, -5, 8], 18, "fire", 20, cheer, seed + 5, **w), crowd([5, -8, 14, 8], 18, "water", -20, cheer, seed + 7, **w)]
    return c
def STREET(seed=1, pal="fire", mood="calm", walk=0.5):
    w = dict(mood=mood, walk=walk, walkDir=0, bothWays=True)
    return [crowd([-8, -80, 12, -16], 30, pal, 0, 0, seed, **w), crowd([-8, -150, 14, -84], 22, pal, 0, 0, seed + 3, **w), crowd([7, -14, 13, -6], 5, pal, -40, 0, seed + 5, mood=mood)]
def KIDS(seed=1, mood="cheer", cheer=0.3): return [crowd([-14, -20, 14, -9], 22, "fire", 0, cheer, seed, mood=mood), crowd([-14, -20, 14, -9], 14, "water", 0, cheer, seed + 2, mood=mood)]

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    seq = POPS if kind == "pop" else WHOOSH; v = seq[_k[kind] % len(seq)]; _k[kind] += 1; return v

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, dress=True, talk=True, **over):
    d = DRESS.get(scene)
    vfx = list(vfx) + ([props(*d)] if d and dress else [])
    for i, a in enumerate(actors):
        if a.get("talk") is False: del a["talk"]
        elif talk and "talk" not in a and i == 0 and a["character"] == "chimney" and a["faces"][0]["v"] in TALKERS: a["talk"] = True   # the narrator mouths the words
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    out = []
    for v in vfx:
        if v["type"] == "_chim":
            for a in actors:
                if a["character"] == "chimney": a["prop"] = "lantern"; a["lantern"] = {"flame": "smoke", "smoke": v["smoke"]}
            continue
        if v["type"] == "props":
            items = []
            for it in v["items"]:
                if "_held" in it:
                    for a in actors:
                        if a["pos"] == it["_held"] and a.get("prop") != "spear": a["prop"] = "lantern"; a["lantern"] = {"flame": it["flame"]}
                elif "type" in it: out.append(it)
                else: items.append(it)
            if items: out.append({**v, "items": items})
            continue
        out.append(v)
    vfx = out
    if s["set"] == "fairSquare":
        if scene == "square" and cue >= 194: s["setParams"] = {**s["setParams"], "roofOpen": True}
        if scene == "squareD": s["setParams"] = {**s["setParams"], "roofOpen": False}
        for c in crowds:
            c["palette"] = "town"; a0 = c["area"]; c["area"] = [max(-15, a0[0]), a0[1], min(15, a0[2]), a0[3]]
    if vfx: s["vfx"] = vfx
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    for v in vfx:
        if v["type"] == "flame" and not any(x["type"] == "fire" for x in sx): sx.append({"type": "fire", "at": 0, "dur": "shot", "gain": -6})
    s["_scene"] = scene
    s.update(over)
    if sx: s["sfx"] = sx
    shots.append(s)
at = lambda i: i

# ================================================================ A. the world and the rule (0-53)
S("world", at(0), "aerial", [], {"fov": 47, "keys": [{"f": -1, "pos": [40, 180, 120], "target": [-30, 0, -300]}, {"f": 4, "pos": [40, 180, 120], "target": [0, 0, -300], "ease": "easeOutCubic"}, {"u": 1, "pos": [30, 150, 40], "target": [0, 0, -320], "ease": "linear"}]})
S("lantern", at(3), "home", [A("kidA", -4, -4, 20, "bigHappy", look=[0, 0.04])], close(-4, -4, side=-1.4, dist=7.6, ty=3.6, h=4.2),
  vfx=[props(*held(-4, -4, 20, "gold")), flame_at(*[hand(-4, -4, 20)[0], 2.0, hand(-4, -4, 20)[1]], size=0.5, light=5)], pop=5)
S("birthday", at(7), "home", [A("kidA", -5, -3, 30, "laugh"), A("grandpa", -0.5, -2.5, -30, "dotSmile", clips=[("cheerLoop", 8)]), A("kidB", -3, -7, 10, "bigHappy", clips=[HELD("armsUp")])],
  med(-3, -3.5, side=1.5, dist=13, ty=4.0), vfx=[props(*TABLE(-3, -0.5), *CAKE(-3, 2.75, -0.5)), props(*held(-5, -3, 30, "gold"))], pop=9)
S("colour", at(11), "square", [A("kidA", -4, 0, 15, "neutralTalk", look=[0.04, 0.02]), A("kidB", 0, 0, 0, "neutralTalk", look=[0, 0.03]), A("otto", 4, 0, -15, "smug")],
  cam([0, 3.6, 0], [0.5, 6.2, 19], push=0.2), vfx=[props(*held(-4, 0, 15, "red"), *held(0, 0, 0, "blue"), *held(4, 0, -15, "gold"))], crowds=FAIRGOERS(2, mood="calm", cheer=0, near=False), pop=15)
S("bakers", at(20), "bakers", [A("baker", 2, -6, 10, "bigHappy", clips=[("pointUp", 22)])], med(2, -6, whip=-9), vfx=[props(*held(2, -6, 10, "red"), *STALL(-5, -14, "#c8382c", 10))], crowds=STREET(1, "fire"), sfx=[{"type": "transition", "at": 0}])
S("fishers", at(26), "fishers", [A("fisher", 4, -6, -10, "happyArcs", clips=[("wave", 27)])], med(4, -6, side=-3, whip=9),
  vfx=[props(*held(4, -6, -10, "blue")), {"type": "water", "pos": [20, 0.05, -60], "size": [12, 200]}], crowds=STREET(4, "water"))
S("guards", at(30), "square", [A("guard", -3, -12, 0, "angryFrown", prop="spear", propColor="#d4a020"), A("guard2", 3, -12, 0, "angryFrown", prop="spear", propColor="#d4a020")],
  cam([0, 5, -12], [2, 3.2, 3], push=0.22), vfx=[props(*held(-3, -12, 0, "gold"), *held(3, -12, 0, "gold")), flame_at(-7.5, 7.9, -21, 1.3, 0)], pop=36)
S("forlife", at(37), "home", [A("grandpa", -4, -4, 25, "dotSmile", look=[0.03, 0.03])], med(-4, -4, side=2.5, dist=11.5), vfx=[props(*held(-4, -4, 25, "blue"))])
S("onerule", at(44), "home", [A("grandpa", -4, -4, 25, "neutralTalk", faces=[(48, "angryTalk")], clips=[("pointUp", 47)], talk=[44, 48])], close(-4, -4, side=1.2, dist=8.2), vfx=[props(*held(-4, -4, 25, "blue"))])
S("never", at(49), "square", [A("guard", -2, -14, 180, "angryFrown", prop="spear", propColor="#d4a020", talk=False)],
  cam([0, 34, -44], [3, 1.6, 8], push=0.15, shake=RUMBLE(20, 30, 0.3)), crowds=FAIRGOERS(3, mood="calm", cheer=0, walk=0.3, near=False), sfx=[{"type": "riser", "at": 0, "lead": 1.84}], sound="hit", dress=False, vfx=[props(*TOWER())])

# ================================================================ B. the weird part (54-86)
S("weird", at(54), "square", [A("guard", -2.5, -8, 20, "worried", look=[0, -0.05]), A("guard2", 2.5, -8, -20, "smug", faces=[(57, "worried")], look=[0, -0.05])],
  med(0, -8, side=1, dist=12.5, ty=4.3), crowds=FAIRGOERS(5, mood="calm", cheer=0, near=False))
S("hums", at(59), "square", [A("baker", -3, -6, 0, "worried", look=[0, -0.05]), A("fisher", 2, -7, 0, "blank", look=[0, -0.05])],
  cam([0, 32, -44], [2, 5, 14], push=0.2, shake=HUM(90)), crowds=FAIRGOERS(6, mood="worried", cheer=0, walk=0.1), sfx=[{"type": "loading_anim", "at": 0, "gain": -6}])
S("night", at(65), "squareN", [A("guard", 0, -14, 0, "worried", prop="spear", propColor="#d4a020", look=[0, -0.05])],
  cam([0, 30, -44], [4, 4, 12], push=0.2, shake=HUM(60)), vfx=[props(*held(0, -14, 0, "gold"))], sfx=[{"type": "transition", "at": 0}])
S("nobody", at(68), "squareN", [A("baker", -3, -4, 15, "worried", clips=[("shrugOut", 70)]), A("fisher", 3, -4, -15, "blank", clips=[("shrugOut", 71)])],
  med(0, -4, side=0.5, dist=13), vfx=[props(*held(-3, -4, 15, "red"), *held(3, -4, -15, "blue"))], crowds=[crowd([-20, -18, 20, -10], 24, "fire", 0, 0, 8, mood="worried")])
S("roof", at(72), "square", [], {"fov": 40, "keys": [{"u": 0, "pos": [6, 12, 6], "target": [0, 26, -42]}, {"u": 1, "pos": [4, 26, -14], "target": [0, 38, -40], "ease": "easeInOutSine"}]},
  crowds=FAIRGOERS(7, mood="calm", cheer=0, walk=0.3, near=False))
S("hook", at(77), "square", [], cam([0, 35.5, -39.6], [4, 31, -20], push=0.2, fov=40), pop=80, dress=False, vfx=[props(*TOWER())])
S("whose", at(82), "square", [A("guard2", 0, -10, 0, "blank", faces=[(85, "nervous")], look=[0, -0.05], prop="spear", propColor="#d4a020")],
  close(0, -10, side=-1.2, dist=8.0), crowds=FAIRGOERS(8, mood="calm", cheer=0, near=False))

# ================================================================ C. me, the smoke, the cat (87-125)
S("me", at(87), "bakers", [A("chimney", 1, -6, 10, "deadpan", faces=[(89, "blank")])], med(1, -6, whip=9), vfx=chim_fx(1, -6, 10), crowds=STREET(9, "fire"), sound="hit")
S("lit", at(90), "home", [A("chimney", -5, -3, 25, "bigHappy", faces=[(94, "laugh")]), A("grandpa", -0.5, -3, -35, "dotSmile", clips=[("cheerLoop", 92)])],
  med(-3, -3, side=1.5, dist=12.5), vfx=[props(*TABLE(-3, -0.2), *CAKE(-3, 2.75, -0.2)), props(*held(-5, -3, 25, "off"))], sfx=[{"type": "loading_soft", "at": 0, "gain": -4}])
S("noflame", at(97), "home", [A("chimney", -4, -4, 15, "blank", faces=[(99, "hollowShock")], look=[0.03, 0.04])], close(-4, -4, side=-1.2, dist=7.6, ty=3.8, h=4.2),
  vfx=chim_fx(-4, -4, 15), sfx=[{"type": "hiss", "word": 99, "gain": -4}], sound="hit")
S("thick", at(101), "home", [A("chimney", -4, -4, 15, "deadpan", look=[0, -0.03])], close(-4, -4, side=1.4, dist=8.2), vfx=chim_fx(-4, -4, 15, big=True))
S("follows", at(105), "bakers", [A("chimney", 2, -40, None, "deadpan", faces=[(107, "worried")], clips=[("walk", -100)], to=[2, -31], talk=False)],
  track([2, 4.6, -40], [5.2, 4.2, -27], [0, 0, 9]), vfx=chim_fx(2, -40, 180, follow=0), crowds=[crowd([-8, -90, -2.5, -10], 20, "fire", 60, 0, 10, mood="calm", walk=0.5, walkDir=0, bothWays=True), crowd([6.5, -90, 13, -10], 20, "fire", -60, 0, 11, mood="calm", walk=0.5, walkDir=0, bothWays=True)])
S("campfire", at(109), "bakers", [A("chimney", 0, -6, 20, "deadpan"), A("baker", 3.6, -6.5, -70, "disgust", faces=[(113, "grittedAngry")], look=[-0.05, 0])],
  med(1.6, -6, side=1, dist=12.5, ty=4.1), vfx=chim_fx(0, -6, 20) + [props(*STALL(-5, -14, "#c8382c", 10))], crowds=STREET(12, "fire"))
S("cat", at(115), "home", [A("chimney", -6, -5, 40, "dotSmile", look=[0.04, 0.04])], cam([-3, 2.2, -3.5], [0.5, 4.2, 6], push=0.2),
  vfx=chim_fx(-6, -5, 40) + [props(*CAT(-2.5, -3.2)), smoke(-2.6, 1.6, -3.2, n=8, size=2.2, op=0.35, spread=1.6, rise=2)], pop=121)
S("asleep", at(122), "home", [], cam([-2.4, 0.6, -3.2], [-0.8, 2.2, 1.4], push=0.08, fov=40), vfx=[props(*CAT(-2.5, -3.2, asleep=True)), smoke(-2.6, 1.2, -3.2, n=8, size=2, op=0.3, spread=1.6, rise=2), props(*HOME)],
  pop=124, dress=False)

# ================================================================ D. school, Otto, Grandpa (126-168)
S("school", at(126), "school", [A("otto", -2, -2, 20, "smug"), A("chimney", 3, -3, -20, "blank")], wide(0, -3, side=4, dist=22, h=7, ty=4.5),
  vfx=chim_fx(3, -3, -20) + [props(*held(-2, -2, 20, "gold"))], crowds=KIDS(13, "calm", 0), sfx=[{"type": "transition", "at": 0}], talk=False)
S("named", at(128), "school", [A("otto", -2, -2, 20, "smug", faces=[(131, "laugh")], clips=[("pointUp", 130)])], med(-2, -2, side=-2.5, whip=-8),
  vfx=[props(*held(-2, -2, 20, "gold"))], crowds=KIDS(14, "cheer", 0.3))
S("everyone", at(132), "school", [A("kidA", -4, -2, 15, "laugh", clips=[("pointUp", 134)]), A("kidB", 4, -2, -15, "laugh", clips=[("handUpQuick", 135)]), A("otto", 0, -5, 0, "bigHappy")],
  med(0, -3, side=0.5, dist=14), crowds=KIDS(15, "cheer", 0.5), pop=134)
S("teacher", at(137), "school", [A("teacher", 0, -2, -10, "happyArcs", faces=[(139, "laugh")], clips=[("wave", 138)])], med(0, -2, side=2.5, whip=8), crowds=KIDS(16, "cheer", 0.3), sfx=[{"type": "bell_pop", "word": 139}])
S("brightest", at(140), "school", [A("otto", 0, -2, 0, "smug", faces=[(143, "bigHappy")], clips=[("handUpQuick", 142)])], cam([0, 5.2, -2], [1.4, 2.6, 9], push=0.2),
  vfx=[props(*held(0, -2, 0, "gold", up=True)), flame_at(hand(0, -2, 0, True)[0], 8.4, hand(0, -2, 0, True)[1], 0.9, 6)], crowds=KIDS(17, "calm", 0.1), sfx=[{"type": "bell_pop", "word": 143}])
S("nextto", at(148), "school", [A("otto", -1.6, -2, 30, "smug", clips=[("reachForward", 151)]), A("chimney", 1.6, -2, -30, "deadpan", faces=[(153, "disgust")])],
  med(0, -2, side=0.4, dist=12, ty=3.6), vfx=[props(*LANTERN(0.4, 3.2, -0.6, "gold", 0.9)), flame_at(0.4, 4.0, -0.6, 0.5, 4)] + chim_fx(1.6, -2, -30), crowds=KIDS(18, "calm", 0.1), talk=False)
S("comparison", at(157), "school", [A("chimney", 0, -2, 0, "deadpan", look=[-0.04, 0])], close(0, -2, side=1.4), vfx=chim_fx(0, -2, 0), crowds=KIDS(19, "calm", 0.1), sfx=[{"type": "click", "word": 158}])
S("grandpa", at(159), "home", [A("grandpa", -4, -4, 25, "dotSmile"), A("chimney", -0.5, -5, -40, "worried", look=[-0.05, 0])],
  cam([-2.6, 3.8, -4.4], [3.2, 4.4, 5.5], push=0.2), vfx=chim_fx(-0.5, -5, -40) + [props(*held(-4, -4, 25, "blue"))], sfx=[{"type": "transition", "at": 0}], talk=False)
S("neverwrong", at(164), "home", [A("grandpa", -4, -4, 25, "dotSmile", faces=[(167, "happyArcs")], talk=[164, 168], look=[0.04, 0])], close(-4, -4, side=1.2), vfx=[props(*held(-4, -4, 25, "blue"))])

# ================================================================ E. the fair and the crack (169-205)
S("fair", at(169), "square", [A("chimney", 0, 4, 180, "happyArcs", talk=False)], wide(0, -6, side=6, dist=32, h=10, ty=6, whip=-10), vfx=chim_fx(0, 4, 180),
  crowds=FAIRGOERS(20, mood="cheer"), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}, {"type": "transition", "at": 0}])
S("square", at(174), "square", [], cam([0, 4, -8], [10, 26, 30], push=0.2), crowds=FAIRGOERS(21, mood="cheer", walk=0.5), sfx=[{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}])
S("pies", at(181), "square", [A("baker", -17, -9, 15, "bigHappy", clips=[("presentPlate", 181)])], med(-17, -9, side=3, dist=11.5),
  vfx=[props(cyl([-16.4, 3.5, -7.6], 0.6, 0.3, "#c87a3a"))], crowds=FAIRGOERS(22, mood="cheer"), pop=182)
S("lanterns", at(183), "square", [A("kidA", 0, -2, 0, "bigHappy", look=[0, -0.05])], {"fov": 47, "keys": [{"u": 0, "pos": [0.5, 4.6, 6], "target": [0, 4.6, -2]}, {"u": 0.45, "pos": [2, 9, 26], "target": [0, 9, -8], "ease": "easeOutQuad"}, {"u": 1, "pos": [2.2, 9.3, 27], "target": [0, 9, -8], "ease": "linear"}]},
  vfx=[props(*held(0, -2, 0, "red"))], crowds=FAIRGOERS(23, mood="cheer", cheer=0.5), sfx=[{"type": "bell_pop", "word": 184}])
S("noon", at(186), "square", [], cam([0, 36, -44], [1.5, 6, 14], push=0.25), crowds=FAIRGOERS(24, mood="calm", cheer=0.1, near=False), sfx=[{"type": "clock_tick", "at": 0, "gain": -4}], dress=False, vfx=[props(*TOWER())])
S("stopped", at(189), "square", [A("guard", -2, -8, 0, "worried", faces=[(192, "hollowShock")], look=[0, -0.05], prop="spear", propColor="#d4a020"), A("grandpa", 2.5, -7, -15, "blank", look=[0, -0.05])],
  med(0, -8, side=1, dist=12.5, ty=4.3), crowds=FAIRGOERS(25, mood="stunned", cheer=0, walk=0))
S("crack", at(194), "square", [], cam([0, 42, -44], [2, 8, 16], push=0.2, shake=IMPACT(1)), crowds=FAIRGOERS(26, mood="stunned", cheer=0, walk=0, near=False),
  setParams={"crackAt": 1, "roofOpen": False}, vfx=[smoke(0, 44, -44, n=10, size=5, op=0.35, spread=6)], sound="hit", sfx=[{"type": "riser_fear", "at": 0, "lead": 7.15}])
S("split", at(195), "square", [], cam([0, 44, -45], [4, 30, -22], push=0.08, fov=40, shake=RUMBLE(0, 30, 0.3)))
S("poured", at(199), "square", [], cam([0, 38, -40], [4, 14, 6], push=0.2), vfx=[BEES([0, 32, -32], 1200, (20, 12, 16), from_=[0, 40, -42], emitAt=0, emitFrames=40)],
  crowds=FAIRGOERS(27, mood="panic", cheer=0, walk=0.2), sfx=[{"type": "riser_burst", "at": 0, "lead": 2.31}])
S("thousands", at(203), "square", [], wide(0, -6, side=8, dist=34, h=12, ty=8), dress=False, vfx=[props(*TOWER(split=True), *FAIR), BEES([0, 14, -12], 2500, (30, 16, 26), buzz=2.4)],
  crowds=FAIRGOERS(28, mood="panic", cheer=0, walk=0.6, run=True), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -2}])

# ================================================================ F. the fight goes wrong (206-255)
SPLIT = {}
def SQV(*v): return list(v)   # the split tower is the square's dressing from the crack on (see S)
S("torches", at(206), "square", [A("guard", -2.5, -6, 10, "grittedAngry", clips=[("armsUp", 208)]), A("guard2", 2.5, -6, -10, "angryTalk", clips=[("armsUp", 209)])],
  med(0, -6, side=1, dist=13, ty=4.6), vfx=SQV(BEES([0, 9, -8], 900, (16, 8, 10))) + [flame_at(-4.0, 8.0, -5.4, 1.0, 6), flame_at(4.0, 8.0, -5.4, 1.0, 6)], crowds=FAIRGOERS(29, mood="panic", cheer=0, near=False), **SPLIT)
S("angrier1", at(212), "square", [A("guard", 0, -6, 0, "scream", clips=[HELD("armsUp")])], close(0, -6, side=1.4, shake=RUMBLE(0, 40, 0.25)),
  vfx=SQV(BEES([0, 6, -6], 1400, (10, 8, 8))) + [flame_at(-1.5, 8.0, -5.4, 1.0, 6)], **SPLIT)
S("buckets", at(216), "square", [A("fisher", -2, -4, 25, "angryTalk", clips=[("castForward", 219)]), A("kidB", 3, -5, -15, "grittedAngry", clips=[("castForward", 220)])],
  med(0, -4, side=-2, dist=13, ty=4.2), vfx=SQV(BEES([0, 7, -10], 1000, (16, 8, 10)), {"type": "steam", "pos": [0, 4, -8], "count": 14, "spread": 7, "rise": 3, "size": 4, "color": "#dff0ff", "opacity": 0.4},
  props(cyl([-0.6, 4.4, -2.6], 0.5, 0.8, "#7a8a9a"), cyl([3.9, 4.2, -3.6], 0.5, 0.8, "#7a8a9a"))), crowds=FAIRGOERS(30, mood="panic", cheer=0, near=False), sfx=[{"type": "splash", "word": 221}], **SPLIT)
S("wetter", at(223), "square", [A("fisher", 0, -4, 0, "deadpan", faces=[(226, "blank")], look=[0, -0.05])], close(0, -4, side=-1.4),
  vfx=SQV(BEES([0, 6, -4], 900, (8, 6, 6)), {"type": "rain", "count": 300, "box": [3, 6, 3], "centre": [0, 7, -4], "length": 1.2, "opacity": 0.5}), sfx=[{"type": "drip", "word": 225}], **SPLIT)
S("angrier2", at(227), "square", [A("fisher", 0, -4, 0, "scream", clips=[("armsUp", 227)])], med(0, -4, side=2, dist=12, shake=RUMBLE(0, 30, 0.35)), vfx=SQV(BEES([0, 6, -4], 1800, (12, 9, 10))),
  crowds=FAIRGOERS(31, mood="panic", cheer=0, run=True, walk=0.5, near=False), **SPLIT)
S("heldup", at(229), "square", [A("otto", 0, -2, 0, "smug", faces=[(233, "bigHappy")], clips=[("handUpQuick", 230)])], cam([0, 6.4, -2], [1.6, 1.8, 8.5], push=0.2),
  vfx=SQV(BEES([0, 14, -12], 900, (20, 8, 10)), flame_at(hand(0, -2, 0, True)[0], 8.4, hand(0, -2, 0, True)[1], 1.0, 7)) + [props(*held(0, -2, 0, "gold", up=True))], crowds=FAIRGOERS(32, mood="panic", cheer=0, near=False), sfx=[{"type": "bell_pop", "word": 232}], **SPLIT)
S("forhim", at(237), "square", [A("otto", 0, -2, 0, "bigHappy", faces=[(241, "hollowShock")], clips=[HELD("handUpQuick")])], med(0, -2, side=-3, dist=12.5, ty=4.6, whip=10, shake=IMPACT(20)),
  vfx=SQV(BEES([0, 5, -2], 2000, (8, 6, 8), buzz=2.5, centre_keys=[{"f": 0, "v": [0, 14, -22]}, {"f": 25, "v": [0, 5, -2]}]), flame_at(hand(0, -2, 0, True)[0], 8.4, hand(0, -2, 0, True)[1], 1.0, 7)) + [props(*held(0, -2, 0, "gold", up=True))], sound="hit", **SPLIT)
S("ran", at(245), "square", [], wide(0, -6, side=-6, dist=30, h=9, ty=5), vfx=SQV(BEES([0, 6, -4], 1800, (14, 8, 10))),
  crowds=FAIRGOERS(33, mood="panic", cheer=0, walk=1, run=True), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": 2}], **SPLIT)
S("fell", at(247), "square", [A("otto", 0, -2, 0, "scream", clips=[("armsUp", 248)])], cam([0, 1.5, -2], [0.6, 15, 4], push=0.15, shake=IMPACT(8)),
  vfx=SQV(BEES([0, 3, -2], 1500, (7, 6, 7), buzz=2.5)), crowds=FAIRGOERS(34, mood="panic", cheer=0, walk=1, run=True, near=False), sfx=[{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -2}], **SPLIT)
S("buried", at(253), "square", [A("otto", 0, -2, 0, "scream", clips=[HELD("armsUp")])], close(0, -2, side=1.2, dist=8.4), vfx=SQV(BEES([0, 3, -2], 1500, (7, 6, 7), buzz=2.5)), **SPLIT)

# ================================================================ G. the bees around me were sleeping (256-313)
S("coughing", at(256), "square", [A("chimney", 0, 2, 0, "worried", faces=[(259, "disgust")])], med(0, 2, side=2.5, dist=12), vfx=SQV(BEES([0, 7, -12], 1600, (20, 8, 10))) + chim_fx(0, 2, 0, big=True),
  crowds=FAIRGOERS(35, mood="panic", cheer=0, walk=1, run=True, near=False), **SPLIT)
S("noticed", at(264), "square", [A("chimney", 0, 2, 0, "blank", faces=[(267, "worried")], look=[0, 0.05])], close(0, 2, side=-1.4), vfx=SQV() + chim_fx(0, 2, 0, big=True), **SPLIT)
S("around", at(269), "square", [A("chimney", 0, 2, 0, "blank", talk=False)], cam([0, 0.4, 3.6], [1.6, 2.4, 9.5], push=0.08, fov=40),
  vfx=[props(SLEEPING(-2.5, 1, 2.5, 6, 60)), smoke(0, 1.4, 3.5, n=12, size=3, op=0.35, spread=4, rise=2)] + chim_fx(0, 2, 0), sfx=[{"type": "pop_soft", "word": 274}], **SPLIT)
S("sleeping", at(275), "square", [A("chimney", 0, 2, 0, "hollowShock", faces=[(277, "bigHappy")], look=[0, 0.05])], close(0, 2, side=1.4), vfx=chim_fx(0, 2, 0, big=True) + [props(SLEEPING(-2.5, 1, 2.5, 6, 40))],
  sfx=[{"type": "camera_shutter", "word": 277}], **SPLIT)
S("understood", at(278), "square", [A("chimney", 0, 2, 0, "smug", look=[0, -0.04])], close(0, 2, side=-1.6, dist=7.8), vfx=chim_fx(0, 2, 0, big=True), sfx=[{"type": "riser", "at": 0, "lead": 1.84}], **SPLIT)
S("stories", at(282), "squareD", [A("keeper", 0, -12, 0, "dotSmile", look=[0, -0.05])], wide(0, -12, side=5, dist=24, h=9, ty=10),
  vfx=[props(*held(0, -12, 0, "smoke")), smoke(*[hand(0, -12, 0)[0], 2.4, hand(0, -12, 0)[1]], n=12, size=3, op=0.45), BEES([0, 42, -42], 300, (10, 6, 6), buzz=1)],
  sfx=[{"type": "transition", "at": 0}], pop=287)
S("carried", at(291), "squareD", [A("keeper", 0, -12, 0, "happyArcs", clips=[("presentPlate", 293)])], close(0, -12, side=-1.4),
  vfx=[props(*held(0, -12, 0, "smoke")), smoke(-1.45, 3.6, -11.2, n=16, size=3.6, op=0.5, spread=2)], sfx=[{"type": "hiss", "word": 294, "gain": -6}])
S("hookempty", at(296), "square", [], cam([0, 35.5, -39.6], [-3, 33, -27], push=0.08, fov=40, whip=8), vfx=[BEES([0, 40, -42], 200, (8, 4, 6), buzz=1)])
S("waiting", at(306), "square", [], cam([0, 35.5, -39.6], [1.5, 34.5, -31], push=0.08, fov=36), sfx=[{"type": "camera_shutter", "word": 308}])
S("picks", at(309), "square", [A("chimney", 0, 2, 0, "angryTalk", faces=[(312, "grittedAngry")])], close(0, 2, side=1.4, dist=7.8), vfx=chim_fx(0, 2, 0, big=True), **SPLIT)

# ================================================================ H. puff (314-363)
S("ranat", at(314), "square", [A("chimney", 2, 10, None, "grittedAngry", clips=[("runLeaning", -100)], to=[2, 0], talk=False)],
  track([2, 4.4, 10], [6, 4.6, 23], [0, 0, -10]), vfx=SQV(BEES([0, 7, -10], 1800, (18, 9, 12))) + chim_fx(2, 10, 180, follow=0), **SPLIT)
S("thin", at(319), "square", [A("chimney", 0, -2, 0, "worried", faces=[(323, "nervous")])], med(0, -2, side=-2.5), vfx=SQV(BEES([0, 7, -6], 1800, (14, 9, 10))) + chim_fx(0, -2, 0, amount=0.2), **SPLIT)
S("louder", at(325), "square", [A("chimney", 0, -2, 0, "scream", clips=[("armsUp", 327)])], wide(0, -4, side=4, dist=18, h=6, ty=5, shake=RUMBLE(0, 40, 0.4)), vfx=SQV(BEES([0, 7, -4], 3000, (18, 10, 12))), **SPLIT)
S("opened", at(330), "square", [A("chimney", 0, -2, 0, "grittedAngry", clips=[("handUpQuick", 332)])], cam([-1.4, 6.4, -1.2], [1.0, 5.4, 4.8], push=0.08, fov=40),
  vfx=chim_fx(0, -2, 0, amount=[{"f": 0, "v": 0.4}, {"f": fr(332) - fr(330), "v": 0.4}, {"f": fr(332) - fr(330) + 6, "v": 0.9}]), sfx=[{"type": "click", "word": 332}, {"type": "riser_burst", "word": 338, "lead": 2.31}], **SPLIT)
PUFF = lambda x, y, z, s: smoke(x, y, z, n=22, size=s * 0.6, op=0.5, spread=s, rise=3)   # thick smoke whited out whole frames at full size
S("puff1", at(338), "square", [A("chimney", 0, -2, 0, "grittedAngry", clips=[("castForward", -4)], prop="lantern", lantern={"flame": "smoke", "smoke": 1})], med(0, -2, side=2.5, dist=11, shake=IMPACT(0)),
  vfx=SQV(BEES([0, 7, -6], 2400, (16, 9, 12)), PUFF(0, 4, 1, 4)), sfx=[{"type": "pop_b", "at": 0}])
S("puff2", at(339), "square", [A("chimney", 0, -2, 0, "grittedAngry", clips=[("castForward", -4)], prop="lantern", lantern={"flame": "smoke", "smoke": 1})], med(0, -2, side=-4, dist=13, shake=IMPACT(0)),
  vfx=SQV(BEES([0, 7, -6], 1800, (16, 9, 12)), PUFF(0, 4, 1, 6), PUFF(-3, 4, -4, 5)), sfx=[{"type": "pop_c", "at": 0}])
S("puff3", at(340), "square", [A("chimney", 0, -2, 0, "grittedAngry", clips=[("castUpBoth", -4)], prop="lantern", lantern={"flame": "smoke", "smoke": 1})], wide(0, -4, side=2, dist=22, h=7, ty=5, shake=IMPACT(0)),
  vfx=SQV(BEES([0, 8, -8], 1400, (20, 9, 14)), PUFF(0, 4, 1, 8), PUFF(-6, 4, -6, 7), PUFF(6, 4, -6, 7)), sfx=[{"type": "pop_soft_in", "at": 0}])
S("rolled", at(341), "square", [A("chimney", 0, -2, 0, "smug", clips=[HELD("castUpBoth")], talk=False, prop="lantern", lantern={"flame": "smoke", "smoke": 1})], cam([0, 3, -8], [12, 28, 30], push=0.18),
  vfx=SQV(BEES([0, 8, -8], 1500, (30, 9, 20), buzz=1.4, sleepAt=40, sleepFrom=[0, 4], sleepSpeed=0.5)) + [{"type": "smoke", "pos": [0, 0, 6], "wind": [0, -3.5], "amount": 1, "every": 2, "life": 120, "ground": True}],
  crowds=FAIRGOERS(36, mood="stunned", cheer=0, walk=0), sfx=[{"type": "hiss", "at": 0}])
S("slower", at(349), "square", [A("guard", -2.5, -8, 15, "blank", prop="spear", propColor="#d4a020"), A("fisher", 2.5, -8, -15, "worried", faces=[(353, "blank")])],
  med(0, -8, side=1, dist=13, ty=4.1), vfx=SQV(BEES([0, 6, -8], 1200, (20, 6, 14), buzz=[{"f": 0, "v": 1.6}, {"f": 30, "v": 0.6}], sleepAt=10, sleepFrom=[0, 4], sleepSpeed=0.5), smoke(0, 3, -6, n=14, size=8, op=0.4, spread=12, rise=2)), crowds=FAIRGOERS(37, mood="stunned", cheer=0, walk=0, near=False))
S("andslower", at(353), "square", [A("otto", 0, -2, 0, "blank", clips=[HELD("armsUp")])], close(0, -2, side=-1.2), vfx=SQV(BEES([0, 4, -2], 600, (10, 5, 8), buzz=0.6, sleepAt=0, sleepFrom=[0, -2], sleepSpeed=0.4), smoke(0, 3, -2, n=12, size=6, op=0.35, spread=8, rise=2)))
S("silence", at(355), "square", [], wide(0, -6, side=3, dist=30, h=9, ty=5, push=0.12), vfx=SQV(props(SLEEPING(-18, -14, 18, 8, 90, 5)), smoke(0, 2, -6, n=14, size=12, op=0.25, spread=24, rise=1.5)),
  crowds=FAIRGOERS(38, mood="stunned", cheer=0, walk=0))
S("asleepbees", at(357), "square", [A("chimney", 2, -3, -20, "dotSmile", look=[0, 0.05], talk=False)], cam([0, 0, 2], [0, 14, 10], push=0.2),
  vfx=SQV(props(SLEEPING(-6, -4, 6, 6, 120, 7))) + chim_fx(2, -3, -20), sfx=[{"type": "camera_shutter", "word": 360}])

# ================================================================ I. sticky, and the hook (364-417)
S("crawled", at(364), "square", [A("ottoSticky", 0, -2, 10, "disgust", faces=[(367, "deadpan")])], med(0, -2, side=2.5, whip=-8),
  vfx=SQV(props(SLEEPING(-4, -4, 4, 2, 60, 9), box([-1.2, 3.1, -1.4], [0.5, 1.6, 0.3], "#d98f1a"), box([1.1, 2.4, -1.4], [0.4, 1.2, 0.3], "#d98f1a"))), sfx=[{"type": "drip", "word": 368}])
S("staring", at(370), "square", [A("chimney", 0, 2, 180, "blank", talk=False)], cam([0, 4.5, -8], [-3.5, 8, 14], push=0.2),
  vfx=SQV(props(SLEEPING(-14, -12, 14, 6, 80, 11))) + chim_fx(0, 2, 180), crowds=[crowd([-24, -14, -4, -4], 30, "fire", 50, 0, 40, mood="stunned"), crowd([4, -14, 24, -4], 30, "water", -50, 0, 41, mood="stunned")])
S("atme", at(375), "square", [A("chimney", 0, 2, 0, "blank", faces=[(377, "nervous")])], close(0, 2, side=-1.2), vfx=chim_fx(0, 2, 0), crowds=[crowd([-14, -12, 14, -6], 30, "fire", 180, 0, 42, mood="stunned")], **SPLIT)
S("hand", at(378), "square", [A("ottoSticky", -1.6, -2, 50, "worried", faces=[(382, "dotSmile")], clips=[("reachForward", 380)]), A("chimney", 2.6, -1, -100, "blank", talk=False)],
  cam([-1.4, 4.2, -2], [5.2, 4.6, 1.8], push=0.15), vfx=SQV(props(SLEEPING(-5, -5, 5, 3, 50, 13))), sfx=[{"type": "pop_soft_in", "word": 380}])
S("sticky", at(384), "square", [A("chimney", 0, 2, 0, "disgust")], close(0, 2, side=1.4), vfx=chim_fx(0, 2, 0), sfx=[{"type": "drip", "at": 2}])
S("shook", at(385), "square", [A("ottoSticky", -1.8, -2, 75, "bigHappy", clips=[("reachForward", -10)]), A("chimney", 1.8, -2, -75, "happyArcs", clips=[("reachForward", 386)], talk=False)],
  med(0, -2, side=0.5, dist=12, ty=3.8), vfx=SQV(props(SLEEPING(-6, -4, 6, 4, 50, 15))), crowds=FAIRGOERS(39, mood="cheer", cheer=0.5, walk=0, near=False),
  sfx=[{"type": "pop_b", "word": 386}, {"type": "crowd_cheer", "word": 387, "dur": "shot", "gain": -4}])
S("hangs", at(389), "late", [], cam([0, 34.5, -39.6], [3, 30, -24], push=0.15, fov=40), sfx=[{"type": "transition", "at": 0}])
S("high", at(396), "late", [A("chimney", 0, -10, 180, "happyArcs", talk=False)], {"fov": 47, "keys": [{"u": 0, "pos": [2, 4.6, 0], "target": [0, 6, -14]}, {"u": 1, "pos": [4, 9, 12], "target": [0, 36, -40], "ease": "easeInOutSine"}]},
  vfx=[BEES([0, 42, -42], 150, (8, 4, 6), buzz=1)], crowds=FAIRGOERS(40, mood="calm", cheer=0, walk=0.4, near=False))
S("honey", at(402), "late", [A("baker", -2, -6, 15, "bigHappy", clips=[("presentPlate", 403)]), A("grandpa", 2.5, -6, -15, "happyArcs")], med(0, -6, side=1, dist=12.5),
  vfx=[props(cyl([-1.2, 3.4, -4.6], 0.45, 0.9, "#e0a020", glow=0.3), cyl([-1.2, 3.95, -4.6], 0.48, 0.2, "#7a5a3c"))], crowds=FAIRGOERS(41, mood="cheer", cheer=0.3, walk=0.5), sfx=[{"type": "money", "word": 405}])
S("stillcalls", at(408), "late", [A("otto", -1.6, -3, 30, "smug", faces=[(411, "laugh")], clips=[("pointUp", 410)]), A("chimney", 1.8, -3, -30, "deadpan", talk=False)],
  med(0, -3, side=0.5, dist=12), vfx=[props(*held(-1.6, -3, 30, "gold"))] + chim_fx(1.8, -3, -30), crowds=FAIRGOERS(42, mood="calm", cheer=0, walk=0.4, near=False))
S("please", at(413), "late", [A("otto", -1.6, -3, 30, "dotSmile", faces=[(416, "happyArcs")], clips=[("handUpQuick", 416)]), A("chimney", 1.8, -3, -30, "smug", faces=[(417, "bigHappy")], talk=False)],
  close(0, -3, side=0.3, dist=9.5, ty=4.5), vfx=[props(*held(-1.6, -3, 30, "gold"))] + chim_fx(1.8, -3, -30), crowds=FAIRGOERS(43, mood="calm", cheer=0, walk=0.3, near=False), sfx=[{"type": "bell_pop", "word": 417}])

# ---------------------------------------------------------------- live faces: anyone left on one face gets a second one half-way
for i, s in enumerate(shots):
    nxt_cue = shots[i + 1]["cue"] if i + 1 < len(shots) else len(WORDS)
    if nxt_cue - s["cue"] >= 3:
        for a in s["actors"]:
            if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
                a["faces"].append({"word": (s["cue"] + nxt_cue) // 2, "v": PAIR[a["faces"][0]["v"]]})
    del s["_scene"]
    if not SHOT_SFX: s.pop("sfx", None); s.pop("sound", None)

story = {"audio": "audio/lanterns.wav", "names": ["Otto", "Chimney", "Grandpa"], "sfx": ["Crack", "Puff"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(f"{len(shots)} shots for {len(WORDS)} words")
