"""Captain Bolt's suit: homemade but proud. Same helpers and pipeline as suit.py. blender -b -P projects/monster-dad/studio/bolt.py -- [samples 24]
Pieces: torso (with cape), armL, armR, legL, legR, mask, chin. R6 in studs, z up, front -Y; head centre z = 4.5. Renders out/monster-dad/look/bolt_*.png, saves bolt.blend."""
from pathlib import Path; import sys
HERE = Path(__file__).resolve().parent; src = (HERE / "suit.py").read_text(encoding="utf8"); __file__ = str(HERE / "suit.py")
exec(src[:src.index("# ---- torso: foam muscles")])                          # the helpers, the materials and an empty scene
PARTS.clear(); PARTS.update({p: [] for p in ("torso", "cape", "armL", "armR", "legL", "legR", "mask", "chin")})
YEL, AMB, DEEP, WHI, CRE, LINE = C(240, 178, 22), C(206, 128, 14), C(150, 84, 10), C(244, 240, 228), C(206, 198, 178), C(96, 54, 12)
def suit(part, f, budget, paint, quilt=None):                                 # stretchy cloth: fine wrinkles, optional quilted zones, darker in the folds
    v, q = f.mesh(); v = S.smooth(q, v, 2).astype(np.float32); n = S.normals(v, q); d = .012 * S.fbm(v * (1, 1, 1.9), 3.2, 3, 4); col = paint(v, n)
    if quilt is not None:
        w = np.clip(quilt(v, n), 0, 1); u = (np.abs(v[:, 0]) + np.abs(v[:, 1])) / .24; t = v[:, 2] / .24; l = np.minimum(np.abs((u + t) % 1 - .5), np.abs((u - t) % 1 - .5)); g = np.clip(l / .16, 0, 1); d = d + w * .035 * (g - 1); col = mix(col, DEEP, (1 - g) * w * .55)
    cav = np.clip((d - S.smooth(q, d, 10)) / .012, -1, 1); col = mix(col, col * .55, np.clip(-n[:, 2] * .55, 0, .5)); col = mix(col, col * .7, np.clip(-cav, 0, 1) * .6); col = mix(col, np.minimum(col * 1.25, 1), np.clip(cav, 0, 1) * .4)
    o = mk(part, v + n * d[:, None], q, col, cloth); m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, budget / (2 * len(q))); return v, n
def on(v, n, p, lift=.02):                                                    # nearest point of the cloth, lifted off it
    j = ((v - np.array(p, float)) ** 2).sum(1).argmin(); return v[j] + n[j] * lift
def piping(part, v, n, pts, r=.032, col=WHI, steps=26):
    P = np.array(pts, float); k = np.linspace(0, len(P) - 1, steps); L = [on(v, n, P[min(int(t), len(P) - 2)] * (1 - (t - min(int(t), len(P) - 2))) + P[min(int(t), len(P) - 2) + 1] * (t - min(int(t), len(P) - 2))) for t in k]
    L = [L[0]] + [b for a, b in zip(L, L[1:]) if np.linalg.norm(b - a) > .02]; A = np.array(L); [A.__setitem__(slice(1, -1), (A[:-2] + 2 * A[1:-1] + A[2:]) / 4) for _ in range(3)]; L = list(A); tube(part, L, [r] * len(L), col, col, 7, max(steps, len(L)))      # two samples on one point have no direction: NaN
def plate(part, poly, y0, y1, face, side, bevel=.035):                        # a flat foam shape (x, z outline) standing off the chest, bevelled
    P = np.array(poly, float); c = P.mean(0); a = P + (P - c) / np.linalg.norm(P - c, axis=1, keepdims=True) * bevel; N = len(P); vs = [(x, y0, z) for x, z in a] + [(x, y1 + .02, z) for x, z in a] + [(x, y1, z) for x, z in P]
    Q = [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)] + [(N + i, N + (i + 1) % N, 2 * N + (i + 1) % N, 2 * N + i) for i in range(N)] + [tuple(range(2 * N, 3 * N))]
    me = [side] * (2 * N) + [face] * N; import mathutils; area = sum(P[i][0] * P[(i + 1) % N][1] - P[(i + 1) % N][0] * P[i][1] for i in range(N)); Q = Q if area > 0 else [q[::-1] for q in Q]
    tri = [t for t in mathutils.geometry.tessellate_polygon([[Vector((x, z, 0)) for x, z in P]])]; Q = Q[:-1] + [tuple(2 * N + i for i in (t if ((P[t[1]] - P[t[0]])[0] * (P[t[2]] - P[t[0]])[1] - (P[t[1]] - P[t[0]])[1] * (P[t[2]] - P[t[0]])[0]) > 0 else t[::-1])) for t in tri]
    Q = [x for q in Q for x in ([q] if len(q) == 3 else [(q[0], q[1], q[2]), (q[0], q[2], q[3])])]      # all triangles: mk needs one face size
    mk(part, vs, Q, np.array(me), foam)
