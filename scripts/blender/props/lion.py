"""A big sleeping lion lying with its chin between its paws (Scaredy-Cat s13, s64). Faces -Y, belly at z 0, about 11 long without the tail. A child lies along its back: back line z 3.5 from y .4 to 3.4, mane top 4.6.
Second version (2026-12-31; zaiyh on the first: "could be a bit more detailed"): long broad muzzle, split lip, whisker pads, shut lids, muscle, toes and claws, a mane of about 1,500 locks. Studied: Commons "Sleeping male lion at Riverbanks Zoo".
  blender -b -P scripts/blender/props/lion.py -- <out.blend>"""
import sys, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import *
GOLD, LIGHT, DEEP, WHITE, INK = lin(208, 158, 96), lin(236, 206, 156), lin(172, 118, 64), lin(248, 236, 214), lin(46, 28, 22); M0, M1, M2 = lin(222, 160, 84), lin(176, 100, 44), lin(84, 50, 34); B = Build(); R = np.random.default_rng(5)
# short fur: fine streaks along the body, a little deeper where the hair turns
streak = lambda v, f=(11, 2.6, 7): S.noise(v * np.array(f), 1) + .6 * S.noise(v * np.array(f) * 2.1, 1, 3)
coat = lambda v, amp=.02: amp * np.clip(streak(v), -1.2, 1.2)
def shade(c, v, k=.19): return c * (1 + k * np.clip(streak(v), -1.3, 1.3) + .07 * S.noise(v, 1.3, 5))[:, None]
# ---- body: ribs, shoulder, hip, belly, folded legs
f = S.Field((-4.4, -6.1, -.3), (4.4, 7.2, 4.4), .072)
f.path([(0, -1.2, 1.85), (0, 1.0, 1.8), (0, 3.2, 1.72), (0, 4.7, 1.35)], [1.55, 1.66, 1.5, 1.05], .4); f.ell((0, 1.0, .8), (1.75, 2.3, .85), .4)
f.path([(0, -.6, 3.28), (0, 1.4, 3.3), (0, 3.4, 3.05), (0, 4.9, 2.3)], [.24, .2, .22, .2], .3)                                                   # spine
f.ell((1.35, .1, 2.0), (.62, 1.0, 1.15), .3); f.ell((1.5, -.5, 1.05), (.66, .8, .7), .25)                                                          # shoulder blade, upper arm
for i in range(5): f.path([(1.35, 1.05 + i * .42, 2.75 - i * .06), (1.78 - i * .05, 1.2 + i * .42, 1.8), (1.72 - i * .05, 1.3 + i * .42, 1.0)], [.05, .075, .05], .16)                 # ribs, only just there
f.ell((1.42, 3.75, 1.35), (.85, 1.3, 1.25), .2); f.ell((1.62, 2.75, .85), (.62, 1.0, .72), .16); f.ell((1.0, 4.6, 2.05), (.6, .6, .55), .3)      # haunch, knee, hip bone
f.path([(1.95, 3.9, .42), (2.15, 2.8, .34), (2.1, 1.75, .33)], [.42, .33, .34], .12)                                                               # hind foot laid flat
f.path([(1.75, 1.75, 2.2), (2.2, 2.0, 1.4), (2.25, 1.9, .75)], [.05, .06, .05], .1, cut=True); f.path([(1.05, 4.7, .5), (1.75, 4.6, 1.0)], [.05, .05], .12, cut=True)      # the fold in front of the haunch
f.path([(1.35, -.7, .95), (1.42, -2.3, .62), (1.32, -4.2, .5)], [.74, .55, .46], .2); f.ell((1.55, -1.1, .55), (.5, .75, .5), .2)                   # forearm, elbow
def paw(c, k, yaw=0):                                                                                                                                # four toes with gaps, claws half in
    X = np.array((np.cos(yaw), np.sin(yaw), 0)); Y = np.array((np.sin(yaw), -np.cos(yaw), 0)); at = lambda x, y, z: tuple(np.array(c) + k * (X * x + Y * y + np.array((0, 0, z)))); f.ell(at(0, -.05, .02), (.62 * k, .66 * k, .44 * k), .16, mirror=True); C = []
    for i, x in enumerate((-.45, -.155, .155, .45)):
        y = .5 - .5 * x * x * 1.6; f.ell(at(x, y, -.06), (.175 * k, .34 * k, .27 * k), .05); f.ell(at(x, y - .16, .12), (.13 * k, .16 * k, .12 * k), .07); C.append((at(x, y + .26, -.06), at(x, y + .34, -.15)))
    for x in (-.3, 0, .3): f.path([at(x, .22, .34), at(x, .5, .2), at(x, .72, -.02), at(x, .72, -.4)], [.012, .035, .045, .045], .05, cut=True)
    return C
