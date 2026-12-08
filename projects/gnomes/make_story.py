"""Writes story.json for "gnomes" (Flossie and the 100 Angry Gnomes). One block per shot, with the word it starts on.
usage (studio folder): python projects/gnomes/make_story.py && npx tsx scripts/build-video.ts projects/gnomes

Built on lab/TEMPLATE.md (pig-pet v7/v8 blueprint), scripts/story_kit.py and projects/gnomes/notes.md (zaiyh's direction).
Places: gardenLane (new set: the street of gardens, a gnome in each, all facing Flossie; day, midnight, golden), kitchen
(Grandma), summerFair (new set: the fair on the village green, fountain in the middle; day, tomatoes, golden).
Colour arc: day lane -> midnight flash -> fair day -> chaos -> quiet -> midnight callback -> golden hour -> warm coda.
New for this video (engine): sets gardenLane + summerFair, objects lawnFlamingo (whole / broken / glued) + flamingoLeg,
airHorn, hoseNozzle, hoseReel, shovel, gnomeSword, tomato, tomatoCrate, pie; objects tiltKeys / pitchKeys (falling over);
vfx spray (the hose); crowd palette "gnome" with scale; faces asleep, yawn; clips oneLeg, liftLeg, oneLegShake, wobble,
blowHorn, throwOver, sprayHose, singArms, swordRaise, dig, climbUp, turnHeadLeft/Right, yawnStretch.
"""
import os, sys, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT, DOF, FACEKEY

