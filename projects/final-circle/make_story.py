"""Writes story.json for "final-circle" (I WON THE FINAL CIRCLE BY ACCIDENT...). One block per shot, with the word it starts on.
usage (studio folder): python projects/final-circle/make_story.py && npx tsx scripts/build-video.ts projects/final-circle

Built on lab/TEMPLATE.md and scripts/story_kit.py. Sets: bedroom (night, the hook) and forestPath (the final circle; the path
runs along Z, trees and bushes either side). The storm is vfx "zone", plain and see-through (zaiyh), centred at ZC, radius 24:
its far wall is at z -44, its near wall at z +4. Nothing is staged outside it (zaiyh: what it swallowed stays bare).
Staging: the narrator (me) at ME facing -Z; his bush BUSH beside him; Blaze at B0 facing him. The wrong-way ramp runs from
z -24 up to z -31 (4 high) pointing at the far wall. Blaze runs up it and flies FAST into the wall (zaiyh: faster is funnier).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT, DOF, FACEKEY

# ---------------------------------------------------------------- looks
HAZE = {"fog": {"color": "#d6e0f0", "density": 0.005}}
# the win and the lobby end warm (lab/lessons: colour arc); the umbrella key fix so faces are lit from the front
GOLD = {"fog": {"color": "#f0c8a0", "density": 0.005}, "lights": {"hemi": {"sky": "#b8b8e0", "ground": "#6a4a38", "intensity": 1.15},
        "key": {"color": "#ffb878", "intensity": 3.2, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
SCENES = {"room": dict(set="bedroom", look="INTERIOR_CANDLE", setParams={"night": True}),
          "circle": dict(set="forestPath", look="DAY_FAIR", lookOverrides=HAZE),
          "lobby": dict(set="forestPath", look="DAY_FAIR", lookOverrides=HAZE),
          "circlegold": dict(set="forestPath", look="GOLDEN_HOUR", lookOverrides=GOLD),
          "lobbygold": dict(set="forestPath", look="GOLDEN_HOUR", lookOverrides=GOLD)}
CUES = [0, 4, 7, 11, 14, 17, 20, 27, 32, 35, 44, 49, 57, 61, 63, 69, 72, 76, 80, 84, 86, 91, 98, 103, 108, 115, 120, 124,
        131, 139, 145, 152, 156, 159, 165, 169, 175, 182, 186, 188, 193, 198, 205, 213, 219]
REST = {"kid": "eyesClosedTalk", "me": "nervous", "blaze": "smug", "lobbyA": "happyArcs", "lobbyB": "grin", "lobbyC": "catSmile"}
k = Kit(HERE, SCENES, CUES, REST, near_push=0.2)
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

# ---------------------------------------------------------------- places
ZC, ZR = (0.0, -20.0), 24.0
ME = (-1.0, -21.5)                 # the narrator, facing -Z (towards the ramp and the far wall)
BUSH = (-5.6, -19.6)               # his "tree"
B0 = (2.0, -11.0)                  # Blaze, facing the narrator
BUSH2 = (-0.5, -15.5)               # the bush Blaze stands on
RX, R0, R1, RH = -1.0, -24.0, -31.0, 4.0   # ramp: x, base z, top z, top height
BUSH_TOP = 2.3
YB = YAW(B0, ME); YM = YAW(ME, B0)
SEAT = (9.5, -9.3)                 # bedroom desk chair

def ZONE(shrink=None):
    z = {"type": "zone", "centre": list(ZC), "radius": ZR, "height": 60, "next": 11}
    if shrink: z.update(radius=ZR + 4, shrinkTo=ZR, shrinkFrom=0, shrinkUntil=shrink)
    return z
def bush_items(x, z):
    return [{"shape": "box", "pos": [x, 0.8, z], "size": [2.6, 1.6, 2.2], "color": "#3a7a34"},
            {"shape": "box", "pos": [x + 0.2, 1.9, z], "size": [1.8, 0.8, 1.6], "color": "#4a8c3c"}]
def ramp_items(appear=None):
    ln = math.hypot(R1 - R0, RH); ang = math.degrees(math.atan2(RH, R0 - R1)); mz = (R0 + R1) / 2
    ap = {} if appear is None else {"appear": appear}; ap2 = {} if appear is None else {"appear": appear + 2}
    return [{"shape": "box", "pos": [RX, RH / 2, mz], "size": [3.4, 0.3, ln], "rotX": ang, "color": "#b98a52", **ap},
            *[{"shape": "box", "pos": [RX + s * 1.75, RH / 2 + 0.35, mz], "size": [0.22, 0.6, ln], "rotX": ang, "color": "#8a6438", **ap2} for s in (-1, 1)],
            *[{"shape": "box", "pos": [RX + s * 1.5, RH / 2 - 0.2, R1 + 0.6], "size": [0.3, RH, 0.3], "color": "#8a6438", **ap2} for s in (-1, 1)]]
# set dressing inside the circle (lab/lessons: open-field sets are too plain): rocks, crates, a loot chest, leftover
# wooden builds from earlier fights, grass tufts. Kept inside the zone (zaiyh: what it swallowed stays bare), out of every
# actor's spot and path, and low enough that the cameras (y 3.5+) see over them.
import random
KEEP = [(ME, 3.2), (BUSH, 3.0), (B0, 3.2), (BUSH2, 3.0), ((4.0, -8.5), 2.6), ((0.3, -19.5), 2.6)]
def _clear(x, z):
    if math.hypot(x - ZC[0], z - ZC[1]) > ZR - 2.5: return False
    if abs(x - RX) < 3.0 and z < -6: return False                     # Blaze's run, the ramp and his flight
    return all(math.hypot(x - a[0], z - a[1]) > r for a, r in KEEP)
def _dress():
    rnd = random.Random(11); out = []
    def rock(x, z, s):
        out.append({"shape": "box", "pos": [x, 0.35 * s, z], "size": [1.3 * s, 0.8 * s, 1.1 * s], "color": rnd.choice(["#8a8a86", "#7a7c80", "#9a968e"]), "rotY": rnd.uniform(0, 90), "rotX": rnd.uniform(-8, 8)})
    def crate(x, z, n=1):
        for i in range(n):
            ry = rnd.uniform(0, 30)
            out.append({"shape": "box", "pos": [x, 0.65 + 1.3 * i, z], "size": [1.3, 1.3, 1.3], "color": "#a8743e", "rotY": ry})
            out.append({"shape": "box", "pos": [x, 0.65 + 1.3 * i, z], "size": [1.36, 0.22, 1.36], "color": "#6a4424", "rotY": ry})
    def wall(x, z, ry):
        out.append({"shape": "box", "pos": [x, 1.6, z], "size": [3.4, 3.2, 0.22], "color": "#b98a52", "rotY": ry})
        for dy in (-1.4, 0, 1.4): out.append({"shape": "box", "pos": [x, 1.6 + dy, z], "size": [3.5, 0.2, 0.3], "color": "#8a6438", "rotY": ry})
    for x, z, ry in [(9.0, -29.0, 70), (-9.0, -31.0, -60), (9.5, -14.0, 15)]: wall(x, z, ry)
    for x, z, n in [(6.8, -23.0, 2), (-8.0, -24.5, 1), (5.0, -35.0, 1), (-6.5, -6.5, 1)]: crate(x, z, n)
    out += [{"shape": "box", "pos": [-6.2, 0.5, -11.5], "size": [1.6, 1.0, 1.0], "color": "#e8b830", "glow": 0.25, "rotY": 20},
            {"shape": "box", "pos": [-6.2, 1.05, -11.5], "size": [1.7, 0.18, 1.1], "color": "#5a3a8a", "rotY": 20}]  # loot chest
    for x, z, s in [(6.0, -17.5, 1.0), (5.8, -27.5, 1.3), (-7.2, -27.0, 1.1), (7.5, -33.5, 0.9), (-6.8, -35.5, 1.2), (3.8, -38.5, 0.8), (-3.8, -8.5, 0.7), (7.0, -6.0, 1.0), (-8.5, -14.0, 0.9)]:
        if _clear(x, z): rock(x, z, s)
    n = 0
    while n < 60:                                                     # grass tufts
        x, z = rnd.uniform(-14, 14), rnd.uniform(-40, 1)
        if not _clear(x, z): continue
        h = rnd.uniform(0.3, 0.6); out.append({"shape": "box", "pos": [x, h / 2, z], "size": [0.22, h, 0.22], "color": rnd.choice(["#4a9a3a", "#3a8a34", "#5aa83a"]), "rotY": rnd.uniform(0, 90)}); n += 1
    return out
DRESS = _dress()

def world(ramp=True, ramp_appear=None, bush2=True, shrink=None, extra=()):
    items = bush_items(*BUSH) + (bush_items(*BUSH2) if bush2 else []) + (ramp_items(ramp_appear) if ramp else []) + DRESS
    return [ZONE(shrink), {"type": "props", "items": items}, *extra]

# ---------------------------------------------------------------- people
def me(face="nervous", faces=(), x=ME[0], z=ME[1], yaw=180, **kw): return A("me", x, z, yaw, face, faces, **kw)
def blaze(face="smug", faces=(), x=B0[0], z=B0[1], yaw=YB, **kw): return A("blaze", x, z, yaw, face, faces, **kw)
BLASTER = {"kind": "blaster"}; POTION = {"kind": "potion"}
CHICKEN = [("chickenDance", -1)]

# ---------------------------------------------------------------- Blaze's run and flight (global frames; zaiyh: FAST)
G_RUN, G_BASE, G_TOP = fr(175) + 2, fr(178), fr(181) + 2
G_HIT = G_TOP + 13                 # 13 studs through the air in 13 frames
G_LAND = fr(186) + 10
WALL_Z = ZC[1] - ZR - 0.6
def blaze_at(g):
    """x, z, y, roll of Blaze at global frame g: run to the ramp, up it, a fast flat arc into the far wall, drop"""
    if g <= G_RUN: return RX, -17.0, 0.0, 0.0
    if g <= G_BASE: u = (g - G_RUN) / (G_BASE - G_RUN); return RX, -17.0 + (R0 + 17.0) * u, 0.0, 0.0
    if g <= G_TOP: u = (g - G_BASE) / (G_TOP - G_BASE); return RX, R0 + (R1 - R0) * u, RH * u, 0.0
    if g <= G_HIT: u = (g - G_TOP) / (G_HIT - G_TOP); return RX, R1 + (WALL_Z - R1) * u, RH + 3.5 * u + 6 * u * (1 - u), 40 * u
    if g <= fr(186): return RX, WALL_Z, RH + 3.5, 40.0
    u = min(1.0, (g - fr(186)) / 10); return RX, WALL_Z, (RH + 3.5) * (1 - u * u), 40 * (1 - u)
def blaze_move(cue):
    g0, d = fr(cue), D(cue)
    fs = sorted(set(range(g0, g0 + d + 1, 2)) | {g0 + d})
    pts = [(f - g0,) + blaze_at(f) for f in fs]
    return dict(path=[(f, x, z) for f, x, z, y, r in pts], lift=[(f, y) for f, x, z, y, r in pts], roll=[{"f": f, "v": r} for f, x, z, y, r in pts])

# ================================================================ 1. the hook (0-13)
# hook v3 (zaiyh, retention): frame 0 = the kid's face front-on in the monitor glow, centred for 9:16
S("asleep", 0, "room", [A("kid", *SEAT, 180, "eyesClosedTalk", clips=[("sit", -1), ("dozeNod", -1)], look=[0, -0.06])],   # vidIQ: moving on frame 0
  cam([SEAT[0], 3.7, SEAT[1]], [SEAT[0] - 5.5, 4.8, SEAT[1] - 3.2], push=0.18, fov=46),
  lights=[{"kind": "point", "pos": [9.5, 4.2, -11.5], "color": "#6ab0f0", "intensity": 18, "distance": 12}], touch=["kid", "set"])
S("woke", 4, "circle", [me("hollowShock", [(6, "shocked")], yaw=150, clips=[("handUpQuick", 5)])],
  close_on(*ME, 150, push=0.12, whip=-6), vfx=world(ramp=False), lights=[FACEKEY(*ME)])
# "in the final circle": looking down on him from in front, he looks up in shock, the storm wall closing behind him
S("aerial", 7, "circle", [me("shocked", [(9, "hollowShock")], yaw=YM, look=[0, -0.1])],
  cam([ME[0], 3.2, ME[1] - 3], [ME[0] + 1.2, 8.5, ME[1] + 8.5], push=0.22, fov=50, hh=0.3),
  vfx=world(ramp=False, shrink=D(7)), pop=9, lights=[FACEKEY(*ME)])
# "Two players left": a versus line-up, both facing camera with the storm behind (a cutaway: the hook only)
VS = ((-2.2, -26.0), (3.4, -25.0))   # 5.6 apart: a comfortable gap (lab/lessons)
S("twoleft", 11, "circle", [me("worried", [(13, "nervous")], *VS[0], yaw=0), blaze("smug", [(13, "grin")], *VS[1], yaw=-8)],
  cam([0.6, 3.9, -26.6], [0.9, 4.7, -9.0], push=0.1, fov=48), vfx=world(ramp=False, bush2=False), pop=12, lights=[FACEKEY(0.6, -26.6)])
S("me", 14, "circle", [me("awkward", yaw=YM + 20, clips=[("wave", 14)])], close_on(*ME, YM + 20, push=0.12), vfx=world(ramp=False), lights=[FACEKEY(*ME)])
S("blaze", 17, "circle", [blaze("smug", [(19, "proud")])], cam([B0[0], 4.8, B0[1]], [B0[0] - 2.5, 2.2, B0[1] - 7], push=0.1, fov=48, whip=5),
  vfx=world(ramp=False), lights=[FACEKEY(*B0)], pop=19)
S("gold", 20, "circle", [blaze("proud", [(25, "smug")], clips=[("pointUp", 24)])], close_on(*B0, YB, push=0.12, dist=6.8), vfx=world(ramp=False),
  lights=[FACEKEY(*B0, c="#fff2c8")], pop=25)

# ================================================================ 2. the storm, the bush (27-60)
S("storm", 27, "circle", [me("worried", yaw=0), blaze("suspicious", yaw=0)], cam([0, 5, -40], [-6.5, 4.0, -5], push=0.15, fov=52, hh=0.4),
  vfx=world(ramp=False, shrink=D(27)))
S("purple", 32, "circle", [me("nervous", [(34, "scream")], yaw=200)], close_on(*ME, 200, push=0.12, shake=IMPACT(L(32, 34), 0.4)), vfx=world(ramp=False), lights=[FACEKEY(*ME)])
d = D(35)
S("hide", 35, "circle", [me("determined", [(40, "sweatSmile")], path=[(0, ME[0] + 3.5, ME[1] + 2.0), (int(d * 0.7), BUSH[0] + 3.7, BUSH[1]), (d, BUSH[0] + 3.7, BUSH[1])], clips=[("runLeaning", -1)])],
  cam([BUSH[0] + 2, 3.5, BUSH[1]], [BUSH[0] + 9, 5.5, BUSH[1] + 11], push=0.15, fov=50), vfx=world(ramp=False))
S("bush", 44, "circle", [me("awkward", [(48, "blank")], x=BUSH[0] + 2.4, z=BUSH[1], yaw=-90, look=[-0.1, -0.06])],
  cam([BUSH[0] + 3.7, 3.6, BUSH[1]], [BUSH[0] - 5.5, 4.2, BUSH[1] + 2.5], push=0.12, fov=46), vfx=world(ramp=False), pop=48)
S("ontop", 49, "circle", [me("sweatSmile", [(54, "awkward")], x=BUSH[0], z=BUSH[1], yaw=20, lift=BUSH_TOP, clips=[("shrugOut", 52)])],
  cam([BUSH[0], 4.5, BUSH[1]], [BUSH[0] + 2, 4.5, BUSH[1] + 11], push=0.25, fov=48), vfx=world(ramp=False), touch=["me", "props"], lights=[FACEKEY(*BUSH, y=BUSH_TOP)])
S("saw", 57, "circle", [blaze("suspicious", [(60, "smug")], yaw=YAW(B0, BUSH)), me("hollowShock", x=BUSH[0], z=BUSH[1], yaw=YAW(BUSH, B0), lift=BUSH_TOP)],
  ots(B0, BUSH, y=1.0), vfx=world(ramp=False), touch=[["me", "props"]], pop=60)

# ================================================================ 3. panic, the wrong-way ramp (61-90)
S("panicked", 61, "circle", [me("scream", [(62, "hollowShock")], yaw=YM)], close_on(*ME, YM, push=0.12, whip=-5, shake=IMPACT(L(61, 62), 0.35)), vfx=world(ramp=False), lights=[FACEKEY(*ME)])
S("buttons", 63, "circle", [me("squeeze", [(66, "scream")], yaw=YM, clips=[("cheerLoop", 64)])], cam([ME[0], 4.2, ME[1]], [ME[0] - 4, 4.4, ME[1] + 7.5], push=0.25, fov=48, hh=0.6),
  vfx=world(ramp=False))
S("noshoot", 69, "circle", [blaze("shocked", [(71, "blank")], clips=[("cower", 69)])], close_on(*B0, YB, push=0.12), vfx=world(ramp=False), lights=[FACEKEY(*B0)])
S("built", 72, "circle", [me("blank", [(75, "surprised")], yaw=180)], cam([RX, 2.5, -27], [RX + 7.5, 4.5, -18.5], push=0.15, fov=50),
  vfx=world(ramp_appear=L(72, 75)), sfx=[{"type": "build_place", "word": 75, "gain": -8}])
S("wrongway", 76, "circle", [me("sweatSmile", [(78, "awkward")], yaw=20, look=[0.08, 0])], close_on(*ME, 20, push=0.12), vfx=world(), lights=[FACEKEY(*ME)])
S("intostorm", 80, "circle", [me("blank", yaw=180)], cam([RX, 2, -34], [RX + 5, 8, -13], push=0.2, fov=50), vfx=world(), pop=83)
S("stopped", 84, "circle", [blaze("shocked", [(85, "suspicious")], path=[(0, B0[0] + 2, B0[1] + 2.5), (8, *B0), (D(84), *B0)], clips=[("skidStop", -1)])],
  cam([B0[0], 4.2, B0[1]], [B0[0] - 4, 4.6, B0[1] - 8], push=0.12, fov=50, whip=5), vfx=world(), pop=85)
S("baiting", 86, "circle", [blaze("suspicious", [(89, "thinking")], look=[-0.05, 0])], close_on(*B0, YB, push=0.12, dist=6.4), vfx=world(), lights=[FACEKEY(*B0)], talk=True)

# ================================================================ 4. loot, potion, the chicken dance (91-138)
S("loot", 91, "circle", [me("bigHappy", [(97, "grin")], yaw=YM, item=BLASTER, clips=[("presentPlate", 93)])], close_on(*ME, YM, push=0.12), vfx=world(), lights=[FACEKEY(*ME)], pop=95)
S("threw", 98, "circle", [me("hollowShock", [(102, "scream")], yaw=YM, clips=[("castForward", -1)])],
  cam([ME[0], 4, ME[1]], [ME[0] - 6, 4.5, ME[1] + 6], push=0.25, fov=50),
  vfx=world(extra=[{"type": "burst", "pos": [ME[0] + 0.8, 4.6, ME[1] + 0.6], "at": 2, "count": 1, "size": 0.55, "color": "#e8742a", "dir": [0.5, 1.2, 1], "spread": 0, "speed": 0.9, "gravity": 1.4, "drag": 0, "life": 40}]),
  sfx=[{"type": "whoosh_quick", "word": 98}, {"type": "coconut_fall", "at": 14, "gain": 8, "duck": 6}])   # zaiyh: the thud right after the throw
S("mindgames", 103, "circle", [blaze("thinking", [(105, "smug")], clips=[("pointUp", 104)])], close_on(*B0, YB, push=0.12, dist=6.6), vfx=world(), lights=[FACEKEY(*B0)], talk=True)
S("potion", 108, "circle", [me("determined", [(113, "grin")], yaw=YM, item=POTION, clips=[("handUpQuick", 111)])], close_on(*ME, YM, push=0.12), vfx=world(), lights=[FACEKEY(*ME)], pop=113)
S("dance", 115, "circle", [me("awkward", [(118, "sweatSmile")], yaw=YM, clips=[("chickenDance", L(115, 116))])],
  cam([ME[0], 3.6, ME[1]], [ME[0] - 1.5, 4.2, ME[1] + 11], push=0.25, fov=48), vfx=world(), pop=118)
S("baddance", 120, "circle", [me("squeeze", [(122, "awkward")], yaw=YM, clips=CHICKEN)], close_on(*ME, YM, push=0.12, side=-1.5), vfx=world(), lights=[FACEKEY(*ME)])
S("chicken", 124, "circle", [me("sweatSmile", [(130, "embarrassed")], yaw=YM, clips=CHICKEN)], cam([ME[0], 4.5, ME[1]], [ME[0] + 3.5, 1.4, ME[1] + 6.5], push=0.2, fov=52),
  vfx=world(), pop=130)
S("stared", 131, "circle", [blaze("blank", [(137, "suspicious")])], close_on(*B0, YB, push=0.12, dist=7.2, hh=0.15), vfx=world(), lights=[FACEKEY(*B0)])

# ================================================================ 5. Blaze copies everything (139-174)
S("nobody", 139, "circle", [blaze("sternTalk", [(143, "stern")], clips=[("pointSide", 140)]), me("nervous", yaw=YM)], ots(ME, B0), vfx=world(), talk=True)
S("secret", 145, "circle", [blaze("suspicious", [(151, "smug")], look=[0.05, 0])], close_on(*B0, YB, push=0.12, dist=6.2, side=-1.2), vfx=world(), lights=[FACEKEY(*B0)], talk=True, pop=151)
S("copied", 152, "circle", [blaze("determined", [(155, "proud")], clips=[("chickenDance", L(152, 154))]), me("shocked", [(155, "hollowShock")], yaw=YM)],
  ots(ME, B0, dist=3.6), vfx=world(), pop=154)
# both dancers side by side to camera, as the versus line-up: the old 2-shot lost both of them out of the 9:16 frame
# (it is also the cold open, see k.write)
S("bothdance", 156, "circle", [me("awkward", x=VS[0][0], z=VS[0][1] + 4.5, yaw=0, clips=CHICKEN), blaze("proud", [(158, "starstruck")], VS[1][0], VS[1][1] + 4.5, yaw=-8, clips=CHICKEN)],
  cam([0.6, 3.7, -22.1], [0.9, 5.2, -4.5], push=0.06, fov=62), vfx=world(), lights=[FACEKEY(0.6, -22.1)])   # in front of the ramp, built by now; wide so both faces fit 9:16
S("blazebush", 159, "circle", [blaze("determined", [(162, "proud")], x=BUSH2[0], z=BUSH2[1], lift=BUSH_TOP, clips=CHICKEN)],
  cam([BUSH2[0], 4.6, BUSH2[1]], [BUSH2[0] - 3.5, 4.2, BUSH2[1] - 10], push=0.25, fov=48), vfx=world(), touch=["blaze", "props"], pop=164)
S("decided", 165, "circle", [blaze("thinking", [(168, "suspicious")], yaw=YAW(B0, (RX, R0)), look=[-0.06, 0])], close_on(*B0, YAW(B0, (RX, R0)), push=0.12, dist=6.6), vfx=world(), lights=[FACEKEY(*B0)])
S("theramp", 169, "circle", [], cam([RX, 2.2, -27.5], [RX - 6.5, 3.0, -21], push=0.25, fov=46, whip=-5), vfx=world(), pop=174)

# ================================================================ 6. full speed into the storm (175-192)
S("ran", 175, "circle", [A("blaze", 0, 0, 180, "determined", [(180, "starstruck")], clips=[("runLeaning", -1)], **blaze_move(175))],
  cam([RX, 2.5, -18], [RX + 7, 4.5, -12], fov=55, hh=0.5, keys=[{"u": 0, "pos": [RX + 2.2, 5.0, -9.5], "target": [RX, 3.2, -18]}, {"u": 1, "pos": [RX + 2.6, 8.5, -17.5], "target": [RX, 6.5, -31], "ease": "easeInOutSine"}]), vfx=world(), touch=["blaze", "props"])
S("straight", 182, "circle", [A("blaze", 0, 0, 180, "starstruck", [(184, "scream")], clips=[("armsUp", -1)], **blaze_move(182))],
  cam([RX, 6.5, -38], [RX + 9, 5.0, -27], to=[RX + 8, 6.5, -33], fov=56, hh=0.6), vfx=world(), touch=[["blaze", "set"], ["blaze", "props"]], sfx=[{"type": "whoosh_air", "at": 0}])
S("zap", 186, "circle", [A("blaze", 0, 0, 180, "hollowShock", clips=[("armsUp", -1)], keepyaw=True, **blaze_move(186))],
  cam([RX, 5.5, WALL_Z], [RX + 6, 6, WALL_Z + 9], push=0.15, fov=50, shake=IMPACT(0, 0.8)),
  vfx=world(extra=[{"type": "burst", "pos": [RX, 7, WALL_Z], "at": 0, "count": 40, "size": 0.3, "color": "#c8a0ff", "color2": "#ffffff", "speed": 0.7, "spread": 1, "gravity": 0, "drag": 0.12, "life": 18}]),
  sfx=[{"type": "thunder", "word": 186, "gain": -6}])
BAR = lambda: {"type": "props", "items": [{"shape": "box", "pos": [RX, 7.4, WALL_Z], "size": [2.6, 0.36, 0.12], "color": "#1e1e24"},
       {"shape": "box", "pos": [RX, 7.4, WALL_Z + 0.08], "size": [2.46, 0.26, 0.12], "color": "#3ad84a", "glow": 0.4,
        "scaleX": [{"f": 0, "v": 1}, {"f": L(188, 190), "v": 1}, {"f": L(188, 190) + 4, "v": 0.66}, {"f": L(188, 191), "v": 0.66},
                   {"f": L(188, 191) + 4, "v": 0.33}, {"f": L(188, 192), "v": 0.33}, {"f": L(188, 192) + 4, "v": 0.0}]}]}
S("health", 188, "circle", [A("blaze", RX, WALL_Z, 0, "dizzy", [(190, "hollowShock"), (192, "dizzy")])],
  cam([RX, 5.2, WALL_Z], [RX + 1.8, 5.6, WALL_Z + 8.5], push=0.12, fov=46), vfx=world(extra=[BAR()]),
  sfx=[{"type": "pop_b", "word": 190}, {"type": "pop_c", "word": 191}, {"type": "pop_soft", "word": 192}])

# ================================================================ 7. victory and the lobby (193-227)
S("victory", 193, "circlegold", [me("shocked", [(197, "starstruck")], yaw=0)], close_on(*ME, 0, push=0.12, whip=5), vfx=world(), lights=[FACEKEY(*ME)], pop=197)
FW = [{"type": "burst", "pos": [ME[0] + dx, 16 + dy, ME[1] + dz], "at": a, "count": 28, "size": 0.32, "color": c, "color2": "#ffffff", "speed": 0.55, "spread": 1,
       "gravity": 0.25, "drag": 0.05, "life": 30} for dx, dy, dz, a, c in [(-5, 0, -4, 4, "#ff5a8a"), (4, 3, -6, 12, "#ffd23a"), (0, 6, -9, 20, "#5ad0ff"), (-3, 2, -7, 28, "#9aff6a")]]
S("fireworks", 198, "circlegold", [me("bigHappy", [(203, "laugh")], yaw=0, clips=[("armsUp", 199)])], cam([ME[0], 9, ME[1] - 4], [ME[0] + 2, 1.6, ME[1] + 9], push=0.2, fov=58),
  vfx=world(extra=FW), sfx=[{"type": "yay", "word": 199, "gain": -4}])   # zaiyh: "yayyy" as his arms go up for the win
LOBBY = [("lobbyA", -2.6, -7.5, 20, True), ("lobbyB", 3.2, -17.5, 0, False), ("lobbyC", 2.6, -10.5, -15, True), ("blaze", -2.4, -14.5, 10, True), ("me", 0.0, -3.5, 0, False)]
def lobby(faces=True):
    return [A(c, x, z, y, "laugh" if dance else "blank", [(209, "bigHappy" if dance else "shocked")] if faces else (), clips=CHICKEN if dance else [("shrugOut", -1)]) for c, x, z, y, dance in LOBBY]
S("lobby", 205, "lobbygold", lobby(), cam([0, 4, -9], [3, 6, 7], push=0.25, fov=52, whip=-5), crowds=[], pop=209)
S("everymatch", 213, "lobbygold", [a for a in lobby(False) if a["character"] != "me"], cam([0, 4, -11], [6, 7, 5], push=0.2, fov=50))
S("won", 219, "lobbygold", [me("wink", [(223, "bigHappy"), (226, "smug")], x=0.0, z=-3.5, yaw=0)], close_on(0.0, -3.5, 0, push=0.12), lights=[FACEKEY(0.0, -3.5)], pop=223)

# ================================================================ energy pass (lab/lessons, final-circle review: camera 24)
# the hook punches hard through its first seconds; every other shot gets one snap zoom on its strongest word
k.snap("asleep", 0, amt=0.15, a=0.3, sound="pop")   # vidIQ: "start with more movement": snap zoom from frame 0
k.snap("asleep", 2, a=0.3, sound="pop")    # hook v3: snap + shake + pop on "asleep"
k.SHOT["asleep"]["camera"]["handheld"] = {"ampDeg": 0.5}
k.snap("woke", 5, a=0.55, sound=None); k.snap("aerial", 9, amt=0.18, a=0.4, sound=None); k.snap("twoleft", 13, amt=0.05, a=0.45, sound="pop_b")
k.snap("gold", 25, a=0.4, sound=None); k.snap("panicked", 62, a=0.45, sound=None); k.snap("built", 75, a=0.35, sound=None)
k.snap("theramp", 171, a=0, sound=None); k.snap("victory", 197, a=0, sound=None)
k.energy(skip={"asleep", "ran", "straight", "fireworks"})   # fireworks: a push drops his face to the frame bottom

# ================================================================ sound pass (stage 6, sfx/usage.md and lab/TEMPLATE.md)
# Warrior risers on the hook and each hype moment, each file once, lead = its loudest point (peaks.json) so the peak lands
# on the cue word; fahhh twice with a scared face on the same word; pops, clicks and whooshes for the edit's punctuation.
add_sfx, punch = k.add_sfx, k.punch
WR = "warrior_risers/"
add_sfx("asleep", {"type": WR + "riser_05", "at": 0, "gain": 10}, {"type": "snore", "at": 0, "gain": 2, "duck": 6})   # zaiyh: a quick snore while he sleeps                     # the hook: peaks 1.37 s in, in "woke"
k.SHOT["woke"]["camera"].setdefault("shake", []).extend(IMPACT(41 - fr(4), 0.3))      # small shake on the hook riser's peak
add_sfx("storm", {"type": WR + "riser_04", "word": 28, "lead": 2.09, "gain": 5},      # "The storm"
        {"type": "desert_wind", "word": 27, "dur": 2.6, "gain": -12})
add_sfx("built", {"type": WR + "riser_11", "word": 75, "lead": 0.83, "gain": 4})      # the wrong-way ramp
add_sfx("dance", {"type": WR + "riser_02", "word": 118, "lead": 0.73, "gain": 5})     # "did a dance instead"
add_sfx("copied", {"type": WR + "riser_09", "word": 154, "lead": 1.37, "gain": 4})    # "So he copied me."
add_sfx("zap", {"type": WR + "riser_15", "word": 186, "lead": 0.61, "gain": 6})       # "Zap." - the hype peak
add_sfx("victory", {"type": WR + "riser_08", "word": 197, "lead": 1.74, "gain": 6})   # "Victory"
add_sfx("won", {"type": WR + "riser_13", "word": 223, "lead": 2.67, "gain": 4})       # "...how I won" - softer ending
add_sfx("gold", {"type": "money", "word": 25, "gain": -6})                            # 900 wins
add_sfx("buttons", *[{"type": t, "word": w, "gain": -4} for t, w in [("click", 64), ("pop_soft", 65), ("click", 66), ("pop_c", 67), ("click", 68)]])
add_sfx("threw", {"type": "fahhh", "word": 102, "gain": -4})                          # face: scream on "weapon"
add_sfx("health", {"type": "fahhh", "word": 190, "gain": -4})                         # face: hollowShock on "down"
add_sfx("stared", {"type": "clock_tick", "word": 132, "gain": -6})                    # "for a long time"
add_sfx("fireworks", *[{"type": t, "at": a, "gain": -3} for t, a in [("pop_b", 4), ("bell_pop", 12), ("pop_c", 20), ("pop_soft_in", 28)]])
add_sfx("lobby", {"type": "transition", "at": 0, "gain": -2}, {"type": "kids_laugh", "word": 209, "gain": -10})
punch("ontop", 52, 0.3, "pop_c"); punch("theramp", 171, 0.35, "pop_b"); punch("blazebush", 161, 0.3, "pop_soft_in")
k.SHOT["victory"]["camera"].setdefault("shake", []).extend(IMPACT(L(193, 197), 0.4))  # punch on "Victory" (its pop is already there)
# template rule: no bare walls behind anyone indoors. The hook looks at the bedroom's right wall (x 15): three framed pictures.
def _pic(z, y, w, h, frame, art, x=14.84):
    items = [{"shape": "box", "pos": [x, y, z], "size": [0.16, h, w], "color": frame}]
    for (az, ay, aw, ah, c) in art: items.append({"shape": "box", "pos": [x - 0.12, y + ay * h, z + az * w], "size": [0.06, ah * h, aw * w], "color": c})
    return items
k.SHOT["asleep"]["vfx"] = [{"type": "props", "items": _pic(-12.0, 6.4, 2.6, 2.0, "#3a3a44", [(0, 0, 0.84, 0.8, "#6a4ad0"), (0.2, -0.1, 0.25, 0.4, "#ece6d6")])
                                                      + _pic(-7.6, 7.2, 1.8, 2.4, "#6a4228", [(0, 0.05, 0.8, 0.8, "#9cc4e0"), (0, -0.3, 0.8, 0.2, "#5a9a4a")])
                                                      + _pic(-9.8, 4.6, 1.4, 1.1, "#e8742a", [(0, 0, 0.8, 0.76, "#2a2c34")])}]

# vidIQ (2026-12-06): frame 1 is a visual event before a word is spoken: 0.8 s of the chicken-dance face-off first
# (intriguing, and it does not give away the win); mix with --lead 0.8
k.write(audio="audio/final-circle.wav", names=["Blaze"],
        coldOpen={"from": "bothdance", "at": 14, "frames": 24, "sfx": [{"type": "pop", "at": 0}]})
