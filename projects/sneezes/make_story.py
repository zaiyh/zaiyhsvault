"""Writes story.json for "sneezes" (Sneezes Change The Weather). One block per shot, with the word it starts on.
usage (studio folder): python projects/sneezes/make_story.py && npx tsx scripts/build-video.ts projects/sneezes

Built on lab/TEMPLATE.md (pig-pet v7/v8 blueprint) and scripts/story_kit.py. Places: oldTown (the street, sunny and
drizzly), park (Jett's lightning), bedroom, grandmaRoom (Grandpa), fairSquare (the Spring Kite Fair, the storm, the
golden ending) and a ledge on the square's church tower (props). Colour arc: day -> grey drizzle -> fair day -> storm
-> gold from "the sun came out".
The storm is a grid of dark `cloud` tiles: they appear back to front ("rolled over"), a tile over the tower vanishes
for "a hole in the cloud", reappears for "closed it". A low layer (y 28) for ground shots, a high one (y 50) over the
tower ledge (y 30). Behind the high layer a glowing pale-blue disc is the clear sky the hole shows.
New for this video (engine): objects kite, pepperShaker, bandTrumpet, tissue; clips sneezeKid, playTrumpet, shakeItem.
"""
import os, sys, math, random, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT, DOF, FACEKEY

