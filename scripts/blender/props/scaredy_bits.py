"""Three small things for Scaredy-Cat's detail pass (2026-12-31), one painted mesh each, in the set's own coordinates (Blender x, y, z = Roblox -x, z, y):
sea_top: the water of SEA (s12, s63), waves with dark troughs, broken foam on the crests, a churned patch where the shark comes up.  zoo_bits: bone, straw and claw marks on ZOO's rock (s13, s64).
frost_hand: the end of a frozen arm (s63), 1 stud wide, finger tips at z 0: four fingers, pale nails, white cracks, a ragged frost edge.
blender -b -P scripts/blender/props/scaredy_bits.py -- <sea_top.blend> <zoo_bits.blend> <frost_hand.blend>"""
import sys, bpy, numpy as np; from pathlib import Path; from mathutils.bvhtree import BVHTree; from mathutils import Vector as Q
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import *
R = np.random.default_rng(8); ROOT = Path(__file__).resolve().parents[3]; OUT = sys.argv[-3:]
# ---------------------------------------------------------------- the sea: fine where a lens is near, wide cells far out
def axis(a, b, d, far, g):
    L = [np.arange(a, b, d)]; up, dn, s = [b], [a], d
    while up[-1] < far[1]: s *= g; up.append(up[-1] + s)
    s = d
    while dn[-1] > far[0]: s *= g; dn.append(dn[-1] - s)
    return np.unique(np.concatenate([dn, L[0], up]))
X, Z = axis(-15, 15, .19, (-90, 90), 1.09), axis(-27, 22, .19, (-27, 150), 1.045); x, z = (a.ravel() for a in np.meshgrid(X, Z)); p = np.c_[x, z, z * 0]
bend = 1.3 * np.sin(x * .13 + z * .05) + .9 * S.noise(p, .16) + .35 * S.noise(p, .5); ph = (z + bend) * 2 * np.pi / 6.4; amp = (.2 + .16 * step(-20, 10, z)) * step(-26.6, -21, z) * (.75 + .5 * S.noise(p, .11, 3))
w = ((np.sin(ph) + 1) / 2) ** 1.8; h = amp * (2 * w - .75) + amp * .32 * np.sin((z * .8 + x * .45 + bend) * 2.1) + .05 * S.noise(p, 1.3, 5) * step(-26, -22, z) + .025 * S.noise(p, 3.1, 6) * step(-26, -22, z)
churn = np.clip(1 - np.hypot((x + 5.2) / 7.5, (z - 2.8) / 4.6), 0, 1); h += .16 * churn * S.noise(p, 1.1, 9)
DARK, MID, LIGHT, FOAM = lin(16, 84, 112), lin(34, 136, 154), lin(92, 192, 188), lin(244, 252, 252); wob = p + np.c_[S.noise(p, .9, 21), S.noise(p, .9, 22), z * 0] * .5
lace = np.abs(S.noise(wob * (.55, 1.5, 1), 1.0, 11)); net = np.clip(1 - lace / .13, 0, 1); patch = step(.05, .5, S.noise(p, .22, 13)); lip = step(.93, 1.02, w + .09 * S.noise(p, 1.9, 14)) * step(-.1, .3, S.noise(p * (.45, 1, 1), .55, 15)) * (.55 + .45 * step(-.3, .3, S.noise(p, 4, 19)))
foam = np.clip(np.maximum(lip, net ** 1.5 * patch * step(.3, .8, w) * .6) + step(.12, .6, churn + .22 * S.noise(p, 1.4, 16)) * (.55 + .6 * net) + step(-23.5, -26.3, z + .8 * S.noise(p, .5, 17)) * .9, 0, 1)
c = mix(mix(DARK, MID, step(.05, .55, w)), LIGHT, .8 * step(.6, 1, w)) * (1 + .1 * S.noise(p, .3, 18))[:, None]; c = mix(c, DARK * .9, .45 * step(20, 110, z)); c = mix(c, FOAM, foam); h += .015 * foam
nx = len(X); i, j = np.meshgrid(np.arange(len(Z) - 1), np.arange(nx - 1), indexing="ij"); a = (i * nx + j).ravel(); B = Build(); v = np.c_[-x, z, h]; q = np.c_[a, a + nx, a + nx + 1, a + 1]
if np.cross(v[q[0, 2]] - v[q[0, 0]], v[q[0, 3]] - v[q[0, 1]])[2] < 0: q = q[:, ::-1]
B.add(v, q, c); B.save(OUT[0], "sea_top")
# ---------------------------------------------------------------- on the zoo rock (zoo_rock, scale 1.15, 1.2 down)
with bpy.data.libraries.load(str(ROOT / "library/props/zoo_rock/rock.blend")) as (a, b): b.objects = a.objects
me = [o for o in b.objects if o and o.type == "MESH"][0].data; T = BVHTree.FromPolygons([tuple(np.array(u.co) * 1.15 - (0, 0, 1.2)) for u in me.vertices], [t.vertices[:] for t in me.polygons]); B = Build()
def hit(o, d): p, n, _, _ = T.ray_cast(Q(o), Q(d)); return (None, None) if p is None else (np.array(p), np.array(n))
L, N, C0, C1, WD = [], [], [], [], []
for cx, cz, r, n in ((-2.9, 3.3, 1.1, 90), (-4.2, 1.5, 1.2, 60), (.6, 3.7, 1.0, 45), (2.4, 4.0, .8, 18), (-1.4, 4.2, .9, 30)):         # straw: a bed under him, spilling to the edge
    for _ in range(n):
        x0, z0, th, ln = cx + R.normal() * r * .5, cz + R.normal() * r * .32, R.uniform(0, np.pi), R.uniform(.35, .95); P = [hit((-(x0 + np.cos(th) * ln * t), z0 + np.sin(th) * ln * t, 9), (0, 0, -1)) for t in (-.5, 0, .5)]
        if any(q[0] is None for q in P) or max(q[0][2] for q in P) - min(q[0][2] for q in P) > .25: continue
        up = R.uniform(.02, .11); L.append([P[0][0] + (0, 0, .02), P[1][0] + (0, 0, up), P[2][0] + (0, 0, R.uniform(.02, .16))]); N.append((0, 0, 1)); k = R.uniform(.8, 1.12); C0.append(lin(206, 164, 78) * k); C1.append(lin(240, 208, 124) * k); WD.append(R.uniform(.035, .06))
