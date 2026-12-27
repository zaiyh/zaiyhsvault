"""Raffle: who stands where, what each body does, and the camera, for all 32 shots of shots.md, in plan studs (town.py).
Read by blockout.py (test frames in Blender) and export_luau.py (Studio). Angles in degrees; yaw 0 = east, 90 = north.
A(who, start, end=None, **pose): start/end = (x, y, z, yaw). Pose values are fixed, (first, last), or a list of (share of the shot, value): RA/LA = (up, out), BF = lean
forward, BT = turn, HU = head up, HT = head left, RL/LL = leg forward, sit = 1, gait = (kind, steps a second), face = name.
C(lens, aim, push, fov, roll, slide): push > 0 goes in, < 0 pulls out; slide = extra lens travel (x, y, z)."""
import math, os, re, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from town import T, R, STAGE, GATE, SQUARE_Z, KIT, gate_yaw, ground

SQ, TOP, RZ, KX = SQUARE_Z + 0.1, SQUARE_Z + 2.85, 21.3, KIT[0]
SIZE = {"Boy": 0.75, "Kid1": 0.7, "Kid2": 0.58, "School": 0.78, "Child": 0.68, "Small": 0.56, "Big": 0.76}
def A(who, start, end=None, **p): return dict(who=who, a=start, b=end or start, keys=start if isinstance(start, list) else None, pose=p, scale=SIZE.get(who, 1.0))
def C(lens, aim, push=0.12, fov=38, roll=0.0, slide=(0, 0, 0)): return dict(lens=lens, aim=aim, push=push, fov=fov, roll=roll, slide=slide)
def PR(name, a, b=None, rot=(0, 0, 0), rot2=None, on=None, **k): return dict(name=name, a=a, b=b or a, rot=rot, rot2=rot2 or rot, on=on, **k)   # rot = (yaw, pitch, roll); on = (actor, "R"/"L") hangs from that hand
def st(x, y, z=2.85): return tuple((STAGE @ np.array((x, y, z, 1.0)))[:3])                         # a point on the stage
_G = T(GATE[0], GATE[1], 14.0) @ R("Z", gate_yaw())
def g(x, y, z=0.0): return tuple((_G @ np.array((x, y, z, 1.0)))[:3])                              # a point at the hill gate: x right, y up the road
ROAD = 16.0                                                                                          # the road's bearing
def road(t, side=0.0):
    x, y = -70 + 60.5 * t, 40 + 17.3 * t; r = math.radians(ROAD); return (x + side * math.sin(r), y - side * math.cos(r), 14 + 14 * t + 0.3)
def P4(p, yaw): return (p[0], p[1], p[2], yaw)

S, GONE = [], (9,)                                        # GONE: numbers that joined the shot before them; the others keep theirs
def shot(sett, cam, actors, props=(), **k): S.append(dict(n=next(n for n in range(S[-1]["n"] + 1 if S else 1, 99) if n not in GONE), set=sett, cam=cam, actors=list(actors), props=list(props), **k))
def yaw_of(cam): return math.degrees(math.atan2(cam["aim"][1] - cam["lens"][1], cam["aim"][0] - cam["lens"][0]))
def P(cam, d, sx, z=None, rel=0):
    """A place in the picture: d studs in front of the first frame's lens, sx across it (-1 left edge, 1 right edge).
    rel 0 = facing the lens, + = turned to picture right, 180 = back to us. z None = standing on the ground there."""
    y = math.radians(yaw_of(cam)); hw = math.tan(math.radians(cam["fov"] / 2)) * 0.5625 * d * sx; x0, y0 = cam["lens"][0] + math.cos(y) * d + math.sin(y) * hw, cam["lens"][1] + math.sin(y) * d - math.cos(y) * hw
    if z is None: z = SQ if (-97 < x0 < -33 and 61 < y0 < 113) else (0.0 if x0 > 100 or y0 < 22 else ground(x0, y0) + 0.3)
    return (round(x0, 3), round(y0, 3), round(z, 3), round(yaw_of(cam) + 180 + rel, 2))
def crowd(cam, spots, look, umb=(), seed=0, z=None, **pose):
    """Neighbours in grey capes at (d, sx) places, looking at a point, each with its own small shift."""
    out, props = [], []
    for i, (d, sx) in enumerate(spots):
        x, y, z0, _ = P(cam, d, sx, z); yaw = math.degrees(math.atan2(look[1] - y, look[0] - x)); w = f"Town{i + 1}"; k = (i * 7 + seed) % 5
        out.append(A(w, (x, y, z0, yaw - 4 + k * 2), (x + 0.1 * (k - 2), y + 0.1, z0, yaw + 6 - k * 2), **{**dict(HT=(-8 + 4 * k, 10 - 5 * k), BT=(-3 + k, 4 - k), RA=((62, 0), (66, 0)) if i in umb else (6 + k, 5), LA=(8, 5), face="calm"), **pose}))
        if i in umb: props.append(PR("umbrella", (0, 0, 0), on=(w, "R"), upright=True))
    return out, props
STG = (-50, 82)
BOARD = [PR("numbers", st(-2.5, 1.6), rot=(246, 0, 0), swing=("cards", 5)), PR("drum", st(2.9, 1.2), rot=(246, 0, 0), spin=("drum", 200))]
def man(x0, x1, **p): return A("RaffleMan", P4(st(x0, -0.6), 156 + (38 if x1 > x0 else -38)), P4(st(x1, -0.6), 156), **p)
def bag(cam, d, sx, z=None): x, y, z0, w = P(cam, d, sx, z); return [PR("sandbags", (x, y, z0), rot=(w, 0, 0))]

