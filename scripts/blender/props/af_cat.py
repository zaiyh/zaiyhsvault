"""The cat that leaves in Asleep First s8: a silver tabby with a white bib and socks, mid-walk, tail up, ears turned out, lids half down (it has had enough of the drums).
Proportions read off side and front photos of walking cats on Wikimedia Commons (looked at, not kept); head and ears about a third bigger than life, for phone size.
Front -Y, ground z = 0, back 1.15 studs. One painted mesh per moving part: body head tail legFL legFR legBL legBR (L = -x), format of af_dog, so push_kit.py loads it.
  blender -b -P scripts/blender/props/af_cat.py      -> library/props/af_cat/af_cat_vc.npz + joints.json
  blender -b -P scripts/blender/props/asleep_look.py -- cat_front cat_side cat_s8"""
import sys, json, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import Build, arc, dist_line, mix, near, step, unit
from mathutils.kdtree import KDTree
ROOT = Path(__file__).resolve().parents[3]; OUT = ROOT / "library/props/af_cat"; R = np.random.default_rng(8); C = lambda *c: np.array(c) / 255
SILVER, PALE, DARK, WHITE, PINK, INK, MINT = C(172, 174, 194), C(206, 208, 222), C(62, 60, 82), C(246, 246, 252), C(236, 150, 164), C(24, 22, 34), C(122, 232, 186)
JOINT = {"body": (0, 0, .9), "head": (0, -.88, 1.26), "tail": (0, .76, 1.02), "legFL": (-.14, -.52, .84), "legFR": (.14, -.52, .84), "legBL": (-.14, .5, .86), "legBR": (.14, .5, .86)}
# shoulder, elbow, wrist, ball of the paw  /  hip, knee, hock, ball of the paw
LEG = {"legFL": [(-.13, -.52, .82), (-.155, -.6, .55), (-.135, -.86, .33), (-.125, -.95, .14)], "legFR": [(.13, -.5, .82), (.155, -.37, .55), (.14, -.43, .24), (.135, -.45, .055)],
       "legBL": [(-.12, .5, .84), (-.17, .47, .52), (-.14, .86, .33), (-.135, .87, .07)], "legBR": [(.12, .46, .84), (.175, .2, .53), (.145, .48, .27), (.14, .38, .055)]}
TAIL = arc([(0, .6, .98), (0, .82, 1.06), (0, 1.0, 1.26), (0, 1.03, 1.55), (.01, 1.0, 1.84), (.03, 1.07, 2.08), (.06, 1.24, 2.17), (.08, 1.36, 2.1)], 40)
HC = np.array((0, -1.06, 1.43))                                            # middle of the skull

def leg(f, n):
    a, b, c, d = LEG[n]; hind = n[3] == "B"; k = .07
    f.path([a, b, c, d], [.15, .092, .058, .062] if hind else [.12, .078, .062, .064], k, mirror=False)
    if hind: f.ell(tuple((np.array(a) * .55 + np.array(b) * .45)), (.1, .2, .24), .08, mirror=False)
    t = np.array(d); f.ell(tuple(t + (0, -.045, -.0)), (.085, .115, .055), .03, mirror=False)
    for x in (-.048, -.017, .017, .048): f.ell(tuple(t + (x, -.135 + abs(x) * .5, -.006)), (.024, .04, .038), .012, mirror=False)
def torso(f):
    f.ell((0, -.5, .88), (.215, .3, .285), .1); f.ell((0, .0, .91), (.205, .56, .24), .14); f.ell((0, .46, .905), (.21, .33, .25), .1)
    f.ell((.1, -.46, 1.03), (.07, .16, .12), .07); f.ell((.1, .45, 1.0), (.09, .2, .12), .08)
    f.cap((0, -.58, .98), (0, -.95, 1.33), .2, .165, .12); f.ell((0, -.74, .98), (.14, .12, .2), .1)
def tail(f): f.path([tuple(p) for p in TAIL], list(np.interp(np.linspace(0, 1, 40), (0, .15, .5, .85, 1), (.085, .078, .082, .084, .05))), .03, mirror=False)
LO, HI = (-.5, -1.35, -.05), (.5, 1.6, 2.35)
def field(res, *fs, lo=LO, hi=HI):
    f = S.Field(lo, hi, res); [g(f) for g in fs]; return f
