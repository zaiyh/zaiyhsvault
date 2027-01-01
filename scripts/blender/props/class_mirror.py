"""The class mirror (F Class): three people high, old silver, a round plate for each class climbing the frame, F low on the left to A, S on top. Objects: mirror_frame, mirror_glass, marks (three !).
blender -b -P scripts/blender/props/class_mirror.py -- <out.blend> [look.jpg] [close.jpg]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); UP, SC = 1.95, .92; SIL, DEEP, HI, GOLD = lin(168, 176, 190), lin(34, 38, 52), lin(236, 240, 248), lin(226, 178, 84); R = .062
CZ, W, H = 8.1, 3.55, 5.9                                                       # middle of the glass, half width, half height
def rim(t, s=1.0):                                                              # an oval that narrows to a soft point at the top
    a = 2 * np.pi * t; x, z = np.sin(a), np.cos(a); return np.array([x * W * s * (1 - .13 * max(z, 0) ** 2), 0, CZ + H * s * z])
def ring(f, s, y, r, k=.06, n=150): L = [rim(i / n, s) + (0, y, 0) for i in range(n + 1)]; f.path([tuple(p) for p in L], [r] * (n + 1), k, mirror=False)
f = S.Field((-5.1, -1.0, -.1), (5.1, 1.0, 16.3), R)
ring(f, 1.08, .1, .44); ring(f, 1.0, -.16, .2, .05); ring(f, 1.15, -.1, .2, .05); ring(f, 1.075, -.33, .1, .04)
n = 76                                                                          # rope of beads on the inner edge
for i in range(n): f.ell(tuple(rim(i / n, 1.01) + (0, -.36, 0)), (.14, .14, .14), .03, mirror=False)
for i in range(44):                                                             # leaves lying round the outside, all pointing up
    t = (i + .5) / 44; p = rim(t, 1.2); s = 1 if t < .5 else -1; d = rim(t - .012 * s, 1.34) - rim(t + .012 * s, 1.12); d /= np.linalg.norm(d)
    if p[2] < 2.9: continue
    f.path([tuple(p - d * .25 + (0, -.05, 0)), tuple(p + d * .2 + (0, -.2, 0)), tuple(p + d * .72 + (0, -.02, 0))], [.13, .2, .035], .05, mirror=False); f.cap(tuple(p - d * .1 + (0, -.37, 0)), tuple(p + d * .5 + (0, -.25, 0)), .035, .02, .03, cut=True, mirror=False)
# crown of curls under the S plate, side curls, feet
def curl(c, r, a0, turns, s, w=.2, n=34): L = []; [L.append((c[0] + s * r * (1 - .78 * i / n) * math.cos(a0 + turns * 2 * np.pi * i / n), -.05, c[2] + r * (1 - .78 * i / n) * math.sin(a0 + turns * 2 * np.pi * i / n))) for i in range(n + 1)]; f.path(L, [w * (1 - .55 * i / n) for i in range(n + 1)], .05, mirror=False)
for s in (1, -1):
    curl((s * 1.25, 0, 14.75), .78, -1.9, 1.35, s); curl((s * 4.15, 0, 8.1), .5, -2.2, 1.3, s, .15); pass
plates = [("F", -.345), ("E", -.265), ("D", -.18), ("C", .345), ("B", .265), ("A", .18), ("S", 0.0)]; cuts = []; PL = []
for ch, t in plates:
    p = rim(t % 1, 1.085); r = .62
    if ch == "S": p = np.array([0, 0, 15.05]); r = .95
    f.cap((p[0], -.22, p[2]), (p[0], -.5, p[2]), .0, k=.02, mirror=False); X, Y, Z = np.meshgrid(*f.ax, indexing="ij"); rr = np.sqrt((X - p[0]) ** 2 + (Z - p[2]) ** 2); disc = lambda R0, y0, y1: np.maximum(rr - R0, np.maximum(y0 - Y, Y - y1)).astype("f4"); al = (slice(None),) * 3
    f._put(al, disc(r, -.58, .2), .05, False); f._put(al, disc(r * .8, -2, -.5), .03, True); PL.append((p, r))
def silver(v, q, n=8):
    e = crease(v, q, n); k = np.clip(.5 + .62 * e + .12 * S.noise(v, 2.2) + .07 * S.noise(v, 9), 0, 1)[:, None]; return np.where(k < .5, DEEP + (SIL - DEEP) * k * 2, SIL + (HI - SIL) * (k - .5) * 2)
v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), 1); e = crease(v, q, 8); n_ = S.normals(v, q); k = np.clip(.5 + .62 * e + .12 * S.noise(v, 2.2) + .07 * S.noise(v, 9), 0, 1)[:, None]
c = np.where(k < .5, DEEP + (SIL - DEEP) * k * 2, SIL + (HI - SIL) * (k - .5) * 2)
for p, r in PL: m = (np.hypot(v[:, 0] - p[0], v[:, 2] - p[2]) < r * .79) & (v[:, 1] < -.3) & (n_[:, 1] < -.5); c[m] = lin(30, 32, 58)
P.add("mirror_frame", [(v, q, c)], "silver"); L = []
for (ch, _), (p, r) in zip(plates, PL):                                         # raised gold letters in the plates
    h = r * 1.0; g = S.Field((p[0] - r, -.72, p[2] - r), (p[0] + r, -.4, p[2] + r), .028)
    for s in stroke(ch, p[0] - h * .31, p[2] - h * .5, h, -.53): g.path(s, [r * .105] * len(s), .02, mirror=False)
    a, b = g.mesh(); L.append((a, b, GOLD * (1 + .15 * S.noise(a, 9))[:, None]))
P.add("mirror_letters", L, "silver_gold")
# THE BASE (zaiyh: "GIVE IT MORE DETAIL ON THE BOTTOM"), form from a carved 1700s console table (Met Museum, Wikimedia Commons, Pair of console tables 1974.356.127):
# legs that swing out and back in, ribbed shell in the middle, leaves over the joints, a pierced fan tying the feet, stepped foot with beads. Floor at z -UP here.
def spl(P_, n=9):
    P_ = [np.array(p, float) for p in P_]; Z = [2 * P_[0] - P_[1]] + P_ + [2 * P_[-1] - P_[-2]]; o = []
    for a, b, c_, d in zip(Z, Z[1:], Z[2:], Z[3:]):
        for u_ in np.arange(n) / n: o.append(.5 * (2 * b + (c_ - a) * u_ + (2 * a - 5 * b + 4 * c_ - d) * u_ ** 2 + (3 * b - a - 3 * c_ + d) * u_ ** 3))
    return np.array(o + [P_[-1]])
g = S.Field((-4.75, -1.5, -2.0), (4.75, 1.45, 3.75), .04); T = lambda a: [tuple(p) for p in a]
def leaf(x, z, ang, L_, w, y=-.3, lift=.2, vein=True):                                # a curling leaf: fat middle, thin tip turned out, a cut vein
    d = np.array([math.cos(ang), 0, math.sin(ang)]); s_ = np.array([-d[2], 0, d[0]]); o = np.array([x, y, z]); pts = [o + d * L_ * u_ + s_ * (.16 if abs(x) > .01 else 0) * L_ * u_ ** 2 - np.array([0, lift * math.sin(u_ * 2.6), 0]) for u_ in np.linspace(0, 1, 7)]
    g.path(T(pts), [w * a for a in (.5, .85, 1, .95, .75, .5, .2)], .03)
    if vein: g.path(T([p - np.array([0, w * .95, 0]) for p in pts[:-1]]), [.032] * 6, .02, cut=True)
def volute(x, z, r0, a0, turns, w, y=-.25, n=40): g.path([(x + r0 * (1 - .84 * i / n) * math.cos(a0 + turns * 2 * math.pi * i / n), y - .12 * i / n, z + r0 * (1 - .84 * i / n) * math.sin(a0 + turns * 2 * math.pi * i / n)) for i in range(n + 1)], [w * (1 - .5 * i / n) for i in range(n + 1)], .025); g.ell((x, y - .2, z), (w * .95, w * .8, w * .95), .03)
LEG = spl([(2.5, -.05, 3.0), (3.45, -.15, 2.75), (3.95, -.25, 1.85), (3.5, -.3, .95), (2.75, -.35, .25), (2.5, -.4, -.5), (2.85, -.5, -1.12)]); n = len(LEG); rr_ = np.interp(np.linspace(0, 1, n), [0, .2, .4, .6, .8, 1], [.3, .42, .46, .36, .27, .3]); g.path(T(LEG), rr_, .06)
tg = np.gradient(LEG, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); nn = np.c_[-tg[:, 2], tg[:, 1] * 0, tg[:, 0]]
for o_ in (-.5, 0, .5): g.path(T((LEG + nn * (rr_ * o_)[:, None] - np.array([0, 1, 0]) * (rr_ * math.sqrt(1 - o_ ** 2) + .01)[:, None])[5:-4]), [.055] * (n - 9), .025, cut=True)                  # flutes
for i in range(8, n - 6, 5): q_ = LEG[i] + nn[i] * (rr_[i] + .03); g.ell(tuple(q_), (.11, .14, .11), .04)                                       # pearls down the outer edge
volute(3.28, -1.05, .42, -2.6, 1.3, .17, -.5)                                         # the foot rolls up on itself
for a_, L_ in ((2.5, .8), (1.9, .95), (1.3, .8)): leaf(2.85, -1.05, a_, L_, .15, -.62, .14)
for a_, L_, w_ in ((-2.5, 1.0, .18), (-1.95, 1.25, .21), (-1.4, 1.0, .18), (2.6, .7, .15)): leaf(3.78, 2.15, a_, L_, w_, -.62, .22)               # leaves over the knee
volute(4.12, 2.75, .4, -1.6, 1.25, .14, -.2)
g.ell((0, -.05, 1.35), (1.25, .34, 1.0), .1)                                          # the shell
for i in range(13):
    a_ = math.radians(-90 + (i - 6) * 14.5); L_ = 1.5 - .035 * abs(i - 6) ** 1.5; d = np.array([math.cos(a_), 0, math.sin(a_)]); o = np.array([0, -.4, 1.75]); m_ = dict(mirror=False)
    g.path(T([o + d * L_ * u_ - np.array([0, .3 * math.sin(u_ * 2.7), 0]) for u_ in (.12, .4, .7, .95)]), [.05, .1, .15, .17], .015, **m_); g.ell(tuple(o + d * L_ * .98 - np.array([0, .12, 0])), (.19, .15, .19), .02, mirror=False)
g.ell((0, -.62, 1.78), (.34, .24, .34), .03, mirror=False); g.ell((0, -.86, 1.78), (.17, .12, .17), .02, mirror=False)
for i in range(12): a_ = i * math.pi / 6; g.ell((.36 * math.cos(a_), -.7, 1.78 + .36 * math.sin(a_)), (.07, .07, .07), .01, mirror=False)
volute(1.3, 1.75, .46, 2.6, -1.3, .15, -.35); g.path(T(spl([(1.35, -.35, .95), (1.85, -.42, .45), (2.45, -.4, .55), (2.95, -.35, .95)])), [.15] * 28, .04)   # C scroll from shell to leg
for x_, z_, a_ in ((1.55, .7, -2.2), (1.95, .45, -1.5), (2.4, .5, -.95), (1.8, .62, 1.7), (2.3, .68, 1.3)): leaf(x_, z_, a_, .55, .12, -.45, .12)
for i in range(9):                                                                    # pierced fan between the feet
    a_ = math.radians(90 + (i - 4) * 24); leaf(.0001 if i == 4 else .16 * math.cos(a_), -1.12, a_, 1.12 - .05 * abs(i - 4), .125, -.5, .2) if i <= 4 else None
g.ell((0, -.66, -1.12), (.3, .22, .24), .04, mirror=False); g.path(T(spl([(.25, -.5, -1.2), (.95, -.5, -1.22), (1.6, -.48, -.85), (2.45, -.42, -.7)])), [.15] * 28, .04); volute(1.15, -.92, .32, -1.4, 1.2, .1, -.5)
for x_, a_ in ((1.55, 1.9), (1.85, 1.3), (1.7, -1.1)): leaf(x_, -.85, a_, .5, .1, -.5, .1)
for z_, hx_, hy_, hz_ in ((-1.83, 4.45, 1.32, .13), (-1.62, 4.2, 1.12, .1), (-1.48, 3.95, .95, .07)): rbox(g, (0, -.1, z_), (hx_, hy_, hz_), .05, .02)
for x_ in np.arange(0, 4.15, .24): g.ell((x_, -1.24, -1.63), (.085, .085, .085), .015)
for a_, L_, w_ in ((2.9, .85, .16), (2.3, 1.0, .18), (1.7, .95, .17), (-2.9, .6, .13), (.9, .7, .14)): leaf(2.62, 2.95, a_, L_, w_, -.52, .16)
for i in range(8): a_ = i * math.pi / 4; g.ell((2.62 + .2 * math.cos(a_), -.66, 2.95 + .2 * math.sin(a_)), (.13, .1, .13), .02)
g.ell((2.62, -.78, 2.95), (.12, .1, .12), .02)
v, q = g.mesh(); v = S.smooth(q, v.astype("f8"), 1); P.add("mirror_base", [(v, q, silver(v, q, 6))], "silver")
# THE CROWN, made as rich as the base: a leaf fan behind the S, two pairs of rolls, leaves and pearls running down the shoulders
g = S.Field((-4.1, -1.1, 11.6), (4.1, .75, 17.75), .04)
for i in range(6):
    a_ = math.radians(90 - i * 19); leaf(.0001 if i == 0 else .82 * math.cos(a_), 15.05 + .82 * math.sin(a_), a_, 1.5 - .1 * i, .2, -.12, .3)
for i in range(5): a_ = math.radians(80 - i * 19); leaf(.8 * math.cos(a_), 15.05 + .8 * math.sin(a_), a_, .95 - .05 * i, .13, -.36, .16)
g.ell((0, -.3, 16.95), (.2, .2, .26), .04, mirror=False)
volute(1.5, 14.35, .68, 2.5, -1.45, .2, -.3); volute(2.55, 13.3, .5, 2.2, -1.35, .16, -.35)
SH = spl([(1.15, -.45, 13.72), (1.75, -.5, 13.5), (2.3, -.5, 12.95), (2.72, -.45, 12.2)]); g.path(T(SH), list(np.interp(np.linspace(0, 1, len(SH)), [0, .5, 1], [.17, .15, .07])), .04)
for i, (j, s_) in enumerate(((4, 1), (9, -1), (13, 1), (17, -1), (21, 1), (25, -1))): d_ = SH[min(j + 1, len(SH) - 1)] - SH[j - 1]; leaf(SH[j][0], SH[j][2], math.atan2(d_[2], d_[0]) + s_ * .75, .62 - .03 * i, .125, -.52, .15)
for i in range(3): g.ell((.34 * i + .0001 * (i == 0), -.62 + .03 * i, 13.86 - .03 * i * i), (.17 - .03 * i, .15, .17 - .03 * i), .03)
leaf(.28, 13.7, -1.2, .6, .13, -.5, .12); leaf(.0001, 13.7, -math.pi / 2, .72, .15, -.52, .14)
X, Y, Z = np.meshgrid(*g.ax, indexing="ij"); g.d = np.maximum(g.d, -(np.maximum(np.sqrt(X ** 2 + (Z - 15.05) ** 2) - .9, Y + .02)).astype("f4"))     # the S plate stays clear
v, q = g.mesh(); v = S.smooth(q, v.astype("f8"), 1); P.add("mirror_crown", [(v, q, silver(v, q, 6))], "silver")
# the glass: nearly black blue, slow silver swirls, lighter toward the rim
m, kx = 120, 46; a = np.arange(m) / m; rows = [np.array([rim(t, 1.0) for t in a]) * (1, 1, 1)]; C = np.array([0, 0, CZ]); V = np.concatenate([C + (rows[0] - C) * u for u in np.linspace(.002, 1, kx)]); i, j = [x.ravel() for x in np.meshgrid(np.arange(kx - 1), np.arange(m), indexing="ij")]; Q = np.c_[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j]
if S.normals(V, Q)[:, 1].mean() > 0: Q = Q[:, ::-1]
u = np.linalg.norm((V - C) / (W, 1, H), axis=1); sw = S.fbm(V * (.55, 1, .3) + 1.4 * np.c_[S.noise(V, .35), V[:, 1] * 0, S.noise(V, .35, 5)], 1.1, 3); mix = np.clip(.16 + .34 * np.clip(sw, 0, 1) ** 1.3 + .3 * u ** 5, 0, 1)[:, None]; V[:, 1] = -.02
P.add("mirror_glass", [(V, Q, lin(14, 16, 40) * (1 - mix) + lin(128, 140, 190) * mix)], "glass")
M = []
for x, z, h, tilt in ((-1.55, 8.0, 3.3, .03), (0, 8.5, 4.0, 0), (1.55, 8.0, 3.3, -.03)):
    g = S.Field((x - .7, -.55, z - h / 2 - .3), (x + .7, .2, z + h / 2 + .4), .04); g.path([(x + tilt * h, -.2, z + h * .46), (x, -.2, z - h * .16)], [.36, .13], .04, mirror=False); g.ell((x, -.2, z - h * .42), (.26, .2, .26), .03, mirror=False); a, b = g.mesh(); d = S.normals(a, b); M.append((a, b, np.where(np.abs(d[:, 1:2]) < .62, lin(150, 92, 255), lin(255, 250, 255))))
P.add("mirror_marks", M, "glow")
for o in bpy.data.objects: o.data.transform(__import__("mathutils").Matrix.Scale(SC, 4) @ __import__("mathutils").Matrix.Translation((0, 0, UP)))
for n_o, ra in (("mirror_base", .5), ("mirror_crown", .5), ("mirror_frame", .7)): md = bpy.data.objects[n_o].modifiers.new("d", "DECIMATE"); md.ratio = ra      # Studio keeps every mesh in memory
P.save(A[0])
if len(A) > 1: look(A[1], (0, 0, 14.6), 15, yaw=-14, pitch=-4, lens=50, size=(900, 700), sun=.55)
