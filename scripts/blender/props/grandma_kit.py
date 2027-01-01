"""Grandma's house (F Class): stove, soup pot, ladle, bowl, oil lamp, hand saw, plane, mallet, turned leg, wood curl, ball of string, and the red sheet dropped over Toby's chair.
blender -b -P scripts/blender/props/grandma_kit.py -- tools|more|sheet <out.blend> [look.jpg]   Each thing stands on its own origin, floor z 0; the sheet stands where the chair stands."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *; import bmesh
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); IRON, COPPER, BRASS, STEEL = lin(58, 56, 58), lin(176, 98, 58), lin(188, 148, 74), lin(160, 164, 168); OAK, PALE, DARK, CREAM = lin(166, 110, 62), lin(214, 164, 106), lin(112, 70, 40), lin(232, 222, 198)
def skin(rings, closed=True, caps=True):                                       # rings of equal length -> one skin
    n = len(rings[0]); v = [p for r in rings for p in r]; q = []
    for i in range(len(rings) - 1):
        for j in range(n if closed else n - 1): k = (j + 1) % n; q.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
    if caps:
        for b in (0, (len(rings) - 1) * n): c = len(v); v.append(np.mean(v[b:b + n], 0)); q += [(b + j, b + (j + 1) % n, c, c) for j in range(n)]
    return np.array(v, float), q
def lathe(pr, n=32, at=(0, 0, 0)): T = np.linspace(0, 2 * np.pi, n, endpoint=False); v, q = skin([[(r * math.cos(t), r * math.sin(t), z) for t in T] for r, z in pr]); return v + at, q
def tube(pts, r, n=10):
    p = np.array(pts, float); r = np.broadcast_to(r, len(p)); d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; u = np.cross(d[0], (.31, .9, .2)); R = []
    for i in range(len(p)): u = u - d[i] * (u @ d[i]); u /= np.linalg.norm(u); w = np.cross(d[i], u); R.append([p[i] + r[i] * (math.cos(t) * u + math.sin(t) * w) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)])
    return skin(R)
def block(c, h, b=.03):                                                        # box with bevelled edges
    c, h = np.array(c, float), np.array(h, float); o = lambda x, y: [(x, -y + b), (x, y - b), (x - b, y), (-x + b, y), (-x, y - b), (-x, -y + b), (-x + b, -y), (x - b, -y)]
    return skin([[(*(np.array(p) * s), z) for p in o(h[0], h[1])] for z, s in ((-h[2], 1 - b / max(h[0], h[1])), (-h[2] + b, 1), (h[2] - b, 1), (h[2], 1 - b / max(h[0], h[1])))])[0] + c, skin([[(0, 0, 0)] * 8] * 4)[1]
def turn(v, ax, deg, at=(0, 0, 0)): a = math.radians(deg); i, j = [(1, 2), (2, 0), (0, 1)][ax]; v = v.copy(); x, y = v[:, i].copy(), v[:, j].copy(); v[:, i] = x * math.cos(a) - y * math.sin(a); v[:, j] = x * math.sin(a) + y * math.cos(a); return v + at
arc = lambda c, r, a0, a1, n=14, pl="xz": [(c[0] + r * math.cos(math.radians(a)), c[1], c[2] + r * math.sin(math.radians(a))) if pl == "xz" else (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)), c[2]) for a in np.linspace(a0, a1, n)]
metal = lambda v, c, s=0, k=.1: c * (1 + k * S.noise(v, 5, s) + k * .7 * S.noise(v, 17, s + 1))[:, None]
def obj(name, parts, mat="paint"):
    o = P.add(name, [(v, [f[:3] if f[2] == f[3] else f for f in q], c) for v, q, c in parts], mat) if False else None; V, F, Cc, k = [], [], [], 0
    for v, q, c in parts: V.append(v); F += [tuple(int(i) + k for i in (f[:3] if f[2] == f[3] else f)) for f in q]; Cc.append(np.broadcast_to(c, (len(v), 3))); k += len(v)
    v, c = np.vstack(V), np.clip(np.vstack(Cc), 0, 1); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], F); me.materials.append(bpy.data.materials.get(mat) or bpy.data.materials.new(mat)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); print("[prop]", name, len(v), "verts", v.min(0).round(2), v.max(0).round(2)); return o
def tools():
    # STOVE: a pot-bellied iron stove on bowed legs, its door open a hand so the fire shows
    L = []; add = lambda m, c, s=0, k=.1: L.append((m[0], m[1], metal(m[0], c, s, k)))
    add(lathe([(.9, .72), (1.02, .76), (1.02, .88), (.86, .96), (.98, 1.25), (1.16, 1.7), (1.2, 2.1), (1.1, 2.5), (.92, 2.8), (.88, 2.9), (1.06, 2.96), (1.06, 3.06), (.9, 3.12), (.9, 3.2), (1.3, 3.26), (1.34, 3.32), (1.34, 3.4), (1.28, 3.44), (.5, 3.45)], 40), IRON, 1)
    for z, r in ((1.33, 1.03), (1.98, 1.2), (2.63, 1.04)): add(tube(arc((0, 0, z), r, 0, 360, 37, "xy"), .05, 8), IRON * 1.25, 2)
    for a in (45, 135, 225, 315): c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); add(tube([(c_ * r, s_ * r, z) for r, z in ((.8, .85), (1.02, .66), (1.06, .4), (.98, .18), (1.1, .06), (1.24, .07))], [.15, .15, .11, .09, .11, .07]), IRON * 1.1, 3)
    for a in range(0, 360, 20):
        if not 235 < a < 305: c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); add(tube([(c_ * r, s_ * r, z) for r, z in ((1.05, 1.42), (1.17, 1.62), (1.215, 1.85))], [.02, .045, .02], 6), IRON * 1.2, 4)
    add(block((0, -1.16, 1.68), (.56, .1, .52), .05), IRON * 1.15, 5); add(block((0, -1.1, .84), (.4, .2, .09), .03), IRON * 1.2, 6)                # door frame, ash lip
    d = block((.5, 0, 0), (.5, .05, .46), .05); L.append((turn(d[0], 2, -62, (-.52, -1.3, 1.68)), d[1], metal(d[0], IRON * 1.3, 7))); d = tube(arc((.82, -.1, 0), .1, 0, 360, 15), .025, 8); L.append((turn(d[0], 2, -62, (-.52, -1.3, 1.68)), d[1], metal(d[0], BRASS, 8)))
    for z in (1.4, 1.95): add(lathe([(.05, z - .07), (.06, z), (.05, z + .07)], 10, (-.55, -1.27, 0)), IRON * 1.5, 9)
    add(lathe([(.34, 3.42), (.36, 3.5), (.3, 3.56), (.3, 4.3), (.34, 4.34), (.34, 4.44), (.3, 4.48), (.3, 9.6)], 22, (0, .62, 0)), IRON * .95, 10); obj("stove", L, "silver")
    g = block((0, -1.235, 1.66), (.43, .04, .38), .05); t = np.clip((g[0][:, 2:3] - 1.28) / .76, 0, 1); obj("stove_glow", [(g[0], g[1], lin(255, 176, 74) * (1 - t) + lin(226, 92, 26) * t)], "glow")
    # POT with two ears, soup, ladle
    L = []; add(lathe([(.1, 0), (.62, 0), (.76, .06), (.84, .2), (.86, .6), (.82, .86), (.86, .92), (.9, .97), (.86, 1.0), (.79, .96), (.77, .8), (.77, .7)], 36), COPPER, 11, .16)
    for s in (-1, 1): add(tube([(s * .84, -.2, .72), (s * 1.02, -.19, .78), (s * 1.1, 0, .8), (s * 1.02, .19, .78), (s * .84, .2, .72)], .05, 8), BRASS, 12)
    obj("pot", L, "silver"); d = lathe([(.78, .78), (.76, .8), (.3, .815)], 32); n_ = S.noise(d[0], 6, 3); obj("soup", [(d[0], d[1], lin(198, 120, 48) * (1 + .2 * n_)[:, None])] + [(lambda m, c: (m[0], m[1], c))(block((.5 * math.cos(a), .5 * math.sin(a), .82), (.08, .06, .03), .02), c) for a, c in ((.4, lin(224, 110, 36)), (1.6, lin(226, 196, 130)), (2.7, lin(112, 146, 62)), (3.9, lin(224, 110, 36)), (5.2, lin(226, 196, 130)))])
    w = lathe([(.05, -.16), (.16, -.13), (.22, -.03), (.23, .03), (.2, .03), (.17, -.05), (.06, -.1)], 20); h = tube([(0, .2, 0), (0, .3, .14), (0, .34, .7), (0, .36, 1.5), (0, .32, 1.62), (0, .22, 1.62)], [.04, .035, .035, .045, .04, .03], 8); obj("ladle", [(w[0], w[1], wood(w[0], None, 1, PALE, 5)), (h[0], h[1], wood(h[0], None, 2, PALE, 6))], "wood")
    # BOWL, turned from one piece
    w = lathe([(.1, 0), (.22, 0), (.24, .05), (.36, .14), (.47, .3), (.5, .4), (.47, .42), (.42, .34), (.3, .2), (.1, .14)], 30); obj("bowl", [(w[0], w[1], wood(w[0], None, 0, OAK, 8) * (1 - .35 * (np.abs(w[0][:, 2:3] - .28) < .03)))], "wood"); d = lathe([(.44, .32), (.3, .335)], 26); obj("bowl_soup", [(d[0], d[1], lin(198, 120, 48) * (1 + .2 * S.noise(d[0], 9, 2))[:, None])])
    # OIL LAMP that hangs: brass tank, glass, tin shade, wire
    L = []; add(lathe([(.08, 0), (.16, .02), (.3, .08), (.36, .2), (.3, .33), (.16, .38), (.15, .46), (.19, .48), (.19, .54), (.13, .56)], 28), BRASS, 14); add(lathe([(.16, 1.32), (.2, 1.36), (.84, 1.06), (.88, 1.07), (.22, 1.42), (.16, 1.5), (.1, 1.52)], 32), IRON * 2.2, 15)
    for s in (-1, 1): add(tube([(s * .3, 0, .26), (s * .46, 0, .5), (s * .48, 0, 1.0), (s * .4, 0, 1.5), (0, 0, 1.95)], .022, 6), IRON * 1.4, 16)
    add(tube(arc((0, 0, 2.03), .08, 0, 360, 13), .022, 6), IRON * 1.4, 17); obj("lamp", L, "silver"); d = lathe([(.05, .56), (.09, .62), (.1, .74), (.05, .9), (.01, 1.0)], 14); obj("lamp_flame", [(*d, lin(255, 214, 140))], "glow"); d = lathe([(.13, .55), (.2, .66), (.21, .8), (.14, 1.0), (.12, 1.24)], 22); obj("lamp_glass", [(*d, lin(255, 236, 200))])
    # SAW: blade with real teeth, wooden grip with a hole
    X = np.linspace(0, 2.6, 105); top = .62 - .3 * X / 2.6; low = np.where(np.arange(105) % 2, 0, -.06); R = [[(x, -.014, b), (x, .014, b), (x, .014, t), (x, -.014, t)] for x, b, t in zip(X, low, top)]; b = skin(R); L = [(b[0], b[1], metal(b[0], STEEL, 20, .07))]
    g = tube([(-.02, 0, .5), (-.14, 0, .74), (-.5, 0, .72), (-.62, 0, .4), (-.56, 0, .02), (-.3, 0, -.12), (-.06, 0, .02), (-.02, 0, .5)], [.1, .1, .09, .11, .11, .09, .1, .1], 10); L.append((g[0], g[1], wood(g[0], None, 2, DARK, 21))); d = block((-.02, 0, .28), (.16, .075, .3), .03); L.append((d[0], d[1], wood(d[0], None, 2, DARK, 22)))
    for z in (.14, .42): d = lathe([(.045, -.085), (.045, .085)], 10); L.append((turn(d[0], 0, 90, (.02, 0, z)), d[1], BRASS))
    obj("saw", L)
    # PLANE, MALLET, a turned chair LEG, a wood CURL, STRING
    d = block((0, 0, .2), (.8, .2, .2), .04); L = [(d[0], d[1], wood(d[0], None, 0, OAK, 23))]; d = tube([(.42, 0, .36), (.5, 0, .62), (.4, 0, .78), (.3, 0, .74)], [.09, .09, .08, .06]); L.append((d[0], d[1], wood(d[0], None, 2, DARK, 24))); d = lathe([(.05, .38), (.07, .48), (.12, .58), (.1, .68), (.03, .71)], 16, (-.55, 0, 0)); L.append((d[0], d[1], wood(d[0], None, 2, DARK, 25)))
    d = block((0, 0, 0), (.03, .14, .34), .01); L.append((turn(d[0], 1, 32, (.02, 0, .56)), d[1], STEEL * .8)); obj("plane", L, "wood")
    d = block((0, 0, 1.3), (.42, .24, .26), .06); h = tube([(0, 0, 0), (0, 0, .5), (0, 0, 1.62)], [.09, .075, .07]); obj("mallet", [(d[0], d[1], wood(d[0], None, 0, OAK, 26)), (h[0], h[1], wood(h[0], None, 2, PALE, 27))], "wood")
    w = lathe([(.07, 0), (.1, .03), (.1, .1), (.07, .16), (.09, .5), (.14, .95), (.16, 1.05), (.1, 1.1), (.15, 1.16), (.1, 1.22), (.13, 1.3), (.15, 1.7), (.15, 2.0), (.06, 2.04)], 20); obj("turned_leg", [(w[0], w[1], wood(w[0], None, 2, PALE, 28))], "wood")
    T = np.linspace(0, 2 * np.pi * 2.3, 60); R = [[((.09 + .02 * t) * math.cos(t) * (1 + o), y + .035 * t, .26 + (.09 + .02 * t) * math.sin(t) * (1 + o)) for y, o in ((-.1, 0), (.1, 0), (.1, .1), (-.1, .1))] for t in T]; b = skin(R); obj("curl", [(b[0], b[1], wood(b[0], None, 0, PALE * 1.2, 29))], "wood")
    w = lathe([(.02, 0), (.18, .03), (.28, .14), (.31, .28), (.28, .42), (.18, .53), (.02, .56)], 22); L = [(w[0], w[1], CREAM * .7)]
    for i in range(13): a = i * 2.4; n_ = np.array([math.cos(a) * math.sin(i * .9), math.sin(a) * math.sin(i * .9), math.cos(i * .9)]); u = np.cross(n_, (.2, .5, .84)); u /= np.linalg.norm(u); w_ = np.cross(n_, u); m = tube([np.array((0, 0, .28)) + .3 * (math.cos(t) * u + math.sin(t) * w_) for t in np.linspace(0, 2 * np.pi, 25)], .03, 6); L.append((m[0], m[1], CREAM * (1 - .03 * (i % 4))))
    obj("string", L)
def more():
    # second batch, after laying the room beside R15: what stands near the lens and along the walls
    def staves(pr, n, seed, base, hoops, gap=.035):                            # coopered wood: staves with grooves, iron hoops
        T = np.linspace(0, 2 * np.pi, n * 4, endpoint=False); g = np.where(np.arange(n * 4) % 4 == 0, 1 - gap, 1.); v, q = skin([[(r * g[i] * math.cos(t), r * g[i] * math.sin(t), z) for i, t in enumerate(T)] for r, z in pr]); tone = S.noise(np.c_[np.floor(np.arctan2(v[:, 1], v[:, 0]) / (2 * np.pi) * n + .5), v[:, :2] * 0], 3.3, seed)
        L = [(v, q, wood(v, None, 2, base, seed) * (1 + .22 * tone)[:, None])]
        for r, z, h in hoops: m = lathe([(r - .02, z - h), (r + .03, z - h), (r + .035, z), (r + .03, z + h), (r - .02, z + h)], 40); L.append((m[0], m[1], metal(m[0], IRON * 1.3, seed, .2)))
        return L
    obj("barrel2", staves([(.1, .02), (.98, .02), (1.0, .1), (1.16, .7), (1.24, 1.4), (1.16, 2.1), (1.0, 2.7), (.98, 2.8), (.9, 2.8), (.9, 2.68), (.1, 2.68)], 18, 41, OAK * .85, ((1.03, .22, .1), (1.17, .78, .08), (1.17, 2.02, .08), (1.03, 2.58, .1))), "wood")
    L = staves([(.1, 0), (.5, 0), (.52, .05), (.66, .98), (.66, 1.02), (.6, 1.02), (.5, .3), (.1, .3)], 14, 42, PALE * .8, ((.56, .25, .05), (.64, .76, .05)), .05); m = tube(arc((0, 0, .95), .68, 0, 180, 17), .03, 8); L.append((m[0], m[1], IRON * 1.5)); m = tube([(-.16, 0, 1.63), (.16, 0, 1.63)], .07, 8); L.append((m[0], m[1], PALE)); obj("bucket", L, "wood")
    # candle: wax that ran, on a brass dish with a finger ring
    T = np.linspace(0, 2 * np.pi, 20, endpoint=False); R = [[(r * (1 + .12 * S.noise(np.array([[math.cos(t) * 2, math.sin(t) * 2, z * 1.5]]), 1.5, 5)[0]) * math.cos(t), r * math.sin(t), z + (.07 * math.sin(3 * t) if z > .6 else 0)) for t in T] for r, z in ((.2, .06), (.17, .12), (.145, .3), (.14, .7), (.15, .78), (.09, .76))]; m = skin(R); d = lathe([(.1, 0), (.34, 0), (.42, .08), (.4, .1), (.3, .05), (.1, .05)], 26); h = tube(arc((.48, 0, .1), .1, 0, 360, 13), .025, 6); obj("candle", [(m[0], m[1], lin(238, 226, 192)), (d[0], d[1], metal(d[0], BRASS, 3)), (h[0], h[1], BRASS)])
    m = lathe([(.02, .74), (.05, .84), (.045, .94), (.005, 1.12)], 10); obj("candle_flame", [(*m, lin(255, 214, 140))], "glow")
    # mug, oil bottle, chisels, a folded plan is flat paper (Studio)
    m = lathe([(.05, 0), (.2, 0), (.22, .04), (.2, .25), (.22, .5), (.19, .5), (.17, .1), (.05, .1)], 24); h = tube([(.19, 0, .42), (.34, 0, .42), (.37, 0, .26), (.3, 0, .12), (.19, 0, .1)], .035, 8); obj("mug", [(m[0], m[1], lin(126, 146, 142) * (1 + .1 * S.noise(m[0], 9, 1))[:, None]), (h[0], h[1], lin(126, 146, 142))])
    m = lathe([(.05, 0), (.24, 0), (.27, .05), (.27, .6), (.22, .74), (.09, .84), (.08, 1.02), (.11, 1.04), (.11, 1.1), (.05, 1.1)], 24); c = lathe([(.07, 1.08), (.08, 1.22), (.06, 1.24)], 10); obj("bottle", [(m[0], m[1], lin(82, 108, 74)), (c[0], c[1], PALE)])
    for i, w in enumerate((.05, .075, .1)):
        b = block((0, 0, -.28), (w, .018, .3), .01); h = lathe([(.03, 0), (.06, .03), (.05, .08), (.075, .3), (.07, .5), (.05, .54)], 14); f_ = lathe([(.066, .0), (.07, .05), (.06, .06)], 14); obj(f"chisel{i + 1}", [(b[0], b[1], STEEL), (h[0], h[1], wood(h[0], None, 2, OAK, 50 + i)), (f_[0], f_[1], BRASS)])
    # basket woven round upright sticks, full of offcuts
    L = []
    for j in range(11):
        z = .06 + j * .095; r = .62 + .18 * j / 10; m = tube([((r + .035 * (1 if (i + j) % 2 else -1)) * math.cos(a), (r + .035 * (1 if (i + j) % 2 else -1)) * math.sin(a), z) for i, a in enumerate(np.linspace(0, 2 * np.pi, 29))], .052, 6); L.append((m[0], m[1], lin(182, 134, 80) * (.86 + .28 * ((j * 7) % 5) / 5)))
    for i in range(14): a = i * 2 * np.pi / 14; m = tube([(.6 * math.cos(a), .6 * math.sin(a), 0), (.8 * math.cos(a), .8 * math.sin(a), 1.1)], .03, 5); L.append((m[0], m[1], lin(140, 96, 54)))
    m = tube([(.82 * math.cos(a), .82 * math.sin(a), 1.12 + .02 * math.sin(14 * a)) for a in np.linspace(0, 2 * np.pi, 49)], .07, 7); L.append((m[0], m[1], lin(196, 148, 92))); R_ = np.random.RandomState(4)
    for i in range(13): a, r = R_.uniform(0, 6.28), R_.uniform(0, .45); m = block((0, 0, 0), (R_.uniform(.08, .16), .07, R_.uniform(.3, .6)), .02); v = turn(turn(m[0], 0, R_.uniform(-35, 35)), 2, R_.uniform(0, 180), (r * math.cos(a), r * math.sin(a), 1.02 + R_.uniform(-.1, .2))); L.append((v, m[1], wood(v, None, 2, PALE * R_.uniform(.7, 1.1), 60 + i)))
    obj("basket", L, "wood")
    # broom of twigs, herbs with leaves, a string of onions
    m = tube([(0, 0, .9), (.03, 0, 2.4), (0, 0, 4.3)], [.07, .06, .065], 8); L = [(m[0], m[1], wood(m[0], None, 2, OAK, 70))]
    for i in range(46): a, r = i * 2.4, .05 + .33 * math.sqrt(i / 46); m = tube([(.09 * math.cos(a), .09 * math.sin(a), 1.35), (r * .7 * math.cos(a), r * .7 * math.sin(a), .75), (r * math.cos(a), r * .8 * math.sin(a), .0 + .1 * ((i * 7) % 5) / 5)], [.022, .02, .008], 4); L.append((m[0], m[1], lin(170, 124, 66) * (.75 + .5 * ((i * 3) % 7) / 7)))
    for z in (1.0, 1.16): m = tube(arc((0, 0, z), .16, 0, 360, 15, "xy"), .035, 6); L.append((m[0], m[1], CREAM * .8))
    obj("broom", L, "wood")
    for name, c0, c1, flower in (("herb_green", lin(94, 122, 66), lin(140, 158, 92), None), ("herb_violet", lin(104, 112, 84), lin(128, 134, 100), lin(150, 118, 176))):
        L = []; R_ = np.random.RandomState(len(name))
        for i in range(20):
            a, s_ = R_.uniform(0, 6.28), R_.uniform(.1, .42); tip = np.array([s_ * math.cos(a), s_ * math.sin(a), -R_.uniform(1.0, 1.5)]); top = np.array([.04 * math.cos(a), .04 * math.sin(a), 0]); m = tube([top, top * .5 + tip * .5 * (.8, .8, 1), tip], .014, 4); L.append((m[0], m[1], c0 * .8))
            for j in range(6):
                f_ = .35 + j * .12; c_ = top + (tip - top) * f_; b = R_.uniform(0, 6.28); d_ = np.array([math.cos(b), math.sin(b), -.9]) * (.17 if flower is None else .09); n_ = np.cross(d_, (0, 0, 1)); n_ = n_ / (np.linalg.norm(n_) + 1e-9) * (.055 if flower is None else .04); u_ = np.cross(n_, d_); u_ = u_ / (np.linalg.norm(u_) + 1e-9) * .012
                v = np.array([c_, c_ + d_ * .5 + n_, c_ + d_, c_ + d_ * .5 - n_, c_ + d_ * .5 + u_, c_ + d_ * .5 - u_]); L.append((v, [(0, 1, 4, 4), (1, 2, 4, 4), (2, 3, 4, 4), (3, 0, 4, 4), (1, 0, 5, 5), (2, 1, 5, 5), (3, 2, 5, 5), (0, 3, 5, 5)], (flower if flower is not None and j > 1 else c0 + (c1 - c0) * R_.rand()) * R_.uniform(.8, 1.15)))
        m = lathe([(.07, -.14), (.085, -.06), (.07, .02)], 10); L.append((m[0], m[1], CREAM * .8)); m = tube([(0, 0, 0), (0, 0, .7)], .016, 5); L.append((m[0], m[1], CREAM * .8)); obj(name, L)
    L = []
    for i in range(11): a = i * 2.3; c_ = (.17 * math.cos(a), .17 * math.sin(a), -.2 - i * .135); m = lathe([(.01, .2), (.03, .15), (.1, .08), (.16, -.02), (.13, -.11), (.03, -.15)], 14, c_); L.append((m[0], m[1], (lin(206, 142, 74) if i % 3 else lin(222, 196, 152)) * (1 + .12 * np.sin(np.arctan2(m[0][:, 1] - c_[1], m[0][:, 0] - c_[0]) * 7))[:, None]))
    m = tube([(0, 0, .6), (0, 0, -1.6)], .035, 6); L.append((m[0], m[1], lin(190, 160, 104))); obj("onions", L)
    # chest with a round lid and straps; a braided rug in cream and green (red is only the sheet)
    L = []
    for i in range(3): m = block((0, 0, .2 + i * .36), (1.3, .72, .175), .025); L.append((m[0], m[1], wood(m[0], None, 0, OAK * (.8 + .1 * i), 80 + i)))
    Y = np.linspace(0, 180, 9)
    for i in range(8): a, b = math.radians(Y[i] + 1.5), math.radians(Y[i + 1] - 1.5); m = skin([[(x, .74 * math.cos(a), 1.12 + .5 * math.sin(a)), (x, .74 * math.cos(b), 1.12 + .5 * math.sin(b)), (x, .6 * math.cos(b), 1.12 + .38 * math.sin(b)), (x, .6 * math.cos(a), 1.12 + .38 * math.sin(a))] for x in (-1.32, 0, 1.32)]); L.append((m[0], m[1], wood(m[0], None, 0, OAK * (.82 + .06 * (i % 3)), 84 + i)))
    for s in (-1, 1): m = skin([[(s * 1.25 + e, .6 * math.cos(t), 1.12 + .42 * math.sin(t)) for t in np.linspace(0, np.pi, 12)] for e in (-.04, .04)]); L.append((m[0], m[1], wood(m[0], None, 1, OAK * .8, 95)))
    for x in (-.85, .85): m = skin([[(x + e, r * .78 / .78 * y, z) for y, z in ([(-.76, .03), (-.76, 1.1)] + [(-.78 * math.cos(t), 1.12 + .54 * math.sin(t)) for t in np.linspace(.1, np.pi - .1, 12)] + [(.76, 1.1), (.76, .03)])] for e, r in ((-.1, .98), (-.1, 1.0), (.1, 1.0), (.1, .98))], False, False); L.append((m[0], m[1], IRON * 1.3))
    m = block((0, -.78, 1.02), (.16, .05, .2), .03); L.append((m[0], m[1], BRASS)); obj("chest", L, "wood")
    L = []; cols = (lin(214, 200, 164), lin(104, 124, 92), lin(214, 200, 164), lin(150, 112, 70))
    for j in range(13):
        r = .16 + j * .2; n_ = int(14 + j * 13)
        for s in (0, 1): m = tube([((r + .045 * math.sin(k * 1.57 + s * 3.14)) * math.cos(a) * 1.25, (r + .045 * math.sin(k * 1.57 + s * 3.14)) * math.sin(a), .05 + .025 * math.cos(k * 1.57 + s * 3.14)) for k, a in enumerate(np.linspace(0, 2 * np.pi, n_))], .075, 4); L.append((m[0], m[1], cols[(j // 2) % 4] * (1.08 if s else .9)))
    obj("rug", L)
def sheet():
    with bpy.data.libraries.load(str(Path(__file__).resolve().parents[3] / "out/f-class/toby_chair.blend")) as (a, b): b.objects = ["toby_chair"]
    ch = b.objects[0]; bpy.context.scene.collection.objects.link(ch); bpy.context.view_layer.objects.active = ch; m = ch.modifiers.new("d", "DECIMATE"); m.ratio = .06; bpy.ops.object.modifier_apply(modifier="d"); ch.modifiers.new("c", "COLLISION"); ch.collision.thickness_outer = .05; ch.collision.cloth_friction = 12
    hid = []     # a bundle on the seat and one on the floor: the shape must not say "chair" before the end
    for at, sz in (((.1, -.35, 2.55), (1.15, 1.0, 1.35)), ((-.35, -1.0, .9), (1.1, .75, 1.1)), ((1.15, -.2, 1.2), (.6, .9, 1.5)), ((.1, 1.1, 3.9), (.85, .5, .85))):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, location=at); b_ = bpy.context.object; b_.scale = sz; bpy.ops.object.transform_apply(location=False); b_.modifiers.new("c", "COLLISION"); b_.collision.thickness_outer = .05; b_.collision.cloth_friction = 12; hid.append(b_)
    bpy.ops.mesh.primitive_plane_add(size=40); fl = bpy.context.object; fl.modifiers.new("c", "COLLISION"); fl.collision.thickness_outer = .03; fl.collision.cloth_friction = 30
    n = 92; W, D = 9.6, 10.2; g = np.array([(W * (i / (n - 1) - .5), D * (j / (n - 1) - .5) + .1, 5.0) for j in range(n) for i in range(n)]); q = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]
    u, v_ = np.meshgrid(np.linspace(-W / 2, W / 2, n), np.linspace(-D / 2, D / 2, n)); u, v_ = u.ravel(), v_.ravel(); e = np.minimum(W / 2 - np.abs(u), D / 2 - np.abs(v_)); c = np.tile(lin(196, 22, 28), (n * n, 1)) * (1 + .07 * S.noise(g, 1.4, 4) + .05 * np.sin(u * 16) * (.5 + .5 * np.sin(v_ * 15)))[:, None]; c[(e > .18) & (e < .34)] = lin(228, 196, 160)    # a stitched border
    me = bpy.data.meshes.new("red_sheet"); me.from_pydata(g.tolist(), [], q); me.materials.append(bpy.data.materials.new("cloth")); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[np.clip(c, 0, 1), np.ones(n * n)].astype("f4").ravel()); me.shade_smooth(); o = bpy.data.objects.new("red_sheet", me); bpy.context.scene.collection.objects.link(o)
    k = o.modifiers.new("cloth", "CLOTH"); s = k.settings; s.quality = 7; s.mass = .35; s.tension_stiffness = s.compression_stiffness = 18; s.shear_stiffness = 6; s.bending_stiffness = .35; s.air_damping = 1.5; k.collision_settings.distance_min = .03; k.collision_settings.use_self_collision = True; k.collision_settings.self_distance_min = .03; k.point_cache.frame_end = 90
    for f in range(1, 91): bpy.context.scene.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = m2; bpy.context.view_layer.objects.active = o; z_ = o.modifiers.new("m", "SMOOTH"); z_.factor = .5; z_.iterations = 3; bpy.ops.object.modifier_apply(modifier="m"); t = o.modifiers.new("s", "SOLIDIFY"); t.thickness = .035; t.offset = 0; bpy.ops.object.modifier_apply(modifier="s"); o.data.shade_smooth(); p = np.array([x.co for x in o.data.vertices]); print("[prop] red_sheet", len(p), p.min(0).round(2), p.max(0).round(2)); [bpy.data.objects.remove(h_) for h_ in hid]; bpy.data.objects.remove(ch); bpy.data.objects.remove(fl)
{"tools": tools, "more": more, "sheet": sheet}[A[0]](); P.save(A[1])
if len(A) > 2 and A[0] == "sheet": look(A[2], (0, 0, 2.2), 15, yaw=-24, pitch=10, lens=60, size=(640, 640), sun=.3)
elif len(A) > 2 and A[0] == "more":
    for n, at in dict(barrel2=(-3.4, 1, 0), bucket=(-1.5, 0, 0), chest=(.6, 1.4, 0), basket=(2.6, .6, 0), broom=(4.2, 1, 0), herb_green=(-1.9, 1, 3.4), herb_violet=(-.8, 1, 3.4), onions=(.3, 1, 3.5), candle=(-2.7, -1.6, 0), mug=(-1.8, -1.8, 0), bottle=(-1.1, -1.8, 0), chisel1=(-.5, -1.9, .6), chisel2=(-.2, -1.9, .6), chisel3=(.1, -1.9, .6), rug=(2.6, -2.4, 0)).items():
        for o in bpy.data.objects:
            if o.name == n or o.name == n + "_flame": o.location = at
    look(A[2], (.4, 0, 1.7), 15, yaw=-6, pitch=16, lens=46, size=(1400, 900), sun=.3)
elif len(A) > 2:
    for i, n in enumerate(("stove", "pot", "ladle", "bowl", "lamp", "saw", "plane", "mallet", "turned_leg", "curl", "string")):
        at = {"stove": (-3.2, 0, 0), "pot": (-.9, 0, 0), "ladle": (.2, 0, .2), "bowl": (-1.2, -1.8, 0), "lamp": (1.3, 0, 0), "saw": (2.6, 0, .3), "plane": (.6, -1.8, 0), "mallet": (3.2, -1.2, 0), "turned_leg": (5.6, 0, 0), "curl": (2.0, -1.9, 0), "string": (-.1, -2.0, 0)}[n]
        for o in bpy.data.objects:
            if o.name.startswith(n if n != "pot" else ("pot", "soup")): o.location = at
    bpy.data.objects.remove(bpy.data.objects["lamp_glass"]); look(A[2], (.9, 0, 1.9), 15, yaw=-8, pitch=12, lens=48, size=(1500, 950), sun=.16)
