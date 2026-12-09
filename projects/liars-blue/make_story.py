"""Writes story.json for "liars-blue" (Liars Turn Blue Here). One block per shot, with the word it starts on.
usage (studio folder): python projects/liars-blue/make_story.py && npx tsx scripts/build-video.ts projects/liars-blue

Built on lab/TEMPLATE.md (pig-pet v7 pattern) and scripts/story_kit.py. Places: parlour (Grandma's room, day / night /
morning), classroom (school; the assembly and the lunch-time reveal), townSquare (day, night with Elm Row's TV glow, the
golden debate), mayorOffice (night). Every TV is the `tv` effect, all showing the mayor live from the studio at x 400.
Blue on skin is the actor `blue` field (nose -> ears -> all; arms then face for the narrator).
Colour arc: warm parlour with a cold TV in it -> night -> safe morning -> bright classroom turning cruel -> dark blue
reveal -> night office -> golden debate.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT, DOF, FACEKEY

# ---------------------------------------------------------------- looks
HAZE = {"fog": {"color": "#d6e0f0", "density": 0.006}}
GOLD = {"fog": {"color": "#f0c8a0", "density": 0.005}, "lights": {"hemi": {"sky": "#b8b8e0", "ground": "#6a4a38", "intensity": 1.15},
        "key": {"color": "#ffb878", "intensity": 3.2, "from": [0.55, 0.32, 0.75], "shadow": True}}}
SUNBEAM_POST = {"toneMapping": "agx", "exposure": 1.4, "bloom": {"strength": 0.5, "radius": 0.7, "threshold": 0.8}, "ao": {"radius": 1.3, "intensity": 1.1},
                "grade": {"saturation": 1.08, "contrast": 1.06, "lift": [0.015, 0.01, 0.005], "gain": [1.05, 1.0, 0.93], "gamma": 1.0, "vignette": 0.22,
                          "shadowTint": [0, 0.006, 0.016], "highlightTint": [0.03, 0.015, 0], "grain": 0.02}}
ROOM = lambda sun=(-16, 13, 8), lamp=(-3, 7, -8): [
    {"kind": "spot", "pos": list(sun), "target": [2, 0, -4], "color": "#ffe6c0", "intensity": 650, "angle": 16, "penumbra": 0.8, "gobo": "window", "shadow": True},
    {"kind": "point", "pos": list(lamp), "color": "#ffb878", "intensity": 30, "distance": 22},
    {"kind": "rim", "from": [0.4, 0.6, -1], "target": [0, 4, 0], "color": "#ffe8c8", "intensity": 1.2}]
NIGHT_ROOM = [{"kind": "point", "pos": [-8, 6.5, -6], "color": "#ffb060", "intensity": 35, "distance": 22},
              {"kind": "point", "pos": [5, 5.5, 2], "color": "#ffc890", "intensity": 18, "distance": 18},
              {"kind": "rim", "from": [0.4, 0.6, -1], "target": [0, 4, 0], "color": "#9ab0ff", "intensity": 0.8}]
IN = dict(look="INTERIOR_SUNBEAM", lookOverrides={"post": SUNBEAM_POST})
CH = (-5.0, -6.0); CHY = 45                                     # Grandma's wingback chair (parlour), facing her TV
PAR = {"chairAt": [CH[0], CH[1], CHY]}
BOARD = {"board": ["ASSEMBLY TODAY!", "Our Mayor, LIVE"]}
SCENES = {"par": dict(set="parlour", **IN, setParams=PAR),
          "parnight": dict(set="parlour", look="INTERIOR_CANDLE", setParams={**PAR, "night": True}),
          "class": dict(set="classroom", **IN, setParams={"board": ["SPELLING:", "honest, truth"]}),
          "assembly": dict(set="classroom", **IN, setParams=BOARD),
          "sq": dict(set="townSquare", look="DAY_FAIR", lookOverrides=HAZE),
          "sqnight": dict(set="townSquare", look="NIGHT_MOODY", setParams={"night": True, "officeLit": True, "tvGlow": True}),
          "debate": dict(set="townSquare", look="GOLDEN_HOUR", lookOverrides=GOLD, setParams={"stage": True}),
          "office": dict(set="mayorOffice", look="INTERIOR_CANDLE", setParams={"night": True})}
CUES = [0, 8, 15, 21, 32, 37, 41, 44, 48, 55, 62, 70, 80, 87, 92, 100, 105, 113, 120, 125, 135, 140, 151, 159, 161, 167, 171, 176, 177,
        181, 191, 194, 200, 209, 215, 220, 225, 234, 242, 247, 249, 253, 258, 261, 266, 273, 278, 282, 285, 290, 292, 295, 301,
        310, 316, 323, 326, 331, 337, 339, 342, 345, 347, 357, 362, 367, 370, 376, 382, 387, 394, 400, 403, 408, 414, 420, 423, 429,
        430, 432, 433, 439, 445]
REST = {"me": "neutralTalk", "grandma": "deadpan", "mayor": "proud", "otto": "smug", "teacher": "neutralTalk",
        "mayor_blue": "proud", "mayor_bluer": "proud", "mayor_bluest": "proud"}
k = Kit(HERE, SCENES, CUES, REST, near_push=0.2, end_hold=75)   # 2.5 s hold on the last shot, music fading (zaiyh: the ending felt rushed)
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

# ---------------------------------------------------------------- blue skin (actor `blue`: 0..1 or keys, shot-local frames)
def KS(*fv): return [{"f": f, "v": v} for f, v in fv]
def BLUE(**parts): return {p: (KS(*v) if isinstance(v, (list, tuple)) else v) for p, v in parts.items()}
FKN = lambda x, z, i=110, c="#ffe6c8": {"kind": "spot", "pos": [x + 2.5, 8.0, z - 8], "target": [x, 4.6, z], "color": c, "intensity": i, "angle": 16, "penumbra": 0.7}
CLOSE_POST = {**SUNBEAM_POST, "exposure": 1.2, "bloom": {"strength": 0.18, "radius": 0.5, "threshold": 0.95}}   # faces against the classroom front wall
DIM_POST = {**SUNBEAM_POST, "exposure": 0.95, "bloom": {"strength": 0.12, "radius": 0.5, "threshold": 0.97}}   # white paper in front of the glowing goo
FULL = BLUE(nose=1, ears=1, face=1, arms=1)                        # all of them, for the narrator after the assembly

# ---------------------------------------------------------------- TVs (all show the studio mayor, x 400)
TVP = (-1.1, -2.1); TVY = 225                                    # Grandma's prize TV, facing her chair
CTV = (0.0, -10.0)                                               # the classroom TV on its cart (screen to the class)
def TV(*items): return {"type": "tv", "items": list(items)}
GTV = lambda **kw: {"pos": list(TVP), "yaw": TVY, **kw}
CLS = lambda **kw: {"pos": list(CTV), "yaw": 0, "stand": "cart", **kw}
OTV = lambda **kw: {"pos": [5.0, -4.5], "yaw": YAW((5.0, -4.5), (0, -10.5)), "drop": False, **kw}   # the mayor's own TV: no drop
BOWTV = {"pos": [-2.4, 3.25, -7.0], "yaw": 180, "stand": "none", "scale": 0.6, "bow": "#d8202a"}  # Grandma's TV, gift-wrapped, on his desk
def MS(face="neutralTalk", later="neutralTalk", at=24):
    """the mayor in the studio: what every TV shows. Neutral faces so his on-screen grin does not count in the swing"""
    a = A("mayor", 400, 0, 0, talk=True); a["faces"] = [{"f": 0, "v": face}, {"f": at, "v": later}]; return a
def screen_cam(pos, yaw, y0=1.1, dist=3.4, side=0.3, fov=42, **kw):
    """straight at a TV's screen"""
    a = math.radians(yaw); fx, fz = math.sin(a), math.cos(a); x, z = pos
    return cam([x - 0.25 * fz, y0 + 1.35, z + 0.25 * fx], [x + fx * dist + fz * side, y0 + 1.6, z + fz * dist - fx * side], fov=fov, **kw)
