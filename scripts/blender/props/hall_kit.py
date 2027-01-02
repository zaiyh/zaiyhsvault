"""The great hall (F Class): fluted column, carved chair, throne, chandelier, candelabra, window tracery, tablecloth edge, and the feast. White, gold and slate; nothing red.
blender -b -P scripts/blender/props/hall_kit.py -- <out.blend> [look.jpg]   Each thing on its own origin, floor z 0, front -Y."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); GOLD, WHITE, STONE, SLATE, WAX = lin(206, 160, 66), lin(232, 228, 218), lin(206, 204, 200), lin(74, 92, 120), lin(240, 232, 208); L = []
def add(m, c, s=0, k=.08): L.append((m[0], m[1], metal(m[0], c, s, k)))
def done(name, mat="paint"): obj(name, L, mat, out=True); L.clear()
def curl(c, r, turns, a0, d=1, w=.1, y=0, s=1, n=34):                          # a carved scroll in the x-z plane that thins toward its eye
    T = np.linspace(0, 1, n); a = a0 + d * turns * 2 * np.pi * T; q = r * (1 - .86 * T); return tube([(s * (c[0] + q_ * math.cos(a_)), y, c[1] + q_ * math.sin(a_)) for q_, a_ in zip(q, a)], w * (1 - .45 * T), 8)
def leaf(base, tip, w, lift=.15, up=(0, -1, 0)):                               # a carved leaf: ridge in the middle, pointed
    b, t_, u = np.array(base, float), np.array(tip, float), np.array(up, float); d = t_ - b; sd = np.cross(d, u); sd /= np.linalg.norm(sd) + 1e-9; R = []
    for f in np.linspace(0, 1, 9): k = w * math.sin(math.pi * (.12 + .88 * f) ** .8) + .004; c = b + d * f + u * lift * math.sin(math.pi * f); R.append([c - sd * k, c - sd * k * .45 + u * k * .35, c + u * k * .2, c + sd * k * .45 + u * k * .35, c + sd * k, c - u * .03])
    return skin(R)
# COLUMN: 24 flutes, square foot, gold rings, leaves under the top slab. 24 tall
n = 96; T = np.linspace(0, 2 * np.pi, n, endpoint=False); fl = 1 - .075 * np.abs(np.sin(T * 12)) ** .6
add(block((0, 0, .5), (2, 2, .5), .08), STONE, 1); add(lathe([(1.5, 1), (1.85, 1.06), (1.95, 1.3), (1.8, 1.55), (1.55, 1.65), (1.5, 1.8), (1.66, 1.9), (1.66, 2.05), (1.42, 2.15)], 48), WHITE, 2)
m = skin([[(r * f * math.cos(t), r * f * math.sin(t), z) for t, f in zip(T, fl)] for r, z in ((1.42, 2.1), (1.42, 8), (1.36, 14), (1.26, 20.6))]); g = np.linalg.norm(m[0][:, :2], axis=1); L.append((m[0], m[1], WHITE * (.72 + .28 * np.clip((g - 1.15) / .2, 0, 1))[:, None]))
for z in (2.2, 20.5): add(lathe([(1.3, z - .12), (1.5, z - .1), (1.54, z), (1.5, z + .1), (1.3, z + .12)], 48), GOLD, 3)
add(lathe([(1.2, 20.6), (1.25, 21.4), (1.5, 22.3), (1.75, 22.7), (1.2, 22.75)], 40), WHITE, 4)
for j, (z0, z1, r1, w, k) in enumerate(((20.7, 21.9, 1.62, .3, 12), (21.2, 22.75, 1.95, .34, 12))):
    for i in range(k): a = (i + j * .5) * 2 * np.pi / k; c_, s_ = math.cos(a), math.sin(a); add(leaf((1.22 * c_, 1.22 * s_, z0), (r1 * c_, r1 * s_, z1), w, .2, (c_, s_, 0)), GOLD if j else WHITE, 5)
add(block((0, 0, 23), (2.05, 2.05, .25), .1), STONE, 6); add(block((0, 0, 23.6), (2.3, 2.3, .36), .1), WHITE, 7); done("column2")
# CHAIR of the feast: bowed legs, padded slate seat, oval back in a carved gold frame with a crest. 6.2 tall
for x in (-.95, .95):
    add(tube([(x, -.85, 1.75), (x * 1.16, -1.02, 1.4), (x * 1.1, -.95, .8), (x * 1.02, -.88, .35), (x * 1.12, -1.0, .1), (x * 1.16, -1.08, .07)], [.17, .19, .12, .08, .1, .08]), GOLD, 11); add(tube([(x, .85, 1.75), (x * 1.02, .95, .9), (x * 1.06, 1.15, .06)], [.14, .11, .09]), GOLD, 12)
add(block((0, 0, 1.82), (1.18, 1.05, .16), .06), GOLD, 13); add(block((0, -.02, 2.06), (1.06, .94, .17), .14), SLATE, 14, .05)
for s in (-1, 1): add(curl((.34, 1.62), .2, 1.3, -1.57, s, .05, -1.07, s), GOLD * 1.1, 15)
add(leaf((0, -1.06, 1.86), (0, -1.1, 1.42), .2, .1), GOLD * 1.1, 16)
ov = lambda r, y, z0=4.0: [(1.02 * r * math.cos(t), y + .05 * (r * math.sin(t)), z0 + 1.32 * r * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 41)]
add(tube(ov(1, 1.1), .13, 8), GOLD, 17); add(tube(ov(.84, 1.04), .05, 6), GOLD * 1.2, 18); m = skin([[(x * .9, 1.1 + y, 4.0 + (z - 4.0) * .9) for x, _, z in ov(1, 0)[:-1]] for y in (-.05, .1)]); L.append((m[0], m[1], SLATE)); m = skin([[(x * k, 1.06 - .12 * math.cos(k * 1.57), 4.0 + (z - 4.0) * k) for x, _, z in ov(1, 0)[:-1]] for k in (.84, .6, .35, .002)], caps=False); L.append((m[0], m[1], SLATE * 1.12))
for x in (-.78, .78): add(tube([(x, .95, 1.9), (x * .9, 1.06, 2.5), (x * .86, 1.1, 3.1)], .11, 8), GOLD, 19)
for s in (-1, 1): add(curl((.42, 5.42), .3, 1.4, 3.6, -s * s, .07, 1.02, s), GOLD * 1.1, 20); add(leaf((s * .12, 1.02, 5.45), (s * .5, .98, 6.0), .12, .1), GOLD * 1.15, 21)
add(leaf((0, 1.0, 5.3), (0, .96, 6.25), .2, .14), GOLD * 1.2, 22); done("hall_chair", "silver")
# THRONE: far too big for anybody. 12.5 tall, a sun of leaves over the back, scrolled arms, lion-heavy feet
add(block((0, .2, 1.1), (3.1, 2.6, .28), .1), GOLD, 31); add(block((0, .1, 3.3), (2.9, 2.5, .3), .1), GOLD, 32); add(block((0, -.15, 3.85), (2.45, 2.15, .36), .26), SLATE, 33, .05)
for x in (-2.75, 2.75):
    for y in (-2.1, 2.3): add(lathe([(.1, 0), (.55, .02), (.62, .25), (.5, .5), (.36, .7), (.42, .95), (.55, 1.2), (.4, 1.5), (.3, 2.2), (.42, 2.9), (.5, 3.2), (.3, 3.4)], 22, (x, y, 0)), GOLD, 34)
    add(tube([(x, 2.2, 6.3), (x, .6, 6.5), (x, -1.2, 6.3), (x, -2.2, 5.9)], [.3, .36, .36, .3]), GOLD, 35); m = curl((0, 0), .62, 1.6, 1.57, 1, .2); v = turn(m[0], 2, 90, (x, -2.3, 5.5)); L.append((v, m[1], metal(v, GOLD * 1.1, 36))); add(tube([(x, -2.15, 3.5), (x * 1.05, -2.35, 4.2), (x, -2.2, 5.0)], [.26, .34, .24]), GOLD, 37); add(block((x, .5, 6.72), (.3, 1.3, .12), .1), SLATE, 38)
m = skin([[(x, 2.25 + y, z) for x, z in [(-2.2, 3.6), (2.2, 3.6), (2.3, 6), (2.15, 8.2), (1.5, 9.7), (0, 10.3), (-1.5, 9.7), (-2.15, 8.2), (-2.3, 6)]] for y in (-.1, .35)]); L.append((m[0], m[1], SLATE))
for i in range(5):
    for j in range(4):
        x, z = -1.5 + j + (i % 2) * .5 - .25, 4.6 + i * 1.05
        if abs(x) < 1.9: add(lathe([(.02, -.1), (.1, -.05), (.09, .05), (.01, .1)], 10, (x, 2.1, z)), GOLD * 1.2, 39)
bk = [(-2.45, 3.3), (-2.6, 5), (-2.55, 7), (-2.3, 8.4), (-1.65, 9.8), (-.8, 10.4), (0, 10.55), (.8, 10.4), (1.65, 9.8), (2.3, 8.4), (2.55, 7), (2.6, 5), (2.45, 3.3)]; add(tube([(x, 2.25, z) for x, z in bk], .34, 10), GOLD, 40); add(tube([(x * .87, 2.05, 3.6 + (z - 3.6) * .93) for x, z in bk], .1, 6), GOLD * 1.25, 41)
for i in range(13): a = math.radians(90 + (i - 6) * 15); q = 1.95 - .09 * abs(i - 6); add(leaf((.62 * math.cos(a), 2.15, 10.75 + .62 * math.sin(a)), (q * math.cos(a), 2.05, 10.75 + q * math.sin(a)), .19, .14), GOLD * (1.2 if i % 2 else 1), 42)
v, q = lathe([(.1, -.2), (.66, -.2), (.72, 0), (.66, .18), (.5, .2), (.1, .3)], 32); v = turn(v, 0, 90, (0, 2.0, 10.75)); L.append((v, q, metal(v, WHITE, 43)))
for s in (-1, 1): add(curl((1.9, 9.95), .62, 1.5, 2.2, -1, .17, 2.0, s), GOLD * 1.1, 44); add(curl((2.75, 8.3), .48, 1.4, 2.0, -1, .13, 2.05, s), GOLD * 1.1, 45); add(curl((1.1, 2.2), .6, 1.5, -1.57, s, .14, -2.35, s), GOLD * 1.1, 46); add(leaf((s * 1.5, -2.35, 2.2), (s * 2.5, -2.4, 2.75), .24, .12), GOLD * 1.15, 47)
add(leaf((0, -2.35, 3.2), (0, -2.45, 1.7), .42, .2), GOLD * 1.2, 48); done("throne2", "silver")
# CHANDELIER: two rings of candles on a chain; its flames are their own mesh
F_ = []
def cand(x, y, z, h=.75): add(lathe([(.05, -.12), (.24, -.05), (.26, 0), (.1, .02), (.11, h), (.05, h)], 10, (x, y, z)), WAX, 50); m = lathe([(.02, h), (.075, h + .12), (.06, h + .26), (.005, h + .48)], 8, (x, y, z)); F_.append((m[0], m[1], lin(255, 226, 168)))
for r, z, k in ((3.1, 0, 14), (1.8, 1.7, 8)):
    for d_ in (0, .32): add(tube(arc((0, 0, z + d_), r, 0, 360, 49, "xy"), .09, 8), GOLD, 51)
    for i in range(k):
        a = i * 2 * np.pi / k; c_, s_ = math.cos(a), math.sin(a); add(tube([(r * c_, r * s_, z), ((r + .3) * c_, (r + .3) * s_, z - .12), ((r + .42) * c_, (r + .42) * s_, z + .2)], .05, 6), GOLD * 1.1, 52); cand((r + .42) * c_, (r + .42) * s_, z + .34)
        if i % 2 == 0: add(tube([(r * c_, r * s_, z + .3), (r * .55 * c_, r * .55 * s_, z + 1.1), (.12 * c_, .12 * s_, z + (2.6 if z == 0 else 2.2))], .045, 5), GOLD, 53)
add(lathe([(.05, -.6), (.2, -.4), (.1, -.2), (.35, .2), (.12, .7), (.3, 1.5), (.12, 2.2), (.25, 3), (.1, 3.9), (.05, 4)], 18), GOLD, 54)
for i in range(22): m = tube(arc((0, 0, 0), .13, 0, 360, 11), .035, 5); add((turn(m[0] * (1, 1, 1.5), 2, 90 * (i % 2), (0, 0, 4.15 + i * .3)), m[1]), GOLD * .8, 55)
done("chandelier", "silver"); obj("chandelier_flame", F_, "glow"); F_ = []
# CANDELABRA for the tables
add(lathe([(.1, 0), (.5, .02), (.52, .1), (.3, .2), (.1, .35), (.16, .6), (.08, .8), (.12, 1.3), (.08, 1.9), (.14, 2.0), (.05, 2.05)], 22), GOLD, 56); cand(0, 0, 2.15, .8)
for s in (-1, 1):
    for r, z in ((.6, 1.75), (1.1, 1.5)): add(tube([(0, 0, 1.15), (s * r * .5, 0, z - .65), (s * r, 0, z - .45), (s * r, 0, z)], .05, 7), GOLD, 57); cand(s * r, 0, z + .1, .7)
done("candelabra", "silver"); obj("candelabra_flame", F_, "glow")
# WINDOW: pointed stone tracery, 7 wide, 21 tall, opening behind it. Two lights, a rose above
def pt(w, z0, z1, n=12): R = w * 1.0; h_ = math.sqrt(3) * w; return [(-w, 0, z0)] + [(w - 2 * w * math.cos(t), 0, z1 + 2 * w * math.sin(t)) for t in np.linspace(0, math.pi / 3, n)] + [(-w + 2 * w * math.cos(t), 0, z1 + 2 * w * math.sin(t)) for t in np.linspace(math.pi / 3, 0, n)] + [(w, 0, z0)]
add(tube(pt(3.5, 0, 14.5), .42, 8), WHITE, 61); add(tube([(x, -.3, z) for x, _, z in pt(3.1, 0, 14.5)], .14, 6), GOLD, 62)
for s in (-1, 1): add(tube([(x + s * 1.65, .1, z) for x, _, z in pt(1.45, 0, 12.2)], .2, 7), WHITE, 63)
add(tube([(1.15 * math.cos(t), .1, 16.9 + 1.15 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)], .18, 7), WHITE, 64)
for i in range(6): a = i * np.pi / 3 + .52; add(tube([(1.05 * math.cos(a), .1, 16.9 + 1.05 * math.sin(a)), (.3 * math.cos(a), .1, 16.9 + .3 * math.sin(a))], .09, 6), WHITE, 65)
for z in (3, 6, 9, 12): add(tube([(-3.2, .12, z), (3.2, .12, z)], .07, 5), IRON * 2, 66)
add(block((0, -.35, -.25), (4.3, .9, .3), .1), WHITE, 67); done("window_arch")
# TABLECLOTH EDGE: 8 long, hangs 1.5 in folds with a gold hem; laid end to end
X = np.linspace(-4, 4, 129); Z = np.linspace(0, 1, 11); R = [[(x, -.02 - .05 * z ** .5 - z * (.16 + .15 * math.sin(x * math.pi * 1.5) + .05 * math.sin(x * math.pi * 3.5 + 1)), -1.5 * z - .09 * z * math.sin(x * math.pi * .5) ** 2) for x in X] for z in Z]; R += [[(x, y + .05, z) for x, y, z in r] for r in R[::-1]]; m = skin(R, False, False); k = -m[0][:, 2]
c = np.where(((k > 1.18) & (k < 1.3))[:, None], GOLD, WHITE * 1.04) * (.84 + .16 * np.clip(-(m[0][:, 1] + .2) * 5, -1, 1))[:, None]; L.append((m[0], m[1], c)); done("cloth_edge")
# THE FEAST
add(lathe([(.05, 0), (.34, .01), (.36, .05), (.1, .12), (.07, .3), (.1, .5), (.07, .62), (.25, .78), (.33, 1.0), (.33, 1.3), (.3, 1.3), (.28, 1.02), (.05, .85)], 22), GOLD, 71); done("goblet", "silver")
add(lathe([(.1, .0), (.42, .0), (.7, .07), (.74, .1), (.7, .12), (.44, .05), (.1, .05)], 30), WHITE, 72); add(lathe([(.68, .1), (.73, .125), (.77, .1), (.73, .085)], 30), GOLD, 73); done("plate")
m = lathe([(.02, -.95), (.4, -.85), (.66, -.4), (.72, .1), (.6, .6), (.3, .9), (.02, 1.0)], 24); v = turn(m[0] * (1, .82, 1), 0, 90, (0, 0, .85)); BR = lin(178, 104, 44); L.append((v, m[1], BR * (1 + .25 * S.noise(v, 3, 2) + .1 * S.noise(v, 11, 3))[:, None]))
for s in (-1, 1): m = tube([(s * .5, -.35, .9), (s * .72, -.85, .95), (s * .6, -1.25, 1.2), (s * .55, -1.45, 1.32)], [.3, .27, .1, .07]); L.append((m[0], m[1], BR * 1.1)); m = lathe([(.02, -.1), (.12, -.05), (.12, .06), (.02, .1)], 10, (s * .54, -1.5, 1.36)); L.append((m[0], m[1], WHITE)); m = tube([(s * .62, .3, 1.0), (s * .92, .1, .85), (s * .8, -.3, .75)], [.16, .15, .08]); L.append((m[0], m[1], BR * .95))
m = lathe([(.1, .1), (1.2, .1), (1.5, .22), (1.54, .28), (1.2, .2), (.1, .16)], 36); add((m[0] * (1, 1.2, 1), m[1]), GOLD, 74)
for i in range(18): a = i * .349; m = leaf((1.0 * math.cos(a), 1.2 * math.sin(a), .25), (1.42 * math.cos(a), 1.7 * math.sin(a), .36), .17, .1, (0, 0, 1)); L.append((m[0], m[1], lin(92, 128, 58) * (.8 + .4 * (i % 3) / 2)))
done("roast")
for i, (r, z, h) in enumerate(((1.25, .12, .8), (.9, .98, .7), (.55, 1.74, .6))):
    m = lathe([(.1, z), (r, z), (r + .03, z + .06), (r, z + h - .06), (r - .06, z + h), (.1, z + h)], 36); L.append((m[0], m[1], WHITE * 1.05)); b = tube([((r + .05) * math.cos(a), (r + .05) * math.sin(a), z + h - .13 + .09 * abs(math.sin(a * 6)) * -1) for a in np.linspace(0, 2 * np.pi, 97)], .05, 6); L.append((b[0], b[1], lin(154, 190, 220)))
    for j in range(int(r * 16)): a = j * 2 * np.pi / int(r * 16); m = lathe([(.01, -.06), (.07, -.03), (.06, .04), (.01, .07)], 8, ((r + .02) * math.cos(a), (r + .02) * math.sin(a), z + .07)); L.append((m[0], m[1], GOLD))
add(lathe([(.1, 0), (.5, .0), (.4, .05), (1.45, .08), (1.5, .12), (.1, .13)], 36), GOLD, 75); m = leaf((0, 0, 2.3), (0, 0, 2.95), .18, .04); L.append((m[0], m[1], GOLD * 1.2)); done("cake")
add(lathe([(.1, 0), (.5, .02), (.5, .08), (.12, .2), (.1, .55), (.5, .68), (1.0, .95), (1.04, 1.0), (.96, .98), (.45, .74), (.1, .7)], 32), GOLD, 76); R_ = np.random.RandomState(3); FR = (lin(150, 176, 62), lin(226, 168, 54), lin(112, 78, 140), lin(196, 190, 82), lin(228, 140, 48))
for lv, (k, r, z) in enumerate(((9, .68, 1.12), (6, .42, 1.42), (1, 0, 1.7))):
    for i in range(k): a = i * 2 * np.pi / k + lv * .3; q = .2 + .04 * R_.rand(); m = lathe([(.01, q * .8), (q * .5, q * .98), (q * .95, q * .35), (q * .9, -q * .4), (q * .4, -q), (.01, -q * .9)], 12, (r * math.cos(a), r * math.sin(a), z)); L.append((m[0], m[1], FR[(i * 2 + lv) % 5]))
for i in range(22): m = lathe([(.01, .09), (.085, .03), (.085, -.03), (.01, -.09)], 7, (.78 + .16 * R_.randn() * .6, -.62 + .14 * R_.randn() * .6, 1.02 - .035 * i * .8)); L.append((m[0], m[1], FR[2] * .9))
done("fruit"); P.save(A[0])
if len(A) > 1:
    keep = dict(column2=(-5.8, 3, 0), hall_chair=(-2.6, 0, 0), throne2=(2.2, 3, 0), candelabra=(6.6, -1, 0), goblet=(-1.0, -3.4, 0), plate=(.3, -3.4, 0), roast=(2.3, -3.4, 0), cake=(5.2, -3, 0), fruit=(-3.0, -3.4, 0), chandelier=(9.8, 4, 5), window_arch=(13, 8, .6), cloth_edge=(8.4, -2, 1.6))
    for o in bpy.data.objects:
        for n_, at in keep.items():
            if o.name == n_ or o.name == n_ + "_flame": o.location = at
    look(A[1], (3.2, 0, 5.2), 30, yaw=-4, pitch=10, lens=42, size=(1500, 950), sun=.3)
