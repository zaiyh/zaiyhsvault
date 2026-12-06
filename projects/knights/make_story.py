"""Writes story.json for "knights" (I ENTERED A KNIGHTS' TOURNAMENT...). One block per shot, with the word it starts on.
usage (studio folder): python3 projects/knights/make_story.py && npx tsx scripts/build-video.ts projects/knights

Built on lab/TEMPLATE.md and scripts/story_kit.py. Set: tournament (the lists run along X; stands and the royal box at -Z;
the south rail and standing crowd at +Z; snack table at (-27, 9.5); the pig pen beyond the west fence at x -44).
Staging: before the joust Theo stands in front of the royal box at T0; Biscuit grazes the king's west flower bed.
The joust: Theo on Biscuit at J facing +X; Bruno on Thunder charges from the east end along CHARGE and stops dead at its end;
Bruno flies on over Theo and the west fence into the pen. Colour journey: bright morning -> warm golden coda (from the king standing).
"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from story_kit import Kit, YAW, IMPACT, DOF, FACEKEY

# ---------------------------------------------------------------- looks
HAZE = {"fog": {"color": "#d6e4f0", "density": 0.0055}}
GOLD = {"fog": {"color": "#f0c8a0", "density": 0.005}, "lights": {"hemi": {"sky": "#b8b8e0", "ground": "#6a4a38", "intensity": 1.15},
        "key": {"color": "#ffb878", "intensity": 3.2, "from": [-0.75, 0.32, 0.58], "shadow": True}}}
SCENES = {"day": dict(set="tournament", look="DAY_FAIR", lookOverrides=HAZE),
          "gold": dict(set="tournament", look="GOLDEN_HOUR", lookOverrides=GOLD)}
CUES = [0, 8, 9, 15, 20, 25, 33, 37, 41, 48, 53, 61, 68, 75, 77, 86, 89, 91, 97, 99, 103, 106, 108, 111, 117, 120, 125, 134, 138, 146, 150,
        152, 155, 160, 163, 169, 170, 171, 177, 187, 191, 203, 212, 215, 223, 227, 229, 240]
REST = {"theo": "worried", "theoshut": "worried", "bruno": "smug", "brunoshut": "angryFrown", "king": "neutralTalk", "herald": "proud",
        "trumpeter": "determined", "squire": "smug", "lady": "happyArcs", "piewife": "grin", "farmer": "thinking"}
k = Kit(HERE, SCENES, CUES, REST)
S, A, cam, close_on, ots, D, L, fr = k.S, k.A, k.cam, k.close_on, k.ots, k.D, k.L, k.fr

# ---------------------------------------------------------------- places
T0 = (-3.0, -9.9)                 # Theo before the joust, in front of the royal box
KING = (-2.52, -20.85); RY = 3.2    # the king's throne (dais top y 3.2)
BED = (-9.5, -10.3)               # Biscuit at the west flower bed, head down to it
HER = (-6.6, -9.0)                # the herald beside Theo
J = (-20.0, 2.0)                  # Theo on Biscuit at the start of the joust
BACK = (-22.6, 5.6)               # where Biscuit has backed to (the snack table is behind, at (-27, 9.5))
STOP = (-14.4, 4.4)               # Thunder stops dead here, nose at Biscuit's
PEN = (-44.0, 0.0)
NOODLE = {"kind": "poolNoodle", "color": "#2ad84a"}; BENT = {"kind": "poolNoodleBent", "color": "#2ad84a"}
LANCE = lambda c="#b8202a": {"kind": "lance", "color": c, "color2": "#f2e8d8"}
SADDLE = lambda s: 5.45 * s - 2      # a rider's foot height on a horse of size s

def lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def along(G0, G1, P0, P1):
    """position along a straight move from P0 (global frame G0) to P1 (G1), eased in/out"""
    def at(g):
        u = min(1, max(0, (g - G0) / (G1 - G0))); return lerp(P0, P1, u)
    return at
CH0, CH1 = fr(103) + 6, fr(146) + 4
charge = along(CH0, CH1, (31.0, 1.0), STOP)
backing = along(fr(108) + 4, fr(117), J, BACK)
def seg(fn, cue, d=None):
    g = fr(cue); d = d or D(cue); a, b = fn(g), fn(g + d)
    return [(0, a[0], a[1]), (d, b[0], b[1])]

# ---------------------------------------------------------------- people
def theo(face="worried", faces=(), x=T0[0], z=T0[1], yaw=170, v="theo", **kw): return A(v, x, z, yaw, face, faces, **kw)
KING_SITS = []
def king(face="neutralTalk", faces=(), sit=True, **kw):
    return A("king", KING[0], KING[1] if sit else -18.2, 0, face, faces, lift=RY, clips=[("sit", -1)] if sit else kw.pop("clips", []), **kw)
def biscuit(x, z, yaw, face="neutralTalk", faces=(), **kw): return A("biscuit", x, z, yaw, face, faces, **kw)
def thunder(x, z, yaw=-90, face="angryFrown", faces=(), **kw): return A("thunder", x, z, yaw, face, faces, **kw)
def rider(v, horse_index, face, faces=(), **kw):
    a = A(v, 0, 0, None, face, faces, **kw); a["mount"] = {"actor": horse_index}; return a

STAND_X = [(-33, -21), (-18, -10.5), (14, 22), (25, 33)]
def tier(t, x0, x1, n, mood="cheer", seed=1):
    return {"palette": "medieval", "count": n, "area": [x0, -16.4 - 3.2 * t, x1, -16.0 - 3.2 * t], "facing": 0, "mood": mood, "seed": seed + t, "lift": 0.6 + 1.6 * t,
            **({"cheer": 0.8} if mood == "cheer" else {})}
def STANDS(mood="cheer", seed=1, west=True, east=True):
    out = []
    for t in range(3):
        for i, (x0, x1) in enumerate(STAND_X):
            if (i < 2 and west) or (i >= 2 and east): out.append(tier(t, x0, x1, 6, mood, seed + 7 * i))
    return out
def RAIL(mood="cheer", seed=3, x0=-35, x1=35, n=26):
    return [{"palette": "medieval", "count": n, "area": [x0, 14.6, x1, 15.2], "facing": 180, "mood": mood, "seed": seed, **({"cheer": 0.7} if mood == "cheer" else {})},
            {"palette": "medieval", "count": n, "area": [x0, 17.2, x1, 17.8], "facing": 180, "mood": mood, "seed": seed + 1}]
WALKERS = lambda seed=5: [{"palette": "medieval", "count": 8, "area": [-30, 21, 30, 23], "facing": 90, "mood": "calm", "walk": 0.5, "walkDir": 90, "bothWays": True, "seed": seed}]

# ================================================================ 1. where am I (0-12)
S("hook", 0, "day", [theo("hollowShock", [(5, "shocked")], yaw=15, item=NOODLE, clips=[("handUpQuick", 2)])],
  close_on(*T0, 15, dist=6.6, side=1.0, h=4.8, push=0.12, fov=50, whip=-5), lights=[FACEKEY(*T0)], crowds=STANDS("cheer", 1), cine=DOF(0, 0.0018))
S("1350", 8, "day", [], cam([0, 4, -6], [26, 30, 46], push=0.15, fov=46, hh=0.2), crowds=STANDS("cheer", 11) + RAIL("cheer", 13), pop=8, cine=DOF([0, 4, -6], 0.0004))
S("armour", 9, "day", [theo("awkward", [(12, "sweatSmile"), (14, "nervous")], yaw=5, item=NOODLE, clips=[("shrugOut", 11)])],
  cam([T0[0], 3.0, T0[1]], [T0[0] + 1.5, 2.6, T0[1] + 11.5], push=0.2, fov=46, rise=1.2), lights=[FACEKEY(*T0)], crowds=STANDS("calm", 21), cine=DOF(0, 0.0016), pop=14)
S("noodle", 15, "day", [theo("blank", [(18, "mouthSmall")], yaw=10, item=NOODLE, clips=[("presentPlate", -1)], look=[0.03, -0.04])],
  cam([T0[0] + 0.6, 5.2, T0[1] + 0.9], [T0[0] + 3.4, 4.2, T0[1] + 6.0], push=0.12, fov=44), lights=[FACEKEY(*T0)], cine=DOF([T0[0] + 0.6, 5.2, T0[1] + 0.9], 0.0026), pop=18)

# the herald reads the swim bag
d = D(20)
S("grabbed", 20, "day", [theo("shocked", [(23, "worried")], yaw=-50, item=NOODLE),
                         A("herald", 0, 0, None, "proud", [(22, "determined")], path=[(0, -14.5, -9.2), (16, HER[0], HER[1]), (d, HER[0], HER[1])], clips=[("walk", -1), ("reachForward", 22)])],
  cam([-4.6, 4.4, -7.4], [-1.4, 5.4, 2.6], push=0.2, fov=46), crowds=STANDS("calm", 31), lights=[FACEKEY(*T0)], touch=["theo", "herald"], pop=22)
S("bag", 25, "day", [theo("awkward", [(29, "nervous")], yaw=-60, item=NOODLE),
                     A("herald", HER[0], HER[1], 70, "suspicious", [(28, "thinking"), (31, "proud")], clips=[("reachForward", -1)], look=[0.03, 0.03])],
  ots((HER[0] - 0.2, HER[1] - 0.4), (T0[0] - 0.4, T0[1]), dist=6.8, h=6.0, ty=4.4, side=-3.0), lights=[FACEKEY(*T0)], cine=DOF([T0[0] - 0.6, 3.4, T0[1]], 0.0022), pop=31,
  touch=["theo", "herald"])
HER2 = (-8.6, -9.0)
S("swimbag", 33, "day", [A("herald", HER2[0], HER2[1], 150, "bigHappy", [(35, "proud")], item={"kind": "trumpet"}, clips=[("armsUp", 33)], talkStyle="shout"),
                         theo("sweatSmile", x=T0[0], z=T0[1], yaw=-55)],
  close_on(*HER2, 150, dist=7.4, side=-1.4, h=4.4, ty=5.0, push=0.12, whip=4), crowds=STANDS("cheer", 41), lights=[FACEKEY(*HER2)], talk=[(fr(33) - fr(33), fr(37) - fr(33))], pop=36)
S("cheered", 37, "day", [theo("surprised", [(39, "awkward")], yaw=0, item=NOODLE)],
  cam([-12, 4.5, -19], [-6, 5.0, -5.5], push=0.2, fov=50, hh=0.5), crowds=STANDS("cheer", 51), cine=DOF([-12, 4, -19], 0.001), pop=40)

# ================================================================ 2. Bruno, Thunder, Biscuit (12-22)
BR0 = (31.0, 1.0)
S("farend", 41, "day", [thunder(*BR0, -90, "angryFrown"), rider("bruno", 0, "smug", [(45, "stern")], item=LANCE())],
  cam([BR0[0], 10.5, BR0[1]], [BR0[0] - 30, 9.0, 12.2], push=0.06, fov=26, hh=0.25), crowds=STANDS("calm", 61), touch=["thunder", "bruno"], cine=DOF([BR0[0], 7, BR0[1]], 0.0006), pop=47)
S("bruno", 48, "day", [thunder(*BR0, -90, "angryFrown"), rider("bruno", 0, "smug", [(51, "grin")], item=LANCE(), clips=[("armsUp", 50)])],
  cam([BR0[0], 11.2, BR0[1]], [BR0[0] - 9, 4.0, 12.2], push=0.14, fov=46, whip=-4), crowds=STANDS("cheer", 71, west=False), touch=["thunder", "bruno"],
  lights=[FACEKEY(BR0[0], BR0[1], 140, y=SADDLE(1.7))], cine=DOF([BR0[0], 8.6, BR0[1]], 0.0012), pop=52)
S("bus", 53, "day", [thunder(BR0[0] - 4, BR0[1], -90, "angryFrown"), rider("bruno", 0, "smug", item=LANCE()),
                     theo("hollowShock", [(57, "shocked")], x=BR0[0] - 14, z=BR0[1] + 3.5, yaw=-70 + 180, item=NOODLE)],
  cam([BR0[0] - 6, 8.5, BR0[1] + 1], [BR0[0] - 24, 2.4, BR0[1] + 11], push=0.18, fov=52, rise=0.6), crowds=STANDS("calm", 81, west=False), touch=["thunder", "bruno"], pop=60)
S("pony", 61, "day", [biscuit(*BED, 160, "happyArcs", [(65, "neutralTalk")], clips=[("graze", 64)]), theo("worried", [(66, "awkward")], x=BED[0] + 3.8, z=BED[1] + 0.5, yaw=-80, item=NOODLE)],
  cam([BED[0] + 1.6, 3.0, BED[1] - 0.4], [BED[0] - 6.0, 4.2, BED[1] + 9.5], push=0.2, fov=46, whip=-3), crowds=STANDS("calm", 91), cine=DOF([BED[0], 2.6, BED[1]], 0.0018), pop=67, touch=["biscuit", "set"])
S("flowers", 68, "day", [biscuit(*BED, 175, "happyArcs", clips=[("graze", -1)])],
  cam([BED[0] - 0.2, 1.8, BED[1] - 1.6], [BED[0] + 3.6, 2.6, BED[1] - 4.4], push=0.12, fov=50), crowds=STANDS("worried", 101), cine=DOF([BED[0] + 0.4, 1.6, BED[1] - 1.8], 0.0022), pop=73, touch=["biscuit", "set"])

# ================================================================ 3. the helmet, he accepts (22-29)
S("naturally", 75, "day", [theo("thinking", [(76, "awkward")], yaw=20, item=NOODLE, clips=[("pointUp", 76)])],
  close_on(*T0, 20, dist=7.0, side=1.2, push=0.12), lights=[FACEKEY(*T0)], crowds=STANDS("calm", 111), cine=DOF(0, 0.0022), pop=76)
S("explain", 77, "day", [theo("nervous", [(80, "awkward"), (84, "sweatSmile")], yaw=YAW(T0, KING), item=NOODLE, clips=[("shrugOut", 79)]),
                         king("suspicious", [(82, "stern")])],
  ots(T0, KING, dist=3.4, h=6.0, ty=6.6, side=1.3), crowds=STANDS("calm", 121), talk=[(L(77, 78), L(77, 85) + 8)], cine=DOF([KING[0], 6.6, KING[1]], 0.0012))
S("slammed", 86, "day", [theo("worried", [(87, "shocked")], yaw=10, item=NOODLE, clips=[("headShake", 87)])],
  close_on(*T0, 10, dist=6.2, side=0.8, h=5.2, ty=5.3, push=0.1), lights=[FACEKEY(*T0)], cine=DOF(0, 0.0026), pop=89)
# the visor drops on "slammed": a hard cut to the shut helmet with a clang (shake + pop)
S("shut", 89, "day", [theo("squeeze", v="theoshut", yaw=10, item=NOODLE)],
  close_on(*T0, 10, dist=5.6, side=0.4, h=5.4, ty=5.4, push=0.1, shake=IMPACT(0, 0.5)), lights=[FACEKEY(*T0)], cine=DOF(0, 0.0028), pop=89)
S("mmmf", 91, "day", [theo("squeeze", [(95, "eyesClosedTalk")], v="theoshut", yaw=10, item=NOODLE, clips=[("shrugOut", 94)], talkStyle="shout")],
  close_on(*T0, 10, dist=7.0, side=-1.0, h=5.0, ty=5.0, push=0.12), lights=[FACEKEY(*T0)], crowds=STANDS("stunned", 131), talk=[(L(91, 96), L(91, 97))], cine=DOF(0, 0.0022))
S("accepts", 97, "day", [king("bigHappy", [(98, "laugh")], sit=False, clips=[("pointSide", 97)], talkStyle="shout"), A("herald", -5.6, -10.0, 20, "bigHappy", clips=[("armsUp", 98)])],
  close_on(KING[0], KING[1], 0, dist=9.0, side=-1.5, h=4.4 + RY, ty=4.8 + RY, push=0.12, whip=3), crowds=STANDS("cheer", 141), talk=[(0, L(97, 99))],
  lights=[FACEKEY(*KING, 140, y=RY)], cine=DOF(0, 0.0016), pop=98)

# ================================================================ 4. the charge (29-41)
TR = (-14.0, -9.4)
S("trumpet", 99, "day", [A("trumpeter", *TR, 40, "determined", [(101, "squeeze")], item={"kind": "trumpet", "color": "#2a4aa8"}, clips=[("castForward", 100)])],
  close_on(*TR, 40, dist=7.0, side=1.5, h=5.4, ty=5.4, push=0.12, whip=-4), crowds=STANDS("cheer", 151), lights=[FACEKEY(*TR)], cine=DOF(0, 0.0018), pop=101)
d = D(103)
S("charged", 103, "day", [thunder(0, 0, None, "angryFrown", path=seg(charge, 103), clips=[("runLeaning", -1)]),
                          rider("brunoshut", 0, "angryFrown", [(105, "grittedAngry")], item=LANCE(), clips=[("couch", -1)])],
  cam([charge(fr(103))[0] - 2, 9.5, 1.0], [charge(fr(103))[0] - 26, 6.0, 12.2], push=0.25, fov=42, shake=IMPACT(L(103, 105), 0.35)), crowds=STANDS("cheer", 161, west=False), touch=["thunder", "brunoshut"],
  cine=DOF(0, 0.0008))
S("didnt", 106, "day", [biscuit(*J, 90, "blank", [(107, "deadpan")]), rider("theo", 0, "hollowShock", [(107, "scream")], item=NOODLE, clips=[("tugForward", 106)])],
  close_on(J[0] + 0.4, J[1], 120, dist=8.6, side=0.6, h=4.6, ty=4.8, push=0.12), lights=[FACEKEY(J[0], J[1], 120, y=SADDLE(0.62))], touch=["biscuit", "theo"],
  crowds=STANDS("worried", 171, east=False), cine=DOF(0, 0.002), pop=107)
S("backwards", 108, "day", [biscuit(0, 0, 90, "smug", path=seg(backing, 108), clips=[("walk", -1)], keepyaw=True),
                            rider("theo", 0, "worried", [(110, "nervous")], item=NOODLE, clips=[("tugForward", -1)])],
  cam([backing(fr(108))[0] - 1, 3.0, backing(fr(108))[1] + 1], [-10, 3.6, 14], push=0.15, fov=44), touch=["biscuit", "theo"], crowds=RAIL("calm", 181, -34, -6, 16), cine=DOF(0, 0.0012))
S("snacktable", 111, "day", [biscuit(0, 0, 90, "happyArcs", [(115, "starstruck")], path=seg(backing, 111), clips=[("walk", -1)], keepyaw=True),
                             rider("theo", 0, "nervous", [(113, "shocked")], item=NOODLE, look=[-0.04, 0.01]), A("piewife", -33.0, 10.4, 120, "grin", [(115, "surprised")])],
  cam([-24.5, 3.6, 7.0], [-16, 6.5, 19], push=0.18, fov=44), touch=["biscuit", "theo"], crowds=RAIL("calm", 191, -34, -14, 10), cine=DOF([-25, 3, 8], 0.0012), pop=115)
S("closer", 117, "day", [thunder(0, 0, None, "grittedAngry", path=seg(charge, 117), clips=[("runLeaning", -1)]),
                         rider("brunoshut", 0, "grittedAngry", item=LANCE(), clips=[("couch", -1)])],
  cam([charge(fr(117) + 20)[0], 9.5, charge(fr(117) + 20)[1]], [STOP[0] - 8, 2.0, 12.2], push=0.06, fov=44, shake=IMPACT(4, 0.3), hh=0.6), crowds=STANDS("worried", 201), touch=["thunder", "brunoshut"],
  cine=DOF(0, 0.0006))
S("shuteyes", 120, "day", [biscuit(*BACK, 90, "nervous"), rider("theo", 0, "squeeze", [(122, "eyesClosedTalk"), (124, "squeeze")], item=NOODLE, clips=[("headShake", 123)])],
  close_on(BACK[0], BACK[1], 50, dist=8.0, side=0.9, h=7.4, ty=6.0, push=0.1), lights=[FACEKEY(BACK[0], BACK[1], 130, y=SADDLE(0.62))],
  touch=["biscuit", "theo"], cine=DOF(0, 0.0024), pop=124)
S("swung", 125, "day", [biscuit(*BACK, 90, "worried"), rider("theo", 0, "squeeze", [(130, "grittedAngry")], item=NOODLE, clips=[("noodleSwing", -1)], talkStyle="shout"),
                        thunder(0, 0, None, "grittedAngry", path=seg(charge, 125), clips=[("runLeaning", -1)]), rider("brunoshut", 2, "grittedAngry", item=LANCE(), clips=[("couch", -1)])],
  cam([BACK[0] + 2.5, 6.5, BACK[1] - 0.5], [BACK[0] - 2.0, 6.0, 12.2], push=0.1, fov=62, whip=4), touch=[["biscuit", "theo"], ["thunder", "brunoshut"]],
  crowds=RAIL("worried", 211, -34, 4, 16), cine=DOF([BACK[0], 5, BACK[1]], 0.001))

# ================================================================ 5. boink, sneeze, flight, splat (41-52)
NOSE = (STOP[0] - 4.4, STOP[1] + 0.6)   # Thunder's nose at the stop (size 1.7)
S("bent", 134, "day", [biscuit(*BACK, 90, "worried"), rider("theo", 0, "shocked", [(135, "hollowShock")], item=BENT, clips=[("noodleFollow", -1)]),
                       thunder(*STOP, -96, "shocked"), rider("brunoshut", 2, "grittedAngry", item=LANCE(), clips=[("couch", -1)])],
  cam([BACK[0] + 2.6, 6.2, BACK[1] - 0.5], [BACK[0] + 5.5, 7.5, BACK[1] + 6.0], push=0.1, fov=44), touch=[["biscuit", "theo"], ["thunder", "brunoshut"]],
  cine=DOF([BACK[0] + 2.4, 6, BACK[1]], 0.0022), pop=135)
S("boinked", 138, "day", [thunder(*STOP, -96, "shocked", [(141, "dizzy")], clips=[("skidStop", L(138, 139))]), rider("brunoshut", 0, "grittedAngry", item=LANCE(), clips=[("couch", -1)]),
                          biscuit(*BACK, 90, "worried"), rider("theo", 2, "squeeze", item=BENT, clips=[("castForward", -1)])],
  cam([NOSE[0], 9.6, NOSE[1]], [NOSE[0] + 2.5, 9.0, NOSE[1] + 10.0], push=0.1, fov=48, shake=IMPACT(L(138, 139), 0.5)), touch=[["biscuit", "theo"], ["thunder", "brunoshut"]],
  lights=[FACEKEY(NOSE[0], NOSE[1], 120, y=3)], cine=DOF([NOSE[0], 7.4, NOSE[1]], 0.002), pop=139)
S("stopped", 146, "day", [thunder(*STOP, -96, "shocked", [(149, "hollowShock")], clips=[("skidStop", -1)]), rider("brunoshut", 0, "shocked", item=LANCE(), clips=[("couch", -1)]),
                          biscuit(*BACK, 90, "blank"), rider("theo", 2, "squeeze", item=BENT)],
  cam([STOP[0] - 1, 8.0, STOP[1]], [STOP[0] + 4, 3.0, 12.2], push=0.16, fov=54, shake=IMPACT(L(146, 148), 0.4)), touch=[["biscuit", "theo"], ["thunder", "brunoshut"]],
  crowds=RAIL("stunned", 221, -34, 0, 14), cine=DOF(0, 0.001), pop=148)
S("sneezed", 150, "day", [thunder(*STOP, -96, "squeeze", [(151, "dizzy")], clips=[("sneeze", L(150, 151) - 14)]), rider("brunoshut", 0, "shocked", item=LANCE())],
  close_on(NOSE[0] + 1.6, NOSE[1], -96, dist=10.0, side=1.5, h=10.6, ty=9.8, push=0.1), touch=["thunder", "brunoshut"],
  vfx=[{"type": "burst", "pos": [NOSE[0] - 0.6, 6.6, NOSE[1]], "at": L(150, 151), "count": 22, "speed": 0.35, "dir": [-1, -0.2, 0], "spread": 0.6, "gravity": 0, "drag": 0.12,
        "size": 0.45, "color": "#f4f8ff", "color2": "#d8f0c8", "shape": "puff", "life": 30}], cine=DOF(0, 0.0018), pop=151)
# Bruno leaves the saddle and flies on (global): saddle -> over Theo's head -> over the west fence -> the pen
F0 = fr(152) + 6; F1 = fr(169)
# zaiyh: "more fluid when he falls into the pig pen": one smooth ballistic arc sampled every 2 frames, not straight segments.
# Horizontal speed is constant, height is a parabola (apex about 13 over the lists), the tumble eases 0 -> 180 deg.
# Roll pivots at the feet: at 180 he hangs head-down below them, so he lands head-first with his feet at 5.3.
F0 = fr(152) + 6; F1 = fr(169)
Y0, Y1, HUMP = SADDLE(1.7), 5.3, 7.4
def fly_at(g):
    u = min(1, max(0, (g - F0) / (F1 - F0)))
    x = STOP[0] + (PEN[0] + 1 - STOP[0]) * u; z = STOP[1] + (PEN[1] - STOP[1]) * u
    y = Y0 * (1 - u) + Y1 * u + 4 * HUMP * u * (1 - u)
    roll = 180 * (u * u * (3 - 2 * u))
    return x, z, y, roll
def fly(cue):
    g0, d = fr(cue), D(cue)
    fs = sorted(set([max(F0, g0)] + list(range(max(F0, g0), min(F1, g0 + d) + 1, 2)) + [min(F1, g0 + d)]))
    if g0 + d < F0: fs = [F0]
    pts = [(f - g0,) + fly_at(f) for f in fs]
    return dict(path=[(f, x, z) for f, x, z, y, r in pts], lift=[(f, y) for f, x, z, y, r in pts], roll=[{"f": f, "v": r} for f, x, z, y, r in pts])
S("keptgoing", 152, "day", [thunder(*STOP, -96, "dizzy", clips=[("skidStop", -1)]), A("brunoshut", STOP[0], STOP[1], -96, "shocked", [(153, "scream"), (154, "hollowShock")], clips=[("armsUp", L(152, 153))], keepyaw=True, **fly(152)),
                            biscuit(*BACK, 90, "blank"), rider("theo", 2, "squeeze", item=BENT)],
  cam([STOP[0] - 3, 7.5, STOP[1]], [STOP[0] + 5, 5.0, 12.4], push=0.12, fov=60), touch=[["thunder", "brunoshut"], ["biscuit", "theo"], ["brunoshut", "biscuit"], ["brunoshut", "theo"]], crowds=RAIL("stunned", 231, -34, 0, 14), cine=DOF(0, 0.0008))
S("overhead", 155, "day", [biscuit(*BACK, 90, "hollowShock"), rider("theo", 0, "shocked", [(158, "hollowShock")], item=BENT, look=[0.0, -0.05]),
                           A("brunoshut", 0, 0, -96, "scream", clips=[("armsUp", -1)], keepyaw=True, **fly(155))],
  cam([BACK[0] - 1.0, 9.5, BACK[1] - 1.0], [BACK[0] + 5.0, 2.0, BACK[1] + 6.5], push=0.06, fov=64, hh=0.6), touch=[["biscuit", "theo"], ["brunoshut", "biscuit"], ["brunoshut", "theo"]], cine=DOF(0, 0.0006), pop=158)
S("fence", 160, "day", [A("brunoshut", 0, 0, -96, "scream", clips=[("armsUp", -1)], keepyaw=True, **fly(160))],
  cam([-36, 9, 2.4], [-27, 3.0, 11.5], push=0.1, fov=54, whip=-5), crowds=RAIL("stunned", 241, -36, -10, 12), cine=DOF(0, 0.0008))
S("pigpen", 163, "day", [A("brunoshut", 0, 0, -96, "scream", clips=[("armsUp", -1)], keepyaw=True, **fly(163)),
                         A("pig", -47.2, 3.6, 120, "neutralTalk", [(167, "shocked")]), A("pigspot", -40.6, -4.6, -60, "happyArcs", [(166, "surprised")]), A("piglet", -41.0, 4.6, -120, "happyArcs")],
  cam([-44, 2.5, 0], [-36, 5.5, 11], push=0.15, fov=48), cine=DOF([-44, 2, 0], 0.0012), pop=166)
S("splat", 169, "day", [A("brunomud", PEN[0] + 1, PEN[1], 90, "dizzy", [(170, "disgust")], clips=[("lieBack", -1)]),
                        A("pig", -47.2, 3.6, 120, "shocked"), A("pigspot", -40.6, -4.6, -60, "laugh"), A("piglet", -41.0, 4.6, -120, "happyArcs")],
  cam([PEN[0] + 1, 1.2, PEN[1]], [PEN[0] + 7, 4.5, PEN[1] + 7], push=0.12, fov=48, shake=IMPACT(0, 0.6)),
  vfx=[{"type": "burst", "pos": [PEN[0] + 1, 0.6, PEN[1]], "at": 0, "count": 40, "speed": 0.55, "spread": 0.9, "size": 0.45, "color": "#4a3018", "color2": "#6a4a2e", "life": 26}],
  setParams={"mudSplash": 1}, cine=DOF(0, 0.0014), pop=169)
S("silence", 170, "day", [biscuit(*BACK, 60, "blank"), rider("theo", 0, "blank", item=BENT)],
  cam([-10, 5, -14], [12, 13, 24], push=0.06, fov=44, hh=0), crowds=STANDS("stunned", 251) + RAIL("stunned", 253), touch=["biscuit", "theo"], cine=DOF([-10, 5, -14], 0.0004))

# ================================================================ 6. the king, the crowd (52-64): golden light from here
S("stoodup", 171, "gold", [king("blank", [(175, "surprised")], sit=False, clips=[("sit", -1), ("standUp", L(171, 175))])],
  cam([KING[0], 5.2 + RY, KING[1]], [KING[0] + 1.5, 3.4 + RY, KING[1] + 9.5], push=0.14, fov=44), crowds=STANDS("stunned", 261), lights=[FACEKEY(*KING, 120, y=RY)], cine=DOF(0, 0.0016))
S("softsword", 177, "gold", [king("starstruck", [(181, "bigHappy"), (185, "proud")], sit=False, clips=[("castUpBoth", L(177, 178))])],
  close_on(KING[0], KING[1], 8, dist=8.2, side=1.4, h=4.8 + RY, ty=4.9 + RY, push=0.12), crowds=STANDS("calm", 271), talk=[(0, L(177, 187))],
  lights=[FACEKEY(*KING, 140, y=RY)], cine=DOF(0, 0.0018), pop=181)
S("gentle", 187, "gold", [king("laugh", [(189, "bigHappy")], sit=False, clips=[("armsUp", 187)], talkStyle="shout")],
  close_on(KING[0], -18.2, 0, dist=10.0, side=2.4, h=5.0 + RY, ty=5.0 + RY, push=0.12, whip=-4), crowds=STANDS("cheer", 281), talk=[(0, L(187, 191))], pop=190)
TE = (-2.5, -9.9)   # Theo in front of the royal box for the ending
S("bathroom", 191, "gold", [theo("embarrassed", [(196, "sweatSmile"), (200, "awkward")], x=TE[0], z=TE[1], yaw=-10, item=BENT, clips=[("shrugOut", 193)])],
  close_on(*TE, -10, dist=7.0, side=1.0, push=0.12), lights=[FACEKEY(*TE, 120, c="#ffd8b0")], crowds=RAIL("calm", 291, -20, 16, 14), talk=[(L(191, 192), L(191, 203) - 6)], cine=DOF(0, 0.0022), pop=202)
d = D(203)
CARRY = [("farmer", 0.0, -1.6), ("squire", 0.0, 1.6)]
CARRYB = [("herald", 0.0, -2.2), ("trumpeter", 0.0, 2.2)]
def carriers(at, group, mood="cheer"):
    return [A(ch, at[0] + dx, at[1] + dz, 0, bg=(mood, 60), clips=[("armsUp", -1)]) for ch, dx, dz in group]
TC, BC = (-6.0, -2.0), (3.6, -2.4)
S("lifting", 203, "gold", carriers(TC, CARRY) + [theo("bigHappy", [(208, "laugh")], x=TC[0], z=TC[1], yaw=10, lift=[(0, 0), (12, 4.6)], item=BENT, clips=[("armsUp", L(203, 208))])],
  cam([TC[0], 6.0, TC[1]], [TC[0] + 2, 4.0, TC[1] + 11], push=0.18, fov=46, rise=1.0), crowds=RAIL("cheer", 301), touch=[["theo", c] for c, _, _ in CARRY] + [["farmer", "squire"]],
  lights=[FACEKEY(*TC, 120, y=4.6)], cine=DOF(0, 0.0012), pop=208)
S("shoulders", 212, "gold", carriers(TC, CARRY) + carriers(BC, CARRYB) + [theo("laugh", x=TC[0], z=TC[1], yaw=10, lift=4.6, item=BENT, clips=[("armsUp", -1)]),
                                                                           biscuit(BC[0], BC[1], -30, "starstruck", [(213, "bigHappy")], lift=4.4)],
  cam([-1, 6.5, -2], [-2, 12, 20], push=0.12, fov=46, whip=4), crowds=STANDS("cheer", 311) + RAIL("cheer", 313), touch=[["theo", c] for c, _, _ in CARRY] + [["biscuit", c] for c, _, _ in CARRYB] + [["farmer", "squire"], ["herald", "trumpeter"]],
  cine=DOF([-1, 6, -2], 0.0006), pop=214)

# ================================================================ 7. the real lance, the practice round (64-72)
KF = (-0.4, -13.4)   # the king at the front edge of the royal box, above Theo
S("lance", 215, "gold", [king("proud", [(218, "bigHappy")], sit=False, clips=[("handOver", L(215, 218))]).__or__({"pos": [KF[0], KF[1] - 1.0], "yaw": 0}),
                         theo("blank", [(221, "hollowShock")], x=TE[0], z=TE[1], yaw=0, item=LANCE("#6a2490"), clips=[("holdTiny", L(215, 219))])],
  ots(TE, (KF[0], KF[1] - 1.0), dist=3.2, h=5.4, ty=6.6, side=1.2), crowds=STANDS("cheer", 321), talk=[], cine=DOF([KF[0], 7.6, KF[1]], 0.0012), pop=222)
S("only", 223, "gold", [theo("shocked", [(224, "hollowShock"), (226, "scream")], x=TE[0], z=TE[1], yaw=-25, item=LANCE("#6a2490"), clips=[("holdTiny", -1)])],
  close_on(*TE, -25, dist=6.8, side=-2.2, h=5.0, push=0.12, whip=-4), lights=[FACEKEY(*TE, 130, c="#ffd8b0")], crowds=STANDS("calm", 331), cine=DOF(0, 0.0024), pop=225)
EAST = (30.0, 1.0)
S("practice", 227, "gold", [thunder(*EAST, -90, "grittedAngry"), rider("brunomud", 0, "fuming", [(228, "grittedAngry")], item=LANCE(), clips=[("couch", -1)]),
                            A("squire", EAST[0] - 7, EAST[1] - 4.0, -60, "smug", [(228, "grin")], clips=[("pointSide", 227)])],
  cam([EAST[0], 10.5, EAST[1]], [EAST[0] - 13, 5.0, 12.2], push=0.16, fov=48, whip=-4, shake=IMPACT(L(227, 228), 0.35)), crowds=STANDS("cheer", 341, west=False), touch=["thunder", "brunomud"],
  vfx=[{"type": "objects", "items": [{"kind": "sign", "pos": [EAST[0] - 8, 0, -10.0], "yaw": -20, "text": "ROUND 1", "len": 6}]}],
  lights=[FACEKEY(EAST[0], EAST[1], 140, y=SADDLE(1.7))], cine=DOF(0, 0.001), pop=228)
S("thatshow", 229, "gold", [theo("sweatSmile", [(233, "awkward"), (238, "nervous")], x=TE[0], z=TE[1], yaw=-20, item=LANCE("#6a2490"), clips=[("holdTiny", -1)]),
                            biscuit(TE[0] + 6.0, TE[1] - 0.3, 260, "happyArcs", [(236, "smug")])],
  cam([TE[0] + 1.6, 4.0, TE[1]], [TE[0] + 4.5, 4.4, TE[1] + 12], push=0.2, fov=44), lights=[FACEKEY(*TE, 120, c="#ffd8b0")], crowds=STANDS("calm", 351), cine=DOF(0, 0.0016))
S("entered", 240, "gold", [theo("hollowShock", [(241, "shocked")], x=TE[0], z=TE[1], yaw=-15, item=LANCE("#6a2490"), clips=[("holdTiny", -1)])],
  close_on(*TE, -15, dist=6.6, side=-2.2, h=5.0, push=0.12, whip=3), lights=[FACEKEY(*TE, 130, c="#ffd8b0")], crowds=STANDS("cheer", 361), cine=DOF(0, 0.0026), pop=241)

# ---------------------------------------------------------------- energy pass (zaiyh, 2026-12-05: "more zooms, shakes and pops,
# especially the first 2-3 seconds"). snap(): a 4-frame zoom-in on a word with a shake and a pop; every shot gets one.
POPS2 = ["pop_c", "pop_soft_in", "pop_b", "bell_pop", "pop_soft"]; _pi = [0]
def _keys_f(sh):
    d = sh["frames"] if "frames" in sh else D(sh["cue"])
    return [dict(k_, f=(k_["f"] if "f" in k_ else round(k_["u"] * d))) for k_ in sh["camera"]["keys"]], d
def _pos_at(keys, f):
    ks = [k_ for k_ in keys if k_["f"] >= 0] or keys
    if f <= ks[0]["f"]: return ks[0]["pos"]
    for a_, b_ in zip(ks, ks[1:]):
        if a_["f"] <= f <= b_["f"]:
            u = (f - a_["f"]) / max(1, b_["f"] - a_["f"]); return [a_["pos"][i] + (b_["pos"][i] - a_["pos"][i]) * u for i in range(3)]
    return ks[-1]["pos"]
SNAPPED = set()
def snap(name, word, amt=None, a=0.4, sound="pop", frames=4):
    sh = k.SHOT[name]; keys, d = _keys_f(sh); f = max(0, L(sh["cue"], word))
    if f >= d - 3: return
    t = keys[-1]["target"]; p = _pos_at(keys, f); pe = keys[-1]["pos"]
    near = math.dist(p, t) < 9.5; amt = amt if amt is not None else (0.13 if near else 0.24)
    cl = lambda q: [q[i] + (t[i] - q[i]) * amt for i in range(3)]
    if name in SNAPPED:   # a second snap: push on from where the first one left the camera
        pre = [k_ for k_ in keys if k_["f"] < f]; post_end = keys[-1]
        new = pre + [{"f": f, "pos": p, "target": t}, {"f": f + frames, "pos": cl(p), "target": t, "ease": "easeOutCubic"}, {"f": d, "pos": cl(post_end["pos"]), "target": t}]
    else:
        pre = [k_ for k_ in keys if k_["f"] < f]
        new = pre + [{"f": f, "pos": p, "target": t}, {"f": f + frames, "pos": cl(p), "target": t, "ease": "easeOutCubic"}, {"f": d, "pos": cl(pe), "target": t, "ease": "easeOutSine"}]
    sh["camera"]["keys"] = new; SNAPPED.add(name)
    if a: sh["camera"].setdefault("shake", []).extend(IMPACT(f, a))
    if sound:
        snd = POPS2[_pi[0] % len(POPS2)] if sound == "pop" else sound; _pi[0] += 1
        k.add_sfx(name, {"type": snd, "word": word})
def strongest(sh):
    """the longest word in the back two thirds of a shot: usually the one the line leans on"""
    i0 = sh["cue"]; i1 = CUES[CUES.index(i0) + 1] if CUES.index(i0) + 1 < len(CUES) else len(k.WT)
    ws = list(range(i0 + max(1, (i1 - i0) // 3), i1)) or [i0]
    return max(ws, key=lambda i: len(k.WT[i]["w"].strip(".,!?\"'")))

# the hook: rapid punches through the first three seconds
snap("hook", 1, a=0.55); snap("hook", 5, a=0.5, sound="pop_b")
k.SHOT["hook"]["camera"].setdefault("shake", []).extend(IMPACT(0, 0.6))
snap("1350", 8, amt=0.18, a=0.45, sound="transition")
snap("armour", 12, a=0.45); snap("armour", 14, a=0.5, sound="pop_c")
snap("noodle", 19, a=0.4, sound="bell_pop")
# every other shot: one snap on its strongest word (skipping shots that already punch or are wide establishing holds)
SKIP = {"hook", "1350", "armour", "noodle", "silence", "1350"}
for sh in list(k.shots):
    name = sh["id"].split("_", 1)[1]
    if name in SKIP or name in SNAPPED: continue
    snap(name, strongest(sh), a=0, sound=None)   # zaiyh: zoom yes, but fewer shakes and pops after the hook

# more sounds (user pack + story world): word-timed, kept under the voice
X = k.add_sfx
X("noodle", {"type": "whoosh_quick", "word": 16})
X("grabbed", {"type": "whoosh_quick", "word": 22}); X("bag", {"type": "click", "word": 29})
X("swimbag", {"type": "riser_burst", "word": 33, "lead": 2.31, "gain": -3}, {"type": "crowd_cheer", "word": 35, "dur": 3.4, "gain": -6})
X("cheered", {"type": "crowd_cheer", "word": 37, "dur": 1.6, "gain": -3})
X("bruno", {"type": "telescope_clang", "word": 50, "gain": -6}); X("bus", {"type": "horse_whinny", "word": 58, "gain": -5})
X("pony", {"type": "bell_pop", "word": 65}); X("flowers", {"type": "crunch", "word": 71, "gain": -3}, {"type": "crunch", "word": 73, "gain": -3})
X("naturally", {"type": "click", "word": 76})
X("slammed", {"type": "whoosh_quick", "word": 88}); X("shut", {"type": "telescope_clang", "at": 0, "gain": -1})
X("accepts", {"type": "crowd_cheer", "word": 98, "dur": 1.2, "gain": -4})
X("charged", {"type": "riser_burst", "word": 105, "lead": 2.31, "gain": -3}, {"type": "horse_gallop", "at": 0, "dur": "shot", "gain": -4})
X("didnt", {"type": "fahhh", "word": 106, "gain": -4});   # zaiyh's meme sound: the plan fails (Biscuit doesn't move) X("backwards", {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -5})
X("snacktable", {"type": "clock_tick", "at": 0, "dur": "shot", "gain": -5})
X("closer", {"type": "horse_gallop", "at": 0, "dur": "shot", "gain": -1}, {"type": "riser", "word": 139, "lead": 1.84, "gain": -4})
X("swung", {"type": "whoosh_air", "word": 127}, {"type": "horse_gallop", "at": 0, "dur": "shot", "gain": -3})
X("bent", {"type": "whoosh_quick", "word": 135}); X("boinked", {"type": "bell_pop", "word": 140})
X("stopped", {"type": "whoosh_short", "word": 147}); X("sneezed", {"type": "horse_whinny", "word": 151, "gain": -2})
X("keptgoing", {"type": "fahhh", "word": 153, "gain": -6});   # Bruno's "oh shoot" 
X("splat", {"type": "falling", "word": 169, "lead": 4.35, "gain": -2}, {"type": "splash", "at": 0, "gain": -3})   # zaiyh's falling whistle: starts as Bruno leaves the saddle, its thud lands on "Splat"
X("silence", {"type": "camera_shutter", "at": 0})
X("stoodup", {"type": "transition", "at": 0, "gain": -4}); X("gentle", {"type": "crowd_cheer", "word": 189, "dur": 2.0, "gain": -3})
X("lifting", {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -5}); X("shoulders", {"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4})
X("lance", {"type": "no_wait", "word": 222, "gain": -5}); X("practice", {"type": "telescope_clang", "word": 228, "gain": -7})   # zaiyh's pick: Theo gets the real lance, "no no no, wait wait wait" (replaces the Fahhh there)
X("entered", {"type": "riser", "word": 242, "lead": 1.84, "gain": -4})

# ---------------------------------------------------------------- the template's punches (sounds proper come at stage 6)
k.add_sfx("bus", {"type": "pop_c", "word": 60}); k.punch("boinked", 139, 0.45, "pop_b"); k.punch("practice", 228, 0.35, "pop_soft_in")
for n in ("only", "thatshow", "entered"): k.TOUCH.setdefault(k.SHOT[n]["id"], []).append(["theo", "set"])   # the lance tip near the canopy's box (clear in the frames)
for n in ("explain", "stoodup"): k.TOUCH.setdefault(k.SHOT[n]["id"], []).append(["king", "set"])   # sitting on the throne
k.write(audio="audio/knights.wav", names=["Theo", "Bruno", "Biscuit"])