# ---- the square, grey raffle morning
c = C((-72.6, 92.2, 19.0), (-50, 82.0, 21.9), 0.14, 40); cr, pr = crowd(c, [(12.0, -1.02), (12.5, 1.22), (15.5, -0.12), (16.0, 0.62), (17.5, -0.95), (18.0, 0.95)], STG, umb=(1,))
b0, b1 = P(c, 9.6, 0.02, None, 170), P(c, 9.5, 0.02, SQ + 0.35, 170)
shot("square", c, [A("Boy", b0, b1, RA=((160, -10), (164, -10)), LA=(14, 8), HU=[(0, 14), (0.35, 14), (0.65, -4), (1, -4)], HT=[(0, 2), (0.35, 2), (0.65, -24), (1, -24)], RL=(-6, 2), LL=(6, -2), face="scared"), A("Mum", P(c, 10.6, -1.06, None, 175), None, HT=(-6, 8), face="hopeful"), man(1.2, 0.1, RA=((150, 12), (165, 12)), LA=((20, 20), (50, 30)), gait=("walk", 0.9), face="show")] + cr, BOARD + pr + [PR("card", (0, 0, 0), on=("Boy", "R"), stand=True), PR("ball", (0, 0, 0), on=("RaffleMan", "R"))])
c = C((-71.0, 91.3, 19.15), (-66.0, 89.1, 19.35), 0.25, 38, 1.5); cr, pr = crowd(c, [(12, -0.95), (13, 0.95), (16, 0.7)], STG, umb=(1,), seed=2); h = P(c, 4.4, 0.0, 17.75)[:3]
shot("square", c, [man(0.6, 0.3, RA=((60, 8), (150, 10)), BF=(0, 14), face="show")] + cr, BOARD + pr + [PR("hand", h, (h[0], h[1], h[2] + 0.05), rot=("lens", 0), pose=("hold", "hold"), thumb=(0, 40), card=True, cuff=True)])
c = C((-66.0, 86.0, 18.75), (-70.2, 91.0, 18.9), 0.18, 36); cr, pr = crowd(c, [(10, -0.9), (12, -0.35), (13, 0.55), (15, -0.7), (16, 0.2)], (-70, 88), umb=(1, 3), seed=1); h = P(c, 5.0, -0.12, 17.35)[:3]
shot("square", c, [A("Boy", [(0, P(c, 6.4, -0.08, None, -34)), (0.2, P(c, 6.4, -0.08, None, 34)), (0.36, P(c, 6.3, -0.06, None, 20)), (1, P(c, 6.2, -0.04, None, 8))], HT=[(0, -22), (0.2, 26), (0.34, 26), (0.55, 4), (1, -4)], HU=[(0, 0), (0.22, 0), (0.36, 24), (0.5, 20), (0.62, -8), (1, -12)], RA=((66, -26), (74, -34)), LA=((40, -18), (66, -34)), BF=[(0, 0), (0.5, 2), (0.7, 10), (1, 12)], face="scared"),
     A("Mum", P(c, 7.6, 0.98, None, 150), P(c, 7.6, 0.98, SQ + 0.3, 150), RA=(12, 8), LA=(20, 6), HU=(4, 14), HT=(0, 12), face="hopeful")] + cr, pr + [PR("hand", h, (h[0], h[1], h[2] + 0.62), rot=("lens", -22), pose=[(0, "hold"), (0.55, "hold"), (0.8, "fist")], card=True, sink=[(0, 0), (0.55, 0.0), (0.8, 0.3), (1, 0.45)], size=[(0, 1.0), (0.55, 1.0), (0.78, 0.55), (0.9, 0.35), (1, 0.05)], cuff=True)])
c = C((-75.2, 106.4, 19.1), (-60.6, 100.7, 18.6), 0.12, 38); cr, pr = crowd(c, [(18, -0.9), (20, -0.45), (21, 0.05), (24, 0.35), (19, 0.98)], STG, umb=(0, 3), seed=3)
shot("square", c, [A("Mum", [(0, P(c, 16.6, -0.30, None, -58)), (0.3, P(c, 16.2, -0.34, None, -58)), (1, P(c, 16.2, -0.32, None, -30))], RA=[(0, (66, 4)), (0.35, (66, 4)), (0.5, (12, 6)), (1, (8, 6))], LA=(8, 8), HU=2, face=("hopeful", "unsure")), A("Boy", [(0, P(c, 14.8, 0.14, None, 16)), (0.68, P(c, 14.8, 0.14, None, 16)), (0.86, P(c, 14.8, 0.14, None, 30)), (1, P(c, 14.8, 0.14, None, 30))], RA=(58, -22), LA=(12, 6), HT=[(0, 0), (0.7, 0), (0.86, 14), (1, 14)], HU=(4, 8), face=("scared", "stunned")),
     A("Town9", [(0, P(c, 16.8, -0.84, None, 60)), (0.25, P(c, 16.8, -0.84, None, 60)), (0.55, P(c, 17.2, -0.92, None, -120)), (1, P(c, 17.2, -0.96, None, -120))], RA=(8, 5), LA=(8, 5), HU=[(0, 0), (0.15, -14), (0.3, 0)], face="calm"), A("School", [(0, P(c, 15.0, 1.1, None, -78)), (0.38, P(c, 14.6, 0.58, None, -74)), (1, P(c, 14.6, 0.57, None, -70))], BF=[(0, 2), (0.4, 14), (0.65, 14), (0.8, 4)], RA=[(0, (10, 4)), (0.4, (70, -10)), (0.65, (70, -10)), (0.8, (20, 6))], LA=(8, 6), HT=[(0, 0), (0.65, 0), (0.8, 40), (1, 40)], face="sly")] + cr, pr + bag(c, 10.5, -0.92))

# ---- the hill, bright day
c = C(g(-3.4, -10.0, 2.6), g(-1.0, 30, 10.0), 0.14, 40)
def rd(d, sx, rel=180): return P(c, d, sx, None, rel)
shot("hill", c, [A("Win1", rd(27, 0.10), rd(29, 0.08), gait=("walk", 0.9), LA=(4, 6), face="solemn"), A("Win2", rd(24, 0.42), rd(26, 0.38), gait=("walk", 0.9), LA=(4, 6), face="solemn"), A("Big", rd(18.5, 0.52), rd(20.3, 0.46), gait=("walk", 1.0), LA=(4, 6), face="solemn"),
     A("Small", [(0, rd(13.0, 0.06, 120)), (0.14, rd(13.1, 0.06, 8)), (0.48, rd(14.0, 0.08, 8)), (0.66, rd(14.4, 0.10, 175)), (1, rd(15.6, 0.14, 180))], gait=("walk", 1.0), RA=(4, 6), LA=[(0, (10, 10)), (0.45, (20, 16)), (0.55, (80, 20)), (1, (70, 10))], face="worried")],
     [PR("gate", g(0, 0), rot=(gate_yaw(), 0, 0), leaf=(-98, -96))] + [PR("suitcase", (0, 0, 0), on=(w, "R")) for w in ("Win1", "Win2", "Big", "Small")])