def back_cam(pos, yaw, y0=1.1, dist=2.0, side=-0.3, fov=44, **kw):
    """at the drop sticker on a TV's back panel (back-local x -0.6; the TV's local +x is world (cos, -sin) of its yaw)"""
    a = math.radians(yaw); fx, fz = math.sin(a), math.cos(a); x, z = pos[0] - 0.6 * fz, pos[1] + 0.6 * fx
    return cam([x - fx * 1.25, y0 + 1.35, z - fz * 1.25], [x - fx * (1.25 + dist) + fz * side, y0 + 1.6, z - fz * (1.25 + dist) - fx * side], fov=fov, **kw)

# ---------------------------------------------------------------- props
OBJ = lambda *items: {"type": "objects", "items": list(items)}
BANNER = OBJ({"kind": "townBanner", "pos": [0, 17.3, -23.45], "scale": 1.2})       # hung on the clock tower, over the whole town
PODIUM = OBJ({"kind": "podium", "pos": [0, 1.6, -13.8], "text": "DEBATE"})
BENCH = (6.0, -8.6)                                                                 # the narrator's junk table in the parlour
JUNK = OBJ({"kind": "table", "pos": [BENCH[0], 0, BENCH[1]]}, {"kind": "radio", "pos": [BENCH[0] + 0.6, 2.8, BENCH[1] - 0.2], "scale": 0.8, "yaw": -15},
           {"kind": "phone", "pos": [BENCH[0] - 1.4, 2.8, BENCH[1] + 0.3], "yaw": 30})
TAPE = lambda: OBJ({"kind": "tapeRecorder", "pos": [CH[0] - 1.3, 0, CH[1] + 1.3], "yaw": 135, "scale": 0.8})
TOWN = lambda mood="calm", n=14, seed=3: [
    {"palette": "town", "count": n, "area": [-12, -12, -8.5, 10], "facing": 70, "mood": mood, "seed": seed},
    {"palette": "town", "count": n, "area": [8.5, -12, 12, 10], "facing": -70, "mood": mood, "seed": seed + 1},
    {"palette": "town", "count": 8, "area": [-12, 14, 12, 18], "facing": 180, "mood": mood, "seed": seed + 2, "walk": 0.4, "walkDir": 90, "bothWays": True}]
KIDS = lambda mood="calm", seed=5, cheer=0: [
    {"palette": "town", "count": 12, "area": [-16, 13.4, 16, 15.6], "facing": 180, "mood": mood, "seed": seed, "scale": 0.8, **({"cheer": cheer} if cheer else {})},
    {"palette": "town", "count": 4, "area": [-6.6, -2, -4.2, 10], "facing": 160, "mood": mood, "seed": seed + 1, "scale": 0.8, **({"cheer": cheer} if cheer else {})},
    {"palette": "town", "count": 4, "area": [4.2, -2, 6.6, 10], "facing": 200, "mood": mood, "seed": seed + 2, "scale": 0.8, **({"cheer": cheer} if cheer else {})}]
CROWD_DEBATE = lambda mood="calm", seed=31, cheer=0: [
    {"palette": "town", "count": 26, "area": [-12, -9, 12, 4], "facing": 180, "mood": mood, "seed": seed, **({"cheer": cheer} if cheer else {})}]
TVLIGHT = lambda x, z, i=22: {"kind": "point", "pos": [x, 3.0, z], "color": "#5a8aff", "intensity": i, "distance": 12}
FRONTWALL = {"type": "props", "items": [{"shape": "box", "pos": [0, 8, 17.2], "size": [40, 16, 0.3], "color": "#b8a888"},
    {"shape": "box", "pos": [0, 1.8, 17.0], "size": [40, 3.6, 0.2], "color": "#7a9a78"},
    {"shape": "box", "pos": [-5, 7.5, 17.0], "size": [9, 5, 0.15], "color": "#b8875a"},
    *[{"shape": "box", "pos": [-8 + 2.2 * i, 7.6 + (i % 2) * 1.1, 16.9], "size": [1.6, 1.9, 0.05], "color": c} for i, c in enumerate(["#f2e08a", "#f4f2ee", "#a8d0f0", "#f6c6d4"])],
    {"shape": "box", "pos": [9, 4.7, 17.0], "size": [4.4, 9.4, 0.2], "color": "#8a5a3a"},
    *[it for x, y, w, h, c in ((-3.4, 6.6, 2.4, 3.0, "#e86a5a"), (0.4, 7.4, 3.2, 2.2, "#6ab0e0"), (3.6, 6.2, 2.0, 2.6, "#f2c84a"))
      for it in ({"shape": "box", "pos": [x, y, 16.98], "size": [w + 0.3, h + 0.3, 0.08], "color": "#6a4a2e"}, {"shape": "box", "pos": [x, y, 16.92], "size": [w, h, 0.06], "color": c})],
    {"shape": "box", "pos": [0, 3.9, 16.96], "size": [14, 0.25, 0.1], "color": "#6a4a2e"}, {"shape": "box", "pos": [14.5, 11, 17.0], "size": [3, 3, 0.15], "color": "#4a8ae8"}]}
SIT = [("sit", -1)]
GC = lambda facing, **kw: close_on(*CH, facing, side=0, ty=4.6, h=4.8, dist=5.0, **kw)
ME_CL, OT_CL = (0.0, 3.0), (1.8, -1.2)                             # the narrator and Otto in the classroom aisle
ME_LUNCH = (0.0, -13.2)                                           # behind the classroom TV, at its back

# ================================================================ 1. the world's rule (0-47)
# frame 0 is the hook line in picture, voice already running: Grandma in her chair going blue all over, her TV in front of her
S("hook", 0, "par", [A("grandma", *CH, CHY, "happyArcs", [(4, "starstruck")], clips=SIT,
                       blue=BLUE(nose=[(0, 0.7), (3, 1)], ears=[(0, 0.2), (6, 1)], face=[(2, 0.1), (12, 1)], arms=[(4, 0), (14, 1)])), MS()],
  cam([-5, 3.9, -6], [-0.6, 4.6, 2.2], push=0.15, fov=48, shake=IMPACT(0, 0.3)), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6), TVLIGHT(-2.2, -3.2)])
S("town", 8, "sq", [A("otto", 0, -2, 10, "smug", [(12, "cheeky")], clips=[("shrugOut", 12)])],
  cam([0, 9, -16], [3, 6, 22], push=0.2, fov=55, whip=-6), vfx=[BANNER], crowds=TOWN("calm"))
S("patch", 15, "sq", [A("otto", 0, -2, 10, "cheeky", [(20, "shocked"), (20, "embarrassed")], blue=BLUE(nose=[(L(15, 20), 0), (L(15, 20) + 4, 1)]))],
  close_on(0, -2, 10), lights=[FACEKEY(0, -2)], talk=True, pop=20)
