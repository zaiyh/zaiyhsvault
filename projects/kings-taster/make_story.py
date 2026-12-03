"""Writes story.json for "kings-taster" (I BECAME THE KING'S TASTER...). One line per shot, with the word it starts on.
usage: python projects/kings-taster/make_story.py   (from the studio folder), then build-video.ts and spacing_check.py

Places: a modern classroom (kitchen set, default look), the castle kitchen and the great hall (kitchen set restyled:
stone walls, flagstone floor, timber beams, candle chandeliers; furniture.py), and the castle courtyard (fireCourtyard).
User rules applied: nobody touches anybody or goes through anything, with a comfortable gap (spacing_check.py);
faces alive (talk, looks, two expressions per actor); walkers travel; no table side-on between people.
"""
import json, os, math, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from furniture import chair, throne, chandelier, B, C

WT = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
fr = lambda i: round(WT[i]["t"] * 30)
shots = []

# ---------------------------------------------------------------- looks
HALL_L = {"lights": {"hemi": {"sky": "#e8dccc", "ground": "#8a7a6a", "intensity": 1.8}, "key": {"color": "#ffe6c8", "intensity": 2.0, "from": [0.5, 0.8, 0.7], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.32, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.3, "intensity": 1.0},
                   "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 1.0, 0.95], "gamma": 1, "vignette": 0}}}
MORN_L = {"lights": {"hemi": {"sky": "#e4e8f2", "ground": "#8a8278", "intensity": 2.0}, "key": {"color": "#fff4e2", "intensity": 2.3, "from": [-0.6, 0.7, 0.6], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.05, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.3, "intensity": 1.0},
                   "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 1.0, 1.0], "gamma": 1, "vignette": 0}}}
CLASS_L = {"lights": {"hemi": {"sky": "#e6e6ee", "ground": "#8a8a8a", "intensity": 1.9}, "key": {"color": "#f4f6ff", "intensity": 1.8, "from": [0.5, 0.8, 0.7], "shadow": True}}}
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06, "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.35, "cloudScale": 1.3, "cloudSeed": 7}
YARD_L = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.004},
          "lights": {"hemi": {"sky": "#e4eaff", "ground": "#c0b8ac", "intensity": 2.4}, "key": {"color": "#fff0d8", "intensity": 3.6, "from": [0.3, 0.8, 0.9], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 1.12, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.4, "intensity": 1},
                   "grade": {"saturation": 1, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}

STONE = {"chairs": [], "table": None, "floorStyle": "flagstone", "tileBand": None, "stoneBand": None,
         "wall": "#9a9286", "wallDark": "#7e776c", "mortar": "#5a544c", "brickRows": 10, "brickRepeat": 7,
         "ceiling": "#8a8276", "beams": {"spacing": 6, "color": "#5a3c24", "depth": 0.9},
         "window": {"z": -3, "width": 4.4, "y0": 3.4, "y1": 7.6, "glow": 0.95}}
KITCH = {**STONE, "wall": "#8e8274", "wallDark": "#6e6458", "floorStone": {"light": "#a89884", "dark": "#7e705e"}, "window": {"z": -6, "width": 3.6, "y0": 4.2, "y1": 7.6, "glow": 0.95}}
SCENES = {
    "class": dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=CLASS_L, shadow={"focus": [0, 2, -3], "extent": 24}),
    "kitchen": dict(set="kitchen", setParams=KITCH, look="INTERIOR_NEUTRAL", lookOverrides=HALL_L, shadow={"focus": [0, 2, -4], "extent": 26}),
    "hall": dict(set="kitchen", setParams=STONE, look="INTERIOR_NEUTRAL", lookOverrides=HALL_L, shadow={"focus": [0, 2, -4], "extent": 26}),
    "morning": dict(set="kitchen", setParams={**STONE, "window": {**STONE["window"], "glow": 1.15}}, look="INTERIOR_NEUTRAL", lookOverrides=MORN_L, shadow={"focus": [3, 2, -6], "extent": 26}),
    "yard": dict(set="fireCourtyard", setParams={"carpet": None, "stone": "#b08a70", "stoneDark": "#7e5e4c", "floor": "#c0a890", "floorDark": "#8e7664", "mortar": "#5e4a3e"}, look="DAY_SUN", lookOverrides=YARD_L, shadow={"focus": [0, 0, -12], "extent": 40}),
}

# ---------------------------------------------------------------- props
def props(*items, **kw): return {"type": "props", "items": [dict(i) for i in items], **kw}
WOOD, DARK = "#8a5e38", "#5a3a22"
TY = 3.0   # table top height
def TABLE(x=0, z=-0.6, L=12, W=2.4):
    it = [B((x, TY - 0.14, z), (L, 0.28, W), WOOD), B((x, TY + 0.02, z), (L + 0.2, 0.05, W + 0.2), "#efe6d4"),       # top, white cloth
          B((x, TY + 0.05, z), (L - 1, 0.04, 0.8), "#9a1f34")]                                                        # red runner
    for sx in (-1, 1):
        for sz in (-1, 1): it.append(B((x + sx * (L / 2 - 0.5), (TY - 0.28) / 2, z + sz * (W / 2 - 0.4)), (0.4, TY - 0.28, 0.4), DARK))
    return it
def BOWL(x, z, y=TY, soup="#9a6a2a"):
    return [C((x, y + 0.25, z), 0.55, 0.5, "#e8e0d0", r2=0.4), C((x, y + 0.47, z), 0.47, 0.06, soup)]
def PIE(x, z, y=TY): return [C((x, y + 0.08, z), 0.9, 0.12, "#d8d0c4"), C((x, y + 0.32, z), 0.75, 0.38, "#d89a48"), C((x, y + 0.53, z), 0.7, 0.06, "#e8b468")]
def MUSH(x, z, y=TY): return [C((x, y + 0.14, z), 0.08, 0.28, "#f2ece0"), C((x, y + 0.32, z), 0.2, 0.12, "#c8342a", r2=0.22)]
def MUSHROOMS(x0, z, n=8, step=0.6): return [i for k in range(n) for i in MUSH(x0 + k * step, z)]
def CHICKEN(x, z, y=TY, split=False):
    plate = [C((x, y + 0.05, z), 1.0, 0.1, "#d8d0c4")]
    if not split:
        return plate + [B((x, y + 0.45, z), (1.2, 0.7, 0.9), "#b06a2a"), B((x - 0.75, y + 0.55, z - 0.25), (0.6, 0.22, 0.22), "#a05a22", rotZ=25),
                        B((x - 0.75, y + 0.55, z + 0.25), (0.6, 0.22, 0.22), "#a05a22", rotZ=25), C((x - 1.05, y + 0.66, z - 0.25), 0.09, 0.2, "#f2ece0", rotZ=90),
                        C((x - 1.05, y + 0.66, z + 0.25), 0.09, 0.2, "#f2ece0", rotZ=90)]
    return plate + [B((x - 0.45, y + 0.4, z), (0.6, 0.6, 0.9), "#b06a2a", rotZ=-12), B((x + 0.45, y + 0.4, z), (0.6, 0.6, 0.9), "#b06a2a", rotZ=12),
                    B((x, y + 0.2, z), (0.5, 0.06, 0.12), "#c8ccd2"), B((x + 0.36, y + 0.2, z), (0.22, 0.1, 0.16), "#4a2e1c")]   # the tiny knife
def CHEESE(x, z, y=TY): return [C((x, y + 0.05, z), 0.8, 0.1, "#8a5e38"), B((x, y + 0.35, z), (0.9, 0.5, 0.7), "#e8c24a", rotY=20), B((x + 0.15, y + 0.62, z - 0.1), (0.14, 0.05, 0.14), "#b89a3a")]
def CUP(x, y, z): return [C((x, y, z), 0.22, 0.5, "#e8b830", r2=0.16), C((x, y - 0.35, z), 0.08, 0.25, "#e8b830"), C((x, y - 0.5, z), 0.2, 0.06, "#e8b830")]
def BOTTLE(x, z, y=0.3, lying=False):
    if lying: return [C((x, 0.22, z), 0.22, 0.7, "#2fae4a", rotZ=90, glow=0.25), C((x + 0.45, 0.22, z), 0.08, 0.22, "#5a3a22", rotZ=90)]
    return [C((x, y, z), 0.22, 0.6, "#2fae4a", glow=0.25), C((x, y + 0.4, z), 0.08, 0.22, "#5a3a22")]
def RAISINS(x, y, z, n=14, r=0.55, seed=3):
    out = []
    for k in range(n):
        a = k * 2.4 + seed; d = r * ((k * 37 % 10) / 10)
        out.append(B((x + math.cos(a) * d, y, z + math.sin(a) * d), (0.14, 0.1, 0.12), "#3a1e2a"))
    return out
def CART(x, z, rot=0):
    it = [B((x, 1.9, z), (3.2, 0.25, 2.0), WOOD, rotY=rot), B((x, 1.2, z), (3.0, 1.2, 1.8), DARK, rotY=rot),
          C((x, 2.4, z), 0.85, 0.75, "#f2e6d8"), C((x, 2.82, z), 0.88, 0.1, "#e86a8a"), C((x, 3.1, z), 0.55, 0.5, "#f2e6d8"), C((x, 3.38, z), 0.58, 0.08, "#e86a8a")]
    it += RAISINS(x, 2.9, z, 12, 0.7) + RAISINS(x, 3.45, z, 7, 0.4, 5)
    for sx in (-1, 1):
        for sz in (-1, 1): it.append(C((x + sx * 1.2, 0.4, z + sz * 0.95), 0.4, 0.15, "#3a2a1c", rotX=90))
    return it
def SOUPBLOB(x, y, z): return [C((x, y, z), 0.55, 0.16, "#9a6a2a"), C((x - 0.45, y - 0.4, z + 0.3), 0.08, 0.6, "#9a6a2a"), C((x + 0.4, y - 0.55, z + 0.25), 0.08, 0.8, "#9a6a2a")]
def own(items, who): return [{**i, "seatOf": who} for i in items]   # held or worn by `who`: not counted against them
def BUSH(x, z, w=3.2, h=3.4, d=1.6): return [B((x, h / 2, z), (w, h, d), "#3a6a2c"), B((x, h + 0.25, z), (w - 0.6, 0.5, d - 0.4), "#4a7a34")]
def DECOR():
    """shields, candle sconces and a long rug: detail on the walls and floor of the hall"""
    it = []
    for x in (-13, -4.5, 4.5, 13):
        it += [C((x, 6.0, -10.55), 0.9, 0.12, "#c8ccd2", rotX=90), C((x, 6.0, -10.45), 0.6, 0.1, "#2348a8" if x < 0 else "#9a1f34", rotX=90), B((x, 6.0, -10.38), (0.2, 1.0, 0.06), "#e8b830")]
    for x in (-11, 11, -2.6, 2.6):
        it += [B((x, 4.3, -10.5), (0.25, 0.5, 0.35), "#2a2624"), C((x, 4.75, -10.3), 0.12, 0.4, "#f2ead8"), C((x, 5.07, -10.3), 0.06, 0.18, "#ffc070", r2=0.1, glow=2.2)]
    it += [B((0, 0.02, 3.5), (5.0, 0.04, 9.0), "#7a1a2c"), B((0, 0.03, 3.5), (4.2, 0.04, 8.2), "#a8283a")]
    return it
def BANNERS(): return DECOR() +  [B((x, 7.0, -10.6), (2.0, 5.0, 0.12), "#9a1f34") for x in (-9, 9)] + [B((x, 7.4, -10.5), (0.9, 0.9, 0.1), "#e8b830") for x in (-9, 9)]
def HEARTH(x=0, z=-10.2):
    return [B((x, 2.6, z), (8.0, 5.2, 1.4), "#6e6458"), B((x, 1.6, z + 0.3), (5.2, 3.2, 1.0), "#1e1814"), B((x, 5.4, z + 0.4), (8.6, 0.5, 2.0), "#7e7468"),
            B((x - 1.0, 0.3, z + 0.2), (2.4, 0.3, 0.5), "#5a3a22"), B((x + 0.8, 0.45, z + 0.3), (2.2, 0.3, 0.5), "#4a2e1c", rotY=20),
            C((x + 2.6, 3.6, z + 1.0), 0.6, 0.8, "#2a2624"), C((x - 2.8, 6.4, z + 0.8), 0.45, 0.12, "#6a4a30", rotX=90)]
def KTABLE(x=0, z=-2.5): return TABLE(x, z, 9, 2.2) + [C((x - 2.5, TY + 0.35, z), 0.5, 0.7, "#c8a060"), B((x + 1.5, TY + 0.15, z), (1.2, 0.3, 0.8), "#c87a3a"),
                                                       C((x + 3.4, TY + 0.25, z - 0.3), 0.35, 0.5, "#7a9a3a")] + BOWL(x - 0.6, z + 0.3)
def DESK(x, z, owner=None):
    it = [B((x, 2.95, z + 1.7), (3.2, 0.2, 2.0), "#c8a468"), B((x - 1.5, 1.42, z + 1.7), (0.2, 2.85, 1.8), "#9a9aa2"), B((x + 1.5, 1.42, z + 1.7), (0.2, 2.85, 1.8), "#9a9aa2"),
          B((x + 0.4, 3.12, z + 1.6), (1.2, 0.14, 0.9), "#f4f2ee"), B((x - 0.7, 3.14, z + 1.9), (0.7, 0.18, 0.5), "#3a6aa8")]
    return [{**i, "seatOf": owner} if owner else i for i in it]
def KIDCHAIR(x, z, owner=None): return chair(x, z, 0, owner, wood="#c8ccd2", dark="#7a7e86", cushion="#3a6aa8")

HALL_DRESS = lambda: throne(0, -8.5, owner="king") + TABLE() + chandelier(-6, -3) + chandelier(6, -3) + chandelier(0, 4) + BANNERS()
DRESS = {
    "hall": HALL_DRESS,
    "morning": lambda: throne(0, -8.5, owner="king") + chair(6.5, -8.5, -15, owner="tasterHat") + chandelier(-6, -3) + chandelier(6, -3) + chandelier(0, 4) + BANNERS(),
    "kitchen": lambda: HEARTH() + KTABLE() + chandelier(0, 0, n=5),
    "class": lambda: [i for k, (dx, dz) in enumerate([(-6.5, -7), (6.5, -7), (-6.5, 1), (6.5, 1)]) for i in KIDCHAIR(dx, dz, "taster" if k == 0 else None) + DESK(dx, dz, "taster" if k == 0 else None)]
                     + [B((0, 6.4, -10.6), (10, 4.2, 0.2), "#2e4a3a"), B((0, 6.4, -10.45), (9.4, 3.6, 0.1), "#36584a"),            # chalkboard
                        B((-2, 7.2, -10.38), (3.0, 0.12, 0.04), "#e8e8e0"), B((1.8, 6.2, -10.38), (4.0, 0.12, 0.04), "#e8e8e0")],
    "yard": lambda: BUSH(-1.5, -16) + BUSH(2.0, -16) + BUSH(5.5, -16) + BUSH(-5.0, -16) + [B((3, 12.5, -21.6), (3.2, 4.0, 0.4), "#1e1410"), B((3, 10.4, -21.3), (3.8, 0.4, 0.9), "#7a5048")],
}
FLAMES = {"kitchen": [{"type": "flame", "pos": [0, 1.0, -9.6], "size": 1.4, "light": 6}]}

# ---------------------------------------------------------------- actors
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), **kw):
    a = {"character": ch, "pos": [x, z], **({} if yaw is None else {"yaw": yaw}), "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if clips: a["clips"] = [({"clip": c, "word": w} if w >= 0 else {"clip": c, "at": w}) for c, w in clips]
    a.update(kw); return a
HELD = lambda clip: (clip, -10)
# hand positions (right hand, character space: x to the character's right is -x, z forward): rest, reachForward, castForward, handUpQuick, presentPlate
HAND = {"rest": (-1.5, 2.0, 0.0), "reachForward": (-1.5, 3.06, 1.77), "castForward": (-1.5, 4.17, 1.99), "handUpQuick": (-1.7, 5.0, 1.73), "presentPlate": (-1.5, 3.65, 1.97)}
def hand(x, z, yaw, clip="rest"):
    lx, y, lz = HAND[clip]; a = math.radians(yaw or 0)
    return (x + lx * math.cos(a) + lz * math.sin(a), y, z - lx * math.sin(a) + lz * math.cos(a))

# standard places in the hall (the table runs along x at z -0.6, the throne stands at z -8.5)
T = (0, -4.5)        # the taster, behind the table, facing the camera
KING = (0, -8.5)     # on the throne
COOK = (-7.4, -4.8); DOC = (7.4, -4.8); NEPH = (-7.0, -8.5); G1 = (-12.5, -7.6); G2 = (12.5, -7.6)

# ---------------------------------------------------------------- camera (push-ins 15-25 %, close-ups at most 8 %)
def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, rise=0, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    p1 = list(to) if to else [p0[i] + (t[i] - p0[i]) * (min(push, 0.08) if near else push) for i in range(3)]; p1[1] += rise
    if not to: p1[0] += 0.6 * (1 if p0[0] >= t[0] else -1) * (-1 if len(shots) % 2 else 1)
    keys = [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}] if whip else [{"u": 0, "pos": p0, "target": t}]
    keys.append({"u": 1, "pos": p1, "target": t, "ease": "linear"})
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def med(x, z, side=2.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.4, dist=8.0, h=4.9, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=5, dist=24, h=7.5, ty=4.5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, push=0.0, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] + (t1[i] - frm[i] - delta[i]) * push for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
TREMBLE = lambda f=0, n=25: [{"f0": f, "f1": f + n, "ampDeg": [0.25, 0.35], "mode": "random"}]

def crowd(area, n, facing=0, mood="calm", cheer=0.0, seed=1, **kw): return {"palette": "town", "count": n, "area": list(area), "facing": facing, "cheer": cheer, "seed": seed, "mood": mood, **kw}
def COURT(mood="stunned", cheer=0.0, seed=1):
    """courtiers in the two back corners of the hall, clear of the throne, the guards and the walkway"""
    return [crowd([-14.5, -10.5, -10, -4.5], 8, 30, mood, cheer, seed), crowd([10, -10.5, 14.5, -4.5], 8, -30, mood, cheer, seed + 2)]

# ---------------------------------------------------------------- the shot writer
POPS = ["pop_soft_in", "pop_b", "pop_c", "pop_soft"]; WHOOSH = ["whoosh_air", "whoosh_short"]
_k = {"pop": 0, "whoosh": 0}
def nxt(kind):
    seq = POPS if kind == "pop" else WHOOSH; v = seq[_k[kind] % len(seq)]; _k[kind] += 1; return v
TALKERS = {"neutralTalk", "bigHappy", "smug", "angryTalk", "dotSmile", "worried", "deadpan", "happyArcs", "angryFrown", "nervous", "laugh", "blank", "disgust"}

def S(id, cue, scene, actors, camera, vfx=(), crowds=(), sfx=(), pop=None, dress=True, extra=(), talk=True, **over):
    items = (DRESS[scene]() if dress and scene in DRESS else []) + list(extra)
    vfx = list(vfx) + ([props(*items)] if items else []) + (FLAMES.get(scene, []) if dress else [])
    for i, a in enumerate(actors):
        if a.get("talk") is False: del a["talk"]
        elif talk and "talk" not in a and i == 0 and a["character"].startswith("taster") and a["faces"][0]["v"] in TALKERS: a["talk"] = True
    s = {"id": f"{len(shots) + 1:02d}_{id}", "cue": cue, **json.loads(json.dumps(SCENES[scene])), "actors": actors, "camera": camera}
    if vfx: s["vfx"] = vfx
    if crowds: s["crowds"] = list(crowds)
    sx = list(sfx)
    if any(k.get("f") == -1 for k in camera["keys"]): sx.append({"type": nxt("whoosh"), "at": 0})
    if pop is not None: sx.append({"type": nxt("pop"), "word": pop})
    if scene == "kitchen" and dress: sx.append({"type": "fire", "at": 0, "dur": "shot", "gain": -10})
    s["_scene"] = scene
    s.update(over)
    if sx: s["sfx"] = sx
    shots.append(s)

tx, tz = T
# ================================================================ 1. history class -> castle kitchen (0-16)
S("class", 0, "class", [A("taster", -6.5, -7, 0, "deadpan", faces=[(2, "eyesClosedTalk")], clips=[HELD("sit")], talk=False)],
  cam([-6.5, 3.6, -6], [-1.5, 6.5, 6], push=0.2), extra=[], pop=None, sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
S("woke", 6, "kitchen", [A("taster", 0, -5.5, 0, "eyesClosedTalk", faces=[(7, "hollowShock"), (9, "blank")], look=[0, -0.02])], close(0, -5.5, side=-1.2, whip=-8), sound="hit", talk=False)
S("castle", 10, "kitchen", [A("taster", 0, -5.5, 0, "blank", faces=[(13, "worried")], look=[0.04, -0.02]), A("cook", -8, -6.5, 30, "happyArcs", faces=[(14, "dotSmile")], clips=[("wave", 12)])],
  cam([0, 4.5, -6], [9, 9, 14], push=0.2), sfx=[{"type": "transition", "at": 0}], pop=16)

# ================================================================ 2. pushed to the table, the taster ran away (17-34)
S("pushed", 17, "hall", [A("taster", 13, -4.4, None, "worried", faces=[(23, "nervous")], clips=[("walk", -100)], to=[4.9, -4.4], talk=False, look=[0.04, 0]),
                         A("guard", 19.5, -4.4, None, "angryFrown", faces=[(24, "angryTalk")], clips=[("walk", -100), ("reachForward", 19)], to=[11.4, -4.4], talk=[19, 26])],
  track([15, 4, -4.4], [20, 6.5, 13.5], [-8.5, 0, 0]), sfx=[{"type": "transition", "at": 0}])
S("ranaway", 27, "yard", [A("oldTaster", 2, -2, 180, "scream", clips=[("runLeaning", -100)], path=[{"u": 0, "pos": [2, -2]}, {"u": 1, "pos": [0.5, -17]}], talk=False)],
  cam([1.5, 4, -9], [5, 6, 12], push=0.15, whip=9), dress=False, extra=BUSH(-6, -16) + BUSH(8, -16), sfx=[{"type": "whoosh_quick", "word": 33}])

# ================================================================ 3. pickiest eater, the soup (35-53)
S("pickiest", 35, "hall", [A("taster", tx, tz, 0, "smug", faces=[(38, "deadpan")])], med(tx, tz, side=1.5, dist=12.5), pop=38)
S("school", 40, "hall", [A("taster", tx, tz, 0, "deadpan", faces=[(42, "smug")], look=[-0.03, 0])], close(tx, tz, side=-1.2))
S("sniffed", 44, "hall", [A("taster", tx, tz, 0, "smug", faces=[(47, "disgust")], clips=[("reachForward", 47)], look=[0, 0.05]),
                          A("cook", *COOK, 35, "dotSmile", faces=[(49, "worried")], look=[0.05, 0])],
  cam([-1.5, 3.6, -2.5], [-5.5, 6.2, 7.5], push=0.2), extra=BOWL(-0.9, -1.3), pop=49)
S("nothanks", 50, "hall", [A("taster", tx, tz, 0, "disgust", faces=[(52, "angryTalk")], clips=[("shrugOut", 52)])], close(tx, tz, side=1.2, whip=7), extra=BOWL(-0.9, -1.3))
S("tipped", 54, "hall", [A("cook", -12, -3.0, -90, "worried", faces=[(57, "blank")], clips=[("castForward", 55)], talk=False)],
  cam([-12.5, 4.6, -3.0], [-2.0, 6.0, 7.5], push=0.18), extra=own(BOWL(*[hand(-12, -3.0, -90, "castForward")[i] for i in (0, 2)], y=hand(-12, -3.0, -90, "castForward")[1] - 0.25), "cook"),
  sfx=[{"type": "splash", "word": 59, "gain": -6}])

# ================================================================ 4. the spy (61-77)
S("somehow", 61, "yard", [A("spy", 2, -18.0, 0, "smug", faces=[(63, "blank")], look=[0, -0.05], talk=False)],
  cam([2.6, 6, -18], [3, 13.5, -6], push=0.15), sfx=[{"type": "whoosh_quick", "word": 63}])
S("landed", 64, "yard", [A("spy", 2, -18.0, 0, "hollowShock", faces=[(67, "grittedAngry")], talk=False)], close(2, -18.0, side=1.6, dist=8.2, h=5.2),
  extra=own(SOUPBLOB(2, 5.45, -18.0), "spy"), vfx=[{"type": "steam", "pos": [2, 5.6, -18], "count": 6, "spread": 0.6, "rise": 1.2, "size": 0.9, "opacity": 0.35}],
  camera_shake=None, sfx=[{"type": "splash", "at": 0, "gain": -2}, {"type": "drip", "word": 68}])
shots[-1]["camera"]["shake"] = IMPACT(0); shots[-1].pop("camera_shake", None)
S("poison", 71, "yard", [A("spy", 2, -18.0, 0, "scream", faces=[(73, "angryTalk")], talk=[71, 72])], close(2, -18.0, side=-1.2, dist=7.8, h=5.0, whip=-8),
  extra=own(SOUPBLOB(2, 5.45, -18.0), "spy"), vfx=[], sound="hit")
S("ranoff", 75, "yard", [A("spy", 2, -18.0, None, "scream", clips=[("runLeaning", -100)], path=[{"u": 0, "pos": [2, -12.6]}, {"u": 1, "pos": [14, -10.6]}], talk=False)],
  cam([6, 3.5, -14], [-4, 5, 2], push=0.1), extra=BOTTLE(-1.2, -12.6, lying=True), pop=76)
shots[-1]["vfx"].append(props(*own(SOUPBLOB(2, 5.45, -12.6), "spy"), follow=0))

# ================================================================ 5. the pie and the mushrooms (78-103)
S("pie", 78, "hall", [A("cook", *COOK, 35, "bigHappy", faces=[(80, "dotSmile")], clips=[HELD("presentPlate")]), A("taster", tx, tz, 0, "blank", faces=[(81, "worried")], look=[0, 0.05], talk=False)],
  cam([-1, 3.4, -1.5], [3.5, 6.0, 8.0], push=0.2), extra=PIE(-0.6, -1.0), pop=81)
S("picked", 82, "hall", [A("taster", tx, tz, 0, "smug", faces=[(86, "disgust")], clips=[("reachForward", 83)], look=[0, 0.05])],
  cam([0, 3.2, -1.4], [2.6, 7.8, 2.6], push=0.12), extra=PIE(-0.6, -1.0) + MUSHROOMS(1.0, -1.6, 3), sfx=[{"type": "click", "word": 85}, {"type": "click", "word": 86}])
S("lined", 88, "hall", [A("taster", tx, tz, 0, "smug", faces=[(91, "happyArcs")], look=[0, 0.05])],
  cam([0.5, 3.3, -1.4], [2.2, 3.8, 5.5], push=0.15), extra=PIE(-2.6, -0.8) + MUSHROOMS(-1.6, -1.6, 8, 0.55), sfx=[{"type": "pop_soft", "word": 89}, {"type": "pop_c", "word": 91}])
S("doctor", 94, "hall", [A("doctor", *DOC, -35, "blank", faces=[(97, "hollowShock")], look=[-0.05, 0.03], talk=False)], close(DOC[0], DOC[1], side=-1.6, whip=8), sound="hit")
S("deadly", 98, "hall", [A("doctor", *DOC, -35, "hollowShock", faces=[(101, "scream")], clips=[("reachForward", 100)], talk=[98, 103]),
                         A("taster", tx, tz, 0, "blank", faces=[(102, "hollowShock")], talk=False)],
  cam([2.2, 3.4, -2.6], [0.8, 4.6, 8.5], push=0.2, shake=TREMBLE(fr(102) - fr(98), 20)), extra=MUSHROOMS(-1.6, -1.6, 8, 0.55), sfx=[{"type": "riser", "word": 102, "lead": 1.84}])

# ================================================================ 6. chicken and the knife (104-128)
S("chicken", 104, "hall", [A("cook", *COOK, 35, "bigHappy", faces=[(107, "laugh")], clips=[HELD("presentPlate")], talk=[104, 108])],
  med(COOK[0], COOK[1], side=3.5, dist=11.5, whip=-8), extra=CHICKEN(-3.4, -1.0), pop=107)
S("refused", 109, "hall", [A("taster", tx, tz, 0, "disgust", faces=[(113, "angryTalk")], clips=[("shrugOut", 111)])], med(tx, tz, side=-1.5, dist=12),
  extra=CHICKEN(-0.4, -1.0), sfx=[{"type": "click", "word": 111}])
S("skin", 114, "hall", [A("taster", tx, tz, 0, "deadpan", faces=[(117, "disgust")], look=[0, 0.04])], close(tx, tz, side=1.3, dist=7.8), extra=CHICKEN(-0.4, -1.0))
S("cut", 118, "hall", [A("guard", -5.4, -5.0, 25, "angryFrown", faces=[(121, "blank")], clips=[("castForward", 120)], talk=False),
                       A("guard2", 5.4, -5.0, -25, "angryFrown", faces=[(122, "blank")], talk=False)],
  cam([0, 3.4, -1.5], [1.5, 6.0, 9.5], push=0.2), extra=CHICKEN(-0.4, -1.0), sfx=[{"type": "whoosh_quick", "word": 120}], dress=True)
S("knife", 124, "hall", [], cam([-0.4, 3.2, -1.0], [0.6, 4.6, 3.4], push=0.06, shake=IMPACT(fr(127) - fr(124))), extra=CHICKEN(-0.4, -1.0, split=True),
  sfx=[{"type": "camera_shutter", "word": 127}], sound="hit")

# ================================================================ 7. everyone stares, the cheese (129-151)
S("staring", 129, "hall", [A("king", *KING, 0, "blank", faces=[(131, "hollowShock")], clips=[HELD("sit")], look=[0, 0.03], talk=False),
                           A("doctor", *DOC, -35, "blank", look=[-0.05, 0.02], talk=False), A("cook", *COOK, 35, "blank", look=[0.05, 0.02], talk=False),
                           A("nephew", *NEPH, 20, "angryFrown", faces=[(133, "grittedAngry")], look=[0.05, 0.02], talk=False)],
  wide(0, -6, side=-3, dist=22, h=7, whip=-10), crowds=COURT("stunned", seed=3), sfx=[{"type": "riser_burst", "word": 134, "lead": 2.31}])
S("atme", 134, "hall", [A("taster", tx, tz, 0, "nervous", faces=[(136, "hollowShock")], look=[0.04, 0])], close(tx, tz, side=-1.4, dist=7.6), talk=False, sound="hit")
S("cheese", 137, "hall", [A("taster", tx, tz, 0, "disgust", faces=[(140, "grittedAngry")], clips=[("shrugOut", 139)])], med(tx, tz, side=2, dist=12),
  extra=CHEESE(-0.4, -1.0), sfx=[{"type": "pop_b", "word": 141}])
S("feet", 142, "hall", [A("taster", tx, tz, 0, "disgust", faces=[(145, "grittedAngry")])], close(tx, tz, side=-1.3),
  extra=CHEESE(-1.2, -0.8), vfx=[{"type": "steam", "pos": [-1.2, 3.7, -0.8], "count": 5, "spread": 0.4, "rise": 0.7, "size": 0.45, "color": "#9aa85a", "opacity": 0.3}])
S("oldcheese", 147, "hall", [A("guard2", 5.4, -5.0, -25, "deadpan", faces=[(150, "blank")], talk=False), A("doctor", 11.0, -2.6, -40, "deadpan", faces=[(151, "smug")], talk=False)],
  cam([4.0, 3.6, -2.2], [-1.0, 5.2, 8.5], push=0.2), extra=CHEESE(-0.4, -1.0), sfx=[{"type": "click", "word": 150}])

# ================================================================ 8. the king stands: "This child fears nothing on a plate!" (152-168)
KSTAND = [{"word": 154, "pos": [0, -8.5]}, {"word": 156, "pos": [0, -5.9]}]
S("stood", 152, "hall", [A("king", 0, -8.5, 0, "blank", faces=[(155, "bigHappy")], clips=[HELD("sit"), ("standUp", 155)], path=KSTAND, talk=False)],
  cam([0, 4.2, -7.2], [2.5, 4.6, 6.5], push=0.2), crowds=COURT("stunned", seed=5), sfx=[{"type": "whoosh_quick", "word": 155}])
S("cup", 157, "hall", [A("king", 0, -5.9, 0, "bigHappy", faces=[(160, "angryTalk")], clips=[("handUpQuick", 157)], talk=[157, 161])],
  med(0, -5.9, side=-2.0, dist=12.5, ty=4.4), crowds=COURT("stunned", seed=6), extra=CUP(*hand(0, -5.9, 0, "handUpQuick")) if False else [], pop=158)
_hx, _hy, _hz = hand(0, -5.9, 0, "handUpQuick"); shots[-1]["vfx"][0]["items"] += own(CUP(_hx, _hy + 0.35, _hz), "king")
S("fears", 162, "hall", [A("king", 0, -5.9, 0, "angryTalk", faces=[(164, "bigHappy")], clips=[HELD("handUpQuick")], talk=[162, 168])], close(0, -5.9, side=1.2, dist=8.0),
  sound="hit")
shots[-1]["vfx"][0]["items"] += own(CUP(_hx, _hy + 0.35, _hz), "king")
S("plate", 165, "hall", [A("king", 0, -5.9, 0, "bigHappy", faces=[(167, "laugh")], clips=[HELD("handUpQuick")], talk=[165, 168]),
                         A("taster", 8.5, -1.0, -60, "blank", faces=[(167, "bigHappy")], look=[-0.05, -0.02], talk=False)],
  wide(2, -4, side=-4, dist=24, h=6.5), crowds=COURT("cheer", 0.5, seed=7), sfx=[{"type": "crowd_cheer", "word": 166, "dur": "shot", "gain": -6}])
shots[-1]["vfx"][0]["items"] += own(CUP(_hx, _hy + 0.35, _hz), "king")

# ================================================================ 9. the next morning: hat, medal, chair (169-184)
TC = (6.5, -8.5)   # the taster's own chair beside the throne
S("morning", 169, "morning", [A("king", *KING, 0, "happyArcs", clips=[HELD("sit")], talk=False), A("guard", *G1, 40, "neutralTalk", talk=False), A("guard2", *G2, -40, "neutralTalk", talk=False)],
  wide(0, -6, side=6, dist=26, h=9, whip=10), sfx=[{"type": "transition", "at": 0}])
S("velvet", 172, "morning", [A("tasterHat", 4.5, -3.0, -10, "bigHappy", faces=[(176, "laugh")], look=[0, -0.04])], close(4.5, -3.0, side=-1.2, dist=7.8),
  sfx=[{"type": "bell_pop", "word": 176}, {"type": "money", "word": 175, "gain": -4}])
S("chair", 178, "morning", [A("king", *KING, 0, "dotSmile", faces=[(182, "happyArcs")], clips=[HELD("sit")], talk=False),
                            A("tasterHat", *TC, -15, "smug", faces=[(181, "bigHappy")], clips=[HELD("sitLap")])],
  cam([3.2, 3.4, -8.0], [6.5, 6.2, 12], push=0.2), pop=181)

# ================================================================ 10. the dessert cart and the raisin (185-216)
CART_PATH = [{"u": 0, "pos": [15.5, -1.5]}, {"u": 1, "pos": [8.5, -1.5]}]
S("cart", 185, "morning", [A("cook", 13.0, -1.5, None, "bigHappy", faces=[(189, "laugh")], clips=[("walk", -100)], path=[{"u": 0, "pos": [13.0, -1.5]}, {"u": 1, "pos": [7.0, -1.5]}], talk=False)],
  track([10, 3.0, -1.5], [8, 5.4, 11], [-5, 0, 0]), vfx=[props(*CART(9.4, -1.5), follow=0)], sfx=[{"type": "loading_soft", "at": 0, "gain": -6}])
S("raisins", 191, "morning", [], cam([3.6, 3.0, -1.5], [4.4, 6.2, 2.6], push=0.08), extra=CART(3.6, -1.5), pop=193)
S("hate", 194, "morning", [A("tasterHat", *TC, -15, "grittedAngry", faces=[(196, "angryTalk")], clips=[HELD("sitLap")])], close(TC[0], TC[1], side=-1.4, dist=8.0, ty=4.6), sound="hit")
S("flick", 197, "morning", [A("tasterHat", *TC, -15, "angryFrown", faces=[(199, "smug")], clips=[HELD("sit"), ("castForward", 199)], look=[-0.04, 0])],
  med(TC[0], TC[1], side=-3.5, dist=11.5, ty=3.6), sfx=[{"type": "whoosh_quick", "word": 199}, {"type": "pop_soft_in", "word": 201}])
S("bounced", 202, "morning", [A("nephew", -3.5, -3.0, 25, "laugh", look=[0.04, -0.03], talk=False)],
  cam([-3.5, 4.4, -3.0], [-1.0, 4.8, 9.0], push=0.15, whip=8),
  vfx=[{"type": "props", "items": [B((-1.2, 6.2, -1.0), (0.18, 0.14, 0.16), "#3a1e2a")]}], sfx=[{"type": "pop_c", "word": 204}])
# the raisin's flight: a tiny block that hops from the chair toward the nephew's open mouth (keyed path via a stand-in follower)
S("mouth", 207, "morning", [A("nephew", -3.5, -3.0, 25, "laugh", faces=[(211, "hollowShock")], talk=False)], close(-3.5, -3.0, side=1.2, dist=8.0, h=5.0),
  sfx=[{"type": "pop_b", "word": 211}], sound="hit")
S("turned", 213, "morning", [A("nephew", -3.5, -3.0, 25, "hollowShock", faces=[(215, "nervous")], talk=False)], close(-3.5, -3.0, side=-1.0, dist=7.8, h=4.9), sfx=[{"type": "riser", "word": 216, "lead": 1.84}])
S("green", 216, "morning", [A("nephewGreen", -3.5, -3.0, 25, "hollowShock", faces=[(216, "scream")], talk=False)], close(-3.5, -3.0, side=-1.0, dist=7.8, h=4.9, whip=-6),
  sound="hit", sfx=[{"type": "camera_shutter", "at": 2}])
shots[-1]["camera"]["shake"] = IMPACT(2)

# ================================================================ 11. dragged off, the pat, the ending (217-241)
S("dragged", 217, "morning", [A("guard", 3.0, -2.5, None, "angryFrown", clips=[("walk", -100)], to=[-11, -2.5], talk=False),
                              A("nephewGreen", 9.0, -2.5, None, "scream", clips=[("walk", -100)], to=[-5, -2.5], talk=False),
                              A("guard2", 15.0, -2.5, None, "angryFrown", clips=[("walk", -100)], to=[1, -2.5], talk=False)],
  track([8, 3.8, -2.5], [8, 5.5, 13], [-12, 0, 0]), sfx=[{"type": "whoosh_air", "word": 219}])
# the script needs this touch (allowed by the user). Both stand, face to face in profile, so bodies keep a gap and only
# the king's hand rests on the velvet cap (pitch 140: the hand is 1.29 ahead of his shoulder at cap height).
PAT_T = (5.0, -4.2); PAT_K = (6.5, -5.49)   # the king stands just behind the taster; his arm reaches forward over the cap
S("patted", 222, "morning", [A("king", *PAT_K, 0, "dotSmile", faces=[(225, "happyArcs")], clips=[("patHead", 225)], talk=False, look=[0, 0.03]),
                             A("tasterHat", *PAT_T, 0, "blank", faces=[(226, "bigHappy")], look=[0.02, -0.05], talk=False)],
  cam([5.6, 4.4, -4.6], [6.4, 4.7, 7.4], push=0.12), pop=226)
S("plainpasta", 228, "morning", [A("tasterHat", *TC, -15, "smug", faces=[(232, "deadpan"), (236, "smug")], clips=[HELD("sitLap")])], close(TC[0], TC[1], side=-1.3, dist=8.0, ty=4.6))
S("became", 238, "morning", [A("tasterHat", *TC, -15, "smug", faces=[(239, "bigHappy")], clips=[HELD("sitLap")]),
                             A("king", *KING, 0, "happyArcs", clips=[HELD("sit")], talk=False)],
  cam([3.2, 4.0, -8.2], [4.2, 4.6, 5.5], push=0.25), sfx=[{"type": "camera_shutter", "word": 240}, {"type": "riser", "word": 241, "lead": 1.0, "gain": -6}])

# ---------------------------------------------------------------- write
story = {"audio": "audio/kings-taster.wav", "names": [], "sfx": [], "shots": []}
for s in shots:
    s.pop("_scene", None); s.pop("camera_shake", None)
    story["shots"].append(s)
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(f"wrote {len(shots)} shots")