B.locks(L, N, np.array(WD), .03, C0, C1, 5, 5, .4, lambda t: np.interp(t, (0, .1, .9, 1), (.7, 1, .9, .5)))
b0, nn = hit((2.35, 3.75, 9), (0, 0, -1)); f = S.Field(b0 + (-.95, -.5, -.1), b0 + (.95, .5, .55), .016); d = np.array((.94, .34, 0)); e = np.array((-.34, .94, 0)); m = b0 + (0, 0, .17); f.cap(m - d * .5, m + d * .5, .085, .085, .05, mirror=False)      # bone, Roblox x -2.35
for s in (1, -1):
    for t in (1, -1): f.ell(m + d * .57 * s + e * .1 * t, (.14, .14, .125), .05, mirror=False)
BONE, OLD = lin(240, 230, 204), lin(178, 148, 104); B.skin(f, lambda v: mix(mix(BONE, OLD, .7 * step(.02, .5, S.noise(v, 7))), OLD * .8, .8 * step(.1, .02, v[:, 2] - b0[2])), 1, lambda v: .006 * S.noise(v, 14))
for x0, y0, sl, n in ((-3.0, 1.45, .16, 4), (.9, 1.5, -.2, 4), (3.1, 1.42, .1, 3)):                    # claw marks down the front of the ledge: dark cut, pale chipped edge
    for i in range(n):
        P = [hit((-(x0 + i * .2 + sl * t), 12, y0 + .28 - (.72 + .1 * np.sin(i * 2)) * t), (0, -1, 0)) for t in (0, .33, .66, 1)]
        if any(q[0] is None for q in P) or np.ptp([q[0][1] for q in P]) > .6: continue
        g, nm = np.array([q[0] for q in P]), unit(np.mean([q[1] for q in P], 0)); wv = lambda t: np.interp(t, (0, .12, .8, 1), (.3, 1, .7, .05))
        B.locks([g + nm * .004 + (.018, 0, 0)], [nm], .085, .02, [lin(236, 200, 150)], [lin(226, 184, 132)], 12, 6, .8, wv); B.locks([g + nm * .014], [nm], .05, .02, [lin(108, 66, 38)], [lin(134, 86, 50)], 12, 6, .8, wv)