c = C(g(3.9, -11.8, 3.0), g(0.95, 0.0, 3.6), 0.12, 38)
shot("hill", c, [A("Child", [(0, P4(g(-0.9, -3.6), 0)), (0.3, P4(g(0.35, -1.35), -42)), (0.72, P4(g(0.35, -1.35), -42)), (0.92, P4(g(0.5, -2.0), 190)), (1, P4(g(0.5, -2.4), 196))], RA=[(0, (30, 6)), (0.3, (88, -14)), (0.72, (88, -14)), (0.85, (10, 6))], LA=[(0, (50, 6)), (0.3, (86, 52)), (0.72, (86, 52)), (0.85, (10, 6))], HT=[(0, 0), (0.35, 12), (0.7, 12), (0.85, 0)], HU=(6, 4), face="worried")], [PR("gate", g(0, 0), rot=(gate_yaw(), 0, 0), leaf=[(0, -50), (0.15, 0), (0.22, -2), (0.3, 0)])])

# ---- back in the square: Mum, the basket, the scream
c = C((-81.6, 98.0, 19.0), (-69.8, 91.4, 18.8), 0.12, 38); cr, pr = crowd(c, [(17, -0.75), (18, 0.45), (20, 0.0), (22, 0.8), (14, 1.12)], STG, umb=(3,), seed=1)
shot("square", c, [A("Mum", [(0, P(c, 13.6, -0.30, None, 24)), (0.34, P(c, 13.6, -0.30, None, 24)), (0.6, P(c, 13.6, -0.28, SQ, -20)), (0.75, P(c, 13.6, -0.28, SQ + 0.35, 60)), (1, P(c, 13.6, -0.28, SQ + 0.35, 66))], LA=[(0, (22, -4)), (0.12, (34, -10)), (0.3, (10, 10)), (1, (10, 10))], RA=[(0, (8, 10)), (0.32, (22, -4)), (0.45, (34, -10)), (0.62, (10, 10)), (1, (10, 10))], HU=[(0, -16), (0.55, -16), (0.75, 12), (1, 12)], face="hopeful"), A("Boy", P(c, 11.8, 0.55, None, -14), P(c, 11.9, 0.60, None, 10), RA=(50, -24), LA=(40, -20), HT=(-4, -14), HU=2, face="set")] + cr, BOARD + pr)
# s8, s9 joined (zaiyh 2026-12-26): his hand past Mum's pocket, over her basket, open, gone
c = C((-65.8, 88.8, 19.6), (-70.0, 85.8, 19.9), 0.20, 38, 1.5); cr, pr = crowd(c, [(11, -0.35), (12.5, 0.1), (13, 0.9)], (-70, 88), umb=(1,), seed=3); bk = P(c, 5.6, -0.30, 19.75)[:3]; q1, q2, q3 = P(c, 4.8, -0.16, 19.2)[:3], P(c, 5.4, 0.20, 19.5)[:3], P(c, 5.6, 0.46, 19.35)[:3]; h0, h1, h2 = P(c, 4.6, -1.35, 19.9)[:3], P(c, 4.9, -0.40, 20.35)[:3], P(c, 4.6, -1.8, 19.8)[:3]; k0, k1 = P(c, 4.6, -1.05, 20.0)[:3], P(c, 4.95, -0.20, 20.3)[:3]
shot("square", c, [A("Mum", P(c, 8.6, -0.98, None, 120), P(c, 8.6, -1.06, None, 165), RA=(14, 10), LA=(14, 10), HU=8, face="hopeful"), A("Pike", [(0, P(c, 7.6, 0.36, None, -96)), (0.5, P(c, 7.6, 0.36, None, -84)), (0.64, P(c, 7.6, 0.30, None, -24)), (1, P(c, 7.4, 0.26, None, -8))], LA=(74, 2), RA=[(0, (20, 16)), (0.62, (30, 10)), (0.78, (60, -20)), (1, (70, -10))], BF=[(0, 0), (0.62, 10), (0.78, 14), (1, 6)], HU=[(0, 0), (0.62, -16), (1, -12)], face=[(0, "cross"), (0.62, "puzzled")]), A("Kid1", P(c, 9.0, 0.98, None, -40), None, RA=(70, 0), LA=(20, 6), face="calm")] + cr,
     pr + [PR("basket", bk, bk, rot=(210, -12, 0), rot2=(218, -9, 0)), PR("hand", [(0, h0), (0.26, h1), (0.40, h1), (0.60, h2)], None, rot=("lens", -80), pose=[(0, "hold"), (0.31, "open")], cuff=True), PR("card", [(0, k0), (0.26, k1), (0.33, k1), (0.45, q1), (0.78, q1), (0.90, q2), (1, q3)], None, rot=("lens", 8), rot2=("lens", -6))])
c = C((-67.2, 89.9, 20.3), (-70.4, 85.4, 20.65), 0.22, 34, 1.5); cr, pr = crowd(c, [(11, -0.8), (12, 0.75), (14, -0.2)], (-69, 87), umb=(2,), seed=0)
shot("square", c, [A("Pike", P(c, 6.6, -0.10, None, 6), P(c, 6.8, -0.12, None, 10), BF=[(0, 8), (0.25, -4), (1, -6)], HU=[(0, -10), (0.25, 5), (1, 7)], RA=((40, 10), (60, 20)), LA=((80, 6), (120, 18)), face=[(0, "stunned"), (0.24, "scream")])] + cr, pr + [PR("card", [(0, P(c, 5.6, 0.35, 19.5)[:3]), (0.35, P(c, 5.8, 0.56, 20.3)[:3]), (1, P(c, 5.9, 0.54, 20.35)[:3])], None, rot=("lens", 14), rot2=("lens", -10))])
c = C((-67.0, 92.0, 19.4), (-70.6, 85.4, 19.4), -0.13, 38); cr, _ = crowd(c, [(11.5, -0.85), (12, 0.8), (14, -0.35), (14.5, 0.35), (17, 0.0)], (-70, 86), seed=1, RA=((64, -18), (74, -8)), LA=((64, -18), (74, -8)))
shot("square", c, [A("Pike", P(c, 8.8, 0.0, None, 0), P(c, 8.8, 0.02, None, 6), BF=[(0, 4), (0.35, 14), (1, 14)], RA=((40, 24), (56, 4)), LA=((40, 24), (56, 4)), HU=-6, BT=(-6, 8), face="tears"), A("Kid1", P(c, 6.9, -0.95, None, 40), P(c, 7.3, -0.52, None, 26), BF=(0, 4), RA=(20, 10), LA=(50, -10), HT=(0, -6), HU=(6, 10), face="cry"), A("Kid2", P(c, 6.7, 0.98, None, -40), P(c, 7.1, 0.52, None, -26), RA=(50, -10), LA=(20, 10), HT=(0, 6), HU=(6, 10), face="cry")] + cr, [PR("card", P(c, 6.7, 0.10, 17.7)[:3], None, rot=("lens", 10))])
c = C((-44.5, 69.4, 20.0), (-35.4, 50.6, 23.0), 0.10, 38)
shot("square", c, [A("Mum", P(c, 5.6, 1.12, None, 214), P(c, 5.9, 1.06, None, 214), RA=(14, 0), LA=(14, 0), HU=(0, 12), HT=(0, 8), face="unsure"), A("Pike", [(0, P4(road(0.552), 60)), (0.25, P4(road(0.555), 150)), (0.76, P4(road(0.555), 150)), (1, P4(road(0.56), 30))], RA=[(0, (6, 6)), (0.3, (6, 6)), (0.42, (78, 22)), (0.78, (78, 22)), (1, (10, 6))], LA=(6, 6), HU=-4, face="flat"), A("Kid1", P4(road(0.625, -0.8), 16), P4(road(0.655, -0.8), 16), gait=("walk", 1.0), RA=(4, 6), LA=(4, 6), face="calm"), A("Kid2", P4(road(0.60, 1.0), 16), P4(road(0.625, 1.0), 16), gait=("walk", 1.1), RA=(4, 6), LA=(4, 6), face="calm")],
     [PR("suitcase", (0, 0, 0), on=("Pike", "L")), PR("suitcase", (0, 0, 0), on=("Kid1", "R"))])