S("blueberry", 21, "sq", [A("otto", -3.4, 1.0, 30, "laugh", [(29, "bigHappy")], clips=[("pointSide", 27)])],
  cam([1.5, 3.0, -1], [-2.0, 4.2, 9.0], push=0.2, fov=50), vfx=[OBJ({"kind": "blueberry", "pos": [1.5, 0, -1.5], "yaw": -10})],
  crowds=[{"palette": "town", "count": 10, "area": [-9, -9, 9, -6], "facing": 0, "mood": "cheer", "seed": 9, "cheer": 0.6}], touch=["otto", "props"], pop=29)
CLOCK = (9.0, -11.0)
S("six", 32, "par", [], cam([CLOCK[0], 7.0, CLOCK[1]], [CLOCK[0] - 1.2, 6.4, CLOCK[1] + 5.5], push=0.25, fov=46), lights=ROOM())
S("nose", 37, "par", [A("grandma", *CH, CHY, "deadpan", [(40, "awkward")], clips=SIT, blue=BLUE(nose=[(L(37, 40), 0), (L(37, 40) + 5, 1)]))],
  GC(5), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6)], pop=40)
S("ears", 41, "par", [A("grandma", *CH, CHY, "blank", [(43, "mouthSmall")], clips=SIT, blue=BLUE(nose=1, ears=[(L(41, 43), 0), (L(41, 43) + 5, 1)]))],
  GC(-25), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6)])
S("allofher", 44, "par", [A("grandma", *CH, CHY, "mouthSmall", [(46, "dotSmile")], clips=SIT, blue=BLUE(nose=1, ears=1, face=[(L(44, 45), 0), (L(44, 45) + 6, 1)], arms=[(L(44, 45), 0), (L(44, 46) + 6, 1)])), MS()],
  cam([-5, 3.6, -6], [-1.0, 4.8, 3.5], push=0.25, fov=50), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6), TVLIGHT(-2.2, -3.2)])
S("callme", 48, "class", [A("otto", *OT_CL, YAW(OT_CL, ME_CL), "laugh", [(53, "cheeky")], clips=[("pointSide", 51)]), A("me", *ME_CL, YAW(ME_CL, OT_CL))],
  close_on(*OT_CL, YAW(OT_CL, ME_CL) + 40, side=0, ty=4.1, h=4.4), lights=ROOM() + [FACEKEY(*OT_CL)], crowds=KIDS("cheer", cheer=0.5), talk=True)
S("me", 55, "par", [A("me", 3.0, -1.0, 15, "awkward", [(58, "sweatSmile")], clips=[("shrugOut", 56)])],
  close_on(3.0, -1.0, 15), lights=ROOM() + [FACEKEY(3.0, -1.0)], talk=True, pop=58)
S("goblue", 62, "par", [A("me", 3.0, -1.0, 10, "sweatSmile", [(64, "embarrassed")], clips=[("pointUp", 63)], blue=BLUE(face=[(L(62, 64), 0), (L(62, 64) + 4, 1)], nose=[(L(62, 64) - 2, 0), (L(62, 64) + 2, 1)]))],
  close_on(3.0, -1.0, 10, side=-1.2), lights=ROOM() + [FACEKEY(3.0, -1.0)], talk=True, pop=64)
S("fixjunk", 70, "par", [A("me", BENCH[0], BENCH[1] + 2.4, 180, "determined", [(76, "proud")], clips=[("reachForward", 75)], item={"kind": "screwdriver"})],
  cam([BENCH[0], 3.6, BENCH[1] + 1], [BENCH[0] - 5.0, 5.4, BENCH[1] - 3.0], push=0.2, fov=48), vfx=[JUNK], lights=ROOM() + [FACEKEY(BENCH[0], BENCH[1] + 2.4)], touch=["me", "props"])

# ================================================================ 2. the TV, the mayor, the gifts (80-180)
S("prizetv", 80, "par", [A("grandma", *CH, CHY, "dotSmile", [(85, "starstruck")], clips=SIT), MS()],
  cam([-3, 3.2, -4], [4.5, 6.0, 6.0], push=0.2, fov=52, whip=5), vfx=[TV(GTV())], lights=ROOM() + [TVLIGHT(-2.2, -3.2)])
S("noswitch", 87, "par", [MS("neutralTalk", "neutralTalk")], screen_cam(TVP, TVY, dist=3.6, side=1.1, fov=44), vfx=[TV(GTV())], lights=ROOM(), pop=90)
S("onatsix", 92, "par", [MS("neutralTalk", "neutralTalk")],
  screen_cam(TVP, TVY, dist=3.2, side=0.2, fov=38), vfx=[TV(GTV())], lights=ROOM())
S("nobody", 100, "par", [A("me", 6.5, 1.0, YAW((6.5, 1.0), CH), "worried", [(104, "gloomy")], clips=[("peek", -1)]), A("grandma", *CH, CHY, "blank", [(103, "blank")], clips=SIT), MS()],
  ots((6.5, 1.0), CH, dist=3.0, h=5.2, ty=3.8, side=-1.2), vfx=[TV(GTV())], lights=ROOM() + [TVLIGHT(-2.2, -3.2)])
S("window", 105, "sqnight", [], cam([0, 12, -21], [6, 5, 10], push=0.3, fov=46, whip=6), vfx=[BANNER], crowds=[])
S("banner", 113, "sq", [], cam([0, 21, -24], [4, 3, 6], to=[2, 6, -2], fov=55, hh=0.4), vfx=[BANNER], crowds=TOWN("calm", 10), pop=118)
S("nodrop", 120, "sq", [A("mayor", 0, -12, 0, "proud", [(122, "grin")], clips=[("wave", 121)])],
  close_on(0, -12, 0, side=1.4), vfx=[BANNER], lights=[FACEKEY(0, -12)], crowds=TOWN("cheer", 8), pop=124)
ELM = (-11.0, 4.0)                                              # in front of an Elm Row house (houses at x -22)
S("freetv", 125, "sq", [A("mayor", ELM[0] + 3.2, ELM[1], -90, "grin", [(131, "proud")], clips=[("handOver", 128)]),
                         A("grandma", ELM[0] - 1.0, ELM[1], 90, "surprised", [(131, "starstruck")])],
  cam([ELM[0] + 1.2, 3.8, ELM[1]], [ELM[0] + 3.0, 5.0, ELM[1] + 11.0], push=0.2, fov=50, whip=-5),
  vfx=[TV({"pos": [ELM[0] + 1.2, ELM[1] - 0.2], "yaw": -90, "stand": "none", "scale": 0.55, "bow": "#d8202a", "on": False}),
       TV(*[{"pos": [x, z], "yaw": -90, "stand": "none", "scale": 0.55, "bow": "#d8202a", "on": False} for x, z in ((ELM[0] + 7, ELM[1] - 4), (ELM[0] + 8.6, ELM[1] - 4), (ELM[0] + 7.8, ELM[1] - 5.8))])],
  lights=[FACEKEY(ELM[0] + 1, ELM[1])], pop=131)
S("classtv", 135, "class", [A("me", *ME_CL, 180, "surprised", [(139, "confused")], look=[0, 0.05]), MS()],
  cam([0, 4.3, -10], [3.5, 5.6, 9.0], push=0.25, fov=46), vfx=[TV(CLS())], lights=ROOM(), crowds=KIDS("calm"))