claws = paw((1.3, -4.72, .48), 1.06, .06) + paw((2.12, 1.55, .36), .8, .1)
f.path([(-.4, 5.3, 1.0), (-1.9, 5.9, .45), (-3.2, 5.0, .35), (-3.6, 3.7, .35)], [.3, .23, .19, .17], .2, mirror=False)
def body(v):
    x, y, z = v.T; ax = np.abs(x); c = mix(GOLD, LIGHT, step(1.5, .1, z) * .75); c = mix(c, DEEP, step(2.7, 3.5, z) * .55); c = mix(c, LIGHT, step(-3.4, -4.6, y) * .85 * step(1.2, .4, z)); c = mix(c, WHITE, step(-4.9, -5.4, y) * .5)
    c = mix(c, DEEP * .8, .6 * near(v * (np.sign(x)[:, None] * (1, 0, 0) + (0, 1, 1)), (1.9, 1.75, 1.0), (.5, .7, .9))); gap = np.zeros(len(v))                       # shade in the fold of the leg
    for (cx, cy, cz, k) in ((1.3, -4.72, .48, 1.06), (2.12, 1.55, .36, .8)): gap += np.max([np.exp(-((ax - cx - k * g) / .035) ** 2) for g in (-.3, 0, .3)], 0) * step(-.25, -.6, (y - cy) / k) * step(cz + .42 * k, cz + .2 * k, z)
    return shade(mix(c, INK * 1.6, gap * .8), v)
B.skin(f, body, 2, coat)
for a, b in claws:
    for s in (1, -1): a_, b_ = np.array(a) * (s, 1, 1), np.array(b) * (s, 1, 1); B.tube(arc([a_, (a_ + b_) / 2 + (0, 0, .03), b_], 5), np.array((.05, .045, .035, .02, .004)), INK * 1.5, 6)
# ---- head
f = S.Field((-2.0, -5.7, .3), (2.0, -1.4, 4.1), .042)
f.ell((0, -2.75, 2.35), (1.3, 1.15, 1.12), .2); f.ell((.72, -3.3, 1.8), (.62, .72, .6), .25); f.ell((0, -3.35, 2.75), (.85, .5, .5), .3)             # skull, cheekbone, forehead
for t in np.linspace(0, 1, 6): f.ell((0, -3.6 - 1.2 * t, 2.72 - .56 * t), (.42 - .03 * t, .42, .34 - .05 * t), .2)                                    # broad flat bridge of the nose
f.ell((0, -4.1, 1.62), (.82, .95, .55), .25); f.ell((.36, -4.72, 1.62), (.45, .5, .4), .1); f.ell((0, -4.38, 1.08), (.46, .58, .26), .12)             # muzzle, whisker pads, chin
f.ell((.62, -3.68, 2.84), (.36, .16, .08), .26, rot=np.array([[.95, 0, .3], [0, 1, 0], [-.3, 0, .95]])); f.ell((.66, -4.05, 2.42), (.3, .22, .17), .16, cut=True); f.ell((.66, -3.72, 2.45), (.33, .29, .22), .1)   # brow, socket, shut lid
f.path([(0, -5.28, 1.88), (0, -5.2, 1.5), (0, -5.1, 1.3)], [.03, .045, .05], .06, cut=True); LIP = arc([(0, -5.16, 1.36), (.3, -5.12, 1.27), (.62, -4.8, 1.3), (.84, -4.35, 1.45), (.9, -4.0, 1.6)], 16)
f.path([tuple(p) for p in LIP], [.045] * 12 + [.04, .03, .02, .01], .05, cut=True)
for s in (1,): f.ell((1.18, -2.55, 3.42), (.44, .24, .46), .14); f.ell((1.2, -2.8, 3.42), (.29, .17, .31), .08, cut=True)
EYE = np.array([(.36, -4.03, 2.33), (.5, -4.02, 2.29), (.68, -3.98, 2.3), (.86, -3.86, 2.38), (.97, -3.72, 2.47)]); DOT = [(.3 + .13 * i + .05 * (j % 2), 1.78 - .13 * j) for j in range(4) for i in range(4)]
def face(v):
    x, y, z = v.T; ax = np.abs(x); m = v * np.c_[np.sign(x), np.ones((len(v), 2))]; c = np.broadcast_to(GOLD, (len(v), 3)); c = mix(c, DEEP, .55 * step(2.6, 3.3, z) * step(-2.2, -3.4, y)); c = mix(c, DEEP * lin(255, 226, 200), .5 * step(.5, .2, ax) * step(2.05, 2.4, z) * step(-3.2, -3.9, y))
    c = mix(c, LIGHT, 1.5 * near(m, (.72, -3.9, 2.08), (.55, .6, .32))); c = mix(c, LIGHT, .5 * near(m, (.5, -3.9, 2.95), (.4, .5, .28))); c = mix(c, WHITE, step(2.02, 1.7, z) * step(-3.9, -4.5, y) * .95); c = mix(c, WHITE, step(1.32, 1.15, z) * step(-3.5, -4.0, y))
    for dx, dz in DOT: c = mix(c, INK, .8 * np.exp(-(((ax - dx) ** 2 + (z - dz) ** 2) / .03 ** 2)) * (y < -4.3))
    c = mix(c, INK, .95 * np.exp(-(dist_line(m, LIP) / .06) ** 2)); c = mix(c, INK, .9 * np.exp(-(ax / .035) ** 2) * (y < -4.95) * step(1.25, 1.4, z) * (z < 1.95))
    c = mix(c, INK, .85 * np.exp(-(dist_line(m, arc([(.36, -4.03, 2.33), (.27, -4.25, 2.14), (.3, -4.5, 1.98)], 8)) / .05) ** 2)); ear = near(m, (1.2, -2.72, 3.42), (.36, .3, .38)); c = mix(c, lin(196, 140, 112), 2.4 * ear)
    c = mix(c, INK * 1.5, .55 * step(3.72, 3.92, z)); return shade(c, v, .1)