# ---------------------------------------------------------------- looks
HAZE = {"fog": {"color": "#d6e0f0", "density": 0.005}}
GOLD = {"fog": {"color": "#f0c8a0", "density": 0.005}, "lights": {"hemi": {"sky": "#b8b8e0", "ground": "#6a4a38", "intensity": 1.15},
        "key": {"color": "#ffb878", "intensity": 3.2, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
WARM = {"fog": {"color": "#f2dcc0", "density": 0.004}, "lights": {"hemi": {"sky": "#cfdcf6", "ground": "#7a6a58", "intensity": 1.0},
        "key": {"color": "#ffe0b0", "intensity": 3.4, "from": [-0.6, 0.5, 0.6], "shadow": True}}}
NIGHT_FIX = {"fog": {"color": "#1a2640", "density": 0.0045}}
SUNBEAM_POST = {"toneMapping": "agx", "exposure": 1.4, "bloom": {"strength": 0.5, "radius": 0.7, "threshold": 0.8}, "ao": {"radius": 1.3, "intensity": 1.1},
                "grade": {"saturation": 1.08, "contrast": 1.06, "lift": [0.015, 0.01, 0.005], "gain": [1.05, 1.0, 0.93], "gamma": 1.0, "vignette": 0.22,
                          "shadowTint": [0, 0.006, 0.016], "highlightTint": [0.03, 0.015, 0], "grain": 0.02}}
FAIRDAY = {**HAZE, "lights": {"hemi": {"sky": "#cfdcf6", "ground": "#7a6a58", "intensity": 0.8}, "key": {"color": "#ffe8c8", "intensity": 3.6, "from": [-0.6, 0.55, 0.6], "shadow": True}},
           "post": {"toneMapping": "none", "exposure": 1.0, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.8, "intensity": 1.5},
                    "grade": {"saturation": 1.1, "contrast": 1.08, "lift": [0, 0, 0.01], "gain": [1.03, 1.0, 0.96], "gamma": 1, "vignette": 0.16}}}
NOG = {"noGnome": ["-1", "1", "-2"]}   # the three named gnomes are actors in every lane shot (LANE_G)
SCENES = {"lane": dict(set="gardenLane", look="DAY_FAIR", lookOverrides=HAZE, setParams=NOG),
          "lanew": dict(set="gardenLane", look="DAY_FAIR", lookOverrides=HAZE, setParams={**NOG, "gnomes": "awake"}),
          "night": dict(set="gardenLane", look="NIGHT_MOODY", lookOverrides=NIGHT_FIX, setParams={**NOG, "night": True}),
          "nightw": dict(set="gardenLane", look="NIGHT_MOODY", lookOverrides=NIGHT_FIX, setParams={**NOG, "night": True, "gnomes": "awake"}),
          "lanewarm": dict(set="gardenLane", look="GOLDEN_HOUR", lookOverrides=WARM, setParams=NOG),
          "kit": dict(set="kitchen", look="INTERIOR_SUNBEAM", lookOverrides={"post": SUNBEAM_POST}, setParams={"floorStyle": "planks", "beams": {"spacing": 5, "color": "#6a4a2e", "depth": 0.8},
                      "wall": "#e2c8a4", "wallDark": "#c8ac88", "tile": "#7aa88a", "tileDark": "#5a8a6a",
                      "chairs": [{"x": 2.0, "z": 2.9, "yaw": 215}, {"x": 4.3, "z": -6.8, "yaw": 250}]}),   # zaiyh: Grandma stood inside the default chair at (1.0, -5.3)
          "fair": dict(set="summerFair", look="DAY_FAIR", lookOverrides=FAIRDAY),
          "fairt": dict(set="summerFair", look="DAY_FAIR", lookOverrides=FAIRDAY, setParams={"tomatoes": 0.6}),
          "fairg": dict(set="summerFair", look="GOLDEN_HOUR", lookOverrides=GOLD, setParams={"tomatoes": 1.0})}
CUES = [0, 5, 9, 14, 17, 19, 22, 28, 32, 36, 42, 44, 49, 57, 64, 69, 74, 78, 82, 87, 92, 95, 99, 104, 108, 116, 121, 125, 127, 132,
        137, 142, 148, 150, 153, 158, 161, 164, 169, 175, 178, 180, 186, 190, 197, 201, 205, 209, 215, 219, 224, 227, 231, 235, 238,
        242, 247, 250, 253, 257, 260, 265, 270, 274, 277, 279, 285, 289, 294, 303, 304, 305, 306, 309, 313, 319, 322, 328, 332, 337, 345]
REST = {"me": "dotSmile", "bram": "smug", "grandma": "dotSmile", "mayor": "proud", "mayortomato": "blank", "bramdad": "neutralTalk",
        "parksgnome": "asleep", "ozagnome": "asleep", "bramgnome": "asleep"}
k = Kit(HERE, SCENES, CUES, REST, near_push=0.2, end_hold=18)   # review: cut right after the last joke
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

# ================================================================ places and helpers
F = (2.2, -5.5)                                   # Flossie's spot in our garden (gnomeTown.ts FLOSSIE)
FS = 1.15                                         # Flossie's scale: about the kid's chest height
ME_G, BR_G = (5.6, -4.6), (-1.8, -4.6)            # the hero and Bram beside her (raised legs point -x)
laneZ = lambda x: 12 + 0.004 * x * x
PG, OG, BG = (-13.4, laneZ(-17) - 13.2), (13.4, laneZ(17) - 13.2), (-30.4, laneZ(-34) - 13.2)   # the Parks', the Ozas' and Bram's gnome spots
GEAR = {"parksgnome": dict(prop="lantern", lantern={"flame": "gold", "light": 2.5}), "ozagnome": dict(prop="item", item={"kind": "shovel"}),
        "bramgnome": dict(prop="item", item={"kind": "gnomeSword"})}
def GA(ch, x, z, yaw=0, face="asleep", faces=(), gear=True, **kw):
    """a gnome actor: small (scale 0.45), glazed, with its own gear"""
    return A(ch, x, z, yaw, face, faces, scale=0.45, **({**GEAR[ch], **kw} if gear else kw))
def LANE_G(face="asleep", faces=(), **kw):
    """the three named gnomes at their spots on our street, turned to Flossie"""
    return [GA(ch, *p, YAW(p, F), face, faces, **kw) for ch, p in (("parksgnome", PG), ("ozagnome", OG), ("bramgnome", BG))]
def GC(x, z, yaw, **kw):
    """close-up of a gnome (head about 2 studs up)"""
    return close_on(x, z, yaw, **{"dist": 4.4, "side": 0.6, "h": 2.5, "ty": 2.1, **kw})
FLOSSIE = lambda state=None, x=F[0], z=F[1], **kw: {"type": "objects", "items": [{"kind": "lawnFlamingo", "pos": [x, 0, z], "yaw": 0, "scale": FS, **({"text": state} if state else {}), **kw}]}
def LYING(cx, cz, leg=(1.6, 1.2)):
    """Flossie on her side with the body centred at (cx, cz) and her snapped leg beside her (tilt 92 about her foot)"""
    return {"type": "objects", "items": [{"kind": "lawnFlamingo", "text": "broken", "pos": [cx + 2.75 * FS, 0.86, cz], "yaw": 0, "scale": FS, "tiltKeys": [{"f": 0, "v": 92}]},
                                         {"kind": "flamingoLeg", "pos": [cx + leg[0], 0.1, cz + leg[1]], "yaw": 35, "scale": FS, "tiltKeys": [{"f": 0, "v": -86}]}]}
def FALL(c):
    """the snap: from local frame c the body tips over to the left and the leg falls the other way"""
    x, z = F
    return [{"type": "objects", "items": [
        {"kind": "lawnFlamingo", "text": "broken", "pos": [x, 0, z], "yaw": 0, "scale": FS, "tiltKeys": [{"f": 0, "v": -5}, {"f": c, "v": 0}, {"f": c + 3, "v": 8}, {"f": c + 14, "v": 92}, {"f": c + 16, "v": 86}, {"f": c + 19, "v": 92}],
         "keys": [{"f": 0, "pos": [x, 0, z], "yaw": 0}, {"f": c + 6, "pos": [x, 0, z], "yaw": 0}, {"f": c + 14, "pos": [x, 0.86, z], "yaw": 0}]},
        {"kind": "flamingoLeg", "pos": [x, 0, z], "yaw": 0, "scale": FS, "tiltKeys": [{"f": c + 3, "v": 0}, {"f": c + 17, "v": -86}]}]},
        {"type": "burst", "pos": [x - 0.1, 2.1, z + 0.2], "at": c, "count": 14, "speed": 0.3, "spread": 0.8, "size": 0.12, "color": "#e8789a", "color2": "#f4f2ee", "life": 26}]
HOLE = {"type": "props", "items": [{"shape": "cyl", "pos": [F[0] - 0.14, 0.03, F[1]], "size": [0.9, 0.04, 0.9], "color": "#3a2414"}]}   # the empty spot
GN = lambda n, area, mood="angry", facing=0, seed=1, **kw: {"palette": "gnome", "scale": 0.45, "count": n, "area": list(area), "facing": facing, "mood": mood, "seed": seed, **kw}
def ARMY(mood="angry", seed=3, run=False, n=1.0, charge=False):
    """about a hundred gnomes on the green, round the fountain (not in it); charge: all running at +z (toward a camera there)"""
    mv = {"walk": 0.8 if charge else 0.55, "walkDir": 0, "bothWays": not charge, "run": True} if run else {}
    return [GN(round(48 * n), (-16, 8, 16, 18), mood, 0, seed, **mv), GN(round(26 * n), (-17, -14, -7.5, 7), mood, 60, seed + 1, **mv),
            GN(round(26 * n), (7.5, -14, 17, 7), mood, -60, seed + 2, **mv), GN(round(14 * n), (-7, -15, 7, -8), mood, 0, seed + 3, **mv)]
# every gnome in town running down the lane; a walker owns its whole lane, so the street is cut into six stretches
LANE_ARMY = lambda mood="angry", seed=7: [GN(14, (-46 + 15.4 * i, 8.5, -31.6 + 15.4 * i, 16.5), mood, 90, seed + i, walk=1, walkDir=90, bothWays=True, run=True) for i in range(6)]
LANE_FROZEN = lambda seed=40: [GN(60, (-46, 8.5, 46, 16.5), "stunned", 90, seed)]
TOWN = lambda mood="calm", seed=11, walk=0.0: [{"palette": "town", "count": 9, "area": [-16, -6, -11, 6], "facing": 70, "mood": mood, "seed": seed},
                                              {"palette": "town", "count": 9, "area": [11, -6, 16, 6], "facing": -70, "mood": mood, "seed": seed + 1},
                                              {"palette": "town", "count": 12, "area": [-14, 16, 14, 20], "facing": 180, "mood": mood, "seed": seed + 2, **({"walk": walk, "walkDir": 90, "bothWays": True} if walk else {})}]
LANE_FOLK = lambda mood="cheer", seed=21: [{"palette": "town", "count": 12, "area": [-20, 15.5, 20, 18.5], "facing": 180, "mood": mood, "seed": seed, "cheer": 0.3}]
HR, BRR = (-2.8, 4.85), (2.8, 4.85)             # on the fountain rim (top 1.6): the hero and Bram
RIM = 1.6
FL_F = (0.0, 8.2)                                 # broken Flossie, brought to the fair, on the grass in front of the fountain
ME_F, B_F, DAD_F, MAY_F = (-3.4, 10.6), (3.2, 10.6), (9.0, 9.0), (-6.0, 5.6)
HORN = {"kind": "airHorn", "scale": 1.3}
SIG = [{"type": "squeak_toy", "at": 0, "gain": -3}]   # Flossie's signature sound: a squeaky-toy chirp, three times only (intro, callback, new leg)
def ARC(a, b, f0, f1, h=3.0, n=6):
    """object keys along a thrown arc from a to b ([x, y, z]) between local frames f0 and f1"""
    return [{"f": 0, "pos": a}] + [{"f": round(f0 + (f1 - f0) * i / n), "pos": [a[j] + (b[j] - a[j]) * i / n + (h * 4 * (i / n) * (1 - i / n) if j == 1 else 0) for j in range(3)]} for i in range(n + 1)]
def TOMS(froms, to, f0, gap=3, splat=True):
    items = [{"kind": "tomato", "spin": 17 + i * 5, "scale": 1.2, "keys": ARC(fr_, [to[0] + (i % 3 - 1) * 0.5, to[1] + (i % 2) * 0.6, to[2]], f0 + i * gap, f0 + i * gap + 9)} for i, fr_ in enumerate(froms)]
    out = [{"type": "objects", "items": items}]
    if splat: out += [{"type": "burst", "pos": [to[0], to[1] + 0.3, to[2] + 0.3], "at": f0 + i * gap + 9, "count": 10, "speed": 0.22, "spread": 0.9, "size": 0.13, "color": "#c8261e", "color2": "#e8501e", "life": 24} for i in range(len(froms))]
    return out
COOL = lambda x, z, y=0: FACEKEY(x, z, i=120, c="#b8c8ff", y=y)
def NL(x, z):
    """a night gnome close-up: cool face key, a moonlight rim from behind (edges on hat and shoulders), warm lantern fill"""
    a = math.radians(YAW((x, z), F))
    return [COOL(x, z, y=-2.4), {"kind": "rim", "from": [-math.sin(a), 0.6, -math.cos(a)], "target": [x, 1.4, z], "color": "#9ab8ff", "intensity": 1.6},
            {"kind": "point", "pos": [x + 1.2, 0.8, z + 1.2], "color": "#ffc878", "intensity": 6, "distance": 6}]

# ================================================================ 1. the hook (0-11 s): the street of gnomes, Flossie, the army
# "Every house in my town": high over the lane, a gnome in every garden; snap from frame 0
S("street", 0, "lane", LANE_G(), cam([0, 1, -4], [8, 30, 44], to=[3, 18, 26], fov=55), vfx=[FLOSSIE()], sfx=[{"type": "transition", "at": 0, "gain": -4}])
# "has a garden gnome": the Parks' gnome, asleep, low and close
S("agnome", 5, "lane", LANE_G(), GC(*PG, YAW(PG, F), dist=4.0, side=-0.8), vfx=[FLOSSIE()], lights=[FACEKEY(*PG, i=60, y=-2.4)])
# "that guards it at night.": flash to midnight, its eyes snap open and the lantern glows
S("atnight", 9, "nightw", LANE_G("asleep", [(10, "determined")]), GC(*PG, YAW(PG, F), dist=4.6, side=0.8), vfx=[FLOSSIE()], lights=NL(*PG), pop=10)
# "Mine has a": our garden, Flossie alone in the middle, the gnomes around her
S("mine", 14, "lane", LANE_G(), cam([F[0], 2.6, F[1]], [F[0] + 1.0, 4.6, F[1] + 14.5], push=0.2, fov=50), vfx=[FLOSSIE()])
# "plastic flamingo.": Flossie close, her signature sound
S("flossie0", 17, "lane", LANE_G(), cam([F[0], 3.9, F[1]], [F[0] - 1.6, 4.4, F[1] + 7.0], push=0.2, fov=44), vfx=[FLOSSIE()], sfx=SIG)
# "And one day,": flash forward: the gnome army pouring across the fair
# review: the flash-forward must make the viewer ask how a plastic flamingo could stop this: low, the army charging at us
S("army0", 19, "fair", [], cam([0, 0.6, 6], [0.5, 2.6, 23.5], push=0.1, fov=58, shake=IMPACT(4, 0.5)), crowds=ARMY("angry", run=True, n=1.4, charge=True) + [GN(11, (-10, 7 + 2.8 * i, 10, 9.8 + 2.8 * i), "angry", 0, 31 + i, walk=1, walkDir=0, run=True) for i in range(5)], pop=20)   # a walker owns its lane: shallow rows give more runners
# "that flamingo was all that stood": Flossie from low, heroic, the sky behind
S("stood", 22, "lane", LANE_G(), cam([F[0], 3.6, F[1]], [F[0] + 1.6, 1.6, F[1] + 7.0], push=0.15, fov=50), vfx=[FLOSSIE()])
# "between our town and": high over the green, the army filling it
S("between", 28, "fair", [], cam([0, 0, 0], [0, 34, 36], push=0.12, fov=55, rise=-4), crowds=ARMY("angry", run=True, seed=9))
# "a hundred angry gnomes.": the angriest faces, Bram's gnome raising his sword
S("angry", 32, "fair", [GA("bramgnome", 0.5, 13.5, 0, "grittedAngry", [(34, "fuming")], clips=[("swordRaise", 34)])],
  GC(0.5, 13.5, 0, dist=4.8, h=1.6, ty=2.3), crowds=[GN(24, (-8, 9, 8, 12.6), "angry", 0, 4)], lights=[FACEKEY(0.5, 13.5, i=60, y=-2.4)])

# ================================================================ 2. the rules (11-24.5 s)
# "You see, gnomes sleep all day.": the Ozas' gnome asleep in the sun
S("sleep", 36, "lane", LANE_G(), GC(*OG, YAW(OG, F), dist=4.4, side=1.0), vfx=[FLOSSIE()], lights=[FACEKEY(*OG, i=60, y=-2.4)])
# "At midnight,": the lane at night, every window lit
S("midnight", 42, "night", LANE_G(), cam([0, 2, -2], [-10, 9, 22], push=0.15, fov=54), vfx=[FLOSSIE()], sfx=[{"type": "transition", "at": 0, "gain": -4}])
# "they wake up and guard.": the Parks' gnome's eyes open, the others turn
S("wake", 44, "nightw", LANE_G("asleep", [(45, "determined"), (48, "stern")]), cam([-13.4, 1.6, 0], [-8.5, 2.6, 7.5], push=0.2, fov=46), vfx=[FLOSSIE()], lights=NL(-13.4, 0), pop=45)
# "The Parks have a gnome with a lantern.": its lantern glowing
S("lantern", 49, "night", [GA("parksgnome", *PG, YAW(PG, F), "suspicious", [(56, "proud")], gear=True, clips=[("turnHeadRight", 51)])] + LANE_G()[1:],   # review: the lantern gnome slowly looks around
  GC(*PG, YAW(PG, F), dist=4.2, side=-1.2, whip=4), vfx=[FLOSSIE()], lights=NL(*PG), pop=56)
# "The Ozas have one with a shovel.": digging
S("shovel", 57, "lane", [GA("ozagnome", *OG, YAW(OG, F), "determined", [(63, "mischief")], clips=[("dig", 63)])] + [LANE_G()[0], LANE_G()[2]],
  GC(*OG, YAW(OG, F), dist=5.0, side=1.6, whip=-4), vfx=[FLOSSIE()], lights=[FACEKEY(*OG, i=60, y=-2.4)], pop=63)
# "Bram's gnome has a sword.": low angle, the sword goes up, a shake
S("sword", 64, "lane", [GA("bramgnome", *BG, YAW(BG, F), "determined", [(68, "grittedAngry")], clips=[("swordRaise", 68)])] + LANE_G()[:2],
  GC(*BG, YAW(BG, F), dist=4.4, h=1.0, ty=2.6, whip=4), vfx=[FLOSSIE()], lights=[FACEKEY(*BG, i=60, y=-2.4)])
# "And there's only one rule.": snap zoom on the hero, finger up
S("onerule", 69, "lane", [A("me", *ME_G, -10, "smug", [(73, "mischief")], clips=[("pointUp", 72)])] + LANE_G(), close_on(*ME_G, -10, push=0.2), vfx=[FLOSSIE()],
  lights=[FACEKEY(*ME_G)])
# "Never, ever wake a gnome": a sleeping gnome very close, played as a warning
S("never", 74, "lane", LANE_G(), GC(*OG, YAW(OG, F), dist=3.0, side=-0.4, push=0.12), vfx=[FLOSSIE()], lights=[FACEKEY(*OG, i=55, y=-2.4)], cine=DOF(0, 0.004))
# "in the daytime.": the sun on the sleeping street, a small shake
S("daytime", 78, "lane", [A("me", *ME_G, -10, "worried", [(80, "nervous")])] + LANE_G(), cam([F[0] + 1.5, 3.2, F[1]], [F[0] + 3.0, 7.5, F[1] + 16], push=0.18, fov=50), vfx=[FLOSSIE()])

# ================================================================ 3. Flossie, Bird Legs, Grandma (24.5-41 s)
# "But here's the weird part.": the hero, leaning in
S("weird", 82, "lane", [A("me", *ME_G, -15, "mischief", [(85, "suspicious")])] + LANE_G(), close_on(*ME_G, -15, push=0.2, side=-1.2, whip=5), vfx=[FLOSSIE()], lights=[FACEKEY(*ME_G)])
# "Every gnome on our street": along the row, every gnome turned the same way
S("row", 87, "lane", LANE_G(), cam([-14, 1.0, 2], [-32, 9, 20], to=[-26, 8, 20], fov=44), vfx=[FLOSSIE()])
# "faces our flamingo.": over the Ozas' gnome's shoulder to Flossie
S("faces", 92, "lane", [A("me", *BR_G, YAW(BR_G, OG), "suspicious", [(94, "nervous")])] + LANE_G(), cam([F[0], 3.0, F[1]], [OG[0] + 1.4, 2.4, OG[1] + 2.2], push=0.25, fov=40), vfx=[FLOSSIE()], pop=94)
# "Her name is Flossie.": Flossie close
S("name", 95, "lane", LANE_G(), cam([F[0], 4.0, F[1]], [F[0] + 1.4, 4.4, F[1] + 6.4], push=0.15, fov=44, whip=4), vfx=[FLOSSIE()])
# "She stands on one leg,": side on, her one leg
S("oneleg", 99, "lane", LANE_G(), cam([F[0], 2.6, F[1]], [F[0] + 6.0, 3.8, F[1] + 9.0], push=0.15, fov=46), vfx=[FLOSSIE()])
# "and so do I.": the hero lifts a leg beside her
# match cut (zaiyh's beat sheet): the same side-on framing as Flossie's one-leg shot, now on me
S("sodoi", 104, "lane", [A("me", *ME_G, -10, "proud", [(107, "triumphant")], clips=[("liftLeg", 105), ("oneLeg", 106)])] + LANE_G(),
  cam([ME_G[0], 2.8, ME_G[1]], [ME_G[0] + 6.0, 4.0, ME_G[1] + 9.0], push=0.15, fov=46), vfx=[FLOSSIE()], lights=[FACEKEY(*ME_G)], pop=107)
# "I can do it for a whole hour.": proud close-up, still on one leg
S("hour", 108, "lane", [A("me", *ME_G, -10, "proud", [(114, "triumphant")], clips=[("oneLeg", -1)])] + LANE_G(), close_on(*ME_G, -10, push=0.2, side=1.4), vfx=[FLOSSIE()], lights=[FACEKEY(*ME_G)])
# "Bram calls me Bird Legs.": Bram at the fence, laughing and pointing (dialogue: close on the speaker)
BF = (1.6, 7.2)   # on the pavement outside our gate
MG = (-3.4, 7.6)   # the hero beside him on the pavement
S("birdlegs", 116, "lane", [A("bram", *BF, -50, "laugh", clips=[("pointSide", 118)]), A("me", *MG, 50, "blank", [(118, "pout"), (120, "embarrassed")])] + LANE_G(),
  cam([-0.9, 4.2, 7.4], [-0.9, 5.0, 21.0], push=0.12, fov=50, whip=5), vfx=[FLOSSIE()], lights=[FACEKEY(BF[0], BF[1] - 14)], talk=True, pop=119)
# "Now everyone calls me": the neighbours on the pavement, laughing
S("everyone", 121, "lane", LANE_G(), cam([0, 4.2, 17], [1.5, 4.8, 3.0], push=0.2, fov=50), vfx=[FLOSSIE()], crowds=LANE_FOLK("cheer"))
# "Bird Legs.": the hero, embarrassed, leg down
S("embarr", 125, "lane", [A("me", *ME_G, -10, "embarrassed", [(126, "pout")])] + LANE_G(), close_on(*ME_G, -10, push=0.2, side=-1.0), vfx=[FLOSSIE()], lights=[FACEKEY(*ME_G)],
  )
# "Grandma always says one thing.": the kitchen, a pie cooling, Grandma rolling pastry
GR = (1.5, -6.0)
PIES = {"type": "objects", "items": [{"kind": "pie", "pos": [-6.4, 3.0, -1.5], "color": "#8a1a3a", "scale": 1.3}, {"kind": "pie", "pos": [-6.4, 3.0, -4.6], "color": "#e8a838", "scale": 1.3}]}
S("grandma", 127, "kit", [A("grandma", *GR, -20, "dotSmile", [(131, "hopeful")])], cam([GR[0] - 1, 4.0, GR[1]], [GR[0] + 3.5, 5.6, GR[1] + 12], push=0.2, fov=48),
  vfx=[PIES], lights=[FACEKEY(*GR, c="#ffd8a8")], sfx=[{"type": "transition", "at": 0, "gain": -4}])
# "Somebody has to stand watch.": her face, serious
S("standwatch", 132, "kit", [A("grandma", *GR, -10, "stern", [(135, "worried")], clips=[("pointUp", 134)])], close_on(*GR, -10, push=0.12, side=1.2), vfx=[PIES],
  lights=[FACEKEY(*GR, c="#ffd8a8")], talk=True, cine=DOF(0, 0.004))

# ================================================================ 4. the Summer Fair and the first air horn (41-48 s)
S("fair", 137, "fair", [A("me", *ME_F, 160, "excited"), A("bram", *B_F, -160, "grin")], cam([0, 4, 0], [2, 9, 30], push=0.15, fov=54), crowds=TOWN("cheer", walk=0.3),
  sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("horn", 142, "fair", [A("bram", *B_F, -20, "mischief", [(146, "grin")], prop="item", item=HORN, clips=[("presentPlate", 146)])], close_on(*B_F, -20, push=0.12, dist=11.5, ty=4.3, hh=0.5, whip=5),   # fix: show the horn
  lights=[FACEKEY(*B_F)], crowds=TOWN("cheer")[:2], pop=146)   # the back band stood between the wider camera and Bram
S("noon", 148, "fair", [A("me", *ME_F, 20, "worried", [(149, "panicked")])], close_on(*ME_F, 20, push=0.12, side=-1.2, dist=10, ty=4.4, hh=0.5), lights=[FACEKEY(*ME_F)], crowds=TOWN("calm")[:2])
S("blew", 150, "fair", [A("bram", *B_F, -20, "mischief", [(151, "squeeze")], prop="item", item=HORN, clips=[("blowHorn", 151)])],
  close_on(*B_F, -20, push=0.08, side=1.6, dist=12.5, ty=4.3, hh=0.5, shake=IMPACT(L(150, 151) + 2, 0.7)), lights=[FACEKEY(*B_F)], crowds=TOWN("stunned")[:2],
  vfx=[{"type": "burst", "pos": [B_F[0] - 0.4, 5.0, B_F[1] + 1.6], "at": L(150, 151) + 2, "count": 8, "speed": 0.2, "dir": [-1, 0.3, 0.2], "spread": 0.4, "gravity": 0, "drag": 0.12,
        "size": 0.16, "color": "#f4f8ff", "shape": "puff", "life": 22}])
S("street2", 153, "lanew", LANE_G("asleep", [(155, "grittedAngry")]), cam([0, 1, -4], [-18, 10, 24], push=0.12, fov=54), vfx=[FLOSSIE()])
S("eyes", 158, "lanew", [GA("parksgnome", *PG, YAW(PG, F), "asleep", [(160, "grittedAngry")])] + LANE_G()[1:], GC(*PG, YAW(PG, F), dist=3.2, side=0.3, push=0.12),
  vfx=[FLOSSIE()], lights=[FACEKEY(*PG, i=60, y=-2.4)])

# ================================================================ 5. chaos (48-63 s)
d = D(161)
S("pies", 161, "fair", [GA("ozagnome", 0, 0, None, "mischief", [(163, "grin")], gear=False, clips=[("runLeaning", -1)], prop="item", item={"kind": "pie", "color": "#8a1a3a", "scale": 1.4},
                          path=[(0, -14.5, 9.5), (d, -7.0, 12.5)]),
                       GA("parksgnome", 0, 0, None, "grin", gear=False, clips=[("runLeaning", -1)], prop="item", item={"kind": "pie", "color": "#e8a838", "scale": 1.4},
                          path=[(0, -14.0, 6.5), (d, -6.5, 8.5)])],
  cam([-9, 1.8, 10.5], [-4.6, 1.0, 12.2], push=0.1, fov=54), crowds=TOWN("worried"), pop=163)
d = D(164)
S("dog", 164, "fair", [A("dog", 0, 0, None, "scream", clips=[("bark", -1)], path=[(0, -12, 13), (d, 6, 14)]), A("mayor", *MAY_F, 30, "shocked", [(168, "panicked")])],
  cam([0, 1.2, 13.5], [0, 2.6, 22], fov=52, keys=[{"u": 0, "pos": [-10, 2.6, 21.5], "target": [-10.5, 1.2, 13.5]}, {"u": 1, "pos": [4.5, 2.6, 22], "target": [5, 1.2, 14]}]), crowds=[GN(26, (-16, 10, 2, 17), "angry", 90, 6, walk=1, walkDir=90, run=True)])
S("lullaby", 169, "fair", [A("mayor", *MAY_F, 25, "hopeful", [(174, "happyArcs")], clips=[("singArms", -1)])], close_on(*MAY_F, 25, push=0.12, dist=13, h=6.5, ty=3.6, hh=0.5, whip=5),   # fix: the gnomes she sings to in the foreground
  lights=[FACEKEY(*MAY_F)], talk=True, crowds=[GN(14, (-10, 8.4, -2, 11), "angry", 180, 8)])
THROW = [(-6.5, 1.6, 10.6), (-5.0, 1.6, 10.9), (-2.4, 1.6, 10.2), (-7.6, 1.6, 10.2)]
S("threw", 175, "fair", [A("mayor", *MAY_F, 10, "hopeful", [(177, "shocked")], clips=[("singArms", -1)]),
                         GA("ozagnome", -5.0, 10.9, 180, "mischief", gear=False, clips=[("throwOver", 176)]), GA("parksgnome", -2.4, 10.2, 190, "grittedAngry", gear=False, clips=[("throwOver", 177)])],
  cam([-5.5, 3.6, 5.6], [-3.2, 6.0, 17.5], push=0.12, fov=50), vfx=TOMS(THROW, [MAY_F[0], 4.6, MAY_F[1] + 0.5], L(175, 176) + 6, gap=3, splat=False),
  crowds=[GN(10, (-10, 9.2, -1, 12), "angry", 180, 9)])
S("splat", 178, "fairt", [A("mayortomato", *MAY_F, 10, "disgust", [(179, "hollowShock")])], close_on(*MAY_F, 10, push=0.1, side=1.2, shake=IMPACT(2, 0.5)),
  vfx=TOMS([(MAY_F[0] + 2, 3.5, MAY_F[1] + 6)], [MAY_F[0], 4.8, MAY_F[1] + 0.6], -7) + [{"type": "objects", "items": [{"kind": "puddle", "pos": [MAY_F[0] + 0.8, MAY_F[1] + 1.4], "color": "#c8261e", "scale": 0.8}]}],
  lights=[FACEKEY(*MAY_F)], pop=178)
S("hose", 180, "fairt", [A("bramdad", *DAD_F, -90, "determined", [(185, "mischief")], prop="item", item={"kind": "hoseNozzle"}, clips=[("sprayHose", 182)])],
  cam([6, 2.5, 8], [-4, 7, 24], push=0.12, fov=54), vfx=[{"type": "spray", "from": [DAD_F[0] - 1.0, 3.4, DAD_F[1] + 0.4], "dir": [-1, 0.22, 0.05], "speed": 0.75, "start": L(180, 182) + 2},
                                                              {"type": "objects", "items": [{"kind": "hoseReel", "pos": [DAD_F[0] + 3.2, DAD_F[1] - 2.5], "yaw": -40}]}],
  crowds=[GN(16, (0, 6.5, 6.4, 12), "angry", 90, 10)], lights=[FACEKEY(*DAD_F)])
S("tookhose", 186, "fairt", [GA("ozagnome", 4.2, 9.0, 90, "mischief", [(189, "laugh")], gear=False, prop="item", item={"kind": "hoseNozzle", "scale": 1.6}, clips=[("sprayHose", -1)]),
                            A("bramdad", *DAD_F, -90, "shocked", [(188, "squeeze")], clips=[("cower", 187)])],
  cam([6.0, 2.0, 9], [-2.0, 3.0, 14.0], push=0.12, fov=48), vfx=[{"type": "spray", "from": [4.9, 1.9, 9.1], "dir": [1, 0.45, 0], "speed": 0.7, "start": 0},
                                                               {"type": "objects", "items": [{"kind": "hoseReel", "pos": [DAD_F[0] + 3.2, DAD_F[1] - 2.5], "yaw": -40}]}],
  touch=["bramdad", "spray"])
S("again", 190, "fairt", [A("bram", *B_F, -20, "mischief", [(192, "squeeze")], prop="item", item=HORN, clips=[("blowHorn", 192)]), A("me", -0.6, 6.8, 20, "panicked", [(195, "terrified")])],
  close_on(*B_F, -20, push=0.08, side=1.6, dist=13, ty=4.0, hh=0.5, shake=IMPACT(L(190, 192) + 2, 0.8)), lights=[FACEKEY(*B_F)], crowds=[GN(14, (-15, 3, -8, 9), "angry", 60, 12)],
  vfx=[{"type": "burst", "pos": [B_F[0] - 0.4, 5.0, B_F[1] + 1.6], "at": L(190, 192) + 2, "count": 10, "speed": 0.25, "dir": [-1, 0.3, 0.2], "spread": 0.5, "gravity": 0, "drag": 0.1,
        "size": 0.2, "color": "#f4f8ff", "shape": "puff", "life": 26}])
# second horn = the whole town (the first one woke only our street, in close shots): a high crane over every garden, gnomes pouring out
S("thistime", 197, "lanew", LANE_G("asleep", [(200, "grittedAngry")]), cam([0, 0, 6], [-34, 30, 44], push=0.15, fov=56, shake=IMPACT(0, 0.5)), vfx=[FLOSSIE()], crowds=LANE_ARMY(seed=50))
S("intown", 201, "lanew", LANE_G("grittedAngry"), cam([6, 1.0, 12.5], [-12, 4.6, 20.8], push=0.2, fov=54), vfx=[FLOSSIE()], crowds=LANE_ARMY())   # down in the street, the stampede
# the overhead reveal, with the two of us small in the middle of it (the instructions: overwhelming next to the main characters)
S("hundred", 205, "fairt", [A("me", -2.6, 7.0, 0, "terrified"), A("bram", 2.6, 7.0, 0, "panicked", [(207, "squeeze")])], cam([0, 0, 3], [0, 52, 32], push=0.12, fov=56, rise=-3),
  crowds=ARMY("angry", run=True, seed=14, n=1.6) + [GN(30, (-12, 7.5 + 3.4 * i, 12, 10.9 + 3.4 * i), "angry", 180, 60 + i, walk=0.5, walkDir=180, run=True) for i in range(3)], cine={})

# ================================================================ 6. Flossie falls (63-68.7 s)
d = D(209)
S("ran", 209, "lanew", [GA("bramgnome", 0, 0, None, "grittedAngry", gear=False, clips=[("runLeaning", -1)], path=[(0, 0.0, 4.0), (d, F[0] + 1.2, F[1] + 1.6)])] + LANE_G()[:2],
  cam([F[0], 2.0, F[1] + 1], [F[0] - 3, 3.4, F[1] + 11], push=0.18, fov=48),
  vfx=[FLOSSIE(tiltKeys=[{"f": d - 9, "v": 0}, {"f": d - 6, "v": -7}, {"f": d - 3, "v": 6}, {"f": d, "v": -5}])])   # bumped: she wobbles before the crack
S("crack", 215, "lanew", [GA("bramgnome", F[0] + 1.2, F[1] + 1.6, -140, "shocked", gear=False, clips=[("cower", 3)])] + LANE_G()[:2],
  cam([F[0] - 1.4, 2.2, F[1]], [F[0] - 0.6, 3.6, F[1] + 10.0], push=0.08, fov=50, shake=IMPACT(2, 0.9)), vfx=FALL(2), touch=["bramgnome", "objects"])
# review: one unmistakable close-up: Flossie on the grass, the stub, her leg lying beside her
LEG = (F[0] - 0.8, F[1] + 1.5)   # where the snapped leg lies (LYING)
S("snapped", 219, "lanew", LANE_G()[:2], cam([LEG[0] - 0.3, 0.3, LEG[1]], [F[0] + 0.4, 4.4, F[1] + 5.8], push=0.42, fov=46), vfx=[LYING(F[0] - 2.4, F[1] + 0.3)], cine=DOF(0, 0.004))

# ================================================================ 7. the silence and the realisation (68.7-82 s): no snaps, slow pushes
# the silence plays in our street, round Flossie (the beat sheet: the gnomes freeze and turn to the broken leg and the empty spot)
S("quiet", 224, "lanew", LANE_G("blank"), cam([F[0], 1.0, F[1] + 3], [F[0] + 9, 13, F[1] + 31], push=0.06, fov=54, hh=0.2), vfx=[LYING(F[0] - 2.4, F[1] + 0.3)], crowds=LANE_FROZEN())
GF = [("parksgnome", (-2.0, -0.4), 90, "turnHeadRight"), ("ozagnome", (0.2, 0.0), -90, "turnHeadLeft"), ("bramgnome", (2.4, -0.4), 90, "turnHeadRight")]   # frozen in our garden, sideways to Flossie
FROZ = [("parksgnome", (-2.4, 12.0)), ("ozagnome", (0.0, 12.6)), ("bramgnome", (2.4, 12.0))]
S("stopped", 227, "lanew", [GA(ch, *p, y, "blank", gear=False) for ch, p, y, _ in GF], cam([0.2, 1.2, -1.2], [6.5, 2.6, 4.5], push=0.06, fov=48, hh=0.2),
  vfx=[LYING(F[0] - 2.4, F[1] + 0.3)])
# from beside Flossie on the grass: their heads turn slowly round to her (and to us)
S("turned", 231, "lanew", [GA(ch, *p, y, "blank", [(233, "hollowShock")], gear=False, clips=[(c, -1)]) for ch, p, y, c in GF],
  cam([0.2, 1.3, -0.2], [0.6, 1.9, -7.4], push=0.05, fov=56, hh=0.2), vfx=[LYING(F[0] - 2.4, F[1] + 0.3)])
S("emptyspot", 235, "lanew", LANE_G("blank"), cam([F[0] - 1.2, 0.8, F[1]], [F[0] + 0.6, 3.8, F[1] + 10.5], push=0.12, fov=46, hh=0.2), vfx=[LYING(F[0] - 2.4, F[1] + 0.3), HOLE])
S("understood", 238, "fairt", [A("me", *ME_F, -10, "hollowShock", [(241, "holdingTears")])], close_on(*ME_F, -10, push=0.1, hh=0.2), lights=[FACEKEY(*ME_F)],
  crowds=[GN(18, (-9, 13.5, 4, 16.5), "stunned", 180, 17)], cine=DOF(0, 0.004))
# "Gnomes don't sleep all day": the midnight callback (zaiyh's beat sheet): the gnomes awake and on guard, Flossie in front of them,
# her signature sound back very quietly (zaiyh's idea: ties the reveal to her introduction)
S("lazy", 242, "nightw", LANE_G("asleep", [(243, "stern")]), GC(*PG, YAW(PG, F), dist=4.6, side=0.8, push=0.1, hh=0.2),   # same framing as "that guards it at night"
  vfx=[FLOSSIE()], lights=NL(*PG), sfx=[{"type": "squeak_toy", "word": 244, "gain": -16}])
# "because they're lazy.": the Parks' gnome on night duty, lantern up (callback to its introduction)
S("lazy2", 247, "nightw", LANE_G("stern"), GC(*OG, YAW(OG, F), dist=4.4, side=1.0, hh=0.2),
  vfx=[FLOSSIE()], lights=NL(*OG))
# "They sleep because somebody": back in daylight, the street asleep and Flossie in the middle of it
S("watchnight", 250, "lane", LANE_G(), cam([F[0], 2.6, F[1]], [F[0] - 6, 8, F[1] + 20], push=0.12, fov=50, hh=0.2), vfx=[FLOSSIE()])
S("watching", 253, "lane", LANE_G(), cam([F[0], 3.4, F[1]], [F[0] + 1.8, 3.6, F[1] + 6.6], push=0.1, fov=42, hh=0.2), vfx=[FLOSSIE()])
S("wasright", 257, "kit", [A("grandma", *GR, -10, "touched", [(259, "wink")])], close_on(*GR, -10, push=0.1, side=-1.2), vfx=[PIES], lights=[FACEKEY(*GR, c="#ffd8a8")])
S("hasto", 260, "fairt", [A("me", *ME_F, -170, "worried", [(263, "determined")], look=[0, 0.2])], close_on(*ME_F, -170, push=0.15, side=1.2), lights=[FACEKEY(ME_F[0], ME_F[1] - 14)])

# ================================================================ 8. standing watch (82-100 s)
d = D(265)
S("climbed", 265, "fairt", [A("me", *HR, -24, "determined", [(269, "stern")], clips=[("climbUp", 266)], lift=[(0, 0), (L(265, 266) + 4, 0), (L(265, 266) + 14, RIM)])],
  cam([HR[0], 3.4, HR[1]], [HR[0] - 2.5, 4.2, HR[1] + 11], push=0.15, fov=50), vfx=[LYING(*FL_F)], crowds=ARMY("stunned", seed=19, n=0.6), touch=["me", "set"])
S("lifted", 270, "fairt", [A("me", *HR, -24, "determined", [(273, "proud")], clips=[("liftLeg", 271), ("oneLeg", 272)], lift=RIM)],
  cam([HR[0], 4.8, HR[1]], [HR[0] - 1.5, 1.0, HR[1] + 9.5], push=0.15, fov=52), vfx=[LYING(*FL_F)], crowds=ARMY("stunned", seed=19, n=0.6), lights=[FACEKEY(*HR, y=RIM)])
S("yawned", 274, "fairt", [GA("parksgnome", -0.5, 12.5, 180, "blank", [(276, "yawn")], gear=False, clips=[("yawnStretch", 275)])],
  GC(-0.5, 12.5, 180, dist=4.0), crowds=[GN(10, (-6, 13.6, 6, 15.6), "stunned", 180, 20)], lights=[FACEKEY(-0.5, 12.5 - 14, i=60, y=-2.4)])
S("ten", 277, "fairt", [], cam([0, 1.4, 9.5], [0.5, 2.6, 2.5], push=0.15, fov=48), crowds=[GN(26, (-9, 7.4, 9, 12), "yawn", 180, 21), GN(20, (-12, 12, 12, 16), "yawn", 180, 22)])
S("shake", 279, "fairt", [A("me", *HR, -24, "panicked", [(284, "terrified")], clips=[("oneLegShake", -1)], lift=RIM)],
  cam([HR[0], 3.4, HR[1]], [HR[0] - 3.2, 3.6, HR[1] + 8.0], push=0.12, fov=48, shake=[{"f0": 0, "f1": 40, "ampDeg": [0.25, 0.25], "mode": "alt", "decay": 1.0}]),
  vfx=[LYING(*FL_F)], lights=[FACEKEY(*HR, y=RIM)])
d = D(285)
S("lookflossie", 285, "fairt", [A("bram", *B_F, YAW(B_F, FL_F), "thinking", [(288, "worried")], look=[0.0, 0.25])], close_on(*B_F, YAW(B_F, FL_F), push=0.15, side=-1.0),
  vfx=[LYING(*FL_F)], lights=[FACEKEY(*B_F)])
S("lookme", 289, "fairt", [A("bram", *B_F, YAW(B_F, HR), "hopeful", [(293, "determined")], look=[0.0, -0.2])], close_on(*B_F, YAW(B_F, HR), push=0.15, side=1.2),
  lights=[FACEKEY(*B_F)], pop=293)
S("climbs", 294, "fairt", [A("bram", *BRR, 24, "determined", [(301, "proud")], clips=[("climbUp", 295), ("liftLeg", 301), ("oneLeg", 302)], lift=[(0, 0), (L(294, 295) + 4, 0), (L(294, 295) + 14, RIM)]),
                           A("me", *HR, -24, "panicked", [(297, "touched")], clips=[("oneLegShake", -1)], lift=RIM)],
  cam([0, 3.4 + RIM, 5.0], [0.6, 5.4, 22.5], push=0.12, fov=48), vfx=[LYING(*FL_F)], crowds=ARMY("yawn", seed=23, n=0.6), touch=["bram", "set"])
def WOB(a, period=16, n=4):
    return [{"f": i * period // 2, "v": (a if i % 2 else -a)} for i in range(n * 2 + 1)]
# zaiyh: each wobble progressively funnier. 1 = one slow nervous sway; 2 = he tips, over-corrects and hops twice; 3 = he nearly
# goes over (40 deg, toward the hero), three frantic hops while the hero leans away to dodge him (positive roll = toward screen left); then Bram's final near-fall in the coda
HOP = lambda *fs, h=0.5: [(0, RIM)] + [p for f in fs for p in ((f, RIM + h), (f + 3, RIM))]
S("wobble1", 303, "fairt", [A("bram", *BRR, 24, "nervous", clips=[("wobble", -1)], lift=RIM, roll=[{"f": 0, "v": 0}, {"f": 9, "v": 7}, {"f": 18, "v": -3}, {"f": 23, "v": 1}]),
                            A("me", *HR, -24, "determined", clips=[("oneLeg", -1)], lift=RIM)],
  cam([0, 3.4 + RIM, 5.0], [0.4, 5.0, 19.5], push=0.15, fov=48), vfx=[LYING(*FL_F)], pop=303)
S("wobble2", 304, "fairt", [A("bram", *BRR, 24, "panicked", clips=[("wobble", -1)], lift=HOP(5, 11, h=0.45), roll=[{"f": 0, "v": -4}, {"f": 4, "v": 18}, {"f": 9, "v": -12}, {"f": 13, "v": 22}, {"f": 17, "v": 10}]),
                            A("me", *HR, -24, "nervous", clips=[("oneLeg", -1)], lift=RIM, roll=[{"f": 0, "v": 0}, {"f": 8, "v": 6}, {"f": 17, "v": 3}])],
  cam([0, 3.6 + RIM, 5.0], [-0.8, 4.4, 17.0], push=0.1, fov=52), vfx=[LYING(*FL_F)], pop=304)
S("wobble3", 305, "fairt", [A("bram", *BRR, 24, "terrified", clips=[("wobble", -1)], lift=HOP(3, 9, 15, h=0.6), roll=[{"f": 0, "v": 4}, {"f": 4, "v": 24}, {"f": 8, "v": -10}, {"f": 13, "v": 38}, {"f": 16, "v": 34}, {"f": 20, "v": 40}]),
                            A("me", *HR, -24, "panicked", clips=[("wobble", -1)], lift=RIM, roll=[{"f": 0, "v": 0}, {"f": 6, "v": 12}, {"f": 13, "v": 22}, {"f": 20, "v": 18}])],
  cam([0, 3.4 + RIM, 5.0], [0.5, 6.2, 21.0], push=0.12, fov=54), vfx=[LYING(*FL_F)], crowds=ARMY("yawn", seed=24, n=0.6), pop=305)   # no shake: it blurred the gag
S("hourlater", 306, "fairg", [A("me", *HR, -24, "proud", clips=[("oneLeg", -1)], lift=RIM), A("bram", *BRR, 24, "relieved", clips=[("oneLeg", -1)], lift=RIM)],
  cam([0, 3, 4], [-6, 12, 32], push=0.12, fov=54), vfx=[LYING(*FL_F)], crowds=ARMY("asleep", seed=25), sfx=[{"type": "transition", "at": 0, "gain": -4}])
S("snoring", 309, "fairg", [GA(ch, *p, 0, "asleep", gear=False, clips=[("dozeNod", -1 - i * 7)]) for i, (ch, p) in enumerate(FROZ)], cam([0, 1.6, 12.2], [0.6, 2.2, 17.5], push=0.12, fov=46),
  crowds=[GN(22, (-9, 8.2, 9, 11), "asleep", 0, 26)])
S("fairstood", 313, "fairg", [A("mayortomato", -3.6, 13.0, 170, "blank", [(317, "awkward")]), A("bramdad", 3.6, 13.4, -170, "blank", [(318, "sweatSmile")])],
  cam([0, 3.0, 8], [0.5, 4.6, 23], push=0.12, fov=50), crowds=[GN(26, (-9, 7.5, 9, 11), "asleep", 0, 27)] + TOWN("stunned", seed=31)[:2])
S("covered", 319, "fairg", [A("mayortomato", -3.6, 13.0, 170, "blank", [(321, "sweatSmile")])], close_on(-3.6, 13.0, 170, push=0.12, side=1.2), lights=[FACEKEY(-3.6, 13.0 - 14, c="#ffd8a8")],
  crowds=[GN(12, (-9, 7.5, 2, 10.5), "asleep", 0, 28)])

# ================================================================ 9. the coda (100-108 s): the new leg, two of us, Bram wobbles
S("newleg", 322, "lanewarm", LANE_G(), cam([F[0], 3.4, F[1]], [F[0] - 1.6, 4.0, F[1] + 7.4], push=0.2, fov=44), vfx=[FLOSSIE("glued")], sfx=SIG, pop=327)
S("glued", 328, "lanewarm", [A("bram", *BR_G, 15, "proud", [(330, "triumphant")], clips=[("pointSide", 329)])] + LANE_G(), close_on(*BR_G, 15, push=0.2, side=1.2),
  vfx=[FLOSSIE("glued")], lights=[FACEKEY(*BR_G, c="#ffd8a8")])
S("everyday", 332, "lanewarm", [A("me", *ME_G, -10, "proud", clips=[("oneLeg", -1)]), A("bram", *BR_G, 10, "grin", clips=[("oneLeg", -1)])] + LANE_G(),
  cam([F[0], 3.0, F[1]], [F[0] + 1.0, 6.0, F[1] + 21.5], push=0.15, fov=50), vfx=[FLOSSIE("glued")])
S("twoofus", 337, "lanewarm", [A("me", *ME_G, -10, "triumphant", [(343, "proud")], clips=[("oneLeg", -1)]), A("bram", *BR_G, 10, "proud", [(344, "nervous")], clips=[("oneLeg", -1)], roll=WOB(4, 20))],
  cam([F[0], 3.8, F[1]], [F[0] + 0.6, 4.6, F[1] + 16.5], push=0.15, fov=50), vfx=[FLOSSIE("glued")], lights=[FACEKEY(*F, c="#ffd8a8")])
# review: the biggest wobble of the video: he almost falls, recovers for a split second, cut
d = D(345)
S("wobbliest", 345, "lanewarm", [A("bram", *BR_G, 10, "panicked", [(348, "terrified")], clips=[("wobble", -1)],
                                   roll=[{"f": 0, "v": -6}, {"f": 8, "v": 14}, {"f": 16, "v": -18}, {"f": d - 18, "v": 30}, {"f": d - 13, "v": 38}, {"f": d - 10, "v": 40}, {"f": d - 6, "v": 6}, {"f": d, "v": 9}]),
                                 A("me", *ME_G, -10, "shocked", [(347, "laugh")], clips=[("oneLeg", -1)])],
  close_on(BR_G[0] - 0.8, BR_G[1], 0, push=0.1, dist=13.5, side=0.4, ty=3.6, shake=IMPACT(d - 12, 0.5)), vfx=[FLOSSIE("glued")], lights=[FACEKEY(*BR_G, c="#ffd8a8")], pop=348)

# ================================================================ energy pass (lab/lessons) and hook punches
k.snap("street", 0, amt=0.15, a=0.3, sound="pop")         # frame 0 already moving
k.snap("agnome", 6, amt=0.22, a=0.3, sound="pop")         # beat sheet: snap zoom toward the sleeping gnome
k.snap("angry", 34, a=0.5, sound=None); k.snap("onerule", 72, amt=0.2, a=0.3, sound=None); k.snap("sword", 68, a=0.5, sound=None)
k.snap("eyes", 160, amt=0.2, a=0.4, sound=None); k.snap("hundred", 206, a=0.3, sound=None)
k.punch("birdlegs", 119, 0.3); k.punch("intown", 202, 0.35)
# no snap on wides, two-shots, tracking shots or anything in the silence (it must not be rushed: notes.md)
k.energy(skip={"horn", "noon", "blew", "lullaby", "again", "street", "between", "row", "midnight", "everyone", "fair", "pies", "dog", "threw", "hose", "tookhose", "intown", "hundred", "army0", "ran", "crack", "standwatch",
               "quiet", "stopped", "turned", "emptyspot", "understood", "lazy", "lazy2", "watchnight", "watching", "wasright", "climbed", "climbs", "wobble1", "wobble2",
               "wobble3", "hourlater", "snoring", "fairstood", "everyday", "twoofus", "wobbliest", "mine", "daytime", "sodoi", "lifted", "ten", "snapped", "standwatch"})

# ================================================================ sound and music (revision.md section 4; music = "bed" level changes)
X = k.add_sfx
BED = lambda shot, level, fade, **at: X(shot, {"type": "bed", "level": level, "fade": fade, **(at or {"at": 0})})
# hook: whoosh into each night flash; the army flash-forward rumbles
X("atnight", {"type": "whoosh_quick", "at": 0, "gain": -4}); X("midnight", {"type": "whoosh_quick", "at": 0, "gain": -6})
X("army0", {"type": "tiny_feet", "at": 0, "dur": "shot", "gain": -2})
# gnome intros: small character sounds
X("lantern", {"type": "lantern_creak", "word": 51, "gain": -8}); X("shovel", {"type": "shovel_dig", "word": 63, "gain": -6})
X("sword", {"type": "sword_shing", "word": 68, "gain": -4})
X("everyone", {"type": "kids_laugh", "at": 0, "gain": -10})
# Grandma: the theme drops to a soft pad, back up at the fair
BED("grandma", -6, 0.6); BED("fair", 0, 0.3)
X("fair", {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8})
# first horn: medium and dry, the music stops dead for it and comes back with the gnomes waking
X("blew", {"type": "air_horn", "word": 151}); BED("blew", -99, 0.02, word=151); BED("street2", 0, 0.4)
# fair chaos
X("pies", {"type": "whoosh_quick", "word": 163, "gain": -4}); X("pies", {"type": "tiny_feet", "at": 0, "dur": "shot", "gain": -8})
X("dog", {"type": "dog_bark", "at": 2, "gain": -4}); X("dog", {"type": "dog_bark", "word": 166, "gain": -6}); X("dog", {"type": "tiny_feet", "at": 0, "dur": "shot", "gain": -6})
for i in range(len(THROW)): X("threw", {"type": "whoosh_quick", "at": L(175, 176) + 6 + 3 * i, "gain": -10})
X("splat", {"type": "splat", "at": 2})
X("hose", {"type": "hose_spray", "word": 182, "gain": -4}); X("tookhose", {"type": "hose_spray", "at": 0, "gain": -4})
# second horn: louder, echoing across town, then hundreds of tiny feet and a riser into the overhead reveal
h2 = L(190, 192)
X("again", {"type": "air_horn", "word": 192, "gain": 3}); X("again", {"type": "air_horn", "at": h2 + 10, "gain": -10}); X("again", {"type": "air_horn", "at": h2 + 20, "gain": -16})
X("thistime", {"type": "tiny_feet", "at": 0, "dur": "shot", "gain": -2}); X("intown", {"type": "tiny_feet", "at": 0, "dur": "shot", "gain": 2})
X("hundred", {"type": "tiny_feet", "at": 0, "dur": "shot", "gain": 0}); X("hundred", {"type": "riser_burst", "at": 0, "lead": 2.31, "gain": -2})
# "Crack!": sharp plastic snap, a hollow thud on the grass, music cut on the snap
X("crack", {"type": "plastic_snap", "at": 2, "gain": 2}); X("crack", {"type": "coconut_fall", "at": 16, "gain": -6}); BED("crack", -99, 0.01, at=2)
# the silence: faint wind only (Flossie's chirp very quietly in the callback is on "lazy"); music returns gently on "Grandma was right"
for s in ("quiet", "stopped", "turned", "emptyspot", "understood", "lazy", "lazy2", "watchnight", "watching", "wasright", "hasto"): X(s, {"type": "wind_soft", "at": 0, "dur": "shot", "gain": -10})
BED("wasright", -4, 2.0); BED("climbed", 0, 1.0)
# balancing: yawn, then a chorus; each wobble louder (slide whistle), Bram's last the biggest
X("yawned", {"type": "yawn", "word": 276, "gain": -4})
for i, g in enumerate((-8, -12, -10, -14)): X("ten", {"type": "yawn", "at": i * 5, "gain": g})
X("wobble1", {"type": "slide_whistle", "at": 0, "gain": -12}); X("wobble2", {"type": "slide_whistle", "at": 0, "gain": -7}); X("wobble3", {"type": "slide_whistle", "at": 0, "gain": -2})
for i, g in enumerate((-4, -9, -7)): X("snoring", {"type": "snore", "at": i * 13, "gain": g})
X("hourlater", {"type": "snore", "at": 8, "gain": -10})
X("wobbliest", {"type": "slide_whistle", "at": D(345) - 18, "gain": 3})
# zaiyh's Warrior risers on the shocking moments (lead = the clip's peak from sfx/warrior_risers/peaks.json, so it peaks on the word)
WR = "warrior_risers/"
X("street", {"type": WR + "riser_05", "at": 0, "gain": 10})                       # hook, loud (lessons: mirror)
X("army0", {"type": WR + "riser_08", "word": 19, "lead": 1.74, "gain": 6})        # "And one day," the army flash-forward
X("never", {"type": WR + "riser_10", "word": 74, "lead": 2.0, "gain": 5})         # "Never, ever wake a gnome"
X("eyes", {"type": WR + "riser_04", "word": 160, "lead": 2.09, "gain": 5})        # "opened its eyes."
X("crack", {"type": WR + "riser_11", "at": 2, "lead": 0.83, "gain": 6})           # "Crack!": short tail (0.2 s), so the silence stays silent

k.write(audio="audio/gnomes.wav", names=["Flossie", "Bram", "Grandma", "Bird Legs"])
