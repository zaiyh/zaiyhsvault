"""The class mirror (F Class): three people high, old silver, a round plate for each class climbing the frame, F low on the left to A, S on top. Objects: mirror_frame, mirror_glass, marks (three !).
blender -b -P scripts/blender/props/class_mirror.py -- <out.blend> [look.jpg] [close.jpg]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); SIL, DEEP, HI, GOLD = lin(168, 176, 190), lin(34, 38, 52), lin(236, 240, 248), lin(226, 178, 84); R = .062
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
    curl((s * 1.25, 0, 14.75), .78, -1.9, 1.35, s); curl((s * 4.15, 0, 8.1), .5, -2.2, 1.3, s, .15); curl((s * 2.55, 0, 1.55), .95, 1.9, -1.35, s, .26)
    f.path([(s * 1.4, 0, 2.35), (s * 2.3, 0, 1.3), (s * 3.15, -.1, .5), (s * 3.7, -.2, .28)], [.42, .4, .32, .3], .1, mirror=False)
    for dx in (-.3, 0, .3): f.path([(s * 3.6 + dx, -.3, .36), (s * 3.72 + dx * 1.2, -.72, .12)], [.17, .1], .05, mirror=False)
f.cap((-1.5, 0, 2.05), (1.5, 0, 2.05), .42, k=.12, mirror=False); f.ell((0, -.2, 1.75), (1.0, .42, .5), .12, mirror=False)
plates = [("F", -.345), ("E", -.265), ("D", -.18), ("C", .345), ("B", .265), ("A", .18), ("S", 0.0)]; cuts = []; PL = []
for ch, t in plates:
    p = rim(t % 1, 1.085); r = .62
    if ch == "S": p = np.array([0, 0, 15.05]); r = .95
    f.cap((p[0], -.22, p[2]), (p[0], -.5, p[2]), .0, k=.02, mirror=False); X, Y, Z = np.meshgrid(*f.ax, indexing="ij"); rr = np.sqrt((X - p[0]) ** 2 + (Z - p[2]) ** 2); disc = lambda R0, y0, y1: np.maximum(rr - R0, np.maximum(y0 - Y, Y - y1)).astype("f4"); al = (slice(None),) * 3
    f._put(al, disc(r, -.58, .2), .05, False); f._put(al, disc(r * .8, -2, -.5), .03, True); PL.append((p, r))
v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), 1); e = crease(v, q, 8); n_ = S.normals(v, q); k = np.clip(.5 + .62 * e + .12 * S.noise(v, 2.2) + .07 * S.noise(v, 9), 0, 1)[:, None]
c = np.where(k < .5, DEEP + (SIL - DEEP) * k * 2, SIL + (HI - SIL) * (k - .5) * 2)
for p, r in PL: m = (np.hypot(v[:, 0] - p[0], v[:, 2] - p[2]) < r * .79) & (v[:, 1] < -.3) & (n_[:, 1] < -.5); c[m] = lin(30, 32, 58)
P.add("mirror_frame", [(v, q, c)], "silver"); L = []
for (ch, _), (p, r) in zip(plates, PL):                                         # raised gold letters in the plates
    h = r * 1.0; g = S.Field((p[0] - r, -.72, p[2] - r), (p[0] + r, -.4, p[2] + r), .028)
    for s in stroke(ch, p[0] - h * .31, p[2] - h * .5, h, -.53): g.path(s, [r * .105] * len(s), .02, mirror=False)
    a, b = g.mesh(); L.append((a, b, GOLD * (1 + .15 * S.noise(a, 9))[:, None]))
P.add("mirror_letters", L, "silver_gold")
# the glass: nearly black blue, slow silver swirls, lighter toward the rim
m, kx = 120, 46; a = np.arange(m) / m; rows = [np.array([rim(t, 1.0) for t in a]) * (1, 1, 1)]; C = np.array([0, 0, CZ]); V = np.concatenate([C + (rows[0] - C) * u for u in np.linspace(.002, 1, kx)]); i, j = [x.ravel() for x in np.meshgrid(np.arange(kx - 1), np.arange(m), indexing="ij")]; Q = np.c_[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j]
if S.normals(V, Q)[:, 1].mean() > 0: Q = Q[:, ::-1]
u = np.linalg.norm((V - C) / (W, 1, H), axis=1); sw = S.fbm(V * (.55, 1, .3) + 1.4 * np.c_[S.noise(V, .35), V[:, 1] * 0, S.noise(V, .35, 5)], 1.1, 3); mix = np.clip(.16 + .34 * np.clip(sw, 0, 1) ** 1.3 + .3 * u ** 5, 0, 1)[:, None]; V[:, 1] = -.02
P.add("mirror_glass", [(V, Q, lin(14, 16, 40) * (1 - mix) + lin(128, 140, 190) * mix)], "glass")
M = []
for x, z, h, tilt in ((-1.55, 8.0, 3.3, .03), (0, 8.5, 4.0, 0), (1.55, 8.0, 3.3, -.03)):
    g = S.Field((x - .7, -.55, z - h / 2 - .3), (x + .7, .2, z + h / 2 + .4), .04); g.path([(x + tilt * h, -.2, z + h * .46), (x, -.2, z - h * .16)], [.36, .13], .04, mirror=False); g.ell((x, -.2, z - h * .42), (.26, .2, .26), .03, mirror=False); a, b = g.mesh(); d = S.normals(a, b); M.append((a, b, np.where(np.abs(d[:, 1:2]) < .62, lin(150, 92, 255), lin(255, 250, 255))))
P.add("mirror_marks", M, "glow"); P.save(A[0])
if len(A) > 1: look(A[1], (0, 0, 7.9), 31, yaw=-14, pitch=2, lens=60, sun=.55)