Rr = lambda v, x0, x1, k=.05: 1 / (1 + np.exp(-(v - x0) / k)) * 1 / (1 + np.exp((v - x1) / k))
# ---- torso
f = S.Field((-1.5, -1.1, 1.75), (1.5, 1.1, 4.45), .026); box(f, (0, 0, 3), (1.05, .58, 1.05), .2); box(f, (.48, -.5, 3.5), (.45, .2, .3), .15, .05); f.ell((.8, .05, 3.95), (.4, .5, .2), .1); f.ell((.72, .42, 3.55), (.36, .22, .34), .1)
for i in range(3): box(f, (.25, -.57, 3.0 - i * .27), (.22, .09, .115), .07, .035)
f.path([(1.0, -.3, 3.3), (.92, -.5, 2.9), (.8, -.52, 2.5)], [.12, .1, .08], .07)
def ptorso(v, n): x = np.abs(v[:, 0]); c = mix(np.tile(YEL, (len(v), 1)), AMB, Rr(x, .74, 9) * Rr(v[:, 2], 2.2, 3.5, .06)); return mix(c, WHI, Rr(v[:, 2], 3.86 - .0, 9, .02) * Rr(x, -9, .62, .03))
v, n = suit("torso", f, 11000, ptorso, lambda v, n: Rr(np.abs(v[:, 0]), .8, 9) * Rr(v[:, 2], 2.25, 3.45, .05)); say("torso")
for s in (-1, 1): piping("torso", v, n, [(s * .62, -.75, 3.86), (s * .74, -.7, 3.5), (s * .76, -.75, 3.1), (s * .7, -.75, 2.3)]); piping("torso", v, n, [(s * .62, .75, 3.86), (s * .74, .7, 3.4), (s * .7, .75, 2.3)])
piping("torso", v, n, [(-.62, -.75, 3.86), (0, -.8, 3.78), (.62, -.75, 3.86)])
B = np.array([(.16, .52), (-.3, -.06), (-.04, -.06), (-.2, -.56), (.32, .1), (.05, .1), (.36, .52)]) * (1.02, 1.0); ZB = 3.42
plate("torso", [(x * 1.22, z * 1.16 + ZB) for x, z in B], -.62, -.80, LINE, LINE); plate("torso", [(x, z + ZB) for x, z in B], -.70, -.90, WHI, CRE)
f = S.Field((-1.4, -1.0, 1.85), (1.4, 1.0, 2.5), .026); box(f, (0, 0, 2.17), (1.12, .65, .13), .1); v, q = f.mesh(); n = S.normals(v, q); o = mk("torso", v, q, mix(np.tile(WHI, (len(v), 1)), CRE, np.clip(-n[:, 2], 0, 1)), foam); m = o.modifiers.new("d", "DECIMATE"); m.ratio = .12
plate("torso", [(-.34, 2.0), (.34, 2.0), (.34, 2.36), (-.34, 2.36)], -.6, -.74, C(226, 178, 60), C(150, 104, 30)); plate("torso", [(x * .3, z * .27 + 2.18) for x, z in B], -.7, -.79, LINE, LINE, .01)
for s in (-1, 1):
    for x in (.6, .88): plate("torso", [(s * x - .1, 2.05), (s * x + .1, 2.05), (s * x + .1, 2.31), (s * x - .1, 2.31)], -.6, -.76, C(222, 214, 192), CRE, .02)     # pouches
    tube("torso", [(s * .84, -.5, 3.96), (s * .86, -.66, 3.9), (s * .84, -.7, 3.82)], [.12, .15, .05], C(226, 178, 60), C(190, 136, 40), 12, 8)              # cape clasps