S("dropback", 140, "class", [], back_cam(CTV, 0, y0=3.0, fov=40, push=0.25), vfx=[TV(CLS())], lights=ROOM() + [{"kind": "point", "pos": [0.8, 5.5, -13.8], "color": "#ffe8c8", "intensity": 22, "distance": 8}], pop=146)
S("listeners", 151, "par", [A("grandma", *CH, CHY, "angryFrown", [(155, "sternTalk")], clips=SIT)],
  GC(0, whip=-5), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6)], talk=True)
S("listenersdo", 159, "par", [A("grandma", *CH, CHY, "stern", [(160, "wink")], clips=SIT + [("pointUp", 159)])],
  GC(15), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6, c="#fff2c8")], talk=True, pop=160)
S("grumpy", 161, "par", [A("me", 3.0, -1.0, YAW((3.0, -1.0), CH), "suspicious", [(166, "thinking")])],
  close_on(3.0, -1.0, YAW((3.0, -1.0), CH) + 40, side=0), lights=ROOM() + [FACEKEY(3.0, -1.0)])
S("neverlies", 167, "par", [A("grandma", *CH, CHY, "deadpan", [(169, "proud")], clips=SIT)],
  GC(10), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6)])
ME_DR = (-1.6, -4.6)                                             # the narrator holding the drawing out beside her chair
S("drawing", 171, "par", [A("me", *ME_DR, YAW(ME_DR, CH), "hopeful", [(175, "excited")], clips=[("presentPlate", 172)], item={"kind": "drawing"})],
  close_on(*ME_DR, YAW(ME_DR, CH) + 35, side=0), lights=ROOM() + [FACEKEY(*ME_DR)], talk=True)
S("no", 176, "par", [A("grandma", *CH, CHY, "deadpan", [(176, "angryFrown")], clips=SIT)],
  GC(10), lights=ROOM() + [FACEKEY(*CH, y=-0.6)], talk=True, pop=176)
S("pink", 177, "par", [A("grandma", *CH, CHY, "deadpan", [(180, "smug")], clips=SIT), A("me", *ME_DR, YAW(ME_DR, CH), "pout", [(179, "gloomy")], item={"kind": "drawing"})],
  cam([-3.4, 3.8, -5.2], [-2.0, 5.0, 3.6], push=0.2, fov=50), vfx=[TV(GTV())], lights=ROOM() + [FACEKEY(*CH, y=-0.6)], pop=180)

# ================================================================ 3. asleep and blue; the tape (181-260)
NL = NIGHT_ROOM + [TVLIGHT(-2.4, -3.4, 30)]
S("asleep", 181, "parnight", [A("grandma", *CH, CHY, "eyesClosedTalk", [(190, "squeeze")], clips=SIT + [("dozeNod", -1)], look=[0, -0.06]), MS()],
  cam([-4, 3.5, -5], [3.5, 5.5, 5.0], push=0.22, fov=50, whip=-5), vfx=[TV(GTV())], lights=NL)
S("turning", 191, "parnight", [A("grandma", *CH, CHY, "eyesClosedTalk", [(193, "squeeze")], clips=SIT + [("dozeNod", -1)],
                                 blue=BLUE(nose=[(0, 0.3), (6, 1)], ears=[(2, 0), (10, 1)], face=[(4, 0), (16, 1)]))],
  GC(5), vfx=[TV(GTV())], lights=NL + [FACEKEY(*CH, c="#a8c0ff", y=-0.6)], pop=193)
DOOR = (6.5, 1.0)
S("cantlie", 194, "parnight", [A("me", *DOOR, YAW(DOOR, CH), "confused", [(198, "worried")], clips=[("peek", -1)])],
  close_on(*DOOR, YAW(DOOR, CH) + 30, side=0), lights=NL + [FACEKEY(*DOOR, c="#ffd8a8")])
UNDER = (CH[0] - 3.0, CH[1] + 2.6)
S("hid", 200, "parnight", [A("me", *UNDER, YAW(UNDER, CH), "mischief", [(206, "determined")], clips=[("sitFloor", -1), ("reachForward", 203)]),
                           A("grandma", *CH, CHY, "eyesClosedTalk", [(200, "eyesClosedTalk")], clips=SIT + [("dozeNod", -1)], blue=FULL)],
  cam([CH[0] - 1.0, 2.4, CH[1] + 1.2], [CH[0] - 0.4, 4.6, CH[1] + 9.6], push=0.15, fov=50), vfx=[TV(GTV()), TAPE()], lights=NL + [FACEKEY(*UNDER, y=-1.6), {"kind": "point", "pos": [CH[0] + 1.0, 3.5, CH[1] + 5.0], "color": "#ffc890", "intensity": 30, "distance": 10}],
  touch=[["me", "tapeRecorder"], ["me", "grandma"]])
MORN = (BENCH[0], BENCH[1] - 2.6)
TAPE_T = OBJ({"kind": "table", "pos": [BENCH[0], 0, BENCH[1]]}, {"kind": "tapeRecorder", "pos": [BENCH[0], 2.8, BENCH[1] + 0.4], "yaw": 180, "scale": 0.9})
S("pressed", 209, "par", [A("me", *MORN, 0, "hopeful", [(213, "thinking")], clips=[("reachForward", 212)])],
  cam([BENCH[0], 3.8, BENCH[1] - 1.4], [BENCH[0] + 3.5, 5.6, BENCH[1] + 7.5], push=0.2, fov=48), vfx=[TAPE_T], lights=ROOM() + [FACEKEY(*MORN)], touch=["me", "table"], pop=213)
S("snoring", 215, "par", [], cam([BENCH[0], 3.0, BENCH[1] + 0.4], [BENCH[0] + 0.6, 4.8, BENCH[1] + 3.0], push=0.25, fov=40), vfx=[TAPE_T], lights=ROOM())
S("behind", 220, "par", [A("me", *MORN, 0, "surprised", [(224, "shocked")], look=[0, -0.08])],
  close_on(*MORN, 10, side=0, h=4.9, ty=4.6), vfx=[TAPE_T], lights=ROOM() + [FACEKEY(*MORN)], cine=DOF(0, 0.004), pop=224)
S("neverlie", 225, "parnight", [MS("neutralTalk", "neutralTalk")], screen_cam(TVP, TVY, dist=2.6, side=0, fov=36), vfx=[TV(GTV())], lights=NL)
S("earsblue", 234, "parnight", [A("grandma", *CH, CHY, "eyesClosedTalk", [(239, "squeeze")], clips=SIT + [("dozeNod", -1)],
                                  blue=BLUE(nose=1, ears=[(L(234, 239), 0), (L(234, 239) + 5, 1)])), MS()],
  GC(-10), vfx=[TV(GTV())], lights=NL + [FACEKEY(*CH, c="#a8c0ff", y=-0.6)], pop=241)
PLUG = (TVP[0] + 1.6, TVP[1] - 1.6)                              # the socket behind her TV
S("plug", 242, "parnight", [A("me", PLUG[0] + 1.2, PLUG[1] + 3.4, 200, "determined", [(245, "hopeful")], clips=[("tugForward", 245)])],
  cam([PLUG[0], 0.6, PLUG[1]], [PLUG[0] + 2.6, 2.6, PLUG[1] + 3.8], push=0.2, fov=46),
  vfx=[TV(GTV()), OBJ({"kind": "plug", "pos": [PLUG[0], 0.2, PLUG[1]], "yaw": 160,
                         "keys": [{"f": 0, "pos": [PLUG[0], 0.2, PLUG[1]]}, {"f": L(242, 245) + 1, "pos": [PLUG[0], 0.2, PLUG[1]]}, {"f": L(242, 245) + 5, "pos": [PLUG[0] + 0.5, 0.4, PLUG[1] + 1.4]}]})],
  lights=NL + [FACEKEY(PLUG[0] + 1.2, PLUG[1] + 3.4)], touch=["me", "plug"])