u = field(.03, torso, tail, *[lambda f, n=n: leg(f, n) for n in LEG]); uv, uq = u.mesh(); uv = S.smooth(uq, uv.astype("f8"), 1); un = S.normals(uv.astype("f4"), uq); KD = KDTree(len(uv)); [KD.insert(p, i) for i, p in enumerate(uv)]; KD.balance()
def lean(v, n):                                                             # parts shade as the one skin they were: no crease at a shoulder
    o = n.copy()
    for i, p in enumerate(v):
        _, j, d = KD.find(p); o[i] = n[i] + (un[j] - n[i]) * np.clip((.09 - d) / .05, 0, 1)
    return unit(o)

# ---------- the coat
def coat(v):
    x, y, z = v.T; w = y + .05 * S.noise(v, 5, 1) + .1 * np.abs(x)
    s = np.sin(w * 2 * np.pi / .205 + .9 * S.noise(v, 3, 2)); band = step(.0, .5, s) * step(.66, .84, z + .05 * S.noise(v, 9, 3)) * step(-.98, -.8, y)
    c = mix(mix(PALE, SILVER, step(.72, .95, z)), DARK, .86 * band); c = mix(c, DARK, .92 * step(.075, .035, np.abs(x) + .015 * S.noise(v, 14, 4)) * step(.95, 1.05, z) * step(-.95, -.8, y))
    belly = step(.76, .68, z + .03 * S.noise(v, 8, 5)); bib = step(.0, .1, -(y + .56) - (z - .86) * .42 - np.abs(x) * .55 + .03 * S.noise(v, 9, 6)); return mix(c, WHITE, np.maximum(belly, bib))
def legcoat(n):
    L = LEG[n]; zs = L[3][2]
    def g(v):
        x, y, z = v.T; c = coat(v * (1, 1, 1) + (0, 0, .0)); up = z - zs; base = mix(PALE, SILVER, step(.3, .7, z)); ring = step(.15, .55, np.sin(up * 2 * np.pi / .125 + .8 * S.noise(v, 5, 7)))
        low = mix(base, DARK, .8 * ring); c = mix(low, c, step(.66, .8, z)) if n[3] == "F" else mix(low, mix(mix(PALE, SILVER, .8), DARK, .84 * step(.05, .5, np.sin((y * .8 + z * .6) * 2 * np.pi / .2 + S.noise(v, 3, 2)))), step(.4, .52, z))
        if n[3] == "B": c = mix(c, coat(v), step(.84, .96, z))
        inner = step(.1, .05, np.abs(x)) * step(.75, .6, z); sock = step(.2, .15, up + .03 * S.noise(v, 10, 8)); return mix(c, WHITE, np.maximum(inner * .8, sock)) * (1 - .35 * (step(.026, .012, np.min(np.abs((x - L[3][0])[:, None] - np.array((-.033, 0, .033))), 1) * 2.2) * step(L[3][1] - .1, L[3][1] - .14, y) * step(.0, .03, up + .02)))[:, None]
    return g
def tailcoat(v):
    t = np.linspace(0, 1, 40); i = np.argmin(((v[:, None] - TAIL[None]) ** 2).sum(-1), 1); u_ = t[i]; c = mix(SILVER, DARK, .88 * step(-.1, .35, np.sin(u_ * 2 * np.pi * 7.5 + .5 * S.noise(v, 6, 9)))); c = mix(c, coat(v), step(.1, .04, u_)); return mix(c, WHITE, step(.86, .9, u_))
def fuzz(B, v, n, col, N, flow, L=.085, w=.034, lift=.1, skip=None):          # short hairs lying on the skin: three triangles each, seen from outside only
    i = R.choice(len(v), N * 2); p, m = v[i], n[i]
    if skip is not None: k = ~skip(p); p, m = p[k], m[k]
    p, m = p[:N], m[:N]; d = flow(p); d = unit(d - m * (d * m).sum(1, keepdims=True) + R.normal(0, .09, p.shape)); s = unit(np.cross(d, m)); l = (L * R.uniform(.7, 1.25, len(p)))[:, None]; ww = (w * R.uniform(.7, 1.2, len(p)))[:, None]
    a = p - m * .006; mid = p + d * l * .5 + m * l * lift * .45; tip = p + d * l + m * l * lift; V = np.stack([a - s * ww * .35, a + s * ww * .35, mid + s * ww * .5, mid - s * ww * .5, tip], 1).reshape(-1, 3)
    c = col(p) * R.uniform(.95, 1.05, (len(p), 1)); cc = np.stack([c * .93, c * .93, c, c, mix(c, WHITE, np.full(len(c), .12))], 1).reshape(-1, 3); o = np.arange(len(p))[:, None] * 5
    q = np.concatenate([o + np.array((0, 1, 2, 3)), o + np.array((3, 2, 4, 4))]); g = np.cross(V[q[0, 1]] - V[q[0, 0]], V[q[0, 2]] - V[q[0, 0]]); q = q if g @ m[0] > 0 else np.concatenate([o + np.array((3, 2, 1, 0)), o + np.array((4, 2, 3, 3))])
    B.add(V, q, cc, np.repeat(unit(m + d * .12), 5, 0))