c = C((-60.4, 88.0, 20.6), (-64.0, 92.4, 20.3), 0.16, 36); cr, pr = crowd(c, [(15, -0.7), (17, 0.1), (19, 0.6), (21, -0.3)], (-90, 100), umb=(0, 2), seed=2, gait=("walk", 0.8))
shot("square", c, [A("Mum", [(0, P(c, 7.6, -0.14, None, -70)), (0.3, P(c, 7.6, -0.12, None, 6)), (1, P(c, 7.5, -0.10, None, 12))], BF=[(0, 0), (0.3, 8), (1, 10)], RA=[(0, (10, 6)), (0.45, (20, 4)), (0.62, (80, -34)), (1, (84, -36))], LA=(10, 8), HU=[(0, 0), (0.3, -8), (1, -10)], face="smile_talk"), A("Boy", P(c, 5.1, 0.88, None, 162), None, RA=(6, 5), LA=(6, 5), HU=18, HT=8, face="unsure")] + cr, pr)
c = C((-79.0, 90.4, 19.1), (-70.4, 92.0, 18.9), 0.0, 38, 0, slide=(-1.9, -0.35, 0))
shot("square", c, [A("Mum", P(c, 11.4, -0.36, None, 8), P(c, 8.9, -0.40, None, 8), gait=("walk", 1.3), RA=(8, 6), LA=(34, 14), HU=2, face="wistful"), A("Boy", P(c, 10.6, 0.58, None, 4), P(c, 8.1, 0.58, None, 4), gait=("walk", 1.6), RA=(50, 14), LA=(10, 6), BT=[(0, 0), (0.6, 0), (1, 16)], HT=[(0, 6), (0.6, 6), (1, 50)], face="puzzled")])
c = C((-60.6, 69.0, 19.4), (-55.6, 69.2, 19.35), 0.10, 34)
shot("square", c, [A("Boy", P(c, 6.0, -0.02, None, -8), P(c, 6.0, 0.0, None, 10), HU=[(0, 16), (0.45, 16), (0.8, 4), (1, 4)], HT=[(0, -20), (0.45, -20), (0.85, 30), (1, 32)], BF=(3, -2), RA=(10, 5), LA=(6, 5), face=[(0, "puzzled"), (0.55, "worried")]), A("Mum", P(c, 5.8, -2.55, None, 170), P(c, 5.8, -2.6, None, 170), RA=(8, 6), LA=(6, 6), face="wistful")])

# ---- River Street, grey afternoon
c = C((24.5, 24.8, 4.0), (0.0, 2.6, 6.2), 0.14, 44)
shot("street", c, [A("Mum", [(0, P(c, 15.0, 0.22, 0, 172)), (0.45, P(c, 17.4, 0.24, 0, 176)), (0.75, P(c, 18.0, 0.26, 0, 30)), (1, P(c, 18.0, 0.26, 0, 24))], RA=(8, 6), LA=[(0, (8, 6)), (0.5, (10, 8)), (0.8, (60, 24)), (1, (60, 24))], gait=("walk", 1.1), HU=2, face="proud"), A("Boy", P(c, 12.6, 0.62, 0, 184), P(c, 15.0, 0.56, 0, 184), gait=("walk", 1.4), RA=(6, 5), LA=(6, 5), HU=(-6, 8), face="unsure")], [PR("board", P(c, 17.5, -0.52, 0)[:3], rot=(yaw_of(c) - 90 + 12, 0, 0), swing=("plate", 9))])
c = C((21.6, 6.8, 4.9), (13.6, 0.4, 5.0), 0.09, 38); bd = P(c, 10.8, 0.10, 0)[:3]
shot("street", c, [A("Mum", P(c, 11.4, -1.10, 0, 62), P(c, 11.3, -0.86, 0, 62), RA=(8, 6), LA=[(0, (60, 0)), (0.28, (96, 6)), (0.42, (80, 4)), (1, (92, 6))], BF=(0, 6), HT=(0, 6), HU=2, face="proud")], [PR("board", bd, rot=(yaw_of(c) + 90 + 6, 0, 0), swing=("plate", 7), back=True)])
c = C((13.4, -11.9, 3.7), (0.0, -13.9, 3.35), 0.12, 38)
shot("street", c, [A("Mum", [(0, P(c, 13.4, 0.22, 0, 60)), (0.35, P(c, 13.4, 0.20, 0, 14)), (1, P(c, 13.4, 0.20, 0, 10))], RA=[(0, (30, -20)), (0.45, (86, 58)), (1, (86, 62))], LA=(10, 10), face="proud"), A("Boy", P(c, 10.8, 0.78, 0, -30), P(c, 10.6, 0.84, 0, -26), RA=(8, 6), LA=(8, 6), HT=(-10, -14), HU=2, face="unsure")], [PR("box", P(c, 15.6, 0.92, 0.5)[:3], rot=(yaw_of(c) - 90, 0, 0))])