S("click", 247, "parnight", [MS(), A("grandma", *CH, CHY, "eyesClosedTalk", [(247, "eyesClosedTalk")], clips=SIT + [("dozeNod", -1)], blue=FULL)],
  screen_cam(TVP, TVY, dist=4.2, side=0.8, fov=44), vfx=[TV(GTV(offAt=L(247, 248)))], lights=NIGHT_ROOM, pop=248)
S("woke", 249, "par", [A("grandma", -2.0, -4.0, 10, "happyArcs", [(252, "bigHappy")], clips=[("yawnStretch", -1)])],
  close_on(-2.0, -4.0, 10), lights=ROOM() + [FACEKEY(-2.0, -4.0)], pop=252)
S("pancakes", 253, "par", [A("grandma", -2.0, -4.0, 30, "dotSmile", [(257, "eyesClosedTalk")], clips=[("presentPlate", 254)], item={"kind": "pancakes"})],
  close_on(-2.0, -4.0, 30, side=-1.2, h=4.6), lights=ROOM() + [FACEKEY(-2.0, -4.0)], talk=True)
S("fixed", 258, "par", [A("me", 3.0, -1.0, -20, "proud", [(259, "triumphant")], clips=[("pointUp", 259)])],
  close_on(3.0, -1.0, -20), lights=ROOM() + [FACEKEY(3.0, -1.0)], pop=259)

# ================================================================ 4. the assembly (261-309)
S("assembly", 261, "assembly", [A("me", *ME_CL, 180, "worried", [(265, "nervous")]), A("teacher", 7.5, -6.5, 200, "neutralTalk", [(263, "neutralTalk")]), MS()],
  cam([0, 5, -6], [4, 8, 17], push=0.2, fov=55, whip=6), vfx=[TV(CLS())], lights=ROOM(), crowds=KIDS("calm"))
S("smiled", 266, "assembly", [MS("grin", "grin")], screen_cam(CTV, 0, y0=3.0, dist=3.6, side=0.4, fov=40), vfx=[TV(CLS())], lights=ROOM(), pop=268)
S("notone", 273, "assembly", [MS("neutralTalk", "grin", 10)], screen_cam(CTV, 0, y0=3.0, dist=2.4, side=-0.3, fov=36), vfx=[TV(CLS())], lights=ROOM())
S("hands", 278, "assembly", [A("me", *ME_CL, 180, "confused", [(280, "panicked")], clips=[("presentPlate", -1)], look=[0, -0.25],
                                blue=BLUE(arms=[(L(278, 280), 0), (L(278, 280) + 5, 1)]))],
  cam([ME_CL[0], 3.4, ME_CL[1]], [ME_CL[0] - 1.0, 4.4, ME_CL[1] - 6.5], push=0.2, fov=50), lights=ROOM() + [FKN(*ME_CL)], lookOverrides={"post": CLOSE_POST}, pop=281)
S("face", 282, "assembly", [A("me", *ME_CL, 180, "panicked", [(284, "terrified")], blue=BLUE(arms=1, nose=[(L(282, 284) - 3, 0), (L(282, 284), 1)], ears=[(L(282, 284) - 1, 0), (L(282, 284) + 3, 1)], face=[(L(282, 284), 0), (L(282, 284) + 4, 1)]))],
  close_on(*ME_CL, 180, side=0.8), lights=ROOM() + [FKN(*ME_CL)], lookOverrides={"post": CLOSE_POST})
S("pointed", 285, "assembly", [A("otto", *OT_CL, YAW(OT_CL, ME_CL), "smug", [(287, "laugh")], clips=[("pointSide", 286)]), A("me", *ME_CL, YAW(ME_CL, OT_CL), "embarrassed", [(287, "embarrassed")], blue=FULL)],
  close_on(*OT_CL, YAW(OT_CL, ME_CL) + 40, side=0, ty=4.1, h=4.4, whip=5), lights=ROOM() + [FACEKEY(*OT_CL)], crowds=KIDS("worried"), talk=True, pop=289)
S("laughed", 290, "assembly", [A("me", *ME_CL, 180, "embarrassed", [(291, "heartbroken")], blue=FULL)],
  cam([0, 4.0, 7], [1.8, 5.4, -6.5], push=0.25, fov=54), lights=ROOM() + [FACEKEY(*ME_CL)], crowds=KIDS("cheer", 7, cheer=0.7))
S("teacher", 292, "assembly", [A("teacher", 7.5, -6.5, 200, "laugh", [(294, "bigHappy")], clips=[("pointSide", 293)])],
  close_on(7.5, -6.5, 200, side=1.0), lights=ROOM() + [FACEKEY(7.5, -6.5)], pop=294)
S("notlooking", 295, "assembly", [A("me", *ME_CL, 180, "heartbroken", [(298, "suspicious")], look=[0, 0.02], blue=FULL)],
  close_on(*ME_CL, 180, side=-1.0, whip=-5), lights=ROOM() + [FKN(*ME_CL)], lookOverrides={"post": CLOSE_POST}, cine=DOF(0, 0.004))
S("corner", 301, "assembly", [MS()],
  cam([CTV[0] + 0.72, 3.0 + 0.66, CTV[1] + 1.27], [CTV[0] + 1.6, 3.9, CTV[1] + 5.0], push=0.3, fov=30), vfx=[TV(CLS())], lights=ROOM(), pop=309)

# ================================================================ 5. the reveal (310-346, slower voice): the TV's back at lunch
# zaiyh's must-haves (notes.md stage 5): screws out; panel off and a slow push in silence; goo lights the narrator's face;
# tilt down the list; rack focus onto Grandma with a freeze on the narrator; tilt to "my school", whip back to blue hands.
OPEN = lambda *fv: CLS(inside=True, open=KS(*fv))
BK = (CTV[0], CTV[1] - 1.2)                                      # the back panel (z -11.2), centre at y 4.3
LIST = (-0.6, -10.99)                                            # the list on the tub (y 3.8-4.7, faces -z)
GOO = lambda i=12: [FACEKEY(*ME_LUNCH, i=30)] + ([{"kind": "point", "pos": [-0.6, 4.3, -12.4], "color": "#3a7cff", "intensity": i, "distance": 6}] if i else [])
LUNCH_L = ROOM() + [{"kind": "point", "pos": [1.5, 6, -14.5], "color": "#ffe8c8", "intensity": 14, "distance": 10}]
d = D(310)
S("unscrew", 310, "assembly", [A("me", *ME_LUNCH, 0, "determined", [(313, "mischief")], clips=[("reachForward", 312)], item={"kind": "screwdriver"}, blue=FULL)],
  cam([BK[0] - 0.2, 4.4, BK[1]], [BK[0] + 1.6, 5.0, BK[1] - 3.2], push=0.25, fov=42), vfx=[TV(OPEN((0, 0), (L(310, 313), 0.1), (d, 1.0)))],
  lights=LUNCH_L + [FACEKEY(*ME_LUNCH, i=60)], touch=["me", "props"])