P = {k: Build() for k in JOINT}
def skin(part, f, col, k=1):
    v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), k); n = lean(v, S.normals(v.astype("f4"), q)); P[part].add(v, q, np.clip(col(v), 0, 1) * (1 + .05 * S.noise(v * (40, 14, 40), 1))[:, None], n); return v, n
v, n = skin("body", field(.031, torso), coat); fuzz(P["body"], v, n, coat, 2100, lambda p: np.c_[p[:, 0] * .3, np.ones(len(p)), -.35 - .5 * (p[:, 1] < -.6)], skip=lambda p: (p[:, 2] > 1.25) & (p[:, 1] < -.8))
for L in LEG: v, n = skin(L, field(.026, lambda f: leg(f, L), lo=(-.45, -1.25, -.05), hi=(.45, 1.15, 1.1)), legcoat(L)); fuzz(P[L], v, n, legcoat(L), 330, lambda p: np.c_[p[:, 0] * 0, np.full(len(p), .3), -np.ones(len(p))], .055, .026, .08, lambda p, L=L: p[:, 2] < LEG[L][3][2] + .09)
v, n = skin("tail", field(.027, tail), tailcoat); along = np.gradient(TAIL, axis=0); fuzz(P["tail"], v, n, tailcoat, 620, lambda p: unit(along[np.argmin(((p[:, None] - TAIL[None]) ** 2).sum(-1), 1)]), .085, .036, .22)

# ---------- the head
B = P["head"]; H = lambda *p: HC + np.array(p); EYE = H(.118, -.2, .012)
f = S.Field(HC - .5, HC + .5, .0185); f.ell(tuple(H(0, .02, .02)), (.255, .235, .215), .06); f.ell(tuple(H(.13, -.07, -.07)), (.135, .14, .115), .07)          # skull, cheeks
f.cap(tuple(H(0, -.16, .03)), tuple(H(0, -.27, -.045)), .075, .05, .06); f.ell(tuple(H(.048, -.25, -.088)), (.064, .066, .05), .025); f.ell(tuple(H(0, -.215, -.135)), (.06, .07, .04), .03)          # bridge, whisker pads, chin
f.ell(tuple(EYE + (.0, -.035, 0)), (.062, .05, .05), .03, cut=True); f.cap(tuple(H(0, .05, -.1)), tuple(H(0, .17, -.17)), .16, .15, .08)
M = lambda v: np.c_[np.abs(v[:, 0]), v[:, 1:]] - HC                          # both halves as one
LINES = [([(.0, -.1, .22), (.0, -.19, .15)], .016), ([(.05, -.06, .23), (.045, -.17, .165), (.055, -.215, .1)], .015), ([(.1, -.02, .22), (.105, -.14, .17), (.07, -.21, .085)], .014), ([(.19, -.13, .0), (.25, -.03, -.03), (.26, .08, -.05)], .015), ([(.17, -.15, -.055), (.23, -.06, -.1), (.235, .04, -.13)], .014), ([(.16, .03, .2), (.14, .14, .18), (.11, .22, .12)], .02), ([(.05, .06, .235), (.045, .17, .19), (.04, .24, .1)], .02)]
def face(v):
    m = M(v); x, y, z = m.T; c = mix(PALE, SILVER, step(-.1, .1, z)); d = np.min(np.stack([dist_line(m, np.array(L)) / r for L, r in LINES]), 0); c = mix(c, DARK, .9 * step(1.35, .75, d))
    blaze = step(.05, .025, x - .02 * step(.0, -.08, z) + .006 * S.noise(v, 20, 3)) * (y < -.1) * step(.13, .07, z); muz = step(1.1, .9, np.linalg.norm((m - (.03, -.23, -.1)) / (.13, .14, .085), axis=1)); jaw = step(-.09, -.12, z + .25 * (x - .1).clip(0)); c = mix(c, WHITE, np.maximum(np.maximum(blaze, muz), jaw))
    e = np.linalg.norm((m - (EYE - HC)) / (.088, .12, .072), axis=1); c = mix(c, WHITE, .75 * step(1.5, 1.25, e)); c = mix(c, INK, step(1.12, .95, e)); c = mix(c, INK, .85 * step(.016, .008, dist_line(m, np.array([(.085, -.25, -.01), (.055, -.27, -.045)]))))                      # dark rim and tear line
    mouth = np.minimum(dist_line(m, np.array([(0, -.33, -.075), (0, -.31, -.112)])), dist_line(m, arc([(0, -.31, -.112), (.035, -.3, -.132), (.075, -.27, -.126), (.098, -.24, -.116)], 9))); c = mix(c, C(92, 62, 84), step(.017, .008, mouth) * (y < -.17)); return c