B.save(OUT[1], "zoo_bits")
# ---------------------------------------------------------------- the frozen hand
B = Build(); f = S.Field((-.6, -.6, -.06), (.6, .6, 1.0), .019); gx, gy, gz = np.meshgrid(*f.ax, indexing="ij"); full = tuple(slice(0, n) for n in f.d.shape)
top = .80 + .1 * S.noise(np.stack([gx, gy, gx * 0], -1).reshape(-1, 3), 7).reshape(gx.shape); q = np.stack([np.abs(gx) - .45, np.abs(gy) - .45, np.abs(gz - .5) - .42], -1); box = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - .085
f._put(full, np.maximum(box, gz - top).astype("f4"), .01, False)
for x0 in (-.265, 0, .265):                                                                          # between the fingers: over both faces and round the tips
    for y0 in (-1, 1): f.path([(x0, y0 * .56, .56), (x0, y0 * .56, .02)], [.012, .034], .03, cut=True, mirror=False)
    f.path([(x0, -.56, .0), (x0, .56, .0)], [.034, .034], .03, cut=True, mirror=False)
CR = [np.array(P, float) for P in ([(-.55, .1, 0), (-.40, .02, 0), (-.36, -.12, 0), (-.18, -.17, 0), (-.13, -.30, 0)], [(-.36, -.12, 0), (-.44, -.24, 0)], [(.55, -.12, 0), (.42, .02, 0), (.40, .17, 0), (.22, .24, 0), (.17, .40, 0), (.05, .55, 0)], [(.40, .17, 0), (.50, .30, 0)], [(.22, .24, 0), (.10, .14, 0)],
    [(-.5, .55, .62), (-.36, .55, .5), (-.42, .55, .36), (-.24, .55, .22), (-.28, .55, .0)], [(.05, .55, .0), (.10, .55, .2), (.24, .55, .32), (.2, .55, .5), (.36, .55, .66)], [(-.14, -.55, .75), (-.2, -.55, .55), (-.06, -.55, .42), (-.12, -.55, .3)])]                      # sharp, branching: over the finger tips and down both faces
BLU, DEEP_, PALE, RIME = lin(128, 188, 234), lin(70, 128, 192), lin(226, 236, 250), lin(246, 251, 255); crack = lambda v: np.min([dist_line(v, c_) for c_ in CR], 0)
def nail(v):                                                                                         # at the finger tips, on the side toward the back of the hand: with the arms up the lens looks at the tips
    o = np.zeros(len(v))
    for x0 in (-.4, -.133, .133, .4): o = np.maximum(o, step(1.12, .95, np.abs((v[:, 0] - x0) / .08) ** 3 + np.abs((v[:, 1] + .36) / .13) ** 3) * (v[:, 2] < .12))
    return o
def hcol(v):
    c = mix(BLU, DEEP_, .3 * step(.0, .7, S.noise(v, 3.2))); c = mix(c, DEEP_ * .7, .8 * step(.05, .02, np.min([np.hypot(np.abs(v[:, 0] - x0), .0) for x0 in (-.265, 0, .265)], 0)) * step(.6, .5, v[:, 2])); c = mix(c, PALE, nail(v))
    c = mix(c, RIME, step(.017, .006, crack(v))); return mix(c, RIME, np.clip(step(.52, .82, v[:, 2] + .16 * S.noise(v, 9)) + .35 * step(.4, .75, S.noise(v, 13)), 0, 1))
v, n = B.skin(f, hcol, 1, lambda v: .012 * nail(v) - .010 * step(.02, .005, crack(v)) + .006 * S.noise(v, 22))
i = R.choice(np.flatnonzero((v[:, 2] > .62) & (np.abs(n[:, 2]) < .5)), 190, replace=False); d = unit(n[i] * .35 + (0, 0, 1) + R.normal(size=(190, 3)) * .3); l = R.uniform(.05, .15, (190, 1)); B.locks(np.stack([v[i] - n[i] * .01, v[i] + d * l * .5 + n[i] * .012, v[i] + d * l], 1), n[i], .06, .045, np.tile(RIME * .96, (190, 1)), np.tile(RIME, (190, 1)), 4, 5, .3)     # frost needles climbing the sleeve
B.save(OUT[2], "frost_hand")