# ---- cape: a real sheet with folds, hung from the shoulders, its end on the floor
NU, NV = 64, 46; U, W_ = np.meshgrid(np.linspace(-1, 1, NU), np.linspace(0, 1, NV)); drop = np.minimum(W_ * 4.9, 3.92); trail = np.maximum(W_ * 4.9 - 3.92, 0)
wid = 1.0 + .5 * W_; fold = (.05 + .13 * W_) * np.sin(U * 13 + 1.2 * np.sin(W_ * 3)) + .05 * W_ * np.sin(U * 27 + 2); X_ = U * wid; Y_ = .86 + .22 * W_ + fold * (1 - .55 * np.clip(trail, 0, 1)) + trail * .95; Z_ = 4.02 - drop + .02 + np.where(trail > 0, .05 + .06 * (1 + np.sin(U * 13)) * np.clip(1.2 - trail, 0, 1), 0) + .1 * (1 - U * U) * (1 - W_)
for side in (0, 1):                                                           # gold outside, white lining
    vs = np.c_[X_.ravel(), (Y_ - (.03 if side else 0)).ravel(), Z_.ravel()]; Q = [(i * NU + j, i * NU + j + 1, (i + 1) * NU + j + 1, (i + 1) * NU + j) for i in range(NV - 1) for j in range(NU - 1)]; Q = [q[::-1] for q in Q] if side else Q
    sh = np.clip(.62 + 2.6 * fold.ravel(), .42, 1.1)[:, None]; base = np.tile(CRE if side else C(226, 150, 12), (len(vs), 1)); hem = (W_.ravel() > .955) | (np.abs(U.ravel()) > .955); base[hem] = WHI; mk("cape", vs, Q, base * sh, cloth)
say("cape")
# ---- arms and legs
for s, a, l in ((-1, "armR", "legR"), (1, "armL", "legL")):
    X = s * 1.53; f = S.Field((s * 1.5 - .9, -.95, 1.6), (s * 1.5 + .9, .95, 4.35), .026); box(f, (X, 0, 3), (.52, .53, 1.03), .18, mirror=False); f.ell((X + s * .05, 0, 3.74), (.57, .6, .36), .08, mirror=False); f.ell((X, -.16, 3.25), (.5, .5, .28), .07, mirror=False)
    v, n = suit(a, f, 5200, lambda v, n: mix(np.tile(YEL, (len(v), 1)), AMB, Rr(np.abs(v[:, 1]), -9, .2, .03) * Rr(v[:, 2], 2.4, 3.3, .04)), lambda v, n: Rr(np.abs(v[:, 1]), -9, .2, .03) * Rr(v[:, 2], 2.45, 3.25, .04)); piping(a, v, n, [(X - .6, -.6, 3.42), (X, -.8, 3.36), (X + .6, -.6, 3.42), (X + s * .1 + .6, .6, 3.42), (X, .8, 3.36), (X - .6, .6, 3.42), (X - .6, -.6, 3.42)], steps=34)
    f = S.Field((s * 1.5 - 1, -1, 1.7), (s * 1.5 + 1, 1, 3.0), .026); box(f, (X, 0, 2.24), (.58, .6, .28), .17, mirror=False); box(f, (X, 0, 2.6), (.66, .68, .09), .07, .06, mirror=False)
    v, n = suit(a, f, 2600, lambda v, n: mix(np.tile(WHI, (len(v), 1)), CRE, Rr(v[:, 2], 2.47, 2.52, .012)))
    for i in (-1, 0, 1): stitch(a, v, n, [(X + i * .24, -.8, 2.42), (X + i * .24, -.8, 2.02)], C(150, 140, 120), .1, .06, .012)
    plate(a, [(X + x * .42, z * .34 + 2.62) for x, z in B], -.7, -.78, C(226, 178, 60), C(150, 104, 30), .01)
    X = s * .51; f = S.Field((s * .5 - .9, -1.1, -.12), (s * .5 + .9, .95, 2.3), .026); box(f, (X, 0, 1.15), (.49, .52, .9), .16, mirror=False); f.ell((X, -.12, 1.6), (.5, .54, .36), .08, mirror=False)
    v, n = suit(l, f, 4600, lambda v, n: mix(np.tile(YEL, (len(v), 1)), AMB, Rr(s * v[:, 0], .84, 9, .03)), lambda v, n: Rr(s * v[:, 0], .84, 9, .03)); piping(l, v, n, [(s * .8, -.7, 2.05), (s * .84, -.7, 1.4), (s * .82, -.7, .9)], .028)
    f = S.Field((s * .5 - 1, -1.2, -.12), (s * .5 + 1, 1, 1.3), .026); box(f, (X, 0, .42), (.55, .58, .42), .15, mirror=False); box(f, (X, -.3, .2), (.54, .5, .2), .14, .08, mirror=False); box(f, (X, 0, .86), (.62, .65, .08), .06, .05, mirror=False)
    v, n = suit(l, f, 3000, lambda v, n: mix(mix(np.tile(WHI, (len(v), 1)), CRE, Rr(v[:, 2], .72, .77, .012)), C(120, 96, 66), Rr(v[:, 2], -9, .1, .01)))
    plate(l, [(X - .3, .84), (X + .3, .84), (X, 1.2)], -.55, -.7, C(226, 178, 60), C(150, 104, 30), .02)