d = D(316)
S("hatch", 316, "assembly", [], cam([BK[0] - 0.4, 4.3, BK[1]], [BK[0] - 0.1, 4.6, BK[1] - 4.2], to=[BK[0] - 0.3, 4.4, BK[1] - 2.0], fov=44, hh=0.2),
  vfx=[TV(OPEN((0, 1.0), (L(316, 316) + 8, 2.0), (d, 2.0)))], lights=LUNCH_L)
d = D(323)
S("inside", 323, "assembly", [A("me", *ME_LUNCH, 0, "hollowShock", [(325, "terrified")], blue=FULL)],
  close_on(*ME_LUNCH, 0, dist=2.0, side=0.5, h=4.8, ty=4.6, fov=50), vfx=[TV(OPEN((0, 2.0), (12, 3.0)))], lights=LUNCH_L + GOO(), cine=DOF(0, 0.006))
d = D(326)
S("goo", 326, "assembly", [], cam([-0.6, 3.9, -10.6], [-0.4, 4.3, -12.3], push=0.15, fov=46, hh=0.2), vfx=[TV(OPEN((0, 3.0)))], lights=LUNCH_L + GOO(0), lookOverrides={"post": DIM_POST})
S("taped", 331, "assembly", [A("me", *ME_LUNCH, 0, "surprised", [(336, "excited")], blue=FULL)], ots(ME_LUNCH, LIST, dist=1.6, h=5.0, ty=4.3, side=0.6, fov=44), vfx=[TV(OPEN((0, 3.0)))], lights=LUNCH_L + GOO(0), lookOverrides={"post": DIM_POST})
d = D(337)
S("names", 337, "assembly", [], cam([0, 0, 0], [1, 1, 1], fov=36, hh=0.15, keys=[{"f": 0, "pos": [LIST[0] + 0.1, 4.6, LIST[1] - 1.2], "target": [LIST[0], 4.55, LIST[1]]},
                                                                            {"f": d, "pos": [LIST[0] + 0.1, 4.4, LIST[1] - 1.15], "target": [LIST[0], 4.35, LIST[1]], "ease": "easeInOutSine"}]),
  vfx=[TV(OPEN((0, 3.0)))], lights=LUNCH_L + GOO(0), lookOverrides={"post": DIM_POST})
d = D(339)
S("grandmaline", 339, "assembly", [], cam([0, 0, 0], [1, 1, 1], fov=30, hh=0.1, keys=[{"f": 0, "pos": [LIST[0] + 0.1, 4.35, LIST[1] - 1.15], "target": [LIST[0], 4.3, LIST[1]]},
                                                                                {"f": L(339, 341), "pos": [LIST[0] + 0.05, 4.27, LIST[1] - 0.8], "target": [LIST[0], 4.24, LIST[1]], "ease": "easeOutCubic"},
                                                                                {"f": d, "pos": [LIST[0] + 0.05, 4.27, LIST[1] - 0.75], "target": [LIST[0], 4.24, LIST[1]]}]),
  vfx=[TV(OPEN((0, 3.0)))], lights=LUNCH_L + GOO(0), lookOverrides={"post": DIM_POST}, cine={"dof": {"target": [LIST[0], 4.55, LIST[1]], "aperture": 0.01, "pulls": [{"f": max(0, L(339, 341) - 6), "target": [LIST[0], 4.24, LIST[1]]}]}}, pop=341)
d = D(342)
S("bottom", 342, "assembly", [], cam([0, 0, 0], [1, 1, 1], fov=34, hh=0.15, keys=[{"f": 0, "pos": [LIST[0] + 0.05, 4.2, LIST[1] - 1.0], "target": [LIST[0], 4.15, LIST[1]]},
                                                                             {"f": d, "pos": [LIST[0] + 0.05, 3.9, LIST[1] - 0.9], "target": [LIST[0], 3.86, LIST[1]], "ease": "easeInOutSine"}]),
  vfx=[TV(OPEN((0, 3.0)))], lights=LUNCH_L + GOO(0), lookOverrides={"post": DIM_POST})
S("myschool", 345, "assembly", [A("me", *ME_LUNCH, 0, "terrified", [(346, "heartbroken")], clips=[("presentPlate", -1)], look=[0, -0.25], blue=FULL)],
  cam([ME_LUNCH[0], 3.9, ME_LUNCH[1] + 0.4], [ME_LUNCH[0] + 4.4, 5.0, ME_LUNCH[1] + 2.6], push=0.12, fov=50, whip=-6, shake=IMPACT(L(345, 346), 0.4)),
  vfx=[TV(OPEN((0, 3.0)))], lights=LUNCH_L + GOO(8))

# ================================================================ 6. the truth, the gift (347-407)
S("elmrow", 347, "sqnight", [], cam([-16, 4, 4], [8, 9, 24], push=0.25, fov=55, whip=6), vfx=[BANNER])
S("neverliar", 357, "parnight", [A("grandma", *CH, CHY, "eyesClosedTalk", [(361, "touched")], clips=SIT + [("dozeNod", -1)], blue=FULL)],
  GC(0), vfx=[TV(GTV())], lights=NL + [FACEKEY(*CH, c="#ffd8a8", y=-0.6)])
S("fan", 362, "parnight", [A("me", *DOOR, YAW(DOOR, CH), "heartbroken", [(365, "holdingTears")], blue=FULL)],
  close_on(*DOOR, YAW(DOOR, CH) + 25, side=0), lights=NL + [FACEKEY(*DOOR, c="#ffd8a8")], pop=366)
MD = (0.0, -10.5)                                                 # the mayor in his chair behind the desk
OFFL = [FACEKEY(0, -10.5, c="#ffd8a8", y=-0.4), TVLIGHT(3.5, -6.5, 20)]
S("second", 367, "office", [A("mayor", *MD, 0, "smug", [(369, "inLove")], clips=SIT, look=[0.3, 0]), MS()],
  cam([0, 4.0, -10.5], [-2.5, 5.6, -1.0], push=0.2, fov=46, whip=5), vfx=[TV(OTV())], lights=OFFL, pop=369)
S("himself", 370, "office", [A("mayor", *MD, 0, "inLove", [(375, "starstruck")], clips=SIT, look=[0.3, 0]), MS()],
  ots(MD, (5.0, -4.5), dist=2.6, h=5.4, ty=2.6, side=-1.0), vfx=[TV(OTV())], lights=OFFL)
S("nodrop2", 376, "office", [MS()], back_cam((5.0, -4.5), YAW((5.0, -4.5), (0, -10.5)), dist=3.6, side=1.4, fov=48, push=0.2), vfx=[TV(OTV())], lights=OFFL + [{"kind": "point", "pos": [8.0, 5.5, -0.8], "color": "#ffd8a8", "intensity": 45, "distance": 12}], pop=381)
S("gavehim", 382, "par", [A("me", 3.0, -1.0, -10, "mischief", [(386, "smug")], blue=FULL)],
  close_on(3.0, -1.0, -10, side=1.2, whip=-5), lights=ROOM() + [FACEKEY(3.0, -1.0)], talk=True, pop=386)
S("bow", 387, "par", [A("me", TVP[0] + 2.8, TVP[1] + 1.0, -100, "mischief", [(393, "grin")], clips=[("presentPlate", 392)], blue=FULL)],
  cam([TVP[0], 2.6, TVP[1]], [TVP[0] + 2.4, 4.6, TVP[1] + 6.0], push=0.2, fov=48), vfx=[TV(GTV(bow="#d8202a", on=False))], lights=ROOM() + [FACEKEY(TVP[0], TVP[1], i=80)], touch=["me", "props"], pop=393)