# ---------------------------------------------------------------- looks
HAZE = {"fog": {"color": "#d6e0f0", "density": 0.005}}
GOLD = {"fog": {"color": "#f0c8a0", "density": 0.005}, "lights": {"hemi": {"sky": "#b8b8e0", "ground": "#6a4a38", "intensity": 1.15},
        "key": {"color": "#ffb878", "intensity": 3.2, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
SUNBEAM_POST = {"toneMapping": "agx", "exposure": 1.4, "bloom": {"strength": 0.5, "radius": 0.7, "threshold": 0.8}, "ao": {"radius": 1.3, "intensity": 1.1},
                "grade": {"saturation": 1.08, "contrast": 1.06, "lift": [0.015, 0.01, 0.005], "gain": [1.05, 1.0, 0.93], "gamma": 1.0, "vignette": 0.22,
                          "shadowTint": [0, 0.006, 0.016], "highlightTint": [0.03, 0.015, 0], "grain": 0.02}}
def overcast(top, hor, fog, dens, hemi, key, exp, con, sat, vig):
    """RAIN_OVERCAST with a darker or lighter sky; lookOverrides replace whole keys, so every block is complete"""
    return {"sky": {"top": top, "horizon": hor, "gradientHeight": 0.5, "haze": hor, "hazeHeight": 0.03, "cloudLight": "#c8ccd6", "cloudDark": top, "cloudCover": 0.55,
                    "cloudScale": 1, "cloudSeed": 4},
            "fog": {"color": fog, "density": dens},
            "lights": {"hemi": {"sky": "#a8b2c6", "ground": "#4e525c", "intensity": hemi}, "key": {"color": "#dfe6f4", "intensity": key, "from": [-0.5, 0.8, 0.6], "shadow": True}},
            "post": {"toneMapping": "agx", "exposure": exp, "bloom": {"strength": 0.45, "radius": 0.6, "threshold": 0.8}, "ao": {"radius": 1.2, "intensity": 1.0},
                     "grade": {"saturation": sat, "contrast": con, "lift": [0, 0.005, 0.02], "gain": [0.96, 1.0, 1.06], "gamma": 1.0, "vignette": vig,
                               "shadowTint": [0, 0.01, 0.03], "highlightTint": [0, 0, 0.01], "grain": 0.03}}}
STORM = overcast("#3a3f4c", "#5c6271", "#4e5462", 0.009, 1.5, 1.3, 1.3, 1.12, 0.95, 0.3)
GREY = overcast("#7a8496", "#9aa2b2", "#8a93a4", 0.008, 1.7, 1.0, 1.35, 1.0, 0.95, 0.2)
IN = dict(look="INTERIOR_SUNBEAM", lookOverrides={"post": SUNBEAM_POST})
# the fair by day: a lower, stronger sun and less flat fill, deeper ambient shadow (zaiyh: "work on the shading in the fair area")
FAIRDAY = {**HAZE, "lights": {"hemi": {"sky": "#cfdcf6", "ground": "#7a6a58", "intensity": 0.8}, "key": {"color": "#ffe8c8", "intensity": 3.6, "from": [-0.6, 0.55, 0.6], "shadow": True}},
           "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.8, "intensity": 1.5},
                    "grade": {"saturation": 1.1, "contrast": 1.08, "lift": [0, 0, 0.01], "gain": [1.03, 1.0, 0.96], "gamma": 1, "vignette": 0.16}}}
KF = {"kiteFair": True, "gateText": "SPRING KITE FAIR"}   # carts, balloons, kites, tents; arch, Ferris wheel, carousel, houses past the open end
SCENES = {"street": dict(set="oldTown", look="DAY_FAIR", lookOverrides=HAZE), "grey": dict(set="oldTown", look="RAIN_OVERCAST", lookOverrides=GREY),
          "park": dict(set="park", look="DAY_FAIR", lookOverrides=HAZE), "bed": dict(set="bedroom", **IN), "gran": dict(set="grandmaRoom", **IN),
          "fair": dict(set="fairSquare", look="DAY_FAIR", lookOverrides=FAIRDAY, setParams=KF), "storm": dict(set="fairSquare", look="RAIN_OVERCAST", lookOverrides=STORM, setParams=KF),
          "gold": dict(set="fairSquare", look="GOLDEN_HOUR", lookOverrides=GOLD, setParams=KF)}
CUES = [0, 3, 7, 11, 14, 17, 21, 27,
        32, 38, 43, 46, 49, 53, 58, 63, 70, 75, 78, 85, 88, 93, 95,
        97, 103, 107, 111, 116, 120, 123, 126, 129, 133, 134, 135,
        140, 143, 147, 152, 157, 160, 164, 167, 171, 174, 177, 182,
        184, 191, 194, 199, 203, 205, 207, 211,
        216, 221, 227, 228, 233, 234, 237, 240, 244, 251, 255, 262, 263, 264,
        265, 268, 272, 277, 280, 284, 288, 293, 296, 301]
REST = {"tissue": "neutralTalk", "jett": "smug", "grandpa": "dotSmile", "mayor": "proud", "bandkid": "happyArcs"}
k = Kit(HERE, SCENES, CUES, REST, near_push=0.2)
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

# ================================================================ helpers
def AF(ch, x, z, yaw=0, face=None, faces=(), ff=(), sn=(), **kw):
    """A plus faces on local frames (ff = [(f, face)]) and sneezes whose CHOO lands on local frames sn
    (sneezeKid snaps at its frame 14, so it starts 14 frames earlier, before the shot if need be)"""
    a = A(ch, x, z, yaw, face, faces, **kw)
    a["faces"] += [{"f": f, "v": v} for f, v in ff]
    if sn: a["clips"] = a.get("clips", []) + [{"clip": "sneezeKid", "at": c - 14} for c in sn]
    return a
def choo(cue, word): return L(cue, word)
def PUFF(x, z, yaw, at, big=1.0, y=0.0):
    a = math.radians(yaw); fx, fz = math.sin(a), math.cos(a); s = math.radians(yaw + 70); sx, sz = math.sin(s), math.cos(s)   # out of the mouth, off to the side
    return {"type": "burst", "pos": [x + fx * 0.8 + sx * 0.5, 4.4 + y, z + fz * 0.8 + sz * 0.5], "at": at, "count": max(4, round(18 * big)), "speed": 0.35 * big, "dir": [sx, 0.25, sz],
            "spread": 0.45, "gravity": 0, "drag": 0.12, "size": 0.34 * big, "color": "#f4f8ff", "color2": "#dcecf8", "shape": "puff", "life": 30}
def TINY(x, z, yaw, at, y=0.0):   # Tissue's sneeze: a few wisps and a cloud the size of a hamster
    a = math.radians(yaw + 60); fx, fz = math.sin(a), math.cos(a)   # off to the side, clear of the face
    return [PUFF(x, z, yaw, at, 0.25, y), {"type": "cloud", "pos": [x + fx * 1.6, 4.9 + y, z + fz * 1.6], "size": 0.55, "dark": 0, "rain": 0, "appear": at + 1}]
def CLOUD(x, y, z, size=3.2, dark=0.6, appear=None, pour=None, rain=0.5, vanish=None):
    c = {"type": "cloud", "pos": [x, y, z], "size": size, "dark": dark, "rain": rain}
    for kk, v in (("appear", appear), ("pour", pour), ("vanish", vanish)):
        if v is not None: c[kk] = v
    return c
def BOLT(top, bot, at, seed=1, w=0.32, life=5, flicker=True):
    """a zig-zag lightning bolt of glowing boxes from top to bot ([x, y, z]); a flicker repeats it 6 frames later"""
    rnd = random.Random(seed); n = 7
    pts = [[top[i] + (bot[i] - top[i]) * j / n for i in range(3)] for j in range(n + 1)]
    for p in pts[1:-1]: p[0] += rnd.uniform(-2.2, 2.2); p[2] += rnd.uniform(-0.6, 0.6)
    items = []
    for t0 in ([at, at + 6] if flicker else [at]):
        for a, b in zip(pts, pts[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy, b[2] - a[2])
            items.append({"shape": "box", "pos": [(a[i] + b[i]) / 2 for i in range(3)], "size": [w, ln + w, w], "color": "#eef4ff", "glow": 4,
                          "rotZ": -math.degrees(math.atan2(dx, dy)), "appear": t0 - 3, "vanish": t0 + life})
    return {"type": "props", "items": items}
def HAIL(cx, cz, w=30, d=18, y=13, h=26, n=800):
    """hail pellets; the box lies wholly behind (cx, cz) so no pellet passes close to a front camera (v1 storyboard: white tiles over every frame)"""
    return {"type": "rain", "count": n, "box": [w, h, d], "centre": [cx, y, cz - d / 2 - 1.5], "length": 0.32, "width": 0.045, "opacity": 0.7, "color": "#f2f6fa"}
def RAIN(cx, cz, w=24, d=16, y=10, h=22, n=1600):
    return {"type": "rain", "count": n, "box": [w, h, d], "centre": [cx, y, cz], "length": 1.6, "opacity": 0.5}
GRID = [(x, z) for x in (-40, -20, 0, 20, 40) for z in (-80, -60, -40, -20, 0, 20)]
def TILES(level="low", appear=None, gone=(), vanish=None, back=None):
    """the storm: a grid of dark cloud tiles. appear(x, z) -> local frame (rolling in); gone = tiles not there;
    vanish {(x, z): f} = tiles that shrink away (the hole); back {(x, z): f} = tiles that pop back (it closes)"""
    y = 28 if level == "low" else 50; out = []
    for i, (x, z) in enumerate(GRID):
        if (level == "low" and (x, z) == (0, -40)) or (x, z) in gone: continue   # the tower pokes through the low layer
        c = CLOUD(x + (i * 7 % 5) - 2, y + (i * 3 % 4), z + (i * 5 % 7) - 3, size=30 if level == "low" else 23, dark=0.9, rain=0)   # high tiles smaller: v2 hid the hole behind their neighbours
        if appear: c["appear"] = appear(x, z)
        if vanish and (x, z) in vanish: c["vanish"] = vanish[(x, z)]
        if back and (x, z) in back: c["appear"] = back[(x, z)]
        out.append(c)
    return out
ROLL = lambda x, z: max(0, round((z + 80) / 100 * 26))   # back to front over 26 frames: "rolled over the square"
SKYHOLE = {"type": "props", "items": [{"shape": "cyl", "pos": [0, 66, -15], "size": [34, 0.2, 34], "color": "#9ed2ff", "glow": 1.1}]}
SUNSHAFT = lambda frm=(0, 48, -20), to=(-2.8, 30, -37), r=5.0, op=0.4: {"type": "shaft", "from": list(frm), "to": list(to), "radius": r, "radiusTop": r * 0.7, "color": "#fff0c8", "opacity": op}
def PATCH(x, z, h=10.5, r=1.9, idx=0, follow=True):
    """Tissue's little patch of blue sky: a glowing blue disc ringed by white puffs, and a beam of sun on him"""
    f = {"follow": idx} if follow else {}
    out = [{"type": "props", "items": [{"shape": "cyl", "pos": [x, h, z], "size": [r, 0.08, r], "color": "#9ed2ff", "glow": 0.9}], **f},
           {"type": "shaft", "from": [x, h, z], "to": [x, 0, z], "radius": 1.5, "radiusTop": r * 0.9, "color": "#fff2cc", "opacity": 0.3}]
    for j in range(6):
        a = j * math.pi / 3; out.append({**CLOUD(x + math.cos(a) * (r + 0.6), h + 0.2, z + math.sin(a) * (r + 0.6), size=1.6, dark=0.05, rain=0), **f})
    return out
LEDGE_Y = 30.0; TL = (-2.8, -37.0); JL = (2.8, -37.0)
LEDGE = {"type": "props", "items": [{"shape": "box", "pos": [0, 29.7, -37.0], "size": [14, 0.6, 6], "color": "#b8a890"},
         {"shape": "box", "pos": [0, 30.55, -34.25], "size": [14, 1.1, 0.5], "color": "#a89880"},
         *[{"shape": "box", "pos": [sx * 6.75, 30.55, -37.0], "size": [0.5, 1.1, 6], "color": "#a89880"} for sx in (-1, 1)],
         *[{"shape": "box", "pos": [x, 28.4, -34.9], "size": [1.0, 2.0, 1.2], "color": "#857660"} for x in (-5.5, -1.8, 1.8, 5.5)]]}
def FLOWERBED(x, z, w=6.0, rot=0):
    cols = ["#e84a6a", "#f2d23a", "#f4f2ee", "#a86ae8", "#f2803a"]; items = [{"shape": "box", "pos": [x, 0.45, z], "size": [w, 0.9, 1.4], "color": "#7a4a2a", "rotY": rot}]
    for i in range(int(w / 0.55)):
        u = -w / 2 + 0.3 + i * 0.55; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        for dz in (-0.35, 0.35):
            px, pz = x + u * c + dz * s, z - u * s + dz * c
            items += [{"shape": "box", "pos": [px, 1.15, pz], "size": [0.08, 0.5, 0.08], "color": "#4a8a3a"},
                      {"shape": "cyl", "pos": [px, 1.45, pz], "size": [0.24, 0.16, 0.24], "color": cols[(i * 2 + (dz > 0)) % 5]},
                      {"shape": "cyl", "pos": [px, 1.55, pz], "size": [0.09, 0.08, 0.09], "color": "#f6c63a"}]
    return {"type": "props", "items": items}
BEDS = [FLOWERBED(-8.5, 2, rot=90), FLOWERBED(8.5, 2, rot=90), FLOWERBED(-8.5, -12, rot=90), FLOWERBED(8.5, -12, rot=90)]
POLLEN = lambda n=420, area=(-12, 0.5, -14, 12, 8, 8): {"type": "motes", "area": list(area), "count": n, "color": "#f6e070", "size": 0.13, "glow": 1.5}
POLLENWIND = {"type": "wind", "dir": [1, -0.3], "speed": 1.6, "box": [44, 10, 24], "centre": [0, 4, -4], "streaks": 110, "leaves": 70, "streakLength": 5,
              "color": "#f8e88a", "leafColors": ["#f6e070", "#f2d23a", "#fff2a0"], "opacity": 0.45}
KITES = [(-9, 17, -14, "#e84a4a", "#f2d23a"), (6, 20, -20, "#3a8ae8", "#f4f2ee"), (-3, 23, -28, "#5ac85a", "#f2d23a"), (11, 16, -8, "#a86ae8", "#f6c6d4"),
         (-14, 21, -24, "#f2a03a", "#3a8ae8")]
def string(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; ln = math.hypot(dx, dy)
    return {"shape": "box", "pos": [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2]], "size": [0.04, ln, 0.04], "color": "#f4f2ee", "rotZ": -math.degrees(math.atan2(dx, dy))}
def kites(rip_at=None):
    """the fair's kites with their strings down to the crowd; rip_at = local frame they tear loose and fly off"""
    objs, strs = [], []
    for i, (x, y, z, c1, c2) in enumerate(KITES):
        it = {"kind": "kite", "pos": [x, y, z], "scale": 1.8, "color": c1, "color2": c2, "tilt": (i * 13) % 30 - 15}
        if rip_at is not None:
            t = rip_at + i * 3; it["keys"] = [{"f": 0, "pos": [x, y, z]}, {"f": t, "pos": [x, y, z]}, {"f": t + 40, "pos": [x + 26, y + 16, z - 22]}]; it["spin"] = 9
        objs.append(it)
        s = string((x - 4, 2.6, z), (x, y - 2.4, z))
        if rip_at is not None: s["vanish"] = rip_at + i * 3
        strs.append(s)
    return [{"type": "objects", "items": objs}, {"type": "props", "items": strs}]
# a stallholder behind each stall table (stalls at x +-17, z 16 / 0 / -16, facing the middle; zaiyh: "with somebody working them")
STALLFOLK = lambda mood="cheer": [{"palette": "town", "count": 1, "area": [sx * 19.6 - 0.9, z - 2.4, sx * 19.6 + 0.9, z + 2.4], "facing": -90 * sx, "mood": mood, "seed": 40 + i}
                                  for i, (sx, z) in enumerate((sx, z) for sx in (-1, 1) for z in (16, 0, -16))]
def FAIRCROWD(mood="calm", n=16, seed=3, walk=0.0):
    return STALLFOLK("cheer" if mood in ("calm", "cheer") else mood) + [{"palette": "town", "count": n, "area": [-15, -22, -9, 8], "facing": 70, "mood": mood, "seed": seed, **({"walk": walk, "walkDir": 0, "bothWays": True} if walk else {})},
            {"palette": "town", "count": n, "area": [9, -22, 15, 8], "facing": -70, "mood": mood, "seed": seed + 1},
            {"palette": "town", "count": 10, "area": [-9, -30, 9, -26], "facing": 0, "mood": mood, "seed": seed + 2}]
TRUMPET = {"kind": "bandTrumpet", "scale": 1.3}; PEPPER = {"kind": "pepperShaker", "scale": 1.1}
def falling_trumpets(t0=0, n=9, seed=4, box=(-10, -14, 10, 6), land=True):
    rnd = random.Random(seed); its = []
    for i in range(n):
        x, z, f0 = rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3]), t0 + i * 4
        its.append({"kind": "bandTrumpet", "scale": 1.6, "spin": 23 + i * 3, "keys": [{"f": 0, "pos": [x, 40, z]}, {"f": f0, "pos": [x, 32, z]}, {"f": f0 + 18, "pos": [x, 0.4 if land else -3, z]}]})
    return {"type": "objects", "items": its}
LANDED = {"type": "objects", "items": [{"kind": "bandTrumpet", "pos": [x, 0.3, z], "scale": 1.6, "lay": True, "yaw": y} for x, z, y in [(-4, 2, 30), (5, -3, 120), (-7, -8, 70), (2, 6, 200), (7, 3, 10)]]}
PUDDLES = {"type": "objects", "items": [{"kind": "puddle", "pos": [x, z], "scale": s} for x, z, s in [(-5, 4, 2.2), (4, -2, 2.8), (-2, -10, 2.0), (8, 6, 1.8), (-9, -4, 2.4)]]}
TOWN_ST = lambda mood="calm", walk=0.35, seed=5: [{"palette": "town", "count": 12, "area": [-14, -14, 14, -10], "facing": 0, "mood": mood, "seed": seed, "walk": walk, "walkDir": 90, "bothWays": True},
                                                  {"palette": "town", "count": 6, "area": [-14, -20, 14, -17], "facing": 0, "mood": mood, "seed": seed + 1}]
PARKCROWD = lambda mood="cheer", seed=9: [{"palette": "town", "count": 14, "area": [-9, -17, 9, -13], "facing": 0, "mood": mood, "seed": seed, "cheer": 0.6},
                                          {"palette": "town", "count": 8, "area": [-12, -23, 12, -20], "facing": 0, "mood": mood, "seed": seed + 1}]
COOL = lambda x, z, y=0: FACEKEY(x, z, i=90, c="#dfe8ff", y=y)

# ================================================================ 1. the hook (0-11.4 s)
# frame 0 is the hook line in picture (lessons): a kid mid-sneeze, a rain cloud already popping over his head, voice from frame 0
S("world", 0, "street", [AF("mayor", 0, 0, 0, "squeeze", ff=[(6, "hollowShock"), (16, "awkward")], sn=[4])],   # v2: the band hat's peak hid the face
  cam([0, 5.0, 0], [1.4, 4.8, 12.0], push=0.15, fov=52), vfx=[PUFF(0, 0, 0, 4, 0.9), CLOUD(0.6, 9.0, -0.4, size=3.0, dark=0.55, appear=4, pour=10)],
  lights=[FACEKEY(0, 0)], crowds=TOWN_ST("cheer"))
# "sneezes make the weather": a wide of the street, one sneeze a gust of leaves, another a rain cloud
d = D(3)
S("weather", 3, "street", [AF("bandkid", -3.4, -1.0, 20, "squeeze", ff=[(14, "surprised")], sn=[10]), AF("mayor", 3.6, 0.6, -20, "awkward", ff=[(20, "pout")])],   # his cloud from shot 1 still raining
  cam([0, 4.2, -0.5], [0.5, 6.2, 19.0], push=0.12, fov=52),
  vfx=[PUFF(-3.4, -1.0, 20, 10, 0.8), {"type": "wind", "dir": [1, 0.2], "speed": 1.2, "box": [30, 6, 10], "centre": [2, 3, 0], "streaks": 50, "leaves": 40},
       CLOUD(3.6, 7.6, 0.6, size=3.2, dark=0.6, pour=0)], crowds=TOWN_ST("cheer"))
# "Big kids sneeze thunder.": Jett from low, a black cloud and a bolt
S("thunder", 7, "street", [AF("jett", 0, -2.0, 0, "smug", [(10, "triumphant")], sn=[choo(7, 10)])],
  cam([0, 6.4, -2.0], [1.0, 2.8, 11.5], push=0.12, fov=56, shake=IMPACT(choo(7, 10) + 2, 0.6)),
  vfx=[PUFF(0, -2.0, 0, choo(7, 10), 1.4), CLOUD(1.5, 15, -9, size=11, dark=0.85, appear=choo(7, 9), rain=0), BOLT([3, 13, -9], [6, 0, -12], choo(7, 10) + 2, seed=3)],
  lights=[FACEKEY(0, -2.0)])
# "But me? Achoo.": Tissue's tiny sneeze, close (the signature sound goes here at stage 6)
S("butme", 11, "street", [AF("tissue", 0, 0, 0, "nervous", [(13, "squeeze")], ff=[(26, "blank"), (40, "embarrassed")], sn=[14])],
  close_on(0, 0, 0, push=0.12), vfx=TINY(0, 0, 0, 14), lights=[FACEKEY(0, 0)], crowds=TOWN_ST("calm", 0.3))
S("breeze", 14, "street", [AF("tissue", 0, 0, 0, "deadpan", ff=[(14, "sweatSmile")], look=[0.1, 0.05])],
  close_on(0, 0, 0, dist=6.2, side=-1.6, push=0.1), vfx=[CLOUD(1.1, 4.9, 1.2, size=0.55, dark=0, rain=0),
  {"type": "wind", "dir": [1, 0], "speed": 0.15, "box": [3, 1, 2], "centre": [1.3, 4.8, 1.2], "streaks": 6, "leaves": 1, "streakLength": 0.8}], lights=[FACEKEY(0, 0)])
S("hamster", 17, "street", [AF("jett", 1.4, -3.0, -15, "laugh", [(20, "smug")], clips=[("pointSide", 18)])],
  close_on(1.4, -3.0, -15, push=0.2), lights=[FACEKEY(1.4, -3.0)], talk=True, crowds=[{"palette": "town", "count": 10, "area": [-9, -11, 9, -8], "facing": 0, "mood": "cheer", "seed": 7, "cheer": 0.5}])
# the curiosity line: a flash of the big storm over the fair (teases it, gives away nothing)
S("oneday", 21, "storm", [AF("mayor", 2.0, 3.0, 10, "terrified", [(26, "panicked")], clips=[("cower", 24)])],
  cam([0, 9, -12], [3.0, 3.6, 16], push=0.18, fov=56, shake=IMPACT(12, 0.4)), vfx=TILES("low") + kites(rip_at=6) + [HAIL(0, -2), BOLT([-6, 27, -24], [-4, 0, -20], 10, seed=5)],
  crowds=FAIRCROWD("worried"), lights=[COOL(2.0, 3.0)])
S("stopstorm", 27, "storm", [AF("tissue", *TL, 0, "determined", [(29, "hopeful")], look=[0, 0.2], lift=LEDGE_Y)],
  cam([TL[0], LEDGE_Y + 5.6, TL[1]], [TL[0] + 1.6, LEDGE_Y + 2.6, TL[1] + 7.6], push=0.12, fov=52),
  vfx=[LEDGE] + TILES("high") + [HAIL(0, -32, w=20, d=6, y=LEDGE_Y + 8, h=24, n=900)], lights=[COOL(*TL, y=LEDGE_Y)])

# ================================================================ 2. Tissue, Jett, the rule, the blue patch (11.4-32.8 s)
S("forty", 32, "bed", [AF("tissue", 0, -5.6, 0, "sweatSmile", [(37, "awkward")], sn=[choo(32, 33), choo(32, 36)])],
  cam([0, 4.4, -5.6], [1.6, 5.0, 4.0], push=0.2, fov=48), vfx=TINY(0, -5.6, 0, choo(32, 33)) + TINY(0.2, -5.6, 10, choo(32, 36)), lights=[FACEKEY(0, -5.6)])
d = D(38)
S("tiny", 38, "street", [AF("tissue", 0, 0, None, "deadpan", [(42, "gloomy")], clips=[("walk", -1)], path=[(0, 0, -8), (d, 0, -2)])],
  cam([0, 4.4, -6], [1.2, 5.0, 4.0], to=[1.2, 5.0, 7.0], fov=50),
  vfx=[{**PUFF(0, -8, 0, f, 0.25), "follow": 0} for f in (6, 22, 40)], crowds=TOWN_ST("calm"))   # puffs placed at the walk's start: follow adds the distance walked
S("lightning", 43, "park", [AF("jett", 0, -6, 0, "squeeze", [(45, "triumphant")], sn=[choo(43, 45)])],
  cam([0, 6.0, -6], [1.2, 2.8, 5.5], push=0.1, fov=58, shake=IMPACT(choo(43, 45) + 2, 0.5)),
  vfx=[PUFF(0, -6, 0, choo(43, 45), 1.3), CLOUD(2, 17, -16, size=10, dark=0.85, rain=0, appear=choo(43, 45) + 1), BOLT([0.3, 5.0, -5.2], [2.0, 15, -15], choo(43, 45) + 1, seed=7, w=0.28)],
  lights=[FACEKEY(0, -6)], crowds=PARKCROWD("stunned"), touch=["jett", "props"])   # the bolt leaves his sneeze
S("claps", 46, "park", [AF("jett", 0, -6, 0, "proud", [(48, "bigHappy")], clips=[("armsUp", 47)])],
  cam([0, 4.0, -9], [0.5, 6.5, 9.0], push=0.15, fov=52), crowds=PARKCROWD("cheer"), lights=[FACEKEY(0, -6)])
S("callsme", 49, "park", [AF("jett", 0, -6, 15, "smug", [(52, "laugh")], clips=[("pointSide", 51)])], close_on(0, -6, 15, push=0.2, whip=5),
  lights=[FACEKEY(0, -6)], talk=True, crowds=PARKCROWD("cheer"), pop=52)
S("everyone", 53, "park", [AF("tissue", 0, 0, 0, "embarrassed", [(57, "gloomy")], faceFx=[{"type": "blush"}])], close_on(0, 0, 0, push=0.2, side=1.2),
  lights=[FACEKEY(0, 0)], cine=DOF(0, 0.004), crowds=[{"palette": "town", "count": 14, "area": [-10, -8, 10, -5], "facing": 0, "mood": "cheer", "seed": 11, "cheer": 0.6}], pop=57)
S("onerule", 58, "gran", [AF("grandpa", 0, -6, 0, "dotSmile", [(61, "wink")], clips=[("pointUp", 61)])], close_on(0, -6, 0, push=0.2, whip=-5),
  lights=[FACEKEY(0, -6)], talk=True, sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("takeback", 63, "street", [AF("mayor", 0.5, -1.0, 10, "squeeze", [(66, "shocked"), (68, "fuming")], sn=[choo(63, 65)], clips=[("wave", 67)])],
  cam([0.5, 4.8, -1.0], [1.8, 6.0, 11.0], push=0.2, fov=50), vfx=[PUFF(0.5, -1.0, 10, choo(63, 65), 0.9), CLOUD(0.5, 7.8, -1.0, size=3.4, dark=0.7, appear=choo(63, 65) + 1, pour=L(63, 67))],
  lights=[FACEKEY(0.5, -1.0)], crowds=TOWN_ST("cheer"))
S("weird", 70, "street", [AF("tissue", 0, 0, 0, "smug", [(73, "mischief")], look=[0, 0.12])], close_on(0, 0, 0, push=0.2, side=-1.2, whip=5),
  lights=[FACEKEY(0, 0)], pop=73)
d = D(75)
S("wherever", 75, "grey", [AF("tissue", 0, 0, None, "worried", [(77, "nervous")], clips=[("walk", -1)], path=[(0, 0, -6), (d, 0, 0)])],
  cam([0, 5.0, -4], [1.4, 6.0, 7.0], to=[1.4, 6.0, 10.0], fov=52), vfx=PATCH(0, -6) + [RAIN(-5.5, -3, w=7, d=14), RAIN(5.5, -3, w=7, d=14)],
  crowds=TOWN_ST("worried", 0.4, 15), lights=[FACEKEY(0, -3)])
S("patch", 78, "grey", [AF("tissue", 0, 0, 0, "happyArcs", [(83, "bigHappy")], look=[0, 0.25])],
  cam([0, 10.4, -0.6], [1.6, 3.2, 4.2], push=0.1, fov=58, hh=0.4), vfx=PATCH(0, 0) + [RAIN(-5.5, 0, w=7, d=12), RAIN(5.5, 0, w=7, d=12), RAIN(0, -9, w=12, d=6)], pop=84)
S("abovehead", 85, "grey", [AF("tissue", 0, 0, 0, "bigHappy", [(87, "catSmile")])], close_on(0, 0, 0, push=0.2, side=1.4),
  vfx=PATCH(0, 0) + [RAIN(0, -6, w=16, d=4)], lights=[FACEKEY(0, 0, c="#fff2cc")])
S("grandpa", 88, "gran", [AF("grandpa", 0, -6, 0, "happyArcs", [(90, "wink")], prop="item", item=PEPPER)], close_on(0, -6, 0, push=0.2, side=-1.2, whip=-5),
  lights=[FACEKEY(0, -6)], talk=True, sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("smallsneeze", 93, "gran", [AF("grandpa", 0, -6, 0, "wink", [(94, "dotSmile")], prop="item", item=PEPPER, clips=[("presentPlate", 93)], faceFx=[{"type": "sparkles"}])],
  close_on(0, -6, 0, push=0.2, side=1.2), lights=[FACEKEY(0, -6, c="#fff2c8")], talk=True, pop=94)
S("doubt", 95, "gran", [AF("tissue", 2.4, -1.8, YAW((2.4, -1.8), (0, -6)), "confused", [(96, "thinking")], look=[0, 0.08])],   # Tissue doesn't buy it yet
  close_on(2.4, -1.8, YAW((2.4, -1.8), (0, -6)), push=0.2), lights=[FACEKEY(2.4, -1.8)])

# ================================================================ 3. the Spring Kite Fair, the pollen, the storm (32.8-47.6 s)
TS, GP = (-2.9, 3.0), (2.9, 3.4)
S("fair", 97, "fair", [AF("tissue", *TS, 160, "bigHappy"), AF("grandpa", *GP, 170, "happyArcs")],
  cam([0, 9, -16], [3, 13, 30], push=0.22, fov=56, whip=-6), vfx=kites() + BEDS, crowds=FAIRCROWD("cheer", walk=0.3), sfx=[{"type": "transition", "at": 0, "gain": -2}])
S("sun", 103, "fair", [AF("tissue", *TS, 10, "bigHappy", [(106, "excited")]), AF("grandpa", *GP, -10, "happyArcs", prop="item", item=PEPPER)],
  cam([0, 4.4, 3.2], [0, 5.0, 20.5], push=0.1, fov=52), vfx=kites() + BEDS, crowds=FAIRCROWD("cheer"), lights=[FACEKEY(-0.3, 3.2)])
S("kites", 107, "fair", [], cam([0, 0, 0], [1, 1, 1], fov=56, hh=0.4, keys=[{"u": 0, "pos": [2, 3.5, 14], "target": [-2, 5, -10]}, {"u": 1, "pos": [2, 4.5, 12], "target": [-2, 20, -20], "ease": "easeInOutSine"}]),
  vfx=kites() + BEDS, crowds=FAIRCROWD("cheer"), pop=108)
S("flowers", 111, "fair", [AF("tissue", -4.5, 0.4, 0, "dotSmile", [(113, "happyArcs")], look=[0, -0.12])],
  cam([-4.5, 3.4, 1.0], [-3.8, 2.6, 9.5], push=0.18, fov=50), vfx=BEDS + [FLOWERBED(-4.5, 3.2), POLLEN(200, (-8, 0.8, -1, -1, 5, 5))], lights=[FACEKEY(-4.5, 0.4)], crowds=FAIRCROWD("calm"))
S("pollen", 116, "fair", [AF("jett", 0, 0, 0, "blank", [(118, "squeeze")])],
  close_on(0, 0, 0, push=0.2, side=1.2), vfx=[POLLENWIND, POLLEN(500, (-6, 2, -3, 6, 8, 4))] + kites(), lights=[FACEKEY(0, 0)], crowds=FAIRCROWD("worried"))
S("town", 120, "fair", [AF("jett", -5.8, 0, 20, "squeeze", ff=[(10, "shocked")], sn=[6]), AF("mayor", 0, -3, 0, "squeeze", ff=[(12, "hollowShock")], sn=[8]),
                       AF("bandkid", 5.8, 0.5, -20, "squeeze", ff=[(11, "shocked")], sn=[7])],
  cam([0, 5, -3], [0.5, 9.0, 22.0], push=0.12, fov=54, shake=IMPACT(8, 0.5)),
  vfx=[PUFF(-5.8, 0, 20, 6), PUFF(0, -3, 0, 8), PUFF(5.8, 0.5, -20, 7)] + [CLOUD(x, 9 + (i % 3), z, size=3, dark=0.8, rain=0, appear=8 + i * 2) for i, (x, z) in
       enumerate([(-10, -6), (9, -10), (-4, -16), (6, 2), (-12, 6), (12, -18), (0, -22)])] + kites() + [POLLENWIND], crowds=FAIRCROWD("worried"))
S("atonce", 123, "fair", [AF("jett", -5.6, 0, 10, "squeeze", ff=[(6, "shocked")], sn=[0]), AF("mayor", 0, -0.6, 0, "squeeze", ff=[(6, "scream")], sn=[1]),
                         AF("bandkid", 5.6, 0, -10, "squeeze", ff=[(6, "hollowShock")], sn=[0])],
  cam([0, 4.6, -0.3], [0, 5.4, 24.0], push=0.12, fov=54, shake=IMPACT(1, 0.6)), vfx=[PUFF(-5.6, 0, 10, 0, 1.3), PUFF(0, -0.6, 0, 1, 1.3), PUFF(5.6, 0, -10, 0, 1.3)] + kites(),
  crowds=FAIRCROWD("worried"), lights=[FACEKEY(0, -0.3)])
S("blackcloud", 126, "storm", [], cam([0, 22, -30], [4, 3.0, 20], push=0.1, fov=60, hh=0.5), vfx=TILES("low", appear=ROLL) + kites(), crowds=FAIRCROWD("worried", seed=13))
S("rolled", 129, "storm", [AF("grandpa", *GP, -10, "thinking", [(132, "smug")], look=[0, 0.25], prop="item", item=PEPPER)],   # Grandpa alone, calm, knowing (the plant)
  cam([GP[0], 5.8, GP[1]], [GP[0] - 1.2, 3.6, GP[1] + 10.5], push=0.12, fov=56), vfx=TILES("low") + kites(), crowds=FAIRCROWD("worried"), lights=[COOL(*GP)])
S("thunderhit", 133, "storm", [AF("mayor", 4.5, 1.0, -20, "shocked", ff=[(6, "terrified")])],   # v1: his raised arms filled the lens
  cam([-1, 6, -10], [7.5, 4.6, 16], push=0.12, fov=56, shake=IMPACT(4, 0.9)), vfx=TILES("low") + kites() + [BOLT([-7, 27, -14], [-6, 0, -12], 4, seed=9, w=0.45),
  {"type": "burst", "pos": [-6, 0.5, -12], "at": 5, "count": 30, "size": 0.25, "color": "#9e8e78", "color2": "#ffe8a0", "speed": 0.5, "spread": 1, "gravity": 1.2, "drag": 0.03, "life": 26}],
  crowds=FAIRCROWD("worried"), lights=[COOL(4.5, 1.0)])
S("hail", 134, "storm", [AF("mayor", 0, 0, 0, "terrified", ff=[(8, "panicked")], clips=[("cower", -1)])], close_on(0, 0, 0, push=0.12), vfx=[HAIL(0, -1, w=12, d=8, y=10, h=18)] + TILES("low"),
  lights=[COOL(0, 0)], crowds=FAIRCROWD("worried"))
S("kitesrip", 135, "storm", [AF("bandkid", 0, 0, 15, "panicked", [(139, "heartbroken")], clips=[("armsUp", 137)], look=[0, 0.3])],   # v3 showed his back
  cam([0, 7.5, -6], [-1.0, 3.4, 11], push=0.12, fov=56), vfx=TILES("low") + kites(rip_at=4) + [HAIL(0, -4, w=20, d=10)], crowds=FAIRCROWD("worried"), lights=[COOL(0, 0)])

# ================================================================ 4. bigger sneezes, worse storm (47.6-63.7 s)
JS = (-1.0, 2.0)
S("jettwind", 140, "storm", [AF("jett", *JS, 0, "cheeky", [(141, "mischief")], ff=[(11, "squeeze")], sn=[14])], close_on(*JS, 0, push=0.1, side=1.2, dist=8.8, ty=3.9, h=4.6), vfx=TILES("low") + [HAIL(0, -2, w=14, d=6)],
  lights=[COOL(*JS)])
S("giantwind", 143, "storm", [AF("jett", *JS, 180, "grittedAngry", sn=[0])],
  cam([JS[0], 14, JS[1] - 20], [JS[0] + 1.8, 4.2, JS[1] + 7.0], push=0.1, fov=58, shake=IMPACT(2, 0.5)),
  vfx=TILES("low") + [PUFF(*JS, 180, 0, 1.8), {"type": "wind", "dir": [0, -1], "speed": 2.6, "box": [10, 12, 40], "centre": [JS[0], 9, JS[1] - 18], "streaks": 220, "leaves": 30, "streakLength": 9,
       "color": "#eef4ff", "leafColors": ["#f4f8ff", "#dcecf8"], "opacity": 0.55}, HAIL(0, -6, w=16, d=10)], crowds=FAIRCROWD("worried"))
S("worked", 147, "storm", [AF("jett", *JS, 0, "surprised", [(151, "triumphant")], clips=[("armsUp", 151)])],
  cam([JS[0], 6, JS[1] - 2], [JS[0] + 1.2, 6.0, JS[1] + 15], push=0.15, fov=54),
  vfx=TILES("low", vanish={(0, -20): 6, (-20, -20): 9, (0, 0): 12}) + [SUNSHAFT((0, 26, -8), (JS[0], 0, JS[1]), r=4.5, op=0.35)], crowds=FAIRCROWD("cheer"), lights=[FACEKEY(*JS)], pop=151)
S("spinning", 152, "storm", [AF("jett", 3.0, 4.0, 160, "shocked", ff=[(20, "terrified")], look=[0, 0.3])], cam([0, 26, -20], [12, 6, 6], arc=70, fov=60, hh=0.6),
  vfx=TILES("low", back={(0, -20): 2, (-20, -20): 4, (0, 0): 6}) + [{"type": "wind", "dir": [1, 1], "speed": 2.2, "box": [40, 14, 40], "centre": [0, 12, -20], "streaks": 160, "leaves": 60,
       "color": "#c8d0de", "opacity": 0.4}, HAIL(4, -4, w=24, d=16)], crowds=FAIRCROWD("worried", seed=17), sfx=[{"type": "whoosh_air", "at": 0}])
MY = (0.0, -10.0)
S("mayorsneeze", 157, "storm", [AF("mayor", *MY, 0, "determined", [(159, "squeeze")], sn=[14])],
  cam([MY[0], 5.4, MY[1]], [MY[0] + 1.0, 2.6, MY[1] + 9.0], push=0.12, fov=54), vfx=TILES("low") + [HAIL(0, -6, w=14, d=8)], lights=[COOL(*MY)])
S("thunderback", 160, "storm", [AF("mayor", *MY, 180, "grittedAngry", ff=[(14, "triumphant")], sn=[0])],
  cam([MY[0], 12, MY[1] - 14], [MY[0] - 2.5, 4.0, MY[1] + 8.0], push=0.1, fov=58, shake=IMPACT(3, 0.6)),
  vfx=TILES("low") + [PUFF(*MY, 180, 0, 1.6), BOLT([MY[0], 5, MY[1] - 1.2], [MY[0] + 3, 27, MY[1] - 16], 2, seed=11), HAIL(0, -8, w=18, d=10)], crowds=FAIRCROWD("worried"))
S("cheered", 164, "storm", [AF("mayor", *MY, 0, "triumphant", [(166, "bigHappy")], clips=[("armsUp", 165)])],
  cam([MY[0], 5, MY[1]], [MY[0] + 1.5, 6.0, MY[1] + 13.0], push=0.15, fov=52), vfx=TILES("low") + [HAIL(0, -4, w=14, d=8)],
  crowds=[{"palette": "town", "count": 10, "area": [-14, -14, -6, -6], "facing": 60, "mood": "cheer", "seed": 21, "cheer": 0.7}, {"palette": "town", "count": 10, "area": [6, -14, 14, -6], "facing": -60, "mood": "cheer", "seed": 22, "cheer": 0.7}], lights=[COOL(*MY)])   # v3: a crowd in front hid him
S("louder", 167, "storm", [AF("mayor", *MY, 0, "bigHappy", [(169, "shocked"), (170, "terrified")], look=[0, 0.25])],
  cam([0, 14, -20], [2.0, 3.0, 8.0], push=0.12, fov=60, shake=IMPACT(L(167, 170), 0.8)),
  vfx=TILES("low") + [BOLT([-12, 27, -24], [-10, 0, -22], 4, seed=12), BOLT([10, 27, -30], [9, 0, -26], L(167, 169), seed=13), BOLT([-2, 27, -34], [2, 0, -28], L(167, 170) + 2, seed=14, w=0.5),
       HAIL(0, -10, w=26, d=14)], crowds=FAIRCROWD("worried"), lights=[COOL(*MY)])
BAND = [(-5.6, -5.0, 10), (-2.9, 0.0, 6), (2.9, 0.0, -6), (5.6, -5.0, -10)]   # two in front, two behind (5.6 apart)
S("band", 171, "storm", [AF("bandkid", x, z, y, "proud", ff=[(6, "bigHappy"), (14 + i * 3, "squeeze")], prop="item", item=TRUMPET, clips=[("playTrumpet", -1)]) for i, (x, z, y) in enumerate(BAND)],
  cam([0, 4.8, -2.0], [0.5, 5.8, 19.5], push=0.12, fov=54), vfx=TILES("low") + [HAIL(0, -4, w=16, d=8)], crowds=FAIRCROWD("worried"), lights=[COOL(0, -1.5)])
S("bandsneeze", 174, "storm", [AF("bandkid", x, z, y, "squeeze", ff=[(4, "shocked")], sn=[2]) for x, z, y in BAND],
  cam([0, 6.5, -2.0], [0.5, 5.0, 20.0], push=0.1, fov=56, shake=IMPACT(2, 0.5)),
  vfx=TILES("low") + [PUFF(x, z, y, 2) for x, z, y in BAND] + [{"type": "objects", "items": [{"kind": "bandTrumpet", "scale": 1.3, "spin": 31 + i * 5,
       "keys": [{"f": 0, "pos": [x, -6, z]}, {"f": 1, "pos": [x, -6, z]}, {"f": 2, "pos": [x + 0.3, 4.6, z + 0.6]}, {"f": 26, "pos": [x * 1.5, 30, z - 8]}]} for i, (x, z, y) in enumerate(BAND)]}],
  crowds=FAIRCROWD("worried"), lights=[COOL(0, -1.5)])
S("raining", 177, "storm", [AF("jett", -3.2, 2.0, 15, "panicked", clips=[("cower", -1)]), AF("bandkid", 3.2, 1.0, -15, "terrified", clips=[("cower", -1)])],
  cam([0, 6, -4], [0.5, 8.5, 18.0], push=0.15, fov=56), vfx=TILES("low") + [falling_trumpets(0, 10), HAIL(0, -2, w=24, d=14)], crowds=FAIRCROWD("worried"))
S("trumpets", 182, "storm", [AF("mayor", 0, 0, 0, "hollowShock", ff=[(14, "dizzy")])],
  close_on(0, 0, 0, push=0.12, dist=8.4), vfx=[{"type": "objects", "items": [{"kind": "bandTrumpet", "scale": 1.6, "spin": 25, "keys": [{"f": 0, "pos": [1.6, 14, -0.5]}, {"f": 10, "pos": [1.6, 0.4, -0.5]}]}]},
  HAIL(0, -2, w=12, d=6, y=10, h=18)], lights=[COOL(0, 0)])

# ================================================================ 5. dry in the middle of it (63.7-74.1 s)
TM = (-2.0, 4.0)
DRY = lambda x, z: [HAIL(x - 7.0, z - 2, w=10, d=14), HAIL(x + 7.0, z - 2, w=10, d=14), HAIL(x, z - 11, w=6, d=6)]   # hail all round, none on him
S("middle", 184, "storm", [AF("tissue", *TM, 0, "surprised", [(190, "starstruck")], look=[0, 0.2])],
  cam([TM[0], 2, TM[1] - 4], [TM[0] + 6, 26, TM[1] + 20], push=0.15, fov=56, hh=0.5), vfx=TILES("low") + PATCH(*TM, h=12, r=2.4, follow=False) + DRY(*TM) + [falling_trumpets(0, 6, seed=8)] + [LANDED],
  crowds=FAIRCROWD("worried"))
S("dry", 191, "storm", [AF("tissue", *TM, 0, "surprised", [(193, "confused")])], close_on(*TM, 0, push=0.2, side=1.2),
  vfx=PATCH(*TM, h=12, r=2.4, follow=False) + DRY(*TM) + TILES("low"), lights=[FACEKEY(*TM, c="#fff2cc")], pop=193)
S("lookedup", 194, "storm", [AF("tissue", *TM, 0, "surprised", [(197, "hopeful")], look=[0, 0.3])], cam([TM[0], 5.6, TM[1]], [TM[0] + 2.2, 2.6, TM[1] + 6.4], push=0.12, fov=54),
  vfx=PATCH(*TM, h=12, r=2.4, follow=False) + DRY(*TM) + TILES("low"), lights=[FACEKEY(*TM, c="#fff2cc")])
S("bluepatch", 199, "storm", [], cam([TM[0], 13, TM[1] - 1.5], [TM[0] + 2.5, 3.0, TM[1] + 3.5], push=0.15, fov=58, hh=0.4),
  vfx=PATCH(*TM, h=12, r=2.4, follow=False) + DRY(*TM) + TILES("low"), pop=202)
S("grandpaline", 203, "storm", [AF("grandpa", 3.0, 6.0, -10, "wink", [(204, "dotSmile")], prop="item", item=PEPPER, faceFx=[{"type": "sparkles"}])], close_on(3.0, 6.0, -10, push=0.2, whip=5),
  vfx=[HAIL(3, 0, w=12, d=6)] + TILES("low"), lights=[FACEKEY(3.0, 6.0, c="#fff2c8")], talk=True)
S("clearsky", 205, "storm", [AF("tissue", *TM, 0, "surprised", [(206, "excited")])], close_on(*TM, 0, push=0.2, side=-1.2),
  vfx=PATCH(*TM, h=12, r=2.4, follow=False) + DRY(*TM) + TILES("low"), lights=[FACEKEY(*TM, c="#fff2cc")], pop=206)
S("bigmake", 207, "storm", [AF("jett", -5.0, -6.0, 20, "squeeze", ff=[(10, "grittedAngry")], sn=[6]), AF("mayor", 5.0, -7.0, -20, "squeeze", ff=[(12, "grittedAngry")], sn=[9])],
  cam([0, 9, -10], [0.5, 6.0, 15], push=0.15, fov=56, shake=IMPACT(12, 0.5)), vfx=TILES("low") + [PUFF(-5, -6, 20, 6), PUFF(5, -7, -20, 9), BOLT([0, 27, -26], [1, 0, -20], 11, seed=15),
  HAIL(0, -4, w=24, d=14)], crowds=FAIRCROWD("worried"))
S("takeitback", 211, "storm", [AF("tissue", *TM, 0, "determined", [(214, "excited")], sn=[choo(211, 211)])], close_on(*TM, 0, push=0.12, side=1.2, dist=8.6),
  vfx=TINY(*TM, 0, choo(211, 211)) + PATCH(*TM, h=12, r=2.4, follow=False) + [{"type": "props", "items": [{"shape": "cyl", "pos": [TM[0], 12.1, TM[1]], "size": [4.2, 0.06, 4.2], "color": "#b8e0ff", "glow": 1.0,
       "appear": choo(211, 211) + 3}]}] + DRY(*TM) + TILES("low"), lights=[FACEKEY(*TM, c="#fff2cc")], pop=214)

# ================================================================ 6. the pepper, the tower, the hole (74.1-91 s)
S("pepper", 216, "storm", [AF("grandpa", 1.4, 4.4, -20, "determined", [(219, "wink")], prop="item", item=PEPPER, clips=[("presentPlate", 217)])],
  close_on(1.4, 4.4, -20, push=0.2, side=1.2, whip=-5), vfx=[HAIL(1, -2, w=12, d=6)] + TILES("low"), lights=[FACEKEY(1.4, 4.4, c="#fff2c8")], talk=True, pop=220)
d = D(221)
S("ranup", 221, "storm", [AF("tissue", 0, 0, None, "nervous", ff=[(20, "terrified")], clips=[("runLeaning", -1)], prop="item", item=PEPPER, path=[(0, -2.5, -18), (d, -0.6, -34)])],
  cam([-1.5, 4.5, -26], [3.0, 5.0, -10], to=[1.5, 5.5, -18], fov=54, hh=0.6), vfx=TILES("low") + PATCH(-2.5, -18, h=11, r=2.0) + [HAIL(0, -30, w=20, d=10)],
  sfx=[{"type": "whoosh_quick", "at": 2}])
S("achoo1", 227, "storm", [AF("tissue", *TL, 0, "squeeze", ff=[(16, "hopeful")], prop="item", item=PEPPER, clips=[("shakeItem", -1)], sn=[8], lift=LEDGE_Y)],
  close_on(*TL, 0, y=LEDGE_Y, push=0.12), vfx=[LEDGE, PUFF(*TL, 0, 8, 0.5, y=LEDGE_Y)] + TILES("high") + [HAIL(0, -31, w=16, d=4, y=LEDGE_Y + 8, h=24, n=700)],
  lights=[COOL(*TL, y=LEDGE_Y)])
UP = lambda: cam([0, 54, -16], [TL[0] + 2.0, LEDGE_Y + 2.2, TL[1] + 4.5], push=0.08, fov=62, hh=0.4)   # up and out over the square (v1 looked into the tower roof)
S("hole", 228, "storm", [AF("tissue", *TL, 0, "hopeful", [(229, "excited")], look=[0, 0.3], lift=LEDGE_Y)], UP(),
  vfx=[LEDGE, SKYHOLE] + TILES("high", vanish={(0, -20): 3}), pop=229)
S("achoo2", 233, "storm", [AF("tissue", *TL, 20, "squeeze", ff=[(10, "excited")], prop="item", item=PEPPER, sn=[2], lift=LEDGE_Y)],
  close_on(*TL, 20, y=LEDGE_Y, push=0.12, side=-1.4), vfx=[LEDGE, PUFF(*TL, 20, 2, 0.5, y=LEDGE_Y), SKYHOLE] + TILES("high", gone={(0, -20)}) + [SUNSHAFT(r=3.5, op=0.3)],
  lights=[FACEKEY(*TL, y=LEDGE_Y, c="#fff2cc")])
HOLE2 = {(0, 0): 3, (-20, -20): 5, (20, -20): 7, (0, -40): 9}
S("bigger", 234, "storm", [], cam([0, 30, -40], [10, 12, 18], push=0.12, fov=58),
  vfx=[LEDGE, SKYHOLE] + TILES("high", gone={(0, -20)}, vanish=HOLE2) + [SUNSHAFT(r=6, op=0.4)], crowds=FAIRCROWD("stunned"), pop=235)
S("rumbled", 237, "storm", [AF("tissue", *TL, 0, "worried", [(238, "terrified")], look=[0, 0.3], lift=LEDGE_Y)], close_on(*TL, 0, y=LEDGE_Y, push=0.12, side=1.2, shake=IMPACT(10, 0.6)),
  vfx=[LEDGE, SKYHOLE, BOLT([8, 52, -46], [12, 34, -44], 9, seed=17)] + TILES("high", gone=set(HOLE2) | {(0, -20)}), lights=[COOL(*TL, y=LEDGE_Y)])
S("closed", 240, "storm", [AF("tissue", *TL, 0, "worried", [(242, "heartbroken")], look=[0, 0.3], lift=LEDGE_Y)], UP(),
  vfx=[LEDGE, SKYHOLE] + TILES("high", back={(0, 0): 4, (-20, -20): 7, (20, -20): 10, (0, -40): 13, (0, -20): L(240, 242)}) + [BOLT([-10, 52, -36], [-6, 36, -40], L(240, 240) + 3, seed=19)], pop=242)
d = D(244)
S("jettstairs", 244, "storm", [AF("tissue", *TL, 0, "heartbroken", [(249, "surprised")], lift=LEDGE_Y, look=[0.2, 0]),
                              AF("jett", 0, 0, None, "determined", clips=[("runLeaning", -1)], path=[(0, 6.0, -35.8), (round(d * 0.7), JL[0], JL[1]), (d, JL[0], JL[1])], lift=LEDGE_Y)],
  cam([0.3, LEDGE_Y + 4.4, -37], [0.3, LEDGE_Y + 5.4, -19.5], push=0.1, fov=54), vfx=[LEDGE] + TILES("high") + [HAIL(0, -31, w=16, d=4, y=LEDGE_Y + 8, h=24, n=700)],
  lights=[COOL(0.3, -37, y=LEDGE_Y)], touch=None)
S("laugh", 251, "storm", [AF("tissue", *TL, YAW(TL, JL), "nervous", [(254, "awkward")], lift=LEDGE_Y)], close_on(*TL, YAW(TL, JL), y=LEDGE_Y, push=0.2, side=1.4),
  vfx=[LEDGE] + TILES("high"), lights=[COOL(*TL, y=LEDGE_Y)])
S("grabbed", 255, "storm", [AF("jett", *JL, YAW(JL, TL), "determined", [(258, "mischief")], prop="item", item=PEPPER, clips=[("shakeItem", 260)], lift=LEDGE_Y)],
  close_on(*JL, YAW(JL, TL), y=LEDGE_Y, push=0.2, side=-1.4), vfx=[LEDGE] + TILES("high"), lights=[COOL(*JL, y=LEDGE_Y)], pop=256)
S("choo1", 262, "storm", [AF("tissue", *TL, 8, "squeeze", ff=[(8, "excited")], sn=[2], lift=LEDGE_Y), AF("jett", *JL, -8, "squeeze", ff=[(8, "laugh")], sn=[2], prop="item", item=PEPPER, lift=LEDGE_Y)],
  cam([0, LEDGE_Y + 4.6, -37.0], [0, LEDGE_Y + 5.2, -19.5], push=0.1, fov=54, shake=IMPACT(2, 0.4)),
  vfx=[LEDGE, PUFF(*TL, 8, 2, 0.5, y=LEDGE_Y), PUFF(*JL, -8, 2, 0.5, y=LEDGE_Y)] + TILES("high"), lights=[COOL(0.2, -37, y=LEDGE_Y)])
S("choo2", 263, "storm", [AF("tissue", *TL, 0, "excited", look=[0, 0.3], lift=LEDGE_Y)], UP(), vfx=[LEDGE, SKYHOLE] + TILES("high", vanish={(0, -20): 2, (0, 0): 6, (-20, -20): 9}) + [SUNSHAFT(r=4, op=0.35)])
S("choo3", 264, "storm", [], cam([0, 26, -36], [-14, 8, 16], push=0.15, fov=58),
  vfx=[LEDGE, SKYHOLE] + TILES("high", gone={(0, -20), (0, 0), (-20, -20)}, vanish={(20, -20): 2, (0, -40): 5, (-20, 0): 8, (20, 0): 11, (0, 20): 14}) + [SUNSHAFT(r=7, op=0.45),
  SUNSHAFT((-8, 46, -14), (-6, 0, -6), r=5, op=0.35)], crowds=FAIRCROWD("stunned"), pop=264)

# ================================================================ 7. the sun, the tissue, the pepper (91-105 s)
S("forty2", 265, "storm", [AF("tissue", *TL, 8, "dizzy", [(267, "squeeze")], faceFx=[{"type": "sweat"}], lift=LEDGE_Y), AF("jett", *JL, -8, "dizzy", [(267, "squeeze")], faceFx=[{"type": "sweat"}], prop="item", item=PEPPER, lift=LEDGE_Y)],
  cam([0, LEDGE_Y + 4.4, -37.0], [-0.6, LEDGE_Y + 5.8, -19.5], push=0.1, fov=54), vfx=[LEDGE, SKYHOLE] + TILES("high", gone=set(GRID[i] for i in range(0, 30, 2))),   # no beam: between camera and actors it washed the frame out (v2)
  lights=[FACEKEY(0.2, -37, y=LEDGE_Y, c="#fff2cc")], sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("sunout", 268, "gold", [AF("tissue", TL[0] - 0.6, TL[1], 8, "relieved", [(270, "triumphant")], clips=[("armsUp", 270)], lift=LEDGE_Y), AF("jett", *JL, -8, "relieved", [(270, "triumphant")], prop="item", item=PEPPER, lift=LEDGE_Y, pos=[JL[0] + 0.6, JL[1]])],
  close_on(TL[0] - 0.6, TL[1], 8, y=LEDGE_Y, push=0.1, side=-1.2, dist=9.0, ty=4.1), vfx=[LEDGE],   # v2: the two-shot left them tiny under the tower roof
  lights=[FACEKEY(0.2, -37, y=LEDGE_Y, c="#ffd8a8")])
S("stood", 272, "gold", [AF("mayor", -3.0, 2.0, 180, "blank", [(276, "awkward")], look=[0, 0.3], faceFx=[{"type": "sweat"}]), AF("bandkid", 3.0, 1.5, 175, "blank", look=[0, 0.3], faceFx=[{"type": "sweat"}])],
  cam([0, 9, -14], [0.5, 10.0, 20.0], push=0.15, fov=56), vfx=[PUDDLES, LANDED], crowds=FAIRCROWD("stunned"))
S("dripping", 277, "gold", [AF("mayor", 0, 0, 0, "blank", [(279, "sweatSmile")], look=[0, 0.25], faceFx=[{"type": "sweat"}])], close_on(0, 0, 0, push=0.2, side=1.2),
  vfx=[PUDDLES, {"type": "burst", "pos": [0, 5.6, 0.2], "at": 8, "count": 6, "size": 0.12, "color": "#bfe6ff", "color2": "#ffffff", "speed": 0.1, "spread": 0.3, "gravity": 0.8, "drag": 0.02, "life": 26}],
  lights=[FACEKEY(0, 0, c="#ffd8a8")], crowds=FAIRCROWD("stunned"), pop=None)
S("didntsay", 280, "gold", [AF("jett", *JL, YAW(JL, TL), "deadpan", [(283, "touched")], prop="item", item=PEPPER, lift=LEDGE_Y)], close_on(*JL, YAW(JL, TL), y=LEDGE_Y, push=0.2, side=-1.4),
  vfx=[LEDGE], lights=[FACEKEY(*JL, y=LEDGE_Y, c="#ffd8a8")], talk=True)
S("handed", 284, "gold", [AF("jett", *JL, YAW(JL, TL), "touched", [(286, "dotSmile")], prop="item", item={"kind": "tissue", "scale": 1.4}, clips=[("presentPlate", 284)], lift=LEDGE_Y),
                         AF("tissue", *TL, YAW(TL, JL), "surprised", [(287, "touched")], lift=LEDGE_Y)],
  ots(TL, JL, y=LEDGE_Y, dist=4.2, side=2.4, ty=4.9), vfx=[LEDGE], lights=[FACEKEY(*JL, y=LEDGE_Y, c="#ffd8a8")], pop=287)
S("anyweather", 288, "gold", [AF("bandkid", -3.0, 1.0, 15, "squeeze", ff=[(10, "laugh")], sn=[8]), AF("grandpa", 3.0, 1.5, -15, "happyArcs", [(292, "laugh")])],
  cam([0, 5, 0], [0.5, 6.0, 17.0], push=0.15, fov=52), vfx=[PUDDLES, PUFF(-3.0, 1.0, 15, 8, 0.7), CLOUD(-3.0, 7.6, 1.0, size=3.0, dark=0.0, rain=0, appear=9)], crowds=FAIRCROWD("cheer", walk=0.3))
S("likes", 293, "gold", [AF("mayor", 0, 0, 0, "squeeze", ff=[(10, "embarrassed")], sn=[6])], close_on(0, 0, 0, push=0.2, side=-1.2),
  vfx=[PUFF(0, 0, 0, 6, 0.7), {"type": "wind", "dir": [1, 0], "speed": 0.8, "box": [14, 5, 6], "centre": [2, 4, 0], "streaks": 30, "leaves": 30,
       "leafColors": ["#e84a6a", "#f2d23a", "#f4f2ee", "#a86ae8"]}], lights=[FACEKEY(0, 0, c="#ffd8a8")], crowds=FAIRCROWD("cheer"))
JW, TW_ = (1.8, 2.0), (-1.8, 2.4)
S("stillcalls", 296, "gold", [AF("jett", *JW, -15, "grin", [(300, "laugh")], prop="item", item=PEPPER, clips=[("pointSide", 299)])], close_on(*JW, -15, push=0.2, side=1.2, whip=5),
  vfx=[PUDDLES], lights=[FACEKEY(*JW, c="#ffd8a8")], talk=True, crowds=FAIRCROWD("cheer"))
d = D(301)
S("carries", 301, "gold", [AF("tissue", 0, 0, None, "bigHappy", [(304, "laugh")], clips=[("walk", -1)], path=[(0, -2.9, -8), (d, -2.9, 0)]),
                          AF("jett", 0, 0, None, "happyArcs", [(306, "catSmile")], clips=[("walk", -1)], prop="item", item=PEPPER, path=[(0, 2.9, -8), (d, 2.9, 0)])],
  cam([0, 3.2, -6], [0.3, 5.0, 12.0], to=[0.3, 5.2, 14.5], fov=54), vfx=[PUDDLES] + PATCH(-2.9, -8, h=11, r=2.0), crowds=FAIRCROWD("cheer", walk=0.3),
  lights=[FACEKEY(0, -4, c="#ffd8a8")], pop=306)

# ================================================================ energy pass (lab/lessons) and hook punches
k.snap("world", 0, amt=0.15, a=0.3, sound="pop")       # frame 0 already moving
k.snap("thunder", 10, a=0.45, sound=None); k.snap("butme", 13, a=0.3, sound=None); k.snap("atonce", 123, a=0.5, sound=None)
k.snap("thunderhit", 133, a=0, sound=None); k.snap("dry", 193, a=0.3, sound=None); k.snap("hole", 229, a=0, sound=None)
# no snap on two-shots, wides and tracking shots: in 9:16 a snap pushes the second person out of frame
k.energy(skip={"weather", "tiny", "claps", "wherever", "patch", "fair", "sun", "kites", "town", "blackcloud", "rolled", "kitesrip", "giantwind", "worked", "spinning",
               "thunderback", "cheered", "louder", "band", "bandsneeze", "raining", "middle", "bluepatch", "bigmake", "ranup", "hole", "bigger", "closed", "jettstairs",
               "choo1", "choo2", "choo3", "forty2", "sunout", "stood", "handed", "anyweather", "carries", "oneday", "stopstorm", "lightning"})

# ---- sound pass (stage 6): story-world sounds by rule from what is on screen; the pack's pops and whooshes are placed above
THUNDERY = {"thunder", "lightning", "mayorsneeze", "thunderback", "bigmake"}
for s in k.shots:
    seen = set()
    for a in s["actors"]:
        for c in a.get("clips", []):
            if c["clip"] != "sneezeKid": continue
            f = c["at"] + 14   # sneezeKid's CHOO frame
            if c["clip"] != "sneezeKid" or f < 0 or f >= k.D(s["cue"]) or f in seen: continue
            seen.add(f); tiny = a["character"] == "tissue"
            s.setdefault("sfx", []).append({"type": "sneeze_tiny" if tiny else "sneeze_big", "at": f, "lead": 0.02 if tiny else 0.16, "gain": -3 if tiny else -8})   # zaiyh: the others' sneezes were too loud and got annoying
            if s["id"].split("_", 1)[1] in THUNDERY: s["sfx"].append({"type": "thunder", "at": f, "gain": -3})

def layer(pred, snd, gain):   # one looped bed over each run of consecutive shots that match
    run = None
    for s in k.shots + [None]:
        if s is not None and pred(s):
            run = run or [s, 0]; run[1] += k.D(s["cue"])
        elif run:
            run[0].setdefault("sfx", []).append({"type": snd, "at": 0, "dur": round(run[1] / 30, 2), "gain": gain}); run = None
rains = lambda s: [v for v in s.get("vfx", []) if v.get("type") == "rain"]
STORMY = lambda s: s["set"] == "fairSquare" and s["look"] == "RAIN_OVERCAST"
layer(lambda s: rains(s) and not STORMY(s), "rain_heavy", -12)
layer(lambda s: s["set"] == "fairSquare" and s["look"] == "DAY_FAIR", "night_market", -17)
layer(lambda s: s["set"] == "park", "forest_birds", -18)
layer(STORMY, "crowd_panic", -19)
layer(STORMY, "hail", -11)
for name, items in {"thunderhit": [{"type": "thunder", "at": 0, "gain": -2}], "louder": [{"type": "thunder", "at": 0, "gain": -2}],
                    "giantwind": [{"type": "wind_gust", "at": 0, "lead": 0.3, "gain": -4}], "breeze": [{"type": "wind_gust", "at": 0, "gain": -16}],
                    "claps": [{"type": "crowd_cheer", "at": 0, "gain": -8}], "cheered": [{"type": "crowd_cheer", "at": 0, "gain": -6}],
                    "band": [{"type": "brass_band", "at": 0, "dur": "shot", "gain": -8}], "kitesrip": [{"type": "sail_flap", "at": 4, "gain": -6}],
                    "trumpets": [{"type": "metal_clatter", "at": 4, "lead": 0.63, "gain": -6}, {"type": "metal_clatter", "at": 16, "lead": 0.63, "gain": -9}]}.items():
    k.add_sfx(name, *items)

k.write(audio="audio/sneezes.wav", names=["Tissue", "Jett", "Grandpa"])   # no cold open: the voice starts on frame 0 (zaiyh)
