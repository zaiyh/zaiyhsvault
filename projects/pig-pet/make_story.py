"""Writes story.json for "pig-pet" (Birthdays Give You A Pet). One block per shot, with the word it starts on.
usage (studio folder): python projects/pig-pet/make_story.py && npx tsx scripts/build-video.ts projects/pig-pet

Built on lab/TEMPLATE.md and scripts/story_kit.py. Places: livingRoom (the party), grandmaRoom (Grandma, day and night),
bedroom (socks, homework), park (benches, the fast kid), oldTown (Rory, the street full of dogs), cityStreet (the rich kid),
fairSquare (the town's 300th birthday and the giant cake). Colour arc: day -> golden hour from "That's when I understood"
-> warm night at Grandma's -> golden bench coda.
The giant cake is props: five tiers, each a sponge core + 12 frosting blocks around it, so a bite = blocks that `vanish`
(props vanish added for this video) and show the sponge inside. Puppies wait hidden inside the bottom tier's core and run
out through the slice.
"""
import os, sys, math, random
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
SEPIA_POST = {"toneMapping": "agx", "exposure": 1.3, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.85}, "ao": {"radius": 1.3, "intensity": 1.0},
              "grade": {"saturation": 0.55, "contrast": 1.18, "lift": [0.05, 0.035, 0.015], "gain": [1.12, 1.0, 0.78], "gamma": 1.0, "vignette": 0.55,
                        "shadowTint": [0.02, 0.01, 0], "highlightTint": [0.04, 0.02, 0], "grain": 0.08}}
ROOM = lambda sun=(-16, 13, 8), lamp=(-3, 7, -8): [
    {"kind": "spot", "pos": list(sun), "target": [2, 0, -4], "color": "#ffe6c0", "intensity": 650, "angle": 16, "penumbra": 0.8, "gobo": "window", "shadow": True},
    {"kind": "point", "pos": list(lamp), "color": "#ffb878", "intensity": 30, "distance": 22},
    {"kind": "rim", "from": [0.4, 0.6, -1], "target": [0, 4, 0], "color": "#ffe8c8", "intensity": 1.2}]
NIGHT_ROOM = [{"kind": "point", "pos": [-4, 6.5, -6], "color": "#ffb060", "intensity": 45, "distance": 24},
              {"kind": "point", "pos": [5, 5.5, 2], "color": "#ffc890", "intensity": 25, "distance": 18},
              {"kind": "rim", "from": [0.4, 0.6, -1], "target": [0, 4, 0], "color": "#9ab0ff", "intensity": 0.8}]
IN = dict(look="INTERIOR_SUNBEAM", lookOverrides={"post": SUNBEAM_POST})
SCENES = {"party": dict(set="livingRoom", **IN), "gran": dict(set="grandmaRoom", **IN), "bed": dict(set="bedroom", **IN),
          "park": dict(set="park", look="DAY_FAIR", lookOverrides=HAZE), "street": dict(set="oldTown", look="DAY_FAIR", lookOverrides=HAZE),
          "city": dict(set="cityStreet", look="DAY_FAIR", lookOverrides=HAZE), "square": dict(set="fairSquare", look="DAY_FAIR", lookOverrides=HAZE),
          "squaregold": dict(set="fairSquare", look="GOLDEN_HOUR", lookOverrides=GOLD),
          "photo": dict(set="fairSquare", look="GOLDEN_HOUR", lookOverrides={**GOLD, "post": SEPIA_POST}),
          "night": dict(set="grandmaRoom", look="INTERIOR_CANDLE", setParams={"night": True}),
          "parkgold": dict(set="park", look="GOLDEN_HOUR", lookOverrides=GOLD)}
CUES = [0, 3, 7, 11, 17, 21, 27, 32, 37, 40, 48, 54, 56, 59, 62, 65, 69, 74, 79, 84, 90, 93, 96, 101, 106, 111, 116, 118, 121, 126, 132,
        138, 144, 148, 152, 156, 161, 165, 168, 172, 177, 182, 188, 192, 195, 196, 199, 200, 203, 206, 212, 217, 220, 222, 228, 236, 240,
        243, 248, 253, 259, 263, 269]
REST = {"kid": "neutralTalk", "kidparty": "bigHappy", "kidfrost": "sweatSmile", "grandma": "dotSmile", "rory": "smug", "roryfrost": "awkward",
        "mayor": "proud", "waffles": "happyArcs", "wafflesfrost": "bigHappy"}
k = Kit(HERE, SCENES, CUES, REST, near_push=0.2)
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

def pig_close(x, z, facing, dist=6.8, h=2.9, ty=1.0, side=0.8, y=0, **kw):
    """a close-up on a pig (head about 1.4 high at size 0.7) from the side it faces"""
    a = math.radians(facing); fx, fz = math.sin(a), math.cos(a)
    return cam([x, ty + y, z], [x + fx * dist + fz * side, h + y, z + fz * dist - fx * side], **kw)
PUPS = ["puppy1", "puppy2", "puppy3", "puppy4"]
PP = [[p, q] for p in PUPS for q in PUPS] + [[p, "props"] for p in PUPS]   # a flood out of one slice: allowed to pile

