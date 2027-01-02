"""The dungeon cave (F Class s66-s71), without its giant. cave_shell (hall 60 wide, 80 long, 30 high), cave_floor (flat where people walk), hole_slab (rock face 14 x 10 with a dog-sized hole), fur_tuft, pillar (thin, 17 high), stalag_a/b/c, stalac (hanging cluster), ribs (giant rib cage half in the ground), bone_pile,
long_bone, beast_skull, claw (a big paw for the front of the lens), nest, blanket (a monster's), eyes_a/b/c (pairs, glow), mushroom. blender -b -P scripts/blender/props/dungeon_kit.py -- <out.blend>. Floor z 0, front -Y. Black rock and deep teal, bone pale; no violet, orange or red."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *; from sdf_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); L = []; rg = np.random.RandomState(4); ROCK, DEEP, LITE, BONE, TEAL = lin(66, 82, 94), lin(14, 22, 32), lin(128, 148, 154), lin(240, 214, 162), lin(52, 128, 130)
put = lambda m, c: L.append((m[0], m[1], c))
def done(n, mat="paint"): obj(n, L, mat); L.clear()
def rock(v, seed=0, k=1.0): n = .6 * nz(*v.T, 2.6, seed) + .4 * nz(*v.T, .7, seed + 1); w = np.clip(nz(*v.T, 5, seed + 2) * 1.4 - .35, 0, 1)[:, None]; c = ROCK * k * (1 + .28 * n)[:, None]; return c * (1 - w * .5) + TEAL * .62 * k * w * .5
def face(name, want):                                                          # an open sheet: turn it so its faces look the way want(centre) says, or Studio does not draw it
    me = bpy.data.objects[name].data; s = sum(np.dot(p.normal, want(np.array(p.center))) * p.area for p in me.polygons)
    if s < 0: me.flip_normals()
    print("[face]", name, "turned" if s < 0 else "ok")
# SHELL: arches one behind the other, closed by a wall of rock at both ends
Y, T = np.linspace(-58, 26, 58), np.linspace(-.06, np.pi + .06, 54); TT, YY = np.meshgrid(T, Y); end = np.clip(np.minimum(YY + 58, 26 - YY) / 11, .02, 1) ** .45; W = (28 + 5 * np.sin(YY * .11) + 3 * np.sin(YY * .23 + 2)) * end; H = (25 + 4 * np.sin(YY * .09 + 1)) * end
b = facet(TT * 24, YY, 5.2, 3, .9) * 2.3 + facet(TT * 24, YY, 2.1, 6, .8) * .8; X0, Z0 = np.cos(TT) * (W + b), np.sin(TT) * (H + b * .9) - .3; Y0 = YY + .7 * facet(TT * 24 + 9, YY, 3.5, 8, .6)
R = [list(zip(*r)) for r in zip(X0, Y0, Z0)]; m = skin(R, False, False); put(m, rock(m[0], 5)); done("cave_shell"); face("cave_shell", lambda c: np.array([0, -16, 6]) - c)
X, Y = np.linspace(-36, 36, 56), np.linspace(-60, 28, 66); XX, YY = np.meshgrid(X, Y); far = np.clip((np.abs(XX) - 9) / 14, 0, 1); ZZ = .05 * facet(XX, YY, 2.4, 2, .5) - .05 + far * (1.1 * np.abs(facet(XX, YY, 4, 7, .8)) + .7 * far); m = skin([list(zip(*r)) for r in zip(XX, YY, ZZ)], False, False); put(m, rock(m[0], 9, .9) * (.86 + .2 * nz(*m[0].T, .5, 3)[:, None])); done("cave_floor"); face("cave_floor", lambda c: np.array([0, 0, 1.0]))
# HOLE: slab with a way through just big enough for a dog, worn smooth at the bottom
def hf(X, Y, Z): d = np.maximum(np.maximum(np.abs(X) - 6.6 + .8 * facet(Z, Y, 2, 1), Z - 9.2 + 1.2 * facet(X, Y, 2.4, 2)), np.abs(Y - .9) - 1.5); d = d + .55 * facet(X + .2 * Z, Z, 2.1, 4, .9) + .16 * facet(X, Z, .8, 5, .8) + .04 * nz(X, Y, Z, .3, 3); h = np.minimum(cap(X, Y, Z, (.05, -4, .74), (0, 5, .8), .8, .78), np.maximum(np.abs(X) - .74, np.abs(Z - .35) - .5)); return cut(d, h + .05 * nz(X, Y, Z, .35, 7), .16)
v, q = sculpt(hf, (-8, -2.2, -.6), (8, 3.4, 11), .29); c = crease(v, q, 4)[:, None]; k = rock(v, 12); k = k + (DEEP - k) * np.clip(-c, 0, 1) * .8 + (LITE - k) * np.clip(c, 0, 1) * .5; put((v, q), k); done("hole_slab")
for i in range(150): a = rg.uniform(.2, 2.0); p = np.array([.8 * math.cos(a), -.75 + rg.uniform(-.14, .1), .78 + .8 * math.sin(a)]) if i < 110 else np.array([rg.uniform(-.5, .5), -.9, .04]); d = np.array([rg.uniform(-.3, .3), -.5, -.35 + rg.uniform(-.3, .2)]); l = rg.uniform(.16, .36); put(tube([p, p + d * l, p + d * l * 1.7 - (0, 0, .12 * l)], [.018, .014, .003], 4), lin(238, 220, 182) * rg.uniform(.8, 1.1))
done("fur_tuft")
def spike(h, r, seed, up=1, bend=.5, n=16):
    Q = []; rr = np.random.RandomState(seed); ph = rr.uniform(0, 6, 4)
    for i in range(20):
        t = i / 19; rad = r * ((1 - t) ** 1.25 + .05 * (1 - t)) * (1 + .1 * math.sin(t * 24 + ph[0])) + .02; Q.append([((rad * (1 + .2 * math.sin(3 * a + ph[1] + t * 3) + .1 * math.sin(7 * a + ph[2]))) * math.cos(a) + bend * t * t * math.cos(ph[3]), rad * (1 + .2 * math.sin(3 * a + ph[1] + t * 3)) * math.sin(a) + bend * t * t * math.sin(ph[3]), up * h * t) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)])
    return skin(Q)
def spikes(L_):
    for h, r, x, y, s, u in L_: v, q = spike(h, r, s, u); t = np.clip(np.abs(v[:, 2:3]) / h, 0, 1); put((v + (x, y, 0), q), rock(v + (s * 3, 0, 0), s) * (.7 + .55 * t))
for nm, l in (("stalag_a", [(7.5, 1.7, 0, 0, 1, 1), (4.2, 1.1, 1.8, .6, 2, 1), (2.4, .8, -1.5, -.5, 3, 1)]), ("stalag_b", [(4.8, 1.3, 0, 0, 4, 1), (2.6, .8, 1.3, -.4, 5, 1), (1.4, .5, -1.1, .3, 6, 1)]), ("stalag_c", [(2.0, .8, 0, 0, 7, 1), (1.1, .45, .8, .2, 8, 1)]), ("stalac", [(8.5, 1.4, 0, 0, 9, -1), (5.5, 1.0, 2.1, .7, 10, -1), (3.6, .8, -1.9, -.3, 11, -1), (6.4, .7, .6, -1.9, 12, -1)])): spikes(l); done(nm)
def pf(X, Y, Z): r = np.hypot(X - .25 * np.sin(Z * .5), Y - .2 * np.cos(Z * .6)); t = np.abs(Z - 8.5) / 9; return r - (.72 + 1.7 * t ** 3.2) + .12 * facet(np.arctan2(Y, X) * 1.2, Z, 1.1, 4, .8) + .07 * np.sin(Z * 4 + X)
v, q = sculpt(pf, (-3.4, -3.4, -.5), (3.4, 3.4, 17.6), .2); c = crease(v, q, 4)[:, None]; k = rock(v, 30, 1.1); put((v, q), k + (DEEP - k) * np.clip(-c, 0, 1) * .7 + (LITE - k) * np.clip(c, 0, 1) * .5); done("pillar")
# BONES
bn = lambda v, s=0: BONE * (.84 + .2 * nz(*v.T, .8, s) + .08 * nz(*v.T, .2, s + 1))[:, None]
def long(a, b, r, s=0):
    a, b = np.array(a, float), np.array(b, float); d = b - a; u = d / np.linalg.norm(d); w = np.cross(u, (.3, .2, .9)); w /= np.linalg.norm(w); f = lambda X, Y, Z: U(U(cap(X, Y, Z, a, (a + b) / 2, r, r * .72, ), cap(X, Y, Z, (a + b) / 2, b, r * .72, r), .1 * r), np.minimum.reduce([np.sqrt((X - p[0]) ** 2 + (Y - p[1]) ** 2 + (Z - p[2]) ** 2) - r * 1.35 for e in (a, b) for p in (e + w * r * .95, e - w * r * .95)]), .5 * r); lo, hi = np.minimum(a, b) - 2.8 * r, np.maximum(a, b) + 2.8 * r; v, q = sculpt(f, lo, hi, r * .62); put((v, q), bn(v, s))
long((-1.6, 0, .32), (1.6, .2, .3), .26); done("long_bone")
for i in range(9): a, z = rg.uniform(0, 6.3), .25 + .16 * (i // 3); l = rg.uniform(.8, 1.5); x, y = rg.uniform(-.8, .8), rg.uniform(-.7, .7); long((x - l * math.cos(a), y - l * math.sin(a), z), (x + l * math.cos(a), y + l * math.sin(a), z + rg.uniform(0, .5)), rg.uniform(.12, .2), i)
done("bone_pile")
for i in range(8):
    y = i * 1.9; h = 6.4 - .11 * (i - 2.5) ** 2
    for s in (-1, 1): a = np.linspace(.12, 2.55 - .05 * i, 15); pts = [(s * (h * .62 * math.sin(t) + .15), y + .5 * math.sin(t) + rg.uniform(-.03, .03), h * .46 + h * .52 * math.cos(t)) for t in a]; i != 4 and put((lambda m: (m, bn(m[0], i)))(tube(pts if not (i == 6 and s > 0) else pts[:8], np.linspace(.3, .1, len(pts if not (i == 6 and s > 0) else pts[:8])), 9))[0], BONE * rg.uniform(.8, .98))
    v, q = sculpt(lambda X, Y, Z: U(ell(X, Y, Z, (0, y, h - .1), (.5, .72, .48)), cap(X, Y, Z, (0, y, h), (0, y + .5, h + 1.1), .22, .1), .2), (-1, y - 1.1, h - 1), (1, y + 1.3, h + 1.5), .12); put((v, q), bn(v, i))
done("ribs")
def sf(X, Y, Z):
    x = np.abs(X); d = U(ell(x, Y, Z, (0, .7, 1.9), (1.25, 1.5, 1.15)), cap(x, Y, Z, (.25, -.3, 1.6), (.3, -2.6, 1.0), .75, .42), .4); d = U(d, cap(x, Y, Z, (.9, -.5, 2.1), (1.4, .7, 1.5), .3, .25), .2); d = cut(d, ell(x, Y, Z, (.78, -.75, 1.85), (.42, .6, .42)), .1); d = cut(d, ell(x, Y, Z, (.2, -2.85, 1.3), (.16, .45, .3)), .08); d = cut(d, ell(x, Y, Z, (1.35, .2, 1.1), (.4, .7, .42)), .12); d = d + .1 * np.exp(-(np.abs(nz(X, Y, Z, 1.5, 4)) / .035) ** 2) + .05 * facet(X + .4 * Y, Z + .5 * Y, .75, 6, .9); d = cut(d, cap(x, Y, Z, (0, -1.9, 1.75), (0, 1.9, 3.05), .05, .05), .07); return np.maximum(d, -(Z - .68))
v, q = sculpt(sf, (-2, -3.4, .2), (2, 2.5, 3.4), .085); c = crease(v, q, 4)[:, None]; c2 = crease(v, q, 12)[:, None]; k = bn(v) * (1 + .3 * facet(v[:, 0] + .4 * v[:, 1], v[:, 2] + .5 * v[:, 1], .75, 6, 0)[:, None]); k = k + (lin(58, 40, 30) - k) * np.clip(-c2 * .9 - c * .3, 0, .9); hole = np.minimum(ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (.78, -.75, 1.85), (.44, .62, .44)), ell(np.abs(v[:, 0]), v[:, 1], v[:, 2], (.2, -2.85, 1.3), (.17, .46, .31))) < .03; put((v, q), np.where(hole[:, None], lin(30, 22, 22), k + (lin(255, 240, 206) - k) * np.clip(c, 0, 1) * .6)); [put(tube([(s * (.2 + .55 * (i / 7) ** .8), -2.8 + i * .33, .78), (s * (.22 + .56 * (i / 7) ** .8), -2.84 + i * .33, .35), (s * (.22 + .5 * (i / 7) ** .8), -2.78 + i * .33, .02 if i != 1 else -.25)], [.12, .09, .012], 7), BONE * .9) for s in (-1, 1) for i in range(8)]
for s in (-1, 1): put(tube([(s * 1.0, 1.0, 2.5), (s * 2.0, 1.4, 3.0), (s * 2.9, 1.0, 3.6), (s * 3.1, .2, 4.3)], [.42, .34, .2, .02], 10), BONE * .62)
done("beast_skull")
# CLAW: a paw on a rock edge, seen close from behind the lens
v, q = sculpt(lambda X, Y, Z: U(U(ell(X, Y, Z, (0, 1.2, 1.0), (1.6, 1.5, .8)), cap(X, Y, Z, (0, 2, 1.1), (.3, 5, 1.9), 1.1, 1.4), .6), np.minimum.reduce([np.minimum(cap(X, Y, Z, (x * .8, .6, 1.1), (x, -.7, 1.25), .46, .42), cap(X, Y, Z, (x, -.7, 1.25), (x * 1.1, -1.7, .55), .42, .3)) for x in (-1.25, -.42, .42, 1.25)]), .22) + .05 * nz(X, Y, Z, .4, 3), (-2.4, -2.5, -.2), (2.6, 6.6, 3.6), .13); c = crease(v, q, 4)[:, None]; k = lin(44, 46, 62) * (1 + .3 * nz(*v.T, .7, 5))[:, None]; put((v, q), k * (1 + .5 * c)); [put(tube([(x * 1.08, -1.55, .68), (x * 1.13, -2.2, .62), (x * 1.16, -2.75, .12)], [.24, .17, .012], 9), lin(190, 178, 148)) for x in (-1.25, -.42, .42, 1.25)]; done("claw")
# NEST and BLANKET, MUSHROOM, EYES
for i in range(190): a = i * .41; r = 2.0 + rg.uniform(-.45, .5); z = .1 + rg.uniform(0, .75) * (1 - abs(r - 2.05)); d = a + 1.57 + rg.uniform(-.5, .5); l = rg.uniform(.5, 1.0); x, y = r * math.cos(a), r * math.sin(a); put(tube([(x - l * math.cos(d), y - l * math.sin(d), z), (x, y, z + .1), (x + l * math.cos(d), y + l * math.sin(d), z + rg.uniform(-.05, .2))], [.05, .06, .02], 5), (lin(138, 100, 66) if i % 5 else BONE) * rg.uniform(.7, 1.2))
done("nest")
U_, V_ = np.linspace(-1, 1, 92), np.linspace(-1, 1, 76); g = lambda a: np.floor((a + 6) / .8).astype(int) % 2
F = [[(2.1 * u + .1 * math.sin(v_ * 5), 1.7 * v_ + .1 * math.sin(u * 6), .12 + .8 * math.exp(-((u * 1.35) ** 2 + (v_ * 1.25) ** 2) * 1.5) + .11 * math.sin(u * 8 + v_ * 3.2) * (1 - .5 * abs(u)) + .05 * math.sin(v_ * 11 - u * 3)) for u in U_] for v_ in V_]; m = skin(F, False, False); a, b = np.meshgrid(2.1 * U_, 1.7 * V_); i = (g(a) + g(b)).ravel(); edge = ((np.abs(a) > 1.92) | (np.abs(b) > 1.54)).ravel()[:, None]; put(m, np.where(edge, lin(238, 224, 188), np.array([lin(232, 220, 190), lin(70, 150, 158), lin(30, 86, 104)])[i]))
for x, y, c in ((.75, -.55, lin(226, 190, 96)), (-.95, .5, lin(150, 196, 140))): z = .12 + .8 * math.exp(-((x / 2.1 * 1.35) ** 2 + (y / 1.7 * 1.25) ** 2) * 1.5) + .17; put(block((x, y, z), (.3, .3, .05), .03), c); [put(block((x + sx * .3 * (k % 2 == 0), y + sx * .3 * (k % 2), z + .04), (.07, .02, .02) if k % 2 == 0 else (.02, .07, .02), .005), lin(40, 40, 50)) for sx in (-1, 1) for k in (0, 1)]
done("blanket"); face("blanket", lambda c: np.array([0, 0, 1.0]))
for x, y, h, r in ((0, 0, .9, .5), (.55, .2, .55, .32), (-.4, .3, .4, .25)): put(tube([(x, y, 0), (x + .05, y, h)], [.09, .06], 8), BONE * .8); put(lathe([(.01, h + .28 * r / .5), (r * .6, h + .2 * r / .5), (r, h - .04), (r * .8, h - .07), (.02, h)], 16, (x, y, 0)), lin(78, 190, 182))
done("mushroom", "glow")
def lid(r, up, lo, n=14): return [(r * math.cos(a), r * math.sin(a) * (up if math.sin(a) > 0 else lo)) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
def pair(r, gap, up, lo, slit, tilt):
    for s in (-1, 1):
        for h in (-1, 1): o = [(x, z) for x, z in lid(r, up, lo, 32) if x * h > slit * r]; o = sorted(o, key=lambda p: math.atan2(p[1], p[0] * h)); g = [(h * 0 + x, z) for x, z in o]; c, n_ = math.cos(s * tilt), math.sin(s * tilt); put(skin([[(x * c - z * n_ + s * gap, d, x * n_ + z * c) for x, z in g] for d in (-.03, .03)]), lin(255, 255, 255))
pair(.34, .55, .62, .8, .16, .3); done("eyes_a", "glow"); pair(.3, .46, .95, .95, .2, 0); done("eyes_b", "glow"); pair(.36, .62, .38, .6, .12, .22); done("eyes_c", "glow")
P.save(A[0])