hv, hn = B.skin(f, face, 1, lambda v: coat(v, .012) * step(-5.0, -4.3, v[:, 1]) - .022 * np.max([np.exp(-(((v[:, 2] - 2.55 - .19 * i - .1 * np.abs(v[:, 0])) / .035) ** 2)) for i in range(2)], 0) * step(.62, .1, np.abs(v[:, 0])) * step(-3.0, -3.5, v[:, 1]))
def on(p): p = np.array(p, float); i = np.argmin(((hv - p) ** 2).sum(1)); return hv[i] + hn[i] * .015
for s in (1, -1): L = arc([on(p * (s, 1, 1)) for p in EYE], 14); B.tube(L, .058 * np.interp(np.linspace(0, 1, 14), (0, .12, .8, 1), (.7, 1, 1, .4)), INK, 8)
f = S.Field((-.6, -5.6, 1.6), (.6, -4.7, 2.5), .025); f.ell((0, -5.06, 2.14), (.37, .2, .15), .05); f.ell((.16, -5.12, 2.05), (.17, .15, .13), .05); f.ell((0, -5.14, 1.95), (.12, .12, .14), .07); f.ell((.19, -5.29, 2.04), (.085, .09, .055), .025, cut=True); f.path([(.24, -5.27, 2.03), (.35, -5.13, 1.98)], [.035, .02], .025, cut=True)
B.skin(f, lambda v: mix(lin(150, 88, 80), INK, np.clip(near(v * np.c_[np.sign(v[:, 0]), np.ones((len(v), 2))], (.22, -5.24, 2.03), (.17, .16, .1)) * 2.2 + step(-4.98, -4.9, v[:, 1]), 0, 1)) * (1 + .08 * S.noise(v, 26))[:, None], 1)
# whiskers
for s in (1, -1):
    for i, (z, dz, l) in enumerate(((1.76, .3, 1.0), (1.66, .12, 1.15), (1.55, -.06, 1.1), (1.46, -.22, .95))): p = on((s * (.62 + .04 * i), -4.75, z)); B.tube(arc([p, p + (s * l * .5, -.1, dz * .42), p + (s * l, .16, dz * .5 - .16)], 7), np.linspace(.014, .004, 7), WHITE, 5)