ME_OF = (-4.6, -4.0)
S("desk", 394, "office", [A("me", *ME_OF, YAW(ME_OF, (-2.4, -7.0)), "nervous", [(398, "awkward")], clips=[("handOver", 395)], blue=FULL)],
  cam([-2.6, 3.8, -6.6], [-6.5, 5.2, 2.5], push=0.2, fov=48), vfx=[TV(BOWTV)], lights=[FACEKEY(*ME_OF, c="#ffd8a8"), {"kind": "point", "pos": [-3, 7, -3], "color": "#9ab0ff", "intensity": 18, "distance": 16}])
S("thanks", 400, "office", [], cam([-2.4, 3.9, -7.0], [-1.0, 4.6, -3.2], push=0.25, fov=40), vfx=[TV(BOWTV), OBJ({"kind": "sign", "pos": [-1.6, 3.25, -5.7], "text": "Thank you, Mayor!", "scale": 0.16, "yaw": 10})],
  lights=[FACEKEY(-2.4, -6.0, c="#ffd8a8", i=60)])
S("glowed", 403, "sqnight", [], cam([0, 12, -21], [-5, 7, 6], push=0.35, fov=44), vfx=[BANNER])

# ================================================================ 7. the debate (408-449)
MP = (0.0, -16.5)                                                 # behind the podium on the stage (top 1.6)
S("debate", 408, "debate", [A("me", 3.0, -10.6, 175, "excited", [(412, "mischief")])],
  cam([0, 5, -16], [5, 8, 20], push=0.2, fov=55, whip=-6), vfx=[BANNER, PODIUM], crowds=CROWD_DEBATE("calm"))
d = D(414)
S("walked", 414, "debate", [A("mayor_blue", 0, 0, None, "proud", [(418, "grin")], clips=[("walk", -1), ("wave", 417)], lift=1.6, path=[(0, 0, -18.4), (d - 4, 0, MP[1]), (d, 0, MP[1])])],
  cam([0, 6.0, -17.5], [3, 12.5, 2], to=[2.4, 11.0, -1], fov=48, hh=0.4), vfx=[BANNER, PODIUM], crowds=CROWD_DEBATE("stunned"))
S("brightblue", 420, "debate", [A("mayor_blue", *MP, 0, "grin", [(422, "proud")], lift=1.6)],
  close_on(*MP, 0, y=1.6, side=1.0), vfx=[BANNER, PODIUM], lights=[FACEKEY(*MP, y=1.6)], crowds=CROWD_DEBATE("stunned"), pop=422)
S("ineverlied", 423, "debate", [A("mayor_blue", *MP, 0, "proud", [(426, "smug")], clips=[("pointUp", 425)], lift=1.6)],
  close_on(*MP, 0, y=1.6, side=-1.2, dist=8.4), vfx=[BANNER, PODIUM], lights=[FACEKEY(*MP, y=1.6)], talk=True)
S("bluer", 429, "debate", [A("mayor_bluer", *MP, 0, "smug", [(429, "confused")], lift=1.6)],
  close_on(*MP, 0, y=1.6, side=0.4, dist=6.0), vfx=[BANNER, PODIUM], lights=[FACEKEY(*MP, y=1.6)], pop=429)
S("notone2", 430, "debate", [A("mayor_bluer", *MP, 0, "angryTalk", [(431, "fuming")], clips=[("pointUp", 430)], lift=1.6)],
  close_on(*MP, 0, y=1.6, side=-1.0, dist=7.0), vfx=[BANNER, PODIUM], lights=[FACEKEY(*MP, y=1.6)], talk=True)
S("bluest", 432, "debate", [A("mayor_bluest", *MP, 0, "hollowShock", [(432, "panicked")], lift=1.6, faceFx=[{"type": "sweat"}])],
  cam([0, 5.5, -15.4], [0.5, 4.2, 2.0], push=0.3, fov=48, shake=IMPACT(2, 0.5)), vfx=[BANNER, PODIUM], crowds=CROWD_DEBATE("cheer", cheer=0.6), pop=432)
S("radio", 433, "par", [A("grandma", *CH, CHY, "happyArcs", [(437, "relieved")], clips=SIT)],
  cam([-5.5, 3.6, -6.5], [-1.0, 4.8, 2.0], push=0.2, fov=48, whip=5),
  vfx=[OBJ({"kind": "table", "pos": [-1.2, 0, -8.4], "scale": 0.55, "yaw": 45}, {"kind": "radio", "pos": [-1.2, 1.55, -8.4], "scale": 0.7, "yaw": 225})], lights=ROOM() + [FACEKEY(*CH, y=-0.6)])
S("inthistown", 439, "debate", [A("me", 3.0, -10.6, 175, "smug", [(442, "triumphant")]), A("grandma", 6.4, -10.0, 190, "happyArcs", [(443, "laugh")])],
  close_on(3.0, -10.6, 175, side=-2.2, dist=7.0), lights=[FKN(3.0, -10.6)], crowds=CROWD_DEBATE("cheer", cheer=0.5))
S("rightone", 445, "debate", [A("mayor_bluest", *MP, 0, "embarrassed", [(447, "sweatSmile")], lift=1.6, faceFx=[{"type": "sweat"}])],
  cam([0, 7, -17], [1.0, 5.5, -3.0], push=0.2, fov=55, rise=3), vfx=[BANNER, PODIUM], lights=[FACEKEY(*MP, y=1.6)], crowds=CROWD_DEBATE("cheer", cheer=0.6), pop=447)

# ================================================================ energy pass
k.snap("hook", 0, amt=0.15, a=0.3, sound="pop")      # frame 0 already moving
k.snap("patch", 20, a=0.35); k.snap("face", 284, a=0.45, sound=None); k.snap("inside", 325, a=0, sound=None)
k.snap("bluer", 429, a=0.4, sound=None); k.snap("myschool", 346, a=0, sound=None)
k.energy(skip={"town", "window", "banner", "freetv", "assembly", "laughed", "elmrow", "glowed", "debate", "walked", "bluest", "rightone",
               "hatch", "goo", "taped", "names", "grandmaline", "bottom", "prizetv", "asleep", "hid", "inthistown", "blueberry", "pink"})

# sitting in a chair is meant to touch the chair; the narrator handles the tape recorder, the table and the plug
# ================================================================ sound and music (stage 6; music = "bed" level changes)
X = k.add_sfx
BED = lambda shot, level, fade, **at: X(shot, {"type": "bed", "level": level, "fade": fade, **(at or {"at": 0})})
DUR = lambda shot, t, g: X(shot, {"type": t, "at": 0, "dur": "shot", "gain": g})
SIG = lambda shot, word, g=-6: (X(shot, {"type": "bell_pop", "word": word, "gain": g}),          # signature: someone turns blue
                                 X(shot, {"type": "magic_shimmer", "word": word, "gain": g - 6}))  # + the sparkle effect's shimmer
