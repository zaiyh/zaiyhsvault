"""My Dad Is The Monster (2026-12-28): one creature, two heads. head(k, real=False) is Dad's cheap suit (button eye, felt patch, stitches, open mouth
for the wearer's face); real=True is the living one (wet round eyes, lids, nose, cheeks, thick fur). Same outline and colours, so the mistake is believable.
Units: suit head about 3.6 wide; the real one is this model scaled up in Studio. Faces -Y, chin at z=0. Eyes, irises and lids are their own materials so Studio can move them."""
import math, random
from mathutils import Vector, Matrix
import kit
from kit import T, R
X, Y, Z = "X", "Y", "Z"
COL = {"mo_fur": (126, 62, 190), "mo_furlight": (160, 98, 222), "mo_belly": (214, 178, 240), "mo_horn": (246, 226, 180), "mo_mouth": (44, 12, 48),
       "mo_tooth": (250, 246, 232), "mo_eye": (252, 252, 255), "mo_iris": (58, 34, 24), "mo_glint": (255, 255, 255), "mo_nose": (70, 30, 92),
       "mo_thread": (250, 214, 90), "mo_button": (30, 26, 34), "mo_tongue": (236, 110, 140), "mo_felt": (104, 48, 160)}
for n, c in COL.items():
    f = tuple((v / 255) ** 2.2 for v in c); kit.MAT_DEFS[n] = kit._flat(f, f, 4)
    kit.ROBLOX[n] = ("Fabric" if n in ("mo_fur", "mo_furlight", "mo_belly", "mo_felt", "mo_horn") else "SmoothPlastic", c)
A, B, C, P = 1.8, 1.45, 1.6, 2.7            # half width, half depth, half height, squareness
CZ = 1.6
def skin(az, el, g=1.0):                    # point and outward normal on the rounded-box head; az 0 = front (-Y)
    s = lambda v, p: math.copysign(abs(v) ** (2 / p), v)
    x, y, z = A * s(math.cos(el), P) * s(math.sin(az), P), -B * s(math.cos(el), P) * s(math.cos(az), P), C * s(math.sin(el), P)
    q = Vector((x * g, y * g, z * g)); n = Vector((s(x / A, 2 / (P - 1)) / A, s(y / B, 2 / (P - 1)) / B, s(z / C, 2 / (P - 1)) / C)).normalized()
    return q + Vector((0, 0, CZ)), n
def shell(k, mat):
    us = [2 * math.pi * i / 48 for i in range(49)]; vs = [-math.pi / 2 + math.pi * j / 26 for j in range(27)]
    ob = k.surface(us, vs, lambda u, v: skin(u, v, .97)[0], mat); ob.data.shade_smooth()
LEAN = [False]                               # the real head has far more fur: fewer sides on each lock
def tuft(k, p, n, r, L, mat, droop=1.5):
    d = (n + Vector((0, 0, -droop))).normalized(); q = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    M = Matrix.Translation(p + d * L * .22) @ q @ Matrix.Diagonal((1, .6, 1, 1))                       # soft lock: fat middle, rounded tip
    k.lathe([(r * .55, -L * .5), (r, -L * .18), (r * .8, L * .22), (r * .2, L * .5)], mat, M, segs=5 if LEAN[0] else 7)