v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), 1); n = S.normals(v.astype("f4"), q); B.add(v, q, face(v), n)
def bare(p): m = M(p); return (np.linalg.norm((m - (EYE - HC)) / (.125, .17, .115), axis=1) < 1) | ((m[:, 0] < .05) & (m[:, 1] < -.12) & (m[:, 2] < .14)) | (np.linalg.norm((m - (0, -.3, -.07)) / (.12, .1, .1), axis=1) < 1) | (m[:, 2] < -.2)
fuzz(B, v, n, face, 1150, lambda p: (p - H(0, -.34, -.05)) * (1, .9, 1), .05, .022, .07, bare)
for s in (1, -1):
    mir = np.array((s, 1, 1)); e = HC + (EYE - HC) * mir + (0, .03, 0)
    def eyeball(r, c, off=(0, 0, 0), sq=(1, .8, .92)): B.ball(e + np.array(off) * mir, np.array(sq) * r, c, 20, 14)
    eyeball(.07, MINT); B.ball(e + np.array((-.004, -.026, 0)) * mir, (.03, .036, .05), INK, 16, 10); B.ball(e + np.array((.016, -.056, .02)), (.013, .009, .013), WHITE, 8, 6)
    # upper lid: a hood that cuts the eye flat across the top, lower to the nose
    a = np.linspace(-1, 1, 11); b = np.linspace(0, 1, 6); G = []
    for bb in b:
        for aa in a: th, ph = aa * 1.45, 1.5 - bb * (1.2 + .12 * aa * -1); r = .077; G.append(e + np.array((np.sin(th) * np.cos(ph) * r, -np.cos(th) * np.cos(ph) * r * .84, np.sin(ph) * r * .94)) * mir)
    q = [(i * 11 + j, i * 11 + j + 1, (i + 1) * 11 + j + 1, (i + 1) * 11 + j) for i in range(5) for j in range(10)]; q = [t[::-1] for t in q] if s > 0 else q; G = np.array(G); t0 = q[22]; q = q if np.cross(G[t0[1]] - G[t0[0]], G[t0[2]] - G[t0[0]]) @ (G[t0[0]] - e) > 0 else [t[::-1] for t in q]
    B.add(G, q, np.repeat(np.array([SILVER, SILVER, SILVER * .95, SILVER * .9, DARK, INK]), 11, 0), unit(G - e))
    # ear: a curled leaf, fur outside, pink inside
    U, W = np.linspace(-1, 1, 13), np.linspace(0, 1, 10); root, up = H(.158 * s, .03, .15), unit(np.array((.36 * s, .05, 1.))); out = unit(np.array((.5 * s, -1, .1))); out = unit(out - up * (out @ up)); side = np.cross(up, out); wid = np.interp(W, (0, .15, .4, .7, .9, 1), (.15, .152, .125, .072, .03, .008))
    def leaf(g): return np.array([root + up * .3 * w + side * np.sin(a * 1.15) * (k - g * min(1, k / .05)) / np.sin(1.15) - out * (np.cos(a * 1.15) - .35) * k * .75 + out * g * 1.1 + out * .04 * w for w, k in zip(W, wid) for a in U])
    for g, inner in ((0, False), (.02, True)):
        X = leaf(g); q = [(i * 13 + j, i * 13 + j + 1, (i + 1) * 13 + j + 1, (i + 1) * 13 + j) for i in range(9) for j in range(12)]; t0 = q[30]; want = out if inner else -out; q = q if np.cross(X[t0[1]] - X[t0[0]], X[t0[2]] - X[t0[0]]) @ want > 0 else [t[::-1] for t in q]
        aa, ww = np.tile(np.abs(U), 10), np.repeat(W, 13); col = mix(mix(PINK, PINK * .8, step(.5, .0, aa) * step(.8, .1, ww)), WHITE, step(.72, .9, aa)) if inner else mix(mix(np.broadcast_to(SILVER, (130, 3)), DARK, step(.55, .95, ww)), DARK, .5 * step(.7, 1, aa) * step(.0, .5, ww)); B.add(X, q, col)
    X = np.concatenate([leaf(0), leaf(.02)]); rim = [i * 13 for i in range(10)] + [9 * 13 + 12 - 0] + [i * 13 + 12 for i in range(8, -1, -1)]; q = [(a, b, b + 130, a + 130) for a, b in zip(rim, rim[1:])]; mid_ = X.mean(0); q = [t if np.cross(X[t[1]] - X[t[0]], X[t[2]] - X[t[0]]) @ (X[t[0]] - mid_) > 0 else t[::-1] for t in q]; B.add(X, q, np.tile(mix(np.broadcast_to(SILVER, (130, 3)), DARK, step(.4, .9, np.repeat(W, 13))), (2, 1)), unit(X - root))
    tf = [[root + up * .02 + side * x + out * .03, root + up * .1 + side * x * .6 + out * .07, root + up * .2 + side * x * .2 + out * .06] for x in np.linspace(-.1, .1, 6)]; B.locks(tf, [out] * 6, .035, .012, np.broadcast_to(WHITE, (6, 3)), np.broadcast_to(WHITE, (6, 3)), 4, 4, .7)                                                # the tuft in the ear
    for i, (dz, up_) in enumerate(((.012, .05), (-.008, .0), (-.028, -.06))): B.tube(arc([H(s * .085, -.285, -.085 + dz), H(s * .24, -.33, -.07 + dz + up_ * .6), H(s * .41, -.29, -.1 + dz + up_ * 1.3)], 8), np.linspace(.0062, .0022, 8), WHITE, 4)