# ================================================================ the giant cake (fairSquare; tower at z -46, 30 high)
CX, CZ = 0.0, -30.5
TIERS = [(7.5, 7.0, "#f6c6d4"), (6.0, 6.0, "#fbf3ee"), (4.6, 5.5, "#f6e08a"), (3.4, 5.0, "#f6c6d4"), (2.3, 4.5, "#fbf3ee")]   # radius, height, frosting
SPONGE, JAM, PLATE = "#f0cf8e", "#d8405a", "#e8e4e0"
FRONT0 = CZ + TIERS[0][0]                                    # z of the bottom tier's front face (-23)
def tier_y(t): return sum(h for _, h, _ in TIERS[:t])
G = lambda w, d=3: fr(w) + d                                 # a bite lands a few frames after its word
# global frame each piece is eaten: (tier, segment) -> frame; whole tiers -> frame
SEG_EAT = {(0, 0): G(107), (0, 1): G(195), (0, 11): G(195), (1, 0): G(199), (1, 1): G(199), (2, 0): G(200), (2, 6): G(200, 8)}
TIER_EAT = {4: G(203), 3: G(204), 2: G(205), 1: fr(206) - 1, 0: fr(206) - 1}
CORE_EAT = {2: G(200, 4)}
NEVER = 10 ** 6
def cake(cue, candles=True, sliced=False):
    """props items for the giant cake as it is at this shot (vanish frames are shot-local)"""
    g0 = fr(cue); loc = lambda g: g - g0
    items = [{"shape": "cyl", "pos": [CX, 0.25, CZ], "size": [8.3, 0.5, 8.3], "color": PLATE}]
    for t, (r, h, col) in enumerate(TIERS):
        y0 = tier_y(t); te = TIER_EAT.get(t, NEVER)
        core_v = loc(min(te, CORE_EAT.get(t, NEVER)))
        items += [{"shape": "cyl", "pos": [CX, y0 + h / 2 + 0.5, CZ], "size": [r - 1.2, h, r - 1.2], "color": SPONGE, "vanish": core_v},
                  {"shape": "cyl", "pos": [CX, y0 + h * 0.55 + 0.5, CZ], "size": [r - 1.15, 0.5, r - 1.15], "color": JAM, "vanish": core_v},
                  {"shape": "cyl", "pos": [CX, y0 + h + 0.5 + 0.2, CZ], "size": [r + 0.25, 0.5, r + 0.25], "color": col, "vanish": loc(te)}]
        w = 2 * r * math.tan(math.radians(15)) * 1.04
        for s in range(12):
            a = math.radians(s * 30); rr = r - 0.65; v = loc(min(te, SEG_EAT.get((t, s), NEVER))) if not (sliced and (t, s) == (0, 0)) else -100
            px, pz = CX + math.sin(a) * rr, CZ + math.cos(a) * rr
            items.append({"shape": "box", "pos": [px, y0 + h / 2 + 0.5, pz], "size": [w, h, 1.3], "color": col, "rotY": s * 30, "vanish": v})
            if s % 2 == 0:   # a frosting drip and a sprinkle on every other block
                items.append({"shape": "box", "pos": [CX + math.sin(a) * (r + 0.05), y0 + h - 0.6 + 0.5, CZ + math.cos(a) * (r + 0.05)], "size": [0.7, 1.4, 0.3], "color": "#ffffff", "rotY": s * 30, "vanish": v})
                items.append({"shape": "box", "pos": [CX + math.sin(a + 0.25) * (r - 0.4), y0 + h + 1.0, CZ + math.cos(a + 0.25) * (r - 0.4)], "size": [0.5, 0.3, 0.5],
                              "color": ["#3a8ae8", "#f2d23a", "#5ac85a", "#e84a4a", "#a86ae8"][(s // 2 + t) % 5], "rotY": s * 17, "vanish": loc(te)})
    if candles and TIER_EAT[4] > g0:
        top = tier_y(5) + 0.7
        for dx, c in ((-1.0, "#3a8ae8"), (0.0, "#f2d23a"), (1.0, "#e84a4a")):
            items.append({"shape": "cyl", "pos": [CX + dx, top + 1.25, CZ + 0.4], "size": [0.28, 2.5, 0.28], "color": c, "vanish": loc(TIER_EAT[4])})
    return {"type": "props", "items": items}
def flames(cue):
    return [] if TIER_EAT[4] <= fr(cue) else [{"type": "flame", "pos": [CX + dx, tier_y(5) + 3.2, CZ + 0.4], "size": 0.8, "light": 0} for dx in (-1.0, 0.0, 1.0)]
def crumbs(cue, word, pos, n=26, col=SPONGE):
    return {"type": "burst", "pos": list(pos), "at": max(0, L(cue, word) + 3), "count": n, "size": 0.16, "color": col, "color2": "#fbf3ee",
            "speed": 0.5, "spread": 1, "gravity": 1.2, "drag": 0.04, "life": 26}
TOWN = lambda mood="calm", n=18, seed=3: [
    {"palette": "town", "count": n, "area": [-17, -18, -11, 8], "facing": 70, "mood": mood, "seed": seed},
    {"palette": "town", "count": n, "area": [11, -18, 17, 8], "facing": -70, "mood": mood, "seed": seed + 1},
    {"palette": "town", "count": 8, "area": [-10, 14, 10, 18], "facing": 180, "mood": mood, "seed": seed + 2, "walk": 0.4, "walkDir": 90, "bothWays": True}]

def _from0(keys):
    """keys (f, *values) that may start before frame 0: cut them at frame 0 (interpolated) and keep the rest"""
    if keys[0][0] >= 0: return [(0,) + tuple(keys[0][1:])] + [k_ for k_ in keys if k_[0] > 0]
    for a_, b_ in zip(keys, keys[1:]):
        if a_[0] <= 0 <= b_[0]:
            u = (0 - a_[0]) / max(1, b_[0] - a_[0]); first = (0,) + tuple(a_[i] + (b_[i] - a_[i]) * u for i in range(1, len(a_)))
            return [first] + [k_ for k_ in keys if k_[0] > 0]
    return [(0,) + tuple(keys[-1][1:])]

# puppies: hidden in the bottom tier's core (z < -24.2), they jump out of the slice and run into the square
def pup_run(n, cue, t0, every, spread=14.0, reach=(6, 26), seed=1, jump=True, arc=(-55, 55)):
    """n puppies out of the slice, one every `every` frames from local frame t0. They run out along rays from one point
    (so no two paths cross), at golden-ratio angles, and earlier ones run farther (so later ones stop short of them).
    Near the hole a flood overlaps: allowed in touch_ok (the script: "a hundred" pour out of one slice)."""
    out = []; d = D(cue)
    for i in range(n):
        f0 = t0 + i * every
        if f0 > d - 4: break
        u = (i * 0.618 + seed * 0.37) % 1; ang = math.radians(arc[0] + (arc[1] - arc[0]) * u)
        dist = reach[1] - (reach[1] - reach[0]) * i / max(1, n - 1)
        sx = CX + math.sin(ang) * 1.6; tx, tz = sx + math.sin(ang) * dist, FRONT0 + 0.8 + math.cos(ang) * dist
        tx = max(-spread, min(spread, tx)); f1 = f0 + 5 + int(dist / 0.45)
        path = _from0([(f0 - 1, CX, -26.0), (f0, CX, -26.0), (f0 + 5, sx, FRONT0 + 0.8), (f1, tx, tz), (max(f1 + 1, d), tx, tz)])
        lift = _from0([(f0 - 1, 1.0), (f0, 1.0), (f0 + 3, 2.6), (f0 + 7, 0.0), (f0 + 8, 0.0)]) if jump else [(0, 0.0)]
        out.append(A(PUPS[i % 4], 0, 0, None, "bigHappy", clips=[("walk", -1), ("wag", -1)], path=path, lift=lift))
    return out
def pup_field(n, box, seed=2, faces="bigHappy", gap=3.2, bark=0.25, avoid=()):
    """puppies standing around in an area box (x0, z0, x1, z1), a comfortable gap apart, wagging; some bark; avoid = [(x, z, r)]"""
    rnd = random.Random(seed); pts = [(x, z) for x, z, r in avoid]; tries = 0
    while len(pts) < n and tries < 4000:
        tries += 1; x, z = rnd.uniform(box[0], box[2]), rnd.uniform(box[1], box[3])
        if all(math.hypot(x - a, z - b) > gap for a, b in pts) and all(math.hypot(x - a, z - b) > r for a, b, r in avoid): pts.append((x, z))
    pts = pts[len(avoid):]
    return [A(PUPS[i % 4], x, z, rnd.uniform(-60, 60), faces, clips=[("wag", -1)] + ([("bark", -(i % 9) - 2)] if rnd.random() < bark else [])) for i, (x, z) in enumerate(pts)]

# ================================================================ places
KID = (-3.0, 3.0); PIG = (1.0, 4.4); MAYOR = (0.0, -19.5)
TABLE = lambda x=0.0, z=-5.0: {"type": "props", "items": [{"shape": "box", "pos": [x, 1.15, z], "size": [6.4, 0.3, 3.4], "color": "#e8e0d4"},
        {"shape": "box", "pos": [x, 1.27, z + 1.71], "size": [6.4, 0.5, 0.06], "color": "#e8407a"},
        *[{"shape": "box", "pos": [x + sx * 2.9, 0.5, z + sz * 1.4], "size": [0.3, 1.0, 0.3], "color": "#6a4228"} for sx in (-1, 1) for sz in (-1, 1)]]}
WOBBLE = [{"f": 0, "v": 1.68}, {"f": 1, "v": 1.42}, {"f": 2, "v": 1.62}, {"f": 4, "v": 1.5}]   # the cake bulges as the pet bursts out
PARTYCAKE = lambda x=0.0, z=-5.0, grow=None: {"type": "objects", "items": [{"kind": "birthdayCake", "pos": [x, 1.3, z], "scale": 1.5, **({"grow": grow} if grow else {})}]}
BALLOONS = {"type": "props", "items": [it for x, z, c in ((-8, -11, "#e84a4a"), (-6.5, -11.5, "#3a8ae8"), (7, -11, "#f2d23a"), (8.5, -10.5, "#5ac85a"))
            for it in ({"shape": "cyl", "pos": [x, 7.5, z], "size": [0.9, 1.6, 0.9], "color": c, "glow": 0.1}, {"shape": "box", "pos": [x, 5.0, z], "size": [0.05, 3.6, 0.05], "color": "#f4f2ee"})]}
POP_OUT = lambda cue, word, col="#f6a8c0", z=-5, x=0: {"type": "burst", "pos": [x, 3.0, z], "at": max(0, L(cue, word)), "count": 44, "size": 0.13, "color": col, "color2": "#ffffff",
                                            "speed": 0.55, "spread": 1, "gravity": 1.0, "drag": 0.04, "life": 24}
def bench(x, z, eaten=None, bow=False, cue=None):
    """a park bench along X; eaten = {part index: global frame}, parts 0-2 seat slats, 3-4 back slats, 5-8 legs"""
    parts = [((x, 1.8, z - 0.5 + 0.5 * i), (5.4, 0.18, 0.42), "#9a6a3a") for i in range(3)] + \
            [((x, 2.6 + 0.6 * i, z - 0.85), (5.4, 0.4, 0.16), "#9a6a3a") for i in range(2)] + \
            [((x + sx * 2.3, 0.85, z + sz * 0.4), (0.25, 1.7, 0.25), "#3a3a40") for sx in (-1, 1) for sz in (-1, 1)]
    g0 = fr(cue) if cue is not None else 0
    items = [{"shape": "box", "pos": list(p), "size": list(s), "color": c, **({"vanish": eaten[i] - g0} if eaten and i in eaten else {})} for i, (p, s, c) in enumerate(parts)]
    if bow: items += [{"shape": "box", "pos": [x, 2.9, z - 0.7], "size": [0.35, 1.6, 0.3], "color": "#d8202a"}, {"shape": "box", "pos": [x - 0.55, 3.5, z - 0.6], "size": [0.9, 0.6, 0.3], "color": "#d8202a", "rotZ": 25},
                      {"shape": "box", "pos": [x + 0.55, 3.5, z - 0.6], "size": [0.9, 0.6, 0.3], "color": "#d8202a", "rotZ": -25}]
    if bow and eaten and 4 in eaten:   # the bow goes with the top back slat it is tied to (it floated in the air after, v7)
        for it in items[-3:]: it["vanish"] = eaten[4] - g0
    return {"type": "props", "items": items}

# ================================================================ 1. the world's rule (0-47)
# frame 0: the birthday kid already mid-cheer, lit, snap zoom from frame 0 (lab/lessons: the hook)
# swipe retention (zaiyh, 2026-12-06): no silent cold open; the voice starts on frame 0 and frame 0 IS the hook line in picture:
# Waffles already bursting out of the hero's birthday cake at the camera, frosting flying, the hero's shocked face behind it
# (v8, ChatGPT review of v7: show the pig in the first 2-3 s; v7 had a puppy here and Waffles first at 13.5 s)
S("world", 0, "party", [A("kidparty", 2.4, -8.6, -12, "hollowShock", [(1, "starstruck"), (2, "bigHappy")], clips=[("armsUp", -1)]),
                        A("waffles", -0.4, -5.2, 10, "bigHappy", clips=[("wag", -1), ("bark", -1)], lift=[(0, -2.4), (3, 3.9), (9, 3.1)]),   # hidden under the table until he bursts out (zaiyh)
                        A("kid", -6.4, -9.4, 15, bg=("worried", 60)), A("bravekid", 9.0, -9.6, -15, bg=("cheer", 60))],
  cam([0.3, 4.8, -7.0], [0.2, 6.0, 6.0], push=0.15, fov=52, shake=IMPACT(0, 0.3)),   # farther back than v7: the pig is wider than the puppy was
  vfx=[TABLE(), PARTYCAKE(-0.4, -5.2, grow=WOBBLE), BALLOONS, POP_OUT(0, 0, "#f6c6d4", z=-5.2, x=-0.4)], lights=ROOM() + [FACEKEY(0.4, -7.5)],
  touch=["waffles", "props"])
# "every tenth birthday cake": a flash of the town's giant cake already pouring puppies (teases the big event, gives away nothing)
S("cake", 3, "square", [*pup_run(14, 3, -30, 3, reach=(6, 20), seed=13, spread=9.0)], cam([0, 7, -26], [3.5, 3.2, 8], push=0.15, fov=56),
  vfx=[cake(3, sliced=True)] + flames(3), crowds=TOWN("worried"), touch=PP, pop=5)
# "has a pet inside": another house, another kid, another pet
d = D(7)
S("petinside", 7, "bed", [A("fastkid", 0, -5.6, 0, "surprised", [(10, "bigHappy")], clips=[("shrugOut", 9)]),
                          A("puppy3", 0, -2.0, 0, "bigHappy", clips=[("wag", -1), ("bark", 9)], lift=[(0, -2.4), (L(7, 9), -2.4), (L(7, 9) + 4, 4.0), (L(7, 9) + 8, 3.1)])],
  cam([0, 4.0, -3], [2.0, 4.6, 6.5], push=0.2, fov=46), vfx=[TABLE(0, -2), PARTYCAKE(0, -2), POP_OUT(7, 9, z=-2)], lights=ROOM() + [FACEKEY(0, -3.5)], touch=["puppy3", "props"])
S("brave", 11, "street", [A("bravekid", -1.6, 0, 15, "determined", [(16, "proud")], clips=[("pointUp", 15)]), A("bravewolf", 3.8, 0.4, -10, "smug", clips=[("bark", 16)])],
  cam([1.1, 3.4, 0.2], [2.5, 4.4, 16.0], push=0.15, fov=48, whip=-5), lights=[FACEKEY(0.4, 0)], pop=16)
# fast kid galloping past the camera along the park path (pass-by: start beside, end behind; lab/lessons bikes)
d = D(17)
S("fast", 17, "park", [A("fasthorse", 0, 0, None, "bigHappy", clips=[("runLeaning", -1)], path=[(0, 0.5, -14), (d, 0.5, 6)]),
                       A("fastkid", 0, 0, None, "laugh", [(20, "starstruck")], mount={"actor": 0})],
  cam([0.5, 5.0, -6], [7.0, 6.5, 5], to=[5.0, 6.5, 10], fov=52, hh=0.5), touch=[["fastkid", "fasthorse"]], pop=20)
S("rich", 21, "city", [A("richkid", -1.4, 0, 20, "smug", [(26, "proud")], clips=[("shrugOut", 24)]), A("richpony", 3.2, 0.6, -30, "happyArcs")],
  cam([0.9, 3.2, 0.3], [-0.6, 4.2, 15.5], push=0.15, fov=48, whip=5), lights=[FACEKEY(0.4, 0)], pop=26)
S("onerule", 27, "party", [A("kidparty", 0, -8.6, 0, "neutralTalk", [(30, "determined")], clips=[("pointUp", 30)])], close_on(0, -8.6, 0, push=0.2, whip=-5),
  vfx=[TABLE(), PARTYCAKE(), BALLOONS], lights=ROOM() + [FACEKEY(0, -8.6)], talk=True, pop=31, touch=["kidparty", "props"])   # leans on the table
S("dontpick", 32, "party", [A("kidparty", 0, -8.6, 0, "worried", [(34, "nervous")], look=[0, -0.12], clips=[("headShake", 33)])],
  ots((0.5, -1.0), (0, -8.6), y=-0.3), vfx=[TABLE(), PARTYCAKE(), BALLOONS], lights=ROOM())
S("cakedoes", 37, "party", [], cam([0, 2.8, -5], [0.8, 3.8, 1.5], push=0.25, fov=42, shake=IMPACT(L(37, 39), 0.3)),
  vfx=[TABLE(), PARTYCAKE(grow=[{"f": 0, "v": 1.5}, {"f": L(37, 39), "v": 1.5}, {"f": L(37, 39) + 3, "v": 1.75}, {"f": L(37, 39) + 6, "v": 1.5}]), BALLOONS], lights=ROOM(), pop=39)
S("grannever", 40, "gran", [A("grandma", 0, -6, 0, "dotSmile", [(42, "wink"), (45, "smug")])], close_on(0, -6, 0, push=0.2, whip=5),
  lights=ROOM() + [FACEKEY(0, -6)], talk=True, pop=47)

# ================================================================ 2. Waffles, Rory, "Bacon" (48-89)
S("mine", 48, "party", [A("kidparty", 0, -8.6, 0, "surprised", [(52, "starstruck")]),
                        A("waffles", 0, -5.0, 0, "bigHappy", clips=[("wag", -1)], lift=[(0, -2.4), (L(48, 52), -2.4), (L(48, 52) + 4, 3.9), (L(48, 52) + 8, 3.1)])],
  cam([0, 3.8, -6.5], [-2.0, 4.6, 3.5], push=0.2, fov=46), vfx=[TABLE(), PARTYCAKE(), BALLOONS, POP_OUT(48, 52, "#f6c6d4")], lights=ROOM() + [FACEKEY(0, -6.5)],
  touch=["waffles", "props"])
S("waffles", 54, "party", [A("wafflesfrost", 0, -5.0, 0, "happyArcs", [(55, "bigHappy")], clips=[("wag", -1)], lift=3.1)],
  pig_close(0, -5.0, 0, y=3.1), vfx=[TABLE(), BALLOONS], lights=ROOM() + [FACEKEY(0, -5.0, y=-2)], touch=["wafflesfrost", "props"], pop=55)
SOCK = lambda v: {"type": "props", "items": [{"shape": "box", "pos": [0.6, 0.15, -0.9], "size": [0.6, 0.3, 1.6], "color": "#e8407a", "vanish": v},
                                             {"shape": "box", "pos": [0.6, 0.15, -1.9], "size": [0.6, 0.3, 0.5], "color": "#f4f2ee", "vanish": v}]}
S("socks", 56, "bed", [A("waffles", 0.6, -3.2, 0, "bigHappy", [(58, "happyArcs")], clips=[("graze", -1)])],
  pig_close(0.6, -3.2, 0), vfx=[SOCK(L(56, 58) + 4), crumbs(56, 58, (0.6, 0.8, -1.4), n=10, col="#e8407a")], lights=ROOM(), pop=58, touch=["waffles", "props"])   # eats the sock
HW = lambda v: {"type": "props", "items": [{"shape": "box", "pos": [1.8, 0.05, -0.8], "size": [1.4, 0.08, 1.8], "color": "#f8f6f0", "rotY": 15, "vanish": v},
                                           {"shape": "box", "pos": [1.8, 0.1, -0.8], "size": [1.0, 0.04, 0.08], "color": "#3a5ad8", "rotY": 15, "vanish": v}]}
S("homework", 59, "bed", [A("kid", -2.0, -5.0, 20, "hollowShock", [(61, "scream")], clips=[("armsUp", 60)]), A("waffles", 2.2, -2.4, -30, "catSmile", clips=[("graze", -1)])],
  cam([0, 3.4, -3.5], [1.2, 4.6, 8.0], push=0.22, fov=50), vfx=[HW(L(59, 59) + 6)], lights=ROOM() + [FACEKEY(-2.0, -5.0)])
BENCH = (5.0, -8.0)
S("bench", 62, "park", [A("waffles", BENCH[0] - 1.8, BENCH[1] + 1.6, 0, "bigHappy", [(64, "happyArcs")], clips=[("bark", 63)])],
  cam([BENCH[0] - 0.8, 1.8, BENCH[1]], [BENCH[0] - 6.5, 4.0, BENCH[1] + 11.0], push=0.22, fov=48, whip=-5),
  vfx=[bench(*BENCH, eaten={0: 0, 1: 0, 3: 0, 4: 0, 5: 0, 7: 0, 2: G(64), 6: G(64, 6), 8: G(64, 6)}, cue=62), crumbs(62, 64, (BENCH[0] - 1, 1.8, BENCH[1]), col="#9a6a3a")], pop=64, touch=["waffles", "props"])   # eats the bench
RORY = (0.4, -1.0); WOLF = (5.2, -4.6)
S("rorywolf", 65, "street", [A("rory", *RORY, 10, "smug", [(68, "proud")]), A("wolf", *WOLF, -15, "smug", clips=[("bark", 68)])],
  cam([1.6, 3.6, -2.0], [0.2, 4.4, 14.0], push=0.15, fov=50, whip=5), lights=[FACEKEY(2.0, -0.8)], pop=68)
KIDST = (-1.5, 5.5)
S("calls", 69, "street", [A("rory", *RORY, YAW(RORY, KIDST), "smug", [(73, "laugh")], clips=[("pointSide", 72)]), A("kid", *KIDST, YAW(KIDST, RORY), "awkward")],
  close_on(*RORY, YAW(RORY, KIDST), push=0.2, side=-1.0), lights=[FACEKEY(*RORY)], talk=True, pop=73)   # dialogue = close-up on the speaker (zaiyh)
S("everyone", 74, "street", [A("kid", 0, 0, 0, "embarrassed", [(78, "gloomy")], faceFx=[{"type": "blush"}])],
  close_on(0, 0, 0, push=0.2, side=1.2), lights=[FACEKEY(0, 0)], cine=DOF(0, 0.004),
  crowds=[{"palette": "town", "count": 14, "area": [-12, -7, 12, -4], "facing": 0, "mood": "cheer", "seed": 9, "cheer": 0.6}], pop=78)
S("granalways", 79, "gran", [A("grandma", 0, -6, 0, "happyArcs", [(83, "proud")])],
  close_on(0, -6, 0, push=0.2, side=-1.2, whip=-5), lights=ROOM() + [FACEKEY(0, -6)], talk=True)
S("knows", 84, "gran", [A("grandma", 0, -6, 0, "smug", [(86, "wink"), (89, "dotSmile")], clips=[("pointUp", 86)])], close_on(0, -6, 0, push=0.2, side=-1.2),
  lights=ROOM() + [FACEKEY(0, -6, c="#fff2c8")], talk=True, pop=89)

# ================================================================ 3. the town's 300th birthday (90-137)
S("town300", 90, "square", [A("kid", *KID, 160, bg=("cheer", 70)), A("waffles", *PIG, 170, "bigHappy", clips=[("wag", -1)])],
  cam([0, 12, -30], [6, 14, 26], push=0.25, fov=55, whip=-6), vfx=[cake(90)] + flames(90), crowds=TOWN("cheer"))
# v6: the 2.4 s wide split; "town's 300th birthday" on the kid's face looking up at it (outside review: bigger reactions, no long holds)
S("town300b", 93, "square", [A("kid", *KID, 160, "surprised", [(95, "starstruck")])],
  close_on(*KID, 160, push=0.25), vfx=[cake(90)] + flames(90), crowds=TOWN("cheer"), lights=[FACEKEY(*KID)], pop=95)
S("mayor", 96, "square", [A("mayor", *MAYOR, 0, "proud", [(99, "bigHappy")], clips=[("shrugOut", 98)])], close_on(*MAYOR, 0, push=0.2, ty=5.0, h=5.3, dist=8.6),
  vfx=[cake(96)] + flames(96), lights=[FACEKEY(*MAYOR)], crowds=TOWN("cheer", 10), pop=100)
# "as tall as the church": a low angle tilting up the cake with the tower top beside it
S("tall", 101, "square", [], cam([0, 16, -32], [9, 1.5, 4], to=[7.5, 2.0, 1], fov=60, hh=0.4,
  keys=[{"u": 0, "pos": [9, 1.5, 4], "target": [0, 6, -30]}, {"u": 1, "pos": [8, 2.0, 1], "target": [0, 24, -34], "ease": "easeInOutSine"}]),
  vfx=[cake(101)] + flames(101), crowds=TOWN("calm", 12), pop=105)
S("cut", 106, "square", [A("mayor", 2.0, FRONT0 + 2.6, -150, "determined", [(109, "smug")], clips=[("reachForward", 107)])],
  cam([1.5, 4.0, FRONT0 + 2.4], [-4.0, 4.6, FRONT0 - 0.5], push=0.1, fov=50), vfx=[cake(106), crumbs(106, 107, (0, 3.5, FRONT0 + 0.3))], lights=[FACEKEY(2.0, FRONT0 + 2.6)], touch=["mayor", "props"])   # he cuts it
S("puppyout", 111, "square", [A("mayor", 3.6, FRONT0 + 3.2, -150, "surprised", [(114, "shocked")]), *pup_run(1, 111, L(111, 113), 99, reach=(5, 6), seed=4, arc=(-12, -4))],
  cam([0.8, 2.6, FRONT0 + 3.8], [-6.0, 3.4, FRONT0 + 15.0], push=0.12, fov=52), vfx=[cake(111)], touch=PP, pop=114)
S("ten", 116, "square", [A("mayor", 6.5, FRONT0 + 3.2, -150, "shocked", [(117, "hollowShock")]), *pup_run(10, 116, 0, 2, reach=(5, 12), seed=5, arc=(-55, 15))],
  cam([0, 3.5, FRONT0 + 3], [-5, 5.5, FRONT0 + 15], push=0.2, fov=54), vfx=[cake(116)], touch=PP, pop=117)
S("hundred", 118, "square", [A("kid", *KID, 170, "hollowShock", [(120, "scream")]), *pup_run(24, 118, -40, 2, reach=(8, 24), seed=6, spread=9.0)],
  cam([0, 4.5, -10], [3, 9, 16], push=0.25, fov=56, whip=5), vfx=[cake(118)], crowds=TOWN("worried"), touch=PP, pop=120)
S("dogsponies", 121, "square", [*pup_field(22, (-9.0, -16, 9.0, 9), seed=7, avoid=[(-6, -4, 5.5), (6, 2, 4.5), (1.5, -10, 5.0)]), A("fasthorse", -6, -4, 40, "laugh", clips=[("graze", -1)]),
                                A("richpony", 6, 2, -60, "happyArcs"), A("bravewolf", 1.5, -10, 10, "smug", clips=[("bark", 123)])],
  cam([0, 2, -8], [0, 24, 22], push=0.2, fov=55, hh=0.4), vfx=[cake(121)], crowds=TOWN("stunned"), pop=125)
S("streets", 126, "street", [*pup_field(26, (-14, -12, 14, 3), seed=8)],
  cam([0, 1, -5], [8, 13, 13], push=0.2, fov=55, whip=-6), crowds=[{"palette": "town", "count": 10, "area": [-14, -16, 14, -14], "facing": 0, "mood": "worried", "seed": 12}], pop=131)
# Rory on his back under a mound of puppies
RP = (5.0, -6.0)
PILE = [(RP[0] + dx, RP[1] + dz, y) for dx, dz, y in [(-1.4, 0, 1.2), (0, 0, 1.3), (1.4, 0, 1.2), (-0.7, 0.9, 2.3), (0.7, 0.9, 2.3), (0, -0.9, 2.2),
        (-2.2, 1.2, 0), (2.2, 1.2, 0), (-1.2, 1.8, 0), (1.2, 1.8, 0), (0, 0.4, 3.2), (-2.4, -1.0, 0), (2.4, -1.0, 0)]]
def pile(face="bigHappy"):
    return [A(PUPS[i % 4], x, z, (i * 47) % 120 - 60, face, clips=[("wag", -1)], lift=y) for i, (x, z, y) in enumerate(PILE)]
S("rorystuck", 132, "square", [A("rory", RP[0], RP[1] - 1.0, 0, "hollowShock", [(134, "scream")], clips=[("lieBack", -1)]), *pile()],
  cam([RP[0], 1.0, RP[1] - 2.5], [RP[0] + 0.5, 7.5, RP[1] - 10.0], push=0.15, fov=52), vfx=[cake(132)], touch=PP + [["rory", p] for p in PUPS], pop=137)

# ================================================================ 4. nothing stops it (138-167)
WL = (-8.8, -11.0); BW = (-4.6, -14.8)
S("howled", 138, "square", [A("wolf", *WL, YAW(WL, (CX, CZ)), "angryFrown", clips=[("bark", 140)]), A("bravewolf", *BW, YAW(BW, (CX, CZ)), "angryTalk", clips=[("bark", 140)]),
                            *pup_run(6, 138, 0, 5, reach=(6, 10), seed=9, arc=(5, 55))],
  cam([-6.8, 3.0, -12], [-6.5, 4.5, -25.0], push=0.15, fov=52, whip=5), vfx=[cake(138)], touch=PP, pop=140)
S("keptgoing", 144, "square", [*pup_run(9, 144, 0, 3, reach=(5, 12), seed=10)], cam([0, 3.5, FRONT0], [3.5, 3.0, FRONT0 + 10], push=0.25, fov=50),
  vfx=[cake(144)], touch=PP, pop=147)
d = D(148)
S("kicked", 148, "square", [A("fasthorse", 0, 0, None, "angryTalk", clips=[("runLeaning", -1), ("skidStop", 150)], path=[(0, -4, FRONT0 + 12), (L(148, 150) + 2, -2.2, FRONT0 + 3.8), (d, -2.2, FRONT0 + 3.8)]),
                            A("richpony", 0, 0, None, "fuming", clips=[("runLeaning", -1), ("skidStop", 150)], path=[(0, 4, FRONT0 + 13), (L(148, 150) + 3, 2.6, FRONT0 + 4.0), (d, 2.6, FRONT0 + 4.0)])],
  cam([0, 3.5, FRONT0 + 2], [12, 6, FRONT0 + 15], push=0.15, fov=55, shake=IMPACT(L(148, 150) + 2, 0.7)), vfx=[cake(148), crumbs(148, 150, (0, 3, FRONT0 + 0.5), col="#f6c6d4")], pop=150)
S("stillgoing", 152, "square", [A("fasthorse", -4.5, FRONT0 + 4.5, 150, "shocked"), *pup_run(7, 152, 0, 3, reach=(5, 9), seed=11, spread=8)],
  cam([0, 2.5, FRONT0], [-4, 3.2, FRONT0 + 9], push=0.25, fov=50, whip=-5), vfx=[cake(152)], touch=PP + [["fasthorse", p] for p in PUPS], pop=155)
TRUCK = (13.5, -14.0)
def spray(cue, n=8, every=4):
    return [{"type": "burst", "pos": [TRUCK[0] - 2.0, 6.5, TRUCK[1] - 1.5], "at": i * every, "count": 22, "size": 0.3, "color": "#bfe6ff", "color2": "#ffffff",
             "dir": [-1.0, 0.55, -1.0], "spread": 0.15, "speed": 1.1, "gravity": 0.8, "drag": 0.01, "life": 30} for i in range(n)]
FIRETRUCK = {"type": "objects", "items": [{"kind": "van", "pos": [TRUCK[0], TRUCK[1]], "yaw": 130, "color": "#d8202a", "lights": True}]}
LADDER = {"type": "props", "items": [{"shape": "box", "pos": [TRUCK[0], 5.0, TRUCK[1]], "size": [1.0, 0.3, 7.5], "color": "#c8c8cc", "rotY": 130},
                                     {"shape": "box", "pos": [TRUCK[0] - 1.4, 5.8, TRUCK[1] - 1.1], "size": [0.4, 0.4, 2.2], "color": "#f2c230", "rotY": 135, "rotX": -25}]}
S("firetruck", 156, "square", [], cam([4, 6, -24], [20, 7, -2], push=0.15, fov=55, whip=6), vfx=[cake(156), FIRETRUCK, LADDER] + spray(156, 10, 4), crowds=TOWN("worried", 10), pop=159)
S("wet", 161, "square", [A("mayor", 2.6, FRONT0 + 3.2, 15, "blank", [(164, "awkward")], faceFx=[{"type": "sweat"}])],
  close_on(2.6, FRONT0 + 3.2, 15, ty=5.0, h=5.3, dist=8.6),
  vfx=[cake(161), {"type": "rain", "count": 900, "box": [16, 30, 6], "centre": [0, 15, FRONT0 - 2], "length": 0.8, "opacity": 0.6}] + spray(161, 6, 5), lights=[FACEKEY(2.6, FRONT0 + 3.2)])
S("andstill", 165, "square", [*pup_run(6, 165, 0, 4, reach=(5, 9), seed=12, spread=6, arc=(-55, -5))], cam([0, 2.4, FRONT0 + 2.5], [7.0, 5.0, FRONT0 + 15.0], push=0.15, fov=52),
  vfx=[cake(165)], touch=PP, pop=167)

# ================================================================ 5. eat it (168-211)
S("understood", 168, "squaregold", [A("kid", *KID, 180, "thinking", [(171, "surprised")], look=[0.05, 0.08])], close_on(*KID, 180, push=0.2, whip=-5),
  vfx=[cake(168)], lights=[FACEKEY(*KID)], pop=171)
S("cantfight", 172, "squaregold", [A("kid", *KID, YAW(KID, PIG), "sternTalk", [(176, "determined")], clips=[("pointSide", 174)]), A("waffles", *PIG, YAW(PIG, KID), "happyArcs")],
  close_on(*KID, YAW(KID, PIG), push=0.2, side=1.2), vfx=[cake(172)], lights=[FACEKEY(*KID)], talk=True)
S("eatit", 177, "squaregold", [A("waffles", *PIG, YAW(PIG, KID), "surprised", [(180, "starstruck")])],   # no kid: he stood between pig_close's camera and the pig (QA v3)
  pig_close(*PIG, YAW(PIG, KID)), vfx=[cake(177)], lights=[FACEKEY(*PIG, y=-3)], pop=180)
S("granknows", 182, "gran", [A("grandma", 0, -6, 0, "wink", [(186, "dotSmile")], faceFx=[{"type": "sparkles"}])], close_on(0, -6, 0, push=0.2, whip=5),
  lights=ROOM() + [FACEKEY(0, -6, c="#fff2c8")], talk=True, sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("looked", 188, "squaregold", [A("waffles", *PIG, YAW(PIG, KID), "determined", [(191, "proud")], look=[0, 0.1])], pig_close(*PIG, YAW(PIG, KID), side=-0.8),
  vfx=[cake(188)], lights=[FACEKEY(*PIG, y=-3)])
S("nodded", 192, "squaregold", [A("kid", *KID, YAW(KID, PIG), "determined", [(194, "smug")], look=[0, -0.12])], close_on(*KID, YAW(KID, PIG), push=0.2, side=-1.4),
  vfx=[cake(192)], lights=[FACEKEY(*KID)], pop=194)
# the chomps: Waffles at the slice, up the front, through tier 2, then the top tiers go one a chomp
PZ0 = FRONT0 + 1.4
S("chomp1", 195, "squaregold", [A("waffles", 0, PZ0, 180, "bigHappy", clips=[("bark", -1)])], cam([0, 2.5, PZ0], [3.2, 3.5, PZ0 + 6.5], push=0.15, fov=50, shake=IMPACT(2, 0.6)),
  vfx=[cake(195), crumbs(195, 195, (0, 3, FRONT0))], touch=["waffles", "props"])
d = D(196)
S("upside", 196, "squaregold", [A("waffles", 0, PZ0 - 0.6, 180, "determined", clips=[("walk", -1)], lift=[(0, 0), (d, tier_y(1) + 0.6)])],
  cam([0, 4.5, FRONT0], [9, 3.5, FRONT0 + 6], to=[9, 9.5, FRONT0 + 6], fov=52, hh=0.5), vfx=[cake(196)], touch=["waffles", "props"])
PZ1 = CZ + TIERS[1][0] + 0.9
S("chomp2", 199, "squaregold", [A("waffles", 0, PZ1, 180, "bigHappy", clips=[("bark", -1)], lift=tier_y(1) + 0.6)],
  cam([0, tier_y(1) + 2.5, PZ1], [-3.5, tier_y(1) + 4.0, PZ1 + 6.5], push=0.15, fov=50, shake=IMPACT(2, 0.6)),
  vfx=[cake(199), crumbs(199, 199, (0, tier_y(1) + 3, PZ1 - 1), col="#fbf3ee")], touch=["waffles", "props"])
d = D(200)
S("through", 200, "squaregold", [A("waffles", 0, 0, None, "starstruck", clips=[("walk", -1)], lift=tier_y(2) + 0.6,
                                   path=[(0, 0, CZ - 1.0), (6, 0, CZ - 1.0), (d, 0, CZ - TIERS[2][0] - 1.4)])],
  cam([0, tier_y(2) + 1.6, CZ - 5.2], [5.5, tier_y(2) + 3.0, -38.4], push=0.12, fov=50), vfx=[cake(200), crumbs(200, 200, (0, tier_y(2) + 3, CZ - 4.6), col="#f6e08a")], touch=["waffles", "props"])
TOPS = [(203, tier_y(4) + 0.7), (204, tier_y(3) + 0.7), (205, tier_y(2) + 0.7)]
CHOMP_LIFT = [(0, tier_y(5) + 0.7)] + [kk for w, y in TOPS for kk in ((L(203, w) + 3, y + 5.0), (L(203, w) + 7, y))]
CHOMP_KEYS = [{"f": 0, "pos": [3.0, tier_y(5) + 4.5, CZ + 13.0], "target": [0, tier_y(5) + 1.0, CZ]}] + \
             [{"f": L(203, w) + 8, "pos": [3.0 + 0.4 * i, y + 4.0, CZ + 13.0 - 0.6 * i], "target": [0, y + 0.3, CZ], "ease": "easeOutCubic"} for i, (w, y) in enumerate(TOPS)] + \
             [{"f": D(203), "pos": [3.6, tier_y(2) + 4.5, CZ + 11.4], "target": [0, tier_y(2) + 1.0, CZ]}]
S("chomps", 203, "squaregold", [A("waffles", 0, CZ, 0, "bigHappy", [(204, "laugh"), (205, "starstruck")], clips=[("bark", -1)], lift=CHOMP_LIFT)],
  cam([0, 0, 0], [1, 1, 1], fov=58, keys=CHOMP_KEYS, shake=IMPACT(L(203, 203) + 2, 0.5) + IMPACT(L(203, 204) + 2, 0.5) + IMPACT(L(203, 205) + 2, 0.6)),
  vfx=[cake(203), crumbs(203, 203, (0, tier_y(4) + 2, CZ + 1.5), col="#fbf3ee", n=40), crumbs(203, 204, (0, tier_y(3) + 2, CZ + 1.5), n=40), crumbs(203, 205, (0, tier_y(2) + 2, CZ + 1.5), col="#f6e08a", n=40)],
  touch=["waffles", "props"])
CRUMBS = {"type": "props", "items": [{"shape": "box", "pos": [CX + x, 0.7, CZ + z], "size": [s, s * 0.6, s], "color": c, "rotY": (x * 37) % 90}
          for x, z, s, c in [(-4, 3, 0.8, SPONGE), (3, 4, 0.6, "#f6c6d4"), (5, -2, 0.7, SPONGE), (-5, -3, 0.5, "#fbf3ee"), (1, 6, 0.5, "#f6e08a"), (-2, 5.5, 0.7, SPONGE), (6, 2, 0.5, "#fbf3ee")]]}
S("gone", 206, "squaregold", [A("waffles", CX, CZ + 2, 0, "dizzy", [(211, "bigHappy")], scale=1.45, lift=0.5)],
  cam([CX, 2.5, CZ], [CX + 4, 9, CZ + 18], push=0.25, fov=50, whip=-5), vfx=[cake(206), CRUMBS], crowds=TOWN("stunned"), touch=["waffles", "props"], pop=211)

# ================================================================ 6. frosting, thanks (212-242)
FROST = [{"type": "burst", "pos": [x, 18, z], "at": a, "count": 30, "size": 0.35, "color": "#fbeef0", "color2": "#f6c6d4", "speed": 0.15, "spread": 1, "gravity": 0.6, "drag": 0.02, "life": 40}
         for x, z, a in [(-8, -6, 0), (6, -2, 6), (0, 4, 12), (-4, 8, 18)]]
SPLATS = {"type": "props", "items": [{"shape": "cyl", "pos": [x, 0.04, z], "size": [r, 0.08, r], "color": "#fbeef0"} for x, z, r in [(-6, 1, 1.2), (4, -3, 1.6), (-2, -8, 1.0), (7, 5, 1.3), (-9, -12, 1.4), (2, 8, 0.9)]]}
S("stood", 212, "squaregold", [A("kidfrost", -2.6, -8.0, 180, "blank", [(215, "sweatSmile")]), A("mayorfrost", 3.0, -9.0, 185, "blank", [(216, "awkward")])],
  cam([0.3, 4.3, -8], [0.3, 5.6, -25.0], push=0.1, fov=55), vfx=[cake(212), CRUMBS, SPLATS] + FROST, crowds=TOWN("stunned"), lights=[FACEKEY(*KID)], pop=216)
S("frosting", 217, "squaregold", [A("mayorfrost", 3.0, -4.0, 0, "blank", [(219, "sweatSmile")], faceFx=[{"type": "sweat"}])], close_on(3.0, -4.0, 0, push=0.2, whip=5),
  vfx=[SPLATS] + FROST[:2], lights=[FACEKEY(3.0, -4.0)], pop=219)
S("burped", 220, "squaregold", [A("wafflesfrost", CX, CZ + 2, 0, "bigHappy", [(221, "catSmile")], clips=[("sneeze", 220)], scale=1.45, lift=0.5)],
  pig_close(CX, CZ + 2, 0, dist=9.0, h=3.8, ty=1.6, y=0.5), vfx=[CRUMBS, cake(220), crumbs(220, 221, (CX, 2.4, CZ + 3.6), n=18)],
  lights=[FACEKEY(CX, CZ + 2, y=-3)], touch=["wafflesfrost", "props"], sfx=[{"type": "pop_b", "word": 221}])
LP = (CX - 0.2, CZ + 5.6)
S("lastpuppy", 222, "squaregold", [A("wafflesfrost", CX, CZ + 2, 30, "surprised", [(226, "starstruck")], scale=1.45, lift=0.5),
                                   A("puppy2", LP[0], LP[1], -20, "bigHappy", clips=[("wag", -1), ("bark", 226)], lift=[(0, -1.4), (L(222, 226), -1.4), (L(222, 226) + 4, 1.6), (L(222, 226) + 9, 0.5)])],
  cam([CX, 1.9, CZ + 3.6], [CX + 3.5, 3.6, CZ + 16.0], push=0.15, fov=50), vfx=[CRUMBS, cake(222), crumbs(222, 226, (LP[0], 0.8, LP[1]), n=16)],
  touch=[["wafflesfrost", "props"], ["puppy2", "props"], ["puppy2", "set"]], pop=226)
d = D(228)
S("pulled", 228, "squaregold", [A("kidfrost", RP[0] - 0.4, RP[1] + 4.6, 180, "determined", [(231, "squeeze")], clips=[("tugForward", 229)]),
                                A("roryfrost", RP[0], RP[1] - 1.0, 0, "shocked", [(233, "surprised")], clips=[("lieBack", -1)], lift=[(0, 0), (L(228, 231), 0), (d, 0.3)],
                                  path=[(0, RP[0], RP[1] - 1.0), (L(228, 231), RP[0], RP[1] - 1.0), (d, RP[0], RP[1] + 0.6)], keepyaw=True), *pile("happyArcs")],
  cam([RP[0], 2.8, RP[1] + 1], [RP[0] + 7.5, 5.0, RP[1] + 7.5], push=0.2, fov=52), vfx=[SPLATS], touch=PP + [["roryfrost", p] for p in PUPS] + [["kidfrost", "roryfrost"]])
R2, K2 = (-2.9, 0.0), (3.0, 0.6)
S("nobacon", 236, "squaregold", [A("roryfrost", *R2, 15, "awkward", [(239, "embarrassed")], look=[0.1, -0.05])], close_on(*R2, 15, push=0.2, side=1.4),
  vfx=[SPLATS], lights=[FACEKEY(*R2)], pop=239)
S("thanks", 240, "squaregold", [A("roryfrost", *R2, 12, "dotSmile", [(242, "happyArcs")], faceFx=[{"type": "blush"}])],
  close_on(*R2, 12, push=0.2, side=-1.2, whip=5), vfx=[SPLATS], lights=[FACEKEY(*R2)], talk=True, pop=242)

# ================================================================ 7. the photo, the bench (243-272)
S("photo", 243, "night", [A("grandma", 0, -6, 20, "dotSmile", [(250, "smug")], clips=[("presentPlate", 246)]), A("kid", 2.2, -1.6, YAW((2.2, -1.6), (0, -6)), "surprised", [(250, "starstruck")])],
  close_on(0, -6, 20, push=0.15, side=-1.0, ty=4.3, h=4.6, dist=8.2), talk=True,
  vfx=[{"type": "props", "items": [{"shape": "box", "pos": [-0.1, 3.4, -4.1], "size": [1.6, 1.2, 0.12], "color": "#c89a3a", "rotY": 20, "appear": L(243, 246) + 2},
                                   {"shape": "box", "pos": [0.0, 3.4, -3.95], "size": [1.3, 0.95, 0.04], "color": "#d8c4a0", "rotY": 20, "appear": L(243, 246) + 2}]}],
  lights=NIGHT_ROOM + [FACEKEY(0.1, -5.8, c="#ffd8a8")], touch=["grandma", "props"], sfx=[{"type": "transition", "at": 0, "gain": -2}])
# v6: the 2.6 s shot split; "an old photo of her" on the kid's reaction (no grandma: she stood on the close-up's line, lessons)
S("photokid", 248, "night", [A("kid", 2.2, -1.6, YAW((2.2, -1.6), (0, -6)), "surprised", [(250, "starstruck")])],
  close_on(2.2, -1.6, YAW((2.2, -1.6), (0, -6)), push=0.25), lights=NIGHT_ROOM + [FACEKEY(2.2, -1.6, c="#ffd8a8")], pop=250)
S("oldphoto", 253, "photo", [A("grandmayoung", -1.6, -15.0, 10, "bigHappy", [(258, "laugh")], clips=[("armsUp", -1)]), A("waffles", 3.4, -15.4, -20, "bigHappy", lift=0, clips=[("wag", -1)])],
  cam([0.9, 3.4, -15.2], [1.0, 4.6, -2.0], push=0.08, fov=56, hh=0.15), vfx=[cake(90)] + flames(90), touch=["waffles", "props"],
  sfx=[{"type": "camera_shutter", "at": 0}])
NB = (10.5, -12.0)   # off the path, clear of the park's lamp post (5.2, -8), its bench (7.5, -3) and flower bed: at (5, -8) the post stood inside the bench (zaiyh, v1)
S("newbench", 259, "parkgold", [A("mayor", NB[0] + 4.8, NB[1] + 3.0, -40, "proud", [(265, "bigHappy")], clips=[("presentPlate", 262)]),
                                A("waffles", NB[0] - 3.6, NB[1] + 2.6, 50, "starstruck", [(266, "bigHappy")], clips=[("wag", -1)]), A("kid", NB[0] - 7.0, NB[1] + 1.2, 60, bg=("cheer", 60))],
  cam([NB[0], 3.0, NB[1]], [NB[0] - 1, 5.5, NB[1] + 15.5], push=0.2, fov=50, whip=-5), vfx=[bench(*NB, bow=True)],
  crowds=[{"palette": "town", "count": 10, "area": [8, -20, 18, -16], "facing": 0, "mood": "cheer", "seed": 21, "cheer": 0.6}])
# v6: the 2.7 s shot split; "Waffles a new bench" on Waffles' face lighting up
WB = (NB[0], NB[1] + 3.0); WBY = YAW(NB, WB)   # Waffles in front of the bench, facing away from it, so it stands behind him; camera clear of the lamp post (5.2, -8)
S("newbench2", 263, "parkgold", [A("waffles", *WB, WBY, "starstruck", [(266, "bigHappy")], clips=[("wag", -1)])],
  pig_close(*WB, WBY), vfx=[bench(*NB, bow=True)], lights=[FACEKEY(*WB, y=-2)], crowds=[{"palette": "town", "count": 10, "area": [8, -20, 18, -16], "facing": 0, "mood": "cheer", "seed": 21, "cheer": 0.6}], pop=266)
d = D(269)
S("eatsthat", 269, "parkgold", [A("waffles", NB[0] - 0.6, NB[1] + 1.4, 0, "bigHappy", [(271, "happyArcs"), (272, "catSmile")], clips=[("bark", -1)])],
  cam([NB[0] - 0.6, 1.5, NB[1] + 1.4], [NB[0] - 1.0, 3.6, NB[1] + 9.0], push=0.2, fov=48),
  vfx=[bench(*NB, bow=True, eaten={0: G(270), 1: G(270, 6), 2: G(271), 3: G(271, 6), 4: G(272), 5: G(272, 5), 6: G(272, 9), 7: G(272, 12), 8: G(272, 15)}, cue=269),
       crumbs(269, 270, (NB[0] - 0.6, 1.9, NB[1]), col="#9a6a3a"), crumbs(269, 272, (NB[0], 2.5, NB[1]), col="#9a6a3a")], pop=272, touch=["waffles", "props"])   # eats that too
# (v6 tried cutting "too." to the opening cake as a loop: it hid the punchline, zaiyh: "didn't look good")

# ================================================================ energy pass (lab/lessons) and hook punches
k.snap("world", 0, amt=0.15, a=0.3, sound="pop")      # frame 0 already moving
k.snap("petinside", 9, a=0.45, sound="pop_b"); k.snap("mine", 52, a=0.4, sound=None)
k.snap("ten", 117, a=0.4, sound=None); k.snap("hundred", 120, a=0.5, sound=None); k.snap("chomp1", 195, a=0.6, sound=None)
k.snap("chomp2", 199, a=0.6, sound=None); k.snap("gone", 211, a=0, sound=None)
# no snap on two-shots and wides: in 9:16 a snap pushes the second person out of frame (storyboard v2: stood, thanks, oldphoto)
k.energy(skip={"tall", "fast", "upside", "chomps", "through", "brave", "rich", "rorywolf", "howled", "kicked", "firetruck", "stood",
               "oldphoto", "photo", "newbench", "puppyout", "andstill", "cake", "town300", "dogsponies", "streets", "hundred", "everyone", "calls"})

# ================================================================ sound pass (stage 6: sfx/usage.md, lab/TEMPLATE.md)
# Warrior risers peak on the cue word (lead = peak_s from warrior_risers/peaks.json), each file once; story sounds fetched
# for this video: puppy_yip, wolf_howl, pig_oink, chomp, burp, siren, hose_spray (sfx/credits.json)
add_sfx, punch = k.add_sfx, k.punch
WR = "warrior_risers/"
YIP = lambda *ws, g=-6: [{"type": "puppy_yip", "word": w, "gain": g} for w in ws]
YIPAT = lambda *fs, g=-8: [{"type": "puppy_yip", "at": f, "gain": g} for f in fs]
STING = lambda **at: [{"type": "pig_oink", **at, "gain": 0}, {"type": "bell_pop", **at, "gain": -4}]   # Waffles' signature sound on each reveal (v8)
add_sfx("world", {"type": WR + "riser_10", "at": 0, "gain": 10}, *STING(at=0), {"type": "kids_laugh", "at": 2, "gain": -12})   # hook riser peaks 2.0 s in ("birthday cake")
k.SHOT["cake"]["camera"].setdefault("shake", []).extend(IMPACT(60 - fr(3), 0.3))                                       # small shake on the riser's peak
add_sfx("cake", {"type": "crowd_panic", "word": 3, "dur": 1.3, "gain": -14}, *YIPAT(6, 18))
add_sfx("petinside", *YIP(9, g=-3))
add_sfx("brave", {"type": "wolf_howl", "word": 16, "gain": -10})
add_sfx("fast", {"type": "horse_gallop", "at": 0, "dur": 1.4, "gain": -8}, {"type": "horse_whinny", "word": 20, "gain": -8})
add_sfx("rich", {"type": "money", "word": 26, "gain": -8})
add_sfx("mine", {"type": WR + "riser_09", "word": 52, "lead": 1.37, "gain": 5}, *STING(word=53))
add_sfx("waffles", {"type": "pig_oink", "word": 55, "gain": -6})
add_sfx("socks", {"type": "chomp", "word": 58, "gain": -2})
add_sfx("homework", {"type": "chomp", "word": 59, "gain": -2}, {"type": "fahhh", "word": 60, "gain": -4})          # kid screams on "homework"
add_sfx("bench", {"type": "chomp", "word": 64, "gain": -2}, {"type": "crunch", "word": 64, "gain": -8})
add_sfx("rorywolf", {"type": "wolf_howl", "word": 68, "gain": -12})
add_sfx("calls", {"type": "pig_oink", "word": 73, "gain": -8})                                                         # "Bacon"
add_sfx("everyone", {"type": "kids_laugh", "word": 75, "gain": -8}, {"type": "funny_fart", "word": 78, "gain": 4, "duck": 6})
add_sfx("knows", {"type": "bell_pop", "word": 86, "gain": -4})
add_sfx("town300", {"type": "transition", "at": 0, "gain": -2}, {"type": "crowd_cheer", "word": 92, "dur": 2.3, "gain": -10})
add_sfx("town300b", {"type": WR + "riser_04", "word": 95, "lead": 2.09, "gain": 5})
add_sfx("cut", {"type": "whoosh_quick", "word": 107, "gain": -4})
add_sfx("puppyout", *YIP(113, g=-2))
add_sfx("ten", *YIP(116, 117))
add_sfx("hundred", {"type": WR + "riser_15", "word": 120, "lead": 0.61, "gain": 6}, *YIPAT(4, 11, 19, 26), {"type": "crowd_panic", "word": 119, "dur": 1.2, "gain": -8})
add_sfx("dogsponies", {"type": "horse_whinny", "word": 122, "gain": -8}, *YIP(121, 125), {"type": "crowd_panic", "at": 0, "dur": 1.9, "gain": -12})
add_sfx("streets", *YIPAT(3, 14, 27, 40, 52))
add_sfx("rorystuck", {"type": "thud_pile", "at": 0, "gain": -6}, {"type": "fahhh", "word": 134, "gain": -4}, *YIPAT(20, 44))   # scream face on "stuck"
add_sfx("howled", {"type": "wolf_howl", "word": 140, "gain": -2})
add_sfx("keptgoing", *YIP(146, 147, g=-8))
add_sfx("kicked", {"type": "horse_gallop", "at": 0, "dur": 0.9, "gain": -6}, {"type": "thud_pile", "word": 150, "gain": -2}, {"type": "horse_whinny", "word": 151, "gain": -8})
add_sfx("stillgoing", *YIP(154, 155, g=-8))
add_sfx("firetruck", {"type": "siren", "at": 0, "gain": -6}, {"type": "hose_spray", "word": 159, "dur": 2.4, "gain": -6})
add_sfx("wet", {"type": "hose_spray", "at": 0, "dur": 0.9, "gain": -12}, {"type": "drip", "word": 164, "gain": -4})
add_sfx("andstill", *YIP(166, 167, g=-8))
add_sfx("understood", {"type": WR + "riser_08", "word": 171, "lead": 1.74, "gain": 6})                              # the idea
add_sfx("eatit", {"type": WR + "riser_11", "word": 180, "lead": 0.83, "gain": 4}, {"type": "pig_oink", "word": 180, "gain": -2}, {"type": "pig_oink", "at": 28, "gain": -2})   # "oink oink" on the zoom into Waffles (zaiyh, v4 ~53 s)
add_sfx("looked", {"type": "pig_oink", "word": 190, "gain": -8})
add_sfx("nodded", {"type": "click", "word": 194, "gain": -4})
add_sfx("chomp1", {"type": WR + "riser_02", "word": 195, "lead": 0.73, "gain": 6}, {"type": "chomp", "word": 195, "gain": 2})   # the hype peak
add_sfx("upside", {"type": "whoosh_quick", "word": 196, "gain": -4})
add_sfx("chomp2", {"type": "chomp", "word": 199, "gain": 2})
add_sfx("through", {"type": "crunch", "word": 200, "gain": -6}, {"type": "chomp", "word": 202, "gain": 0})
add_sfx("chomps", *[{"type": "chomp", "word": w, "gain": 2} for w in (203, 204, 205)])
add_sfx("gone", {"type": "clock_tick", "word": 206, "gain": -6}, {"type": "bell_pop", "word": 211, "gain": -4})
add_sfx("stood", {"type": "drip", "at": 6, "gain": -8}, {"type": "drip", "at": 22, "gain": -10})
add_sfx("frosting", {"type": "drip", "word": 219, "gain": -4})
add_sfx("burped", {"type": "burp", "word": 221, "gain": 2, "duck": 6})
add_sfx("lastpuppy", *YIP(226, g=-2))
add_sfx("pulled", {"type": "whoosh_quick", "word": 229, "gain": -4}, {"type": "thud_pile", "word": 233, "gain": -10})
add_sfx("thanks", {"type": "bell_pop", "word": 242, "gain": -6})
add_sfx("newbench", {"type": "crowd_cheer", "at": 0, "dur": 2.6, "gain": -12})
add_sfx("newbench2", {"type": WR + "riser_13", "word": 266, "lead": 2.67, "gain": 4}, {"type": "yay", "word": 265, "gain": -6})
add_sfx("eatsthat", *[{"type": "chomp", "word": w, "gain": 0} for w in (270, 271, 272)], {"type": "crunch", "word": 272, "gain": -8})

k.write(audio="audio/pig-pet.wav", names=["Waffles", "Rory", "Grandma"])   # no cold open: the voice starts on frame 0 (zaiyh)