# ---- the kitchen at night. water = its height above the floor (first, last); table = where the table stands for this shot
c = C((KX - 1.0, 7.5, 4.0), (KX + 0.15, -8, 3.4), 0.22, 52, 1.5)
shot("kitchen", c, [A("Boy", P(c, 13.6, 0.22, 0, 40), P(c, 10.4, 0.10, 0, 32), gait=("walk", 1.6), BF=(0, -10), RA=((40, 8), (60, 24)), LA=((40, 8), (56, 24)), HT=(14, 4), face="scared")], [PR("box", (KX - 6.4, -4.4, 0), rot=(12, 0, 0))], water=(None, None), outside=(1.0, 2.3), table=(3.9, 1.9))
c = C((KX - 3.4, -4.7, 0.95), (KX + 1.95, -8.0, 0.9), 0.20, 42, 1.5)
shot("kitchen", c, [A("Boy", P(c, 6.6, 0.30, 0, 20), P(c, 7.4, 0.95, 0, 20), gait=("walk", 1.6), RA=(150, 20), LA=(150, 20), face="scared")], [PR("slipper", P(c, 5.2, -0.1, 0.05)[:3], P(c, 3.0, 0.40, 0.24)[:3], rot=(30, 0, 0), rot2=(75, 0, 6)), PR("mat", (KX + 1.95, -6.9, 0.1), rot=(0, 0, 0), rot2=(6, 12, 0))], water=(0.05, 0.26), outside=(2.2, 2.3), table=(3.0, 4.6))
c = C((KX + 2.7, -4.4, 1.6), (KX + 2.6, 8.0, 2.9), -0.22, 54, 1.5)
shot("kitchen", c, [A("Boy", [(0, P(c, 5.0, 0.05, 0, 0)), (0.4, P(c, 7.0, -0.10, 0, 4)), (0.62, P(c, 7.7, -0.12, 2.0, 4)), (1, P(c, 7.7, -0.12, 2.0, 0))], gait=("walk", 1.8), RA=((30, 20), (50, 40)), LA=((30, 20), (50, 40)), face="stunned"), A("Mum", (KX + 3.9, 11.6, 0, -90), (KX + 3.8, 7.6, 0, -92), gait=("walk", 1.7), RA=(74, 0), LA=(30, 26), BF=6, face="set")], [PR("chair", P(c, 7.7, -0.12, 0)[:3], rot=(0, 0, 0)), PR("box", (KX + 7.0, 1.8, 0.4), (KX + 6.0, 1.0, 0.5), rot=(12, 0, 0), rot2=(50, 0, 4)), PR("slipper", (KX + 1.3, -1.6, 0.42), (KX + 2.0, -1.0, 0.45), rot=(75, 0, 0)), PR("torch", (0, 0, 0), on=("Mum", "R"), beam=True)], water=(0.4, 0.5), outside=(2.4, 2.4), table=(-1.0, 1.0))
c = C((KX + 2.9, 7.6, 3.9), (KX + 1.0, -2.4, 4.2), 0.22, 48, 1.5)
def back(d, sx, up=2.3): x, y, _, w = P(c, d + 1.05, sx, 0, 0); return (x, y, up, w)
shot("kitchen", c, [A("Mum", P(c, 11.6, 0.0, 0), P(c, 8.8, -0.02, 0), gait=("walk", 1.7), RA=(-24, 18), LA=(-24, 18), BF=12, HU=8, face="set"), A("Boy", back(11.6, 0.0), back(8.8, -0.02, 2.35), RA=(92, 8), LA=(92, 8), RL=56, LL=56, BF=8, HU=4, HT=(0, 14), face="scared")], [PR("chair", (KX + 4.6, -3.4, 0.6), rot=(190, 20, 0), rot2=(210, 80, 0)), PR("torch", (0, 0, 0), on=("Boy", "R"), beam=True, turn=-38), PR("slipper", P(c, 6.2, 0.75, 1.45)[:3], P(c, 5.6, 0.62, 1.5)[:3], rot=(20, 0, 0))], water=(1.4, 1.5), outside=(2.6, 2.6), table=(-0.6, 0.4))

# ---- the roof. The flood stands at 14
def seat(x, yaw=90): return (x, 0.35, RZ, yaw)
SIT = dict(sit=1, RL=52, LL=52)
TELLER = (-13.2, 1.6, RZ - 0.4)                                 # the neighbour who tells them (s24, s27): a step down the street slope, clear of the chimneys
def neighbours(seed=0, arms=None):
    o = []
    for i, x in enumerate((-13.2, -17.6, -31.0, -35.0, -50.0, -62.4)):
        k = (i + seed) % 4; o.append(A(f"Town{i + 1}", (x, 0.35, RZ + (0.8, 0.8, 1.5, 1.5, .3, -.7)[i], 90 + 12 * (k - 1)), None, sit=1, RL=52, LL=52, RA=(34 + 8 * k, -6), LA=(30, -6), HT=(-10 + 6 * k, 12 - 5 * k), BF=(2, 8), blanket=1, face="calm"))
    if arms:                                                    # one of them does something of his own; yaw turns his whole body
        q = dict(arms[1]); a = o[arms[0]]; a["a"] = a["b"] = (*q.pop("at", a["a"][:3]), q.pop("yaw", a["a"][3])); a["pose"].update(q)
    return o
shot("roofnight", C((13.0, 1.9, 23.9), (-6.0, 2.4, 21.6), 0.20, 44, 1.5), [A("Boy", [(0, (0.0, 2.7, 17.4, 30)), (0.35, (-0.2, 2.2, 18.8, 30)), (0.7, (-0.8, 1.6, 19.8, 24)), (1, (-1.0, 1.4, 19.9, 20))], BF=[(0, 10), (0.4, 40), (0.75, 70), (1, 74)], RL=(0, -60), LL=(0, -60), RA=((150, 10), (165, 10)), LA=((130, 10), (150, 10)), HU=(10, 40), face="scared"), A("Mum", [(0, (0.2, 3.4, 13.4, 60)), (0.6, (0.2, 3.3, 14.2, 50)), (1, (0.2, 3.2, 15.2, 30))], RA=(158, 6), LA=(158, 6), HU=20, face="set")]
     + [A(f"Town{i + 1}", (x, 2.6, 16.4, 60), (x, 2.4, 17.6, 40), RA=(150, 16), LA=(60, 20), face="calm") for i, x in enumerate((-16, -32, -48))], [PR("torch", (0, 0, 0), on=(f"Town{i + 1}", "R"), beam=True) for i in range(3)], flood=True)