nose = S.Field(HC + (-.1, -.42, -.13), HC + (.1, -.2, .03), .0095); nose.ell(tuple(H(0, -.315, -.042)), (.042, .03, .021), .01); nose.ell(tuple(H(0, -.32, -.062)), (.016, .024, .02), .012); B.skin(nose, lambda v: mix(np.broadcast_to(PINK, v.shape), PINK * .45, 1.6 * np.maximum(near(v, H(.026, -.335, -.052), (.014, .03, .01)), near(v, H(-.026, -.335, -.052), (.014, .03, .01)))), 1)

D, tot = {}, 0; y_up = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1).astype("f4"); lo, hi = np.full(3, 9.), np.full(3, -9.)
for k, b in P.items():
    v, c, n, q = np.vstack(b.V), np.clip(np.vstack(b.C), 0, 1), unit(np.vstack(b.N).astype("f8")), np.vstack(b.F); t = np.concatenate([q[:, :3], q[q[:, 2] != q[:, 3]][:, [0, 2, 3]]]); t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]; assert len(t) <= 20000 and len(v) < 60000, (k, len(t))
    m = k + "_0"; D[m + "_v"], D[m + "_n"], D[m + "_c"], D[m + "_f"] = y_up(v), y_up(n), (c * 255).round().astype("u1"), t.astype("u2"); tot += len(t); lo, hi = np.minimum(lo, v.min(0)), np.maximum(hi, v.max(0)); print("[cat]", k, len(t), "tris")
OUT.mkdir(parents=True, exist_ok=True); np.savez_compressed(OUT / "af_cat_vc.npz", **D); json.dump({k: [p[0], p[2], -p[1]] for k, p in JOINT.items()}, open(OUT / "joints.json", "w")); print("[cat] total", tot, "size", (hi - lo).round(2), "from", lo.round(2), "to", hi.round(2))