def head(k, real):
    LEAN[0] = real; rnd = random.Random(4); shell(k, "mo_fur")
    rows = 15 if real else 9
    for j in range(rows):                                                     # fur in overlapping rows, longer on the cheeks and crown
        el = math.radians(-62 + 142 * j / (rows - 1)); m = max(5, int((44 if real else 26) * math.cos(el)))
        for i in range(m):
            az = 2 * math.pi * (i + .5 * (j % 2) + rnd.uniform(-.2, .2)) / m; p, n = skin(az, el); fx, fz = p.x, p.z
            front = p.y < -.55
            if front and abs(fx) < 1.28 and .2 < fz < 2.62: continue            # keep the face clear
            s = rnd.uniform(.85, 1.2) * (1 if real else 1.25)
            tuft(k, p, n, .2 * s, .56 * s, "mo_furlight" if rnd.random() < .28 else "mo_fur")
    for i, a in enumerate((-24, -9, 7, 22)): tuft(k, Vector((a / 40, -.35, 3.12)), Vector((a / 60, -.35, 1)), .2, .95 - abs(a) / 60, "mo_furlight", 0)   # quiff
    for s in (-1, 1):                                                          # stubby horns, ringed
        base = Vector((s * 1.02, .1, 2.95)); tilt = 24 if real or s > 0 else 52    # one suit horn has flopped
        M = Matrix.Translation(base) @ R(Y, s * tilt)
        for q in range(4): k.cyl(.36 - .075 * q, .3, "mo_horn", M @ T(0, 0, .1 + q * .25), segs=18, bevel=.05, r2=.31 - .08 * q)
        k.ball(.1, "mo_horn", M @ T(0, 0, 1.0), sub=2)
    y = -B
    if real:
        for s in (-1, 1):
            e = Vector((s * .62, y + .1, 1.93))
            k.ball(.56, "mo_eye", Matrix.Translation(e), sub=4, squash=(1, .62, 1.06))
            k.ball(.39, "mo_iris", Matrix.Translation(e + Vector((-s * .06, -.2, -.02))), sub=4, squash=(1, .48, 1.05))
            k.ball(.135, "mo_glint", Matrix.Translation(e + Vector((-.13, -.375, .17))), sub=3, squash=(1, .4, 1))
            k.ball(.065, "mo_glint", Matrix.Translation(e + Vector((.12, -.385, -.15))), sub=2, squash=(1, .4, 1))
            for i in range(5): a = math.radians(-34 + 17 * i); tuft(k, e + Vector((math.sin(a) * .56, -.08, math.cos(a) * .58)), Vector((math.sin(a), -.5, 1)), .13, .3, "mo_furlight", .1)   # soft brow, inner end up
        k.ball(1.0, "mo_belly", T(0, y + .32, .98), sub=4, squash=(1.12, .5, .62))      # muzzle
        k.ball(.24, "mo_nose", T(0, y - .16, 1.36), sub=3, squash=(1.35, .7, .8)); k.ball(.06, "mo_glint", T(-.08, y - .32, 1.43), sub=2)
        us = [-1 + i / 9 for i in range(19)]                                      # one curved smile line and two little fangs
        for u0, u1 in zip(us, us[1:]):
            q = lambda u: (u * .62, y - .155 + .13 * u * u, .72 + .2 * u * u); k.rod(q(u0), q(u1), .035, "mo_mouth", bevel=0)
        for s in (-1, 1): k.cyl(.085, .24, "mo_tooth", T(s * .4, y - .13, .88) , segs=12, bevel=0, r2=.02)
    else:
        k.box((1.75, .5, 1.12), "mo_mouth", T(0, y + .12, .92), bevel=.22, seg=5)       # open mouth: the wearer's face goes here
        for x in (-.62, -.31, 0, .31, .62): k.cyl(.13, .26, "mo_tooth", T(x, y - .13, 1.4) @ R(X, 180), segs=4, bevel=0, r2=.01)
        for x in (-.5, .5): k.cyl(.13, .28, "mo_tooth", T(x, y - .13, .46), segs=4, bevel=0, r2=.01)
        e = T(.68, y - .02, 2.12); k.cyl(.44, .1, "mo_eye", e @ R(X, 90), segs=28, bevel=.03); k.cyl(.2, .12, "mo_button", e @ T(.1, -.05, -.05) @ R(X, 90), segs=20, bevel=.02)   # googly eye, looking off
        b = T(-.68, y - .02, 2.08); k.cyl(.36, .14, "mo_button", b @ R(X, 90), segs=26, bevel=.05)                                            # button eye
        for dx in (-.1, .1):
            for dz in (-.1, .1): k.cyl(.045, .16, "mo_thread", b @ T(dx, -.02, dz) @ R(X, 90), segs=8, bevel=0)
        k.rod((-.78, y - .11, 1.98), (-.58, y - .11, 2.18), .025, "mo_thread", bevel=0); k.rod((-.78, y - .11, 2.18), (-.58, y - .11, 1.98), .025, "mo_thread", bevel=0)
        k.box((.62, .08, .5), "mo_belly", T(1.2, y + .22, 1.2) @ R(Z, 28) @ R(Y, 12), bevel=.05, seg=2)                                      # felt patch
        for i in range(4): k.rod((1.0 + i * .13, y + .02 + i * .07, 1.5), (1.02 + i * .13, y + .02 + i * .07, 1.36), .02, "mo_thread", bevel=0)
        for i in range(7): k.rod((-.09, -.9 + i * .3, 3.17 - .02 * abs(i - 3) ** 1.6), (.09, -.85 + i * .3, 3.17 - .02 * abs(i - 3) ** 1.6), .025, "mo_thread", bevel=0)    # seam over the top