shot("roof", C((11.4, 5.4, 24.1), (-9.0, -0.9, 22.4), -0.20, 44, 1.5), [A("Mum", (-1.6, 0.35, RZ + 1.3, 56), (-1.6, 0.35, RZ, 66), sit=1, RL=(30, 52), LL=(30, 52), RA=((40, 20), (30, 4)), LA=((40, 20), (30, 4)), HT=(-10, 46), face="unsure"), A("Boy", seat(1.7, 72), None, RA=(26, 0), LA=(26, 0), HT=(14, 0), BF=(12, 4), blanket=1, face="stunned", **SIT)] + neighbours(1, (0, dict(at=TELLER, yaw=20, RA=(52, 20), HT=(0, -24), face="tired_talk"))), [PR("kettle", (-20.0, 0.6, 24.6), (-23.4, 0.6, 24.8), rot=(0, 0, 0)), PR("floatdoor", (-14, 15, 14.1), (-10, 14, 14.1), rot=(20, 0, 0))], flood=True, older=True)
shot("roof", C((19.5, 7.0, 15.7), (6.0, -5.3, 15.3), 0.12, 42), [], [PR("chair", [(0, (9.6, -5.9, 12.0)), (0.36, (7.4, -6.9, 12.1)), (0.5, (7.8, -7.0, 12.1)), (1, (7.6, -7.1, 12.05))], None, rot=(205, 24, 10), rot2=(196, 14, -8)), PR("floatdoor", (-6, -24, 14.1), (-3, -23.6, 14.1), rot=(50, 0, 0))], flood=True, older=True)
shot("roof", C((3.4, 9.9, 24.2), (-0.75, 0.3, 23.8), 0.09, 40), [A("Mum", seat(-1.5, 82), None, RA=((30, 0), (40, 34)), LA=((26, 0), (40, -10)), BT=(-8, 6), BF=(0, 5), HU=-3, HT=[(0, 40), (0.3, 40), (0.6, 8), (1, 8)], blanket=1, face=[(0, "unsure"), (0.4, "stunned")], **SIT), A("Boy", seat(1.2, 96), seat(0.8, 100), RA=(28, 0), LA=(28, 0), HT=(18, 30), HU=(10, 18), blanket=1, face="stunned", **SIT)] + neighbours(2), [], flood=True, older=True)
shot("roof", C((-23.4, 6.4, 24.5), (-13.2, 3.1, 23.5), 0.13, 44), [A("Mum", seat(-1.7, 100), seat(-1.7, 84), RA=(28, 2), LA=(28, 4), HT=[(0, 30), (0.4, 0), (1, 0)], blanket=1, face="stunned", **SIT), A("Boy", seat(1.7, 92), seat(1.7, 74), RA=(28, 2), LA=(28, 2), HT=[(0, 24), (0.45, 6), (1, 0)], BT=(6, -10), blanket=1, face="worried", **SIT)] + neighbours(3, (0, dict(at=TELLER, yaw=104, LA=(28, 4), RA=[(0, (50, 20)), (0.2, (100, 48)), (1, (102, 50))], BT=[(0, 12), (0.2, 2), (1, 0)], HU=4, face="tired_talk"))), [], flood=True, older=True)
c = C(g(2.6, -12.2, 3.2), g(0.6, 0.5, 3.7), 0.12, 38)
shot("flooded hill", c, [A("Kid1", [(0, P4(g(0.45, 1.25, 0.2), 206)), (0.45, P4(g(0.45, 1.0, 0.2), 204)), (1, P4(g(0.45, 1.0, 0.2), 204))], RA=(88, 6), LA=(88, 6), BF=[(0, 0), (0.4, 0), (0.55, 10), (1, 10)], HU=(2, -10), pyjamas=1, face="curious"), A("Kid2", [(0, P4(g(-1.25, 1.2, 0.2), 206)), (0.12, P4(g(-1.25, 1.0, 1.2), 206)), (1, P4(g(-1.25, 1.0, 1.2), 206))], RA=(92, 6), LA=[(0, (92, 6)), (0.78, (92, 6)), (0.9, (62, 6)), (1, (62, 6))], HU=[(0, 0), (0.75, 0), (0.9, -14), (1, -14)], pyjamas=1, face="curious"), A("PikeHome", P4(g(-1.2, 5.2, 1.1), 206), P4(g(-1.1, 4.0, 0.8), 204), gait=("walk", 0.8), LA=(64, -4), RA=(10, 6), HU=-6, face="polite")], [PR("mug", (0, 0, 0), on=("PikeHome", "L"), upright=True), PR("gate", g(0, 0), rot=(gate_yaw(), 0, 0), leaf=[(0, 0), (0.3, 1.5), (0.5, -1), (0.7, 1.5), (1, 0)])], flood=True)
shot("flooded hill", C((4.4, 36.0, 43.2), (0.1, 45.4, 43.3), 0.22, 38), [A("PikeHome", (-0.3, 46.9, 39, -80), (-0.2, 45.9, 39, -72), gait=("walk", 0.8), RA=[(0, (150, 6)), (0.25, (158, 34)), (0.45, (152, 0)), (0.7, (158, 34)), (1, (152, 4))], LA=(64, -4), BT=(-8, 8), HU=(0, -4), face="cheerful")], [PR("mug", (0, 0, 0), on=("PikeHome", "L"), upright=True), PR("basket", (4.1, 44.1, 43.55), rot=(20, 0, 0))], flood=True)
shot("roof", C((0.0, -16.2, 24.5), (0.0, 20, 28.4), 0.14, 34), [A("Mum", seat(-1.45), None, LA=(20, 6), RA=[(0, (30, 6)), (0.45, (30, 6)), (1, (150, 4))], HU=6, face="polite", **SIT), A("Boy", seat(1.35), None, RA=(20, 6), LA=(20, 6), HT=(30, 66), BF=(0, 12), blanket=1, face="unsure", **SIT), A("PikeHome", (0, 45.4, 39, -90), None, RA=((130, 10), (160, 40)), LA=(60, 4), BT=(-6, 8), face="cheerful")], [], flood=True)
shot("roof", C((9.4, 12.4, 24.6), (-0.4, 0.4, 23.2), 0.12, 38), [A("Mum", seat(-1.9, 74), None, BF=(6, -6), RA=[(0, (140, 24)), (0.3, (146, 40)), (0.6, (140, 20)), (1, (146, 38))], LA=(24, 4), HU=6, face="polite", **SIT), A("Boy", [(0, (2.0, 0.35, RZ, 74)), (0.33, (2.0, 0.35, RZ + 0.55, 74)), (0.55, (2.0, 0.35, RZ + 0.5, 74)), (0.72, (2.0, 0.35, RZ, 74)), (1, (2.0, 0.35, RZ, 74))], sit=1, RL=[(0, 52), (0.33, 34), (0.55, 36), (0.72, 52)], LL=[(0, 52), (0.33, 34), (0.55, 36), (0.72, 52)], RA=[(0, (24, 6)), (0.35, (92, 10)), (0.52, (88, 10)), (0.72, (24, 4)), (1, (24, 4))], LA=(24, 4), HU=(6, 0), face="guilty")] + neighbours(1, (0, dict(RA=((120, 10), (150, 20))))), [PR("stove", (4.4, 2.7, 19.3), rot=(40, 0, 0))], flood=True, older=True, life=True)
shot("roof", C((4.3, 6.2, 23.75), (1.35, 0.5, 23.6), 0.08, 34), [A("Boy", seat(1.8, 72), seat(1.6, 76), BF=[(0, 4), (0.4, 10), (0.75, 8), (1, 0)], HT=[(0, 0), (0.4, 24), (0.7, 22), (1, 8)], HU=(0, 3), RA=(24, 4), LA=(24, 4), face=[(0, "unsure"), (0.6, "guilty")], **SIT), A("Mum", seat(-0.95, 82), None, RA=((46, -10), (54, -4)), LA=(30, 4), BT=(-4, 6), blanket=1, face="tired", **SIT)] + neighbours(2), [], flood=True, older=True, life=True)
shot("roof", C((5.0, 14.2, 24.1), (-0.15, 0.4, 22.8), 0.14, 38), [A("Mum", seat(-1.9, 80), seat(-1.6, 78), RA=[(0, (18, 0)), (0.15, (26, -4)), (0.24, (20, 4)), (0.42, (92, 56)), (1, (92, 58))], LA=(24, 4), BF=[(0, 4), (0.25, 4), (0.45, -4), (1, -4)], HT=[(0, -4), (0.4, -4), (0.6, -14), (1, -14)], face="wistful", **SIT), A("Boy", [(0, seat(2.0, 78)), (0.3, seat(2.0, 78)), (0.46, seat(1.35, 82)), (1, seat(1.3, 82))], RA=(30, 2), LA=(20, 4), BF=[(0, 2), (0.45, 4), (0.65, 9), (1, 9)], HT=[(0, 0), (0.12, 30), (0.34, 30), (0.52, -14), (1, -16)], HU=[(0, 0), (0.12, -10), (0.34, -10), (0.52, -20), (1, -22)], face="guilty", **SIT)] + neighbours(3), [PR("stove", (4.6, 2.9, 19.2), rot=(140, 0, 0))], flood=True, older=True, life=True)
assert len(S) == 32 and S[-1]["n"] == 33