# ---- mane: a dark skin underneath, then rows of locks from the face back over the shoulders
f = S.Field((-3.2, -3.4, -.3), (3.2, 1.4, 5.0), .09); f.ell((0, -1.45, 2.3), (2.15, 1.25, 1.95), .2); f.ell((0, -2.35, 2.35), (1.62, .8, 1.5), .25); f.ell((0, -2.6, 1.0), (1.2, .7, .8), .25); B.skin(f, M2 * .7, 2)
L, Nn, W, Ro, Ti = [], [], [], [], []
# y of the row, its radius, length, how far it stands out, how many
ROWS = ((-3.2, 1.12, .8, .8, 34), (-3.0, 1.3, 1.05, .85, 38), (-2.75, 1.5, 1.35, .8, 42), (-2.4, 1.72, 1.6, .72, 44), (-2.0, 1.92, 1.7, .62, 46), (-1.55, 2.06, 1.75, .52, 46), (-1.1, 2.12, 1.7, .42, 46), (-.6, 2.02, 1.45, .32, 42))
for r, (yy, rad, ln, out, n) in enumerate(ROWS):
    for i in range(n):
        a = (i + .5 * (r % 2) + R.uniform(-.3, .3)) / n * 2 * np.pi; d = np.array((np.cos(a), 0, np.sin(a))); top, low, side = max(0, d[2]), max(0, -d[2]), abs(d[0]); k = r / 7
        p = np.array((0, yy + R.uniform(-.08, .08), 2.3)) + d * rad * np.array((1, 1, .95 if d[2] > 0 else .86)); go = unit(d * out * (1 - .3 * top ** 2) + np.array((0, .5 + .45 * k - .35 * low * (1 - k), -.55 * side - .1))); l = ln * R.uniform(.85, 1.15) * (1 - .3 * top * k); s = np.array((-d[2], 0, d[0])) * R.uniform(-.2, .2)
        q1, q2, q3 = p + go * l * .3 + d * .1, p + go * l * .66 + d * .13 + s, p + go * l + s * .5 + np.array((0, .1, -.24 * (1 - top)))
        for q in (q1, q2, q3): q[2] = np.clip(q[2], .1, 4.5)
        L.append((p - d * .06 - go * .12, q1, q2, q3)); Nn.append(d + np.array((0, -.3 + .4 * k, .25))); W.append(R.uniform(.34, .52)); g = np.clip(k * 1.3 - .15 + R.uniform(-.1, .1) + .2 * low * k, 0, 1); c = mix(mix(M0, M1, g * 2), M2, g * 2 - 1) * R.uniform(.88, 1.1); Ro.append(c * .55); Ti.append(c * 1.12)
W = np.array(W); fat = lambda t: np.interp(t, (0, .2, .5, .8, .93, 1), (.6, .95, 1, .7, .35, .04)); B.locks(L, Nn, W, W * .5, Ro, Ti, 8, 8, .6, fat)
fine = np.repeat(np.arange(len(L)), 3); LL = [np.array(L[i]) + unit(np.array(Nn[i])) * W[i] * .19 + np.cross(unit(np.array(Nn[i])), unit(np.array(L[i][3]) - L[i][0])) * W[i] * R.uniform(-.42, .42) + R.normal(0, .06, 3) * np.linspace(0, 1, 4)[:, None] for i in fine]    # single strands on every lock
B.locks(np.maximum(LL, (-9, -9, .08)), [Nn[i] for i in fine], .062, .05, [Ro[i] * R.uniform(1.0, 1.9) for i in fine], [Ti[i] * R.uniform(.85, 1.35) for i in fine], 8, 4, .8, lambda t: np.interp(t, (0, .3, .7, 1), (.3, 1, .8, .02)))
# tail tuft
def tuft(p, go, n, l, w, c0, c1, spread=.3): D = np.array([unit(np.array(go, float) + R.normal(0, spread, 3)) for _ in range(n)]); LL = l * R.uniform(.7, 1.15, n); P0 = np.array(p) + R.normal(0, w * .8, (n, 3)); E_ = P0 + D * LL[:, None]; E_[:, 2] = np.maximum(E_[:, 2], .05); MM = (P0 + E_) / 2 + D * 0 + (0, 0, .06 * l); cc = R.uniform(.8, 1.2, (n, 1)); B.locks(np.stack([P0, MM, E_], 1), D * .2 + (0, -.2, 1), w, w * .5, c0 * cc, c1 * cc, 6, 5, .5)
tuft((-3.6, 3.65, .36), (.12, -1, -.02), 46, 1.25, .16, M2, M1 * .8, .16)
B.save(sys.argv[-1], "lion", "fur")