say("limbs")
# ---- domino mask on the head's curve (radius .6), brows flaring up into two points; and the big chin
DARK, GOLD = C(44, 28, 34), C(240, 178, 22); M, N_ = 97, 27; RI, RO = .606, .655; HA, HZ, HW, HH = .273, 4.56, .205, .128      # a dark band; the holes sit where Faces.luau draws the eyes
def edge(t): at = abs(t); return 4.385 + .2 * max(0, at - .6), 4.79 + .05 * at + .62 * max(0, at - .55) ** 1.3
def hole(a, z): d = (abs(a) - HA) / HW, (z - HZ) / HH; return math.hypot(*d)
pts, keep = {}, []
for i in range(M):
    t = -1 + 2 * i / (M - 1); lo, hi = edge(t)
    for j in range(N_): pts[i, j] = [t * 1.3, lo + (hi - lo) * j / (N_ - 1)]
keep = [(i, j) for i in range(M - 1) for j in range(N_ - 1) if hole((pts[i, j][0] + pts[i + 1, j + 1][0]) / 2, (pts[i, j][1] + pts[i + 1, j + 1][1]) / 2) > 1]
from collections import Counter
E = Counter(frozenset(e) for i, j in keep for e in (((i, j), (i + 1, j)), ((i + 1, j), (i + 1, j + 1)), ((i + 1, j + 1), (i, j + 1)), ((i, j + 1), (i, j)))); rim = [e for e, n in E.items() if n == 1]
for p in {p for e in rim for p in e}:                                         # the holes' stepped edge pulled onto a clean oval
    a, z = pts[p]; h = hole(a, z)
    if h < 1.6: s = math.copysign(1, a); pts[p] = [s * (HA + (abs(a) - HA) / h), HZ + (z - HZ) / h]
used = sorted({p for i, j in keep for p in ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1))}); ix = {p: k for k, p in enumerate(used)}; n = len(used); vs, cs = [], []
for r in (RO, RI):
    for p in used: a, z = pts[p]; i, j = p; g = min(j, N_ - 1 - j) < 2 or hole(a, z) < 1.02; vs.append((r * math.sin(a), -r * math.cos(a), z)); cs.append(GOLD if g and r == RO else DARK if r == RO else DARK * .5)
Q = [(ix[i, j], ix[i + 1, j], ix[i + 1, j + 1], ix[i, j + 1]) for i, j in keep]; Q += [tuple(k + n for k in q[::-1]) for q in Q]
D_ = {(q[k], q[(k + 1) % 4]) for q in Q[:len(keep)] for k in range(4)}; Q += [(b, a, a + n, b + n) for a, b in D_ if (b, a) not in D_]
mk("mask", vs, Q, np.array(cs), foam)
SK = C(226, 174, 136); f = S.Field((-.6, -1.05, 3.6), (.6, -.1, 4.4), .014); box(f, (0, -.5, 4.05), (.23, .16, .085), .07, .04); f.cap((0, -.675, 4.1), (0, -.675, 3.98), .018, .018, .02, cut=True)
v, q = f.mesh(); v = S.smooth(q, v, 3); n = S.normals(v, q); o = mk("chin", v, q, mix(np.tile(SK, (len(v), 1)), SK * .55, np.clip(1 - np.abs(v[:, 0]) / .045, 0, 1) * .6 * (v[:, 1] < -.6)), foam); m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, 1400 / (2 * len(q))); say("mask, chin")
for p in PARTS:
    dg = bpy.context.evaluated_depsgraph_get()
    for o in PARTS[p]:
        if o.modifiers: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); o.modifiers.clear(); o.data = me
    with bpy.context.temp_override(active_object=PARTS[p][0], selected_editable_objects=PARTS[p]): bpy.ops.object.join()
    PARTS[p] = PARTS[p][0]; PARTS[p].name = p; print("[bolt]", p, sum(len(x.vertices) - 2 for x in PARTS[p].data.polygons), "tris", flush=True)
for p, o in PARTS.items(): assert np.isfinite([c for v in o.data.vertices for c in v.co]).all(), p
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "bolt.blend")); say("saved")