def times():
    """Each shot's start from the plan (words.json), the first at 0; the last holds 0.8 s after the voice."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); W = json.load(open(os.path.join(here, "words.json"), encoding="utf-8-sig")); n = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
    out, i = [], 0
    for l in open(os.path.join(here, "shots.md"), encoding="utf-8"):
        if not re.match(r"\| s\d+ \|", l): continue
        want = n(l.split("|")[2].replace("-", "")); out.append(W["words"][i]["t"]); got = ""
        while got != want: got += n(W["words"][i]["w"].replace("-", "")); i += 1
    assert len(out) == 32 and i == len(W["words"]); out[0] = 0.0; [out.insert(g - 1, out[g - 1]) for g in GONE]; return [round(t, 3) for t in out] + [round(W["speech_end"] + 0.8, 3)]


# ---- the bodies: one R6 figure from a pose, the same joints as library/actions/R6Actions.lua
def keyed(L, u):
    """A list of (share of the shot, value): smooth between neighbours; words (faces, hand poses) switch at their key."""
    if u <= L[0][0]: return L[0][1]
    for (a, x), (b, y) in zip(L, L[1:]):
        if u < b:
            if isinstance(x, str): return x
            k = (u - a) / (b - a); k = k * k * (3 - 2 * k); return tuple(p + (q - p) * k for p, q in zip(x, y)) if isinstance(x, tuple) else x + (y - x) * k
    return L[-1][1]
def val(v, u):
    if isinstance(v, tuple) and len(v) == 2 and isinstance(v[0], tuple): return tuple(v[0][i] + (v[1][i] - v[0][i]) * u for i in range(2))
    if isinstance(v, tuple) and not isinstance(v[0], str): return v[0] + (v[1] - v[0]) * u
    if isinstance(v, tuple): return v[0] if u < 0.45 else v[1]
    return v
PAIRS = ("RA", "LA")
def num(p, k, u, d=0.0, raw=0.0):
    v = p.get(k, d)
    if isinstance(v, list): return keyed(v, raw)
    if k in PAIRS and isinstance(v, tuple) and not isinstance(v[0], tuple): return v
    return val(v, u)
def ease(u): u = min(1, max(0, u)); return 0.6 * (1 - (1 - u) ** 2) + 0.4 * u
GAIT = {"run": dict(leg=60, arm=72, out=10, lean=20, twist=10, hop=0.5, sink=0.5, head=14, snap=0.7, kick=6), "walk": dict(leg=38, arm=32, out=4, lean=5, twist=6, hop=0.0, sink=1.0, head=3, snap=0.85, kick=0)}   # gait.lua's numbers
def hash01(w):
    h = 0
    for c in w.encode(): h = (h * 31 + c) % 1000003
    return h / 1000003


def channels(a, u, t):
    """The pose of one body at share u of the shot, t seconds in: place, joints, bounce. player.lua holds the same function."""
    p, e = a["pose"], (u if "gait" in a["pose"] else ease(u)); x, y, z, yw = keyed(a["keys"], u) if a["keys"] else [a["a"][i] + (a["b"][i] - a["a"][i]) * e for i in range(4)]
    g = lambda k, d=0.0: num(p, k, e, d, raw=u); c = dict(x=x, y=y, z=z, yaw=yw, RA=g("RA", (6, 5)), LA=g("LA", (6, 5)), BF=g("BF"), BT=g("BT"), HU=g("HU"), HT=g("HT"), RL=g("RL"), LL=g("LL"), hop=0.0, sit=1 if p.get("sit") else 0); h = hash01(a["who"])
    if "gait" in p:
        G = GAIT[p["gait"][0]]; q = math.sin((t * p["gait"][1] + h) * 2 * math.pi); q = math.copysign(abs(q) ** G["snap"], q); f = lambda k: isinstance(p.get(k), (tuple, list)) and c[k][0] >= 25
        c["RL"], c["LL"] = G["leg"] * q + G["kick"], -G["leg"] * q + G["kick"]; c["BF"] += G["lean"]; c["BT"] += G["twist"] * q; c["HU"] += G["head"]; c["HT"] -= G["twist"] * q
        if not f("RA"): c["RA"] = (c["RA"][0] - G["arm"] * q, c["RA"][1] + G["out"])
        if not f("LA"): c["LA"] = (c["LA"][0] + G["arm"] * q, c["LA"][1] + G["out"])
        c["hop"] = G["hop"] * abs(q) - 2 * (1 - math.cos(math.radians(G["leg"] * abs(q)))) * G["sink"]
    else:                                                                                     # nobody is ever a statue: breath and a small sway
        c["BF"] += 1.3 * math.sin((t * 0.45 + h) * 2 * math.pi); c["HT"] += 2.4 * math.sin((t * 0.31 + h * 3) * 2 * math.pi); c["HU"] += 1.2 * math.sin((t * 0.52 + h * 5) * 2 * math.pi)
    return c


def body(a, u, t):
    """Matrices of the six parts (centres, axes: x right, y forward, z up, scaled) and the two hands."""
    c, s = channels(a, u, t), a["scale"]; S3 = np.diag([s, s, s, 1.0]); root = T(c["x"], c["y"], c["z"]) @ R("Z", c["yaw"] - 90) @ T(0, 0, ((1.5 if c["sit"] else 3.0) + c["hop"]) * s)
    tor = root @ R("Z", c["BT"]) @ T(0, 0, -s) @ R("X", -c["BF"]) @ T(0, 0, s); out = {"torso": tor @ S3, "head": tor @ T(0, 0, s) @ R("Z", c["HT"]) @ R("X", c["HU"]) @ T(0, 0, 0.6 * s) @ S3}
    for n, sg, (up, o) in (("R", 1, c["RA"]), ("L", -1, c["LA"])): out["arm" + n] = tor @ T(sg * s, 0, 0.5 * s) @ R("X", up) @ R("Y", -sg * o) @ T(sg * 0.5 * s, 0, -0.5 * s) @ S3; out["hand" + n] = out["arm" + n] @ T(0, 0, -1.05)
    for n, sg, l in (("R", 1, c["RL"]), ("L", -1, c["LL"])): hip = tor @ np.array((sg * s, 0, -s, 1.0)); out["leg" + n] = T(*hip[:3]) @ T(*-root[:3, 3]) @ root @ R("Z", c["BT"] * 0.3) @ R("X", l) @ T(-sg * 0.5 * s, 0, -1.0 * s) @ S3
    return out


HAND = {"open": (0, 0, 0, 0), "hold": (-5, -6, 122, -1), "fist": (80, 90, 46, 17)}      # near, far, thumb, slide of the thumb for the hand prop
def unit(M): M = M.copy(); M[:3, :3] /= np.linalg.norm(M[:3, 0]); return M
def props_at(sh, u, t, B, lens):
    """Where every prop is: a list of dicts name, M, turns {part: degrees}, and for the hand its card. player.lua holds the same rules."""
    e, out = ease(u), []
    mix = lambda v: keyed(v, u) if isinstance(v, list) else v[0] + (v[1] - v[0]) * e
    for q in sh["props"]:
        nm = q["name"]; pos = np.array(keyed(q["a"], u) if isinstance(q["a"], list) else [q["a"][i] + (q["b"][i] - q["a"][i]) * e for i in range(3)], float)[:3]; d = dict(name=nm, turns={}, q=q)
        if q["on"]:
            H = unit(B[q["on"][0]]["hand" + q["on"][1]]); f = unit(B[q["on"][0]]["torso"])[:3, 1]; M = H
            if q.get("upright") or nm == "suitcase": M = T(*H[:3, 3]) @ R("Z", math.degrees(math.atan2(f[1], f[0])) - 90 + (90 if nm == "suitcase" else 0)) @ R("X", q.get("tip", 0))
            elif nm == "torch": M = H @ R("X", 90) @ R("Z", q.get("turn", 0))
            elif nm == "card": w = lens - H[:3, 3]; M = T(*(H[:3, 3] - H[:3, 2] * 0.45)) @ R("Z", math.degrees(math.atan2(w[1], w[0])) + 90)
        elif q["rot"][0] == "lens":
            w = lens - pos; yaw = math.degrees(math.atan2(w[1], w[0])) + 90; roll = q["rot"][1] + (q["rot2"][1] - q["rot"][1]) * e
            M = T(*pos) @ R("Z", yaw) @ (R("Y", roll) if nm == "card" else R("X", 90) @ R("X", 180) @ R("Y", 180) @ R("Z", roll))
        else: r = [q["rot"][i] + (q["rot2"][i] - q["rot"][i]) * e for i in range(3)]; M = T(*pos) @ R("Z", r[0]) @ R("X", r[1]) @ R("Y", r[2])
        d["M"] = M
        if "leaf" in q: d["turns"]["leaf"] = -mix(q["leaf"])
        if "spin" in q: d["turns"][q["spin"][0]] = q["spin"][1] * t
        if "swing" in q: d["turns"][q["swing"][0]] = q["swing"][1] * math.sin(t * 5 + 0.6)
        if nm == "hand":
            ps = q["pose"]; h = list(keyed([(k, HAND[w]) for k, w in ps], u)) if isinstance(ps, list) else [HAND[ps[0]][i] + (HAND[ps[1]][i] - HAND[ps[0]][i]) * e for i in range(4)]; h[2] -= q.get("thumb", (0, 0))[1] * e
            d["turns"].update(near=h[0], far=h[1], thumb=h[2]); d["size"] = keyed(q["size"], u) if "size" in q else 1.0
            if q.get("card"): d["card"] = M @ T(-0.02, -0.8 + (keyed(q["sink"], u) if "sink" in q else 0), 0.142) @ R("X", -92) @ R("Y", 180)
        out.append(d)
    return out


def camera(c, u):
    """(lens, aim, roll, fov) at share u: the kit's ease and its 6 degree tilt cap."""
    k = ease(u); p, l = np.array(c["lens"], float), np.array(c["aim"], float); p = p + (l - p) * c["push"] * k + np.array(c["slide"], float) * k; d = l - p; h = math.hypot(d[0], d[1]); lim = h * math.tan(math.radians(6))
    if c["push"] == 0: d = np.array(c["aim"], float) - np.array(c["lens"], float)
    d[2] = max(-lim, min(lim, d[2])); return p, p + d, c["roll"] * k, c["fov"]


if __name__ == "__main__":
    t = times(); print(len(S), "shots", t[-1], "s; shortest", round(min(b - a for a, b in zip(t, t[1:])), 2))