WR = "warrior_risers/"   # lead = peak_s from sfx/warrior_risers/peaks.json, so each peaks on its word
# hook and the rule
X("hook", {"type": WR + "riser_05", "at": 0, "gain": 10})
SIG("patch", 20, -4); X("blueberry", {"type": "pop_c", "word": 29, "gain": -6})
# the liar puffing into a berry (render_video.py berry_person: blue from frame 14, puff from 26, the shirt bursts at 29)
X("blueberry", {"type": "magic_shimmer", "at": 14, "gain": -10}); X("blueberry", {"type": "balloon_inflate", "at": 24, "gain": -6})
X("blueberry", {"type": "cloth_rip", "at": 29, "gain": -4})
for at, g in ((34, -8), (38, -11), (41, -13)): X("blueberry", {"type": "button_ping", "at": at, "gain": g})
for s in ("callme", "classtv", "dropback", "assembly", "smiled", "notone", "hands", "face", "pointed", "laughed", "teacher"):
    DUR(s, "school_hall", -20)   # the school's own murmur, far under
for s in ("town", "blueberry", "banner", "nodrop"): DUR(s, "night_market", -20)   # town bustle, far under
DUR("six", "clock_tick", -6)
SIG("nose", 40, -10); SIG("ears", 43, -8); SIG("allofher", 45, -4)
X("callme", {"type": "kids_laugh", "at": 0, "gain": -10}); SIG("goblue", 64, -8)
X("fixjunk", {"type": "wheel_spin", "word": 76, "gain": -10}); X("noswitch", {"type": "click", "word": 90, "gain": -4})
for s in ("six", "callme", "me", "banner", "classtv", "pressed", "woke", "desk", "glowed"): X(s, {"type": "transition", "at": 0, "gain": -6})
# the mayor and his TVs
DUR("window", "wind_soft", -10); X("banner", {"type": "sail_flap", "at": 4, "gain": -10})
X("nodrop", {"type": "pop_b", "word": 122, "gain": -6}); X("freetv", {"type": "pop_c", "word": 128, "gain": -6})
X("dropback", {"type": "camera_shutter", "word": 146}); X("dropback", {"type": WR + "riser_09", "word": 146, "lead": 1.37, "gain": 0})
X("listenersdo", {"type": "pop_soft", "word": 160, "gain": -4})
X("pink", {"type": "slide_whistle", "word": 180, "gain": -10})
# the night she turned blue asleep
X("asleep", {"type": "snore", "word": 190, "gain": -4}); X("turning", {"type": "snore", "at": 0, "gain": -12})
SIG("turning", 193, -4); X("turning", {"type": WR + "riser_04", "word": 193, "lead": 2.09, "gain": 3})
X("hid", {"type": "whoosh_quick", "word": 206, "gain": -8})
X("pressed", {"type": "click", "word": 213}); X("snoring", {"type": "snore", "at": 2, "gain": -6}); X("snoring", {"type": "snore", "at": 20, "gain": -10})
X("behind", {"type": WR + "riser_11", "word": 224, "lead": 0.83, "gain": 4})
SIG("earsblue", 241, -4); X("earsblue", {"type": WR + "riser_10", "word": 241, "lead": 2.0, "gain": 5})
# the plug: music cut dead on "Click!", back with Grandma waking pink
X("plug", {"type": "whoosh_quick", "word": 245, "gain": -8})
X("click", {"type": "click", "word": 248, "gain": 2}); BED("click", -99, 0.12, word=248); BED("woke", 0, 0.5)
X("woke", {"type": "yawn", "at": 4, "gain": -8}); X("pancakes", {"type": "pan_sizzle", "word": 254, "gain": -10})
X("fixed", {"type": "pop_b", "word": 259, "gain": -6})
# the assembly: dread building into the humiliation
X("assembly", {"type": "riser_fear", "word": 261, "gain": -8})
SIG("hands", 281, -2); SIG("face", 284, -2); X("face", {"type": WR + "riser_04", "word": 284, "lead": 2.09, "gain": 5})
X("laughed", {"type": "kids_laugh", "at": 0, "gain": -2}); X("teacher", {"type": "kids_laugh", "at": 0, "gain": -10})
# the investigation: silence on "But I wasn't looking", music back low for the hatch
BED("notlooking", -99, 0.3); X("corner", {"type": "camera_shutter", "word": 309}); BED("unscrew", -6, 1.0)
X("unscrew", {"type": "wheel_spin", "word": 313, "gain": -6})
X("hatch", {"type": "lantern_creak", "word": 322, "gain": -4}); X("hatch", {"type": "click", "word": 322, "gain": -6})
X("inside", {"type": WR + "riser_09", "word": 325, "lead": 1.37, "gain": 4}); X("inside", {"type": "goo_squelch", "word": 325, "gain": -6})
X("goo", {"type": "goo_squelch", "at": 6, "gain": -10}); X("goo", {"type": "drip", "at": 30, "gain": -12})
X("taped", {"type": "pop_soft", "word": 336, "gain": -4}); X("names", {"type": "pop_c", "word": 337, "gain": -6})
X("grandmaline", {"type": WR + "riser_10", "word": 341, "lead": 2.0, "gain": 5})
# "my school": short-tail riser, music out, back gently on "Grandma was never the liar"
X("myschool", {"type": WR + "riser_11", "word": 346, "lead": 0.83, "gain": 6}); BED("myschool", -99, 0.12, word=346)
DUR("elmrow", "wind_soft", -10); BED("neverliar", -6, 1.5)
X("second", {"type": "pop_b", "word": 368, "gain": -6}); X("nodrop2", {"type": "pop_soft", "word": 381, "gain": -6})
# the plan
BED("gavehim", 0, 0.3); X("bow", {"type": "pop_c", "word": 393, "gain": -4}); X("bow", {"type": "whoosh_quick", "word": 391, "gain": -10})
X("desk", {"type": "build_place", "word": 399, "gain": -8}); X("thanks", {"type": "pop_soft_in", "word": 400, "gain": -4})
DUR("glowed", "clock_tick", -8)
# the debate: crowd, band, the mayor going blue, bluer, bluest
DUR("debate", "crowd_cheer", -10); DUR("debate", "brass_band", -14); DUR("walked", "crowd_cheer", -12)
X("walked", {"type": WR + "riser_12", "word": 420, "lead": 2.07, "gain": 5})
SIG("brightblue", 420, 0); SIG("brightblue", 422, -6)
SIG("bluer", 429, 0); X("bluer", {"type": "crowd_gasp", "word": 429, "gain": -4}); X("bluest", {"type": "crowd_gasp", "word": 432, "gain": -6}); SIG("bluest", 432, 2); X("bluest", {"type": "riser_burst", "word": 432, "lead": 2.31, "gain": -2})
X("bluest", {"type": "kids_laugh", "word": 432, "gain": -4})
BED("radio", -4, 0.5); X("radio", {"type": "radio_tune", "at": 0, "gain": -10}); DUR("inthistown", "crowd_cheer", -14); BED("inthistown", 0, 0.5)
X("rightone", {"type": "yay", "word": 447, "gain": -6})

for sh in k.shots:
    if sh["set"] == "classroom": sh.setdefault("vfx", []).append(FRONTWALL)   # its missing front wall, where the narrator close-ups look
    for a in sh["actors"]:
        if any(c.get("clip") == "sit" for c in a.get("clips", [])): k.TOUCH.setdefault(sh["id"], []).append([a["character"], "set"])
    if any(v.get("items", [{}])[0].get("kind") == "townBanner" for v in sh.get("vfx", []) if v["type"] == "objects"):   # bounding box of the tower spire, not a real overlap
        k.TOUCH.setdefault(sh["id"], []).append(["set", "townBanner"])
k.write(audio="audio/liars-blue.wav", names=["Otto", "Grandma", "Mayor"])
