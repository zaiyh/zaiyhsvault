"""A big grinning shark to ride on (Scaredy-Cat s12, s63): great white proportions pushed fat and friendly. Nose faces -Y, 15 studs long, belly at z -1.6. The saddle place for an R6 child is (0, -.6, 2.15), just ahead of the back fin.
Second version (2026-12-31; zaiyh on the first: "could be a bit more detailed"): same form and pose, now with skin grain, nose scars, pores and nostrils, five deep gills, gums with two rows of teeth, a lidded eye, nicked fins and a torn edge between blue and white.
Store sharks tried 2026-12-30 and turned down: 11090487, 12208521433, 7099452736.   blender -b -P scripts/blender/props/shark.py -- <out.blend>"""
import sys, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import *
B = Build(); f = S.Field((-5.6, -7.6, -3.4), (5.6, 9.4, 5.4), .068); mir = lambda v: v * np.c_[np.sign(v[:, 0]) + (v[:, 0] == 0), np.ones((len(v), 2))]
P = [(0, -5.6, .35), (0, -4.2, .35), (0, -2.2, .3), (0, .2, .25), (0, 2.6, .3), (0, 4.8, .5), (0, 6.6, .8)]; Rr = [.95, 1.65, 2.1, 2.0, 1.45, .85, .42]                  # body: fat in front, thin at the tail
f.path(P, Rr, .35); f.ell((0, -5.9, .75), (1.05, 1.25, .75), .5); f.ell((0, -3.6, -.55), (1.75, 2.0, 1.0), .5); f.path([(.55, 5.2, .55), (.62, 6.4, .8), (.3, 7.1, .9)], [.1, .13, .05], .25)      # keel at the root of the tail
def fin(a, b, w0, w1, th, k=.22, nick=()):                                    # a flat blade: a row of thin ellipsoids from root to tip, then bites out of the back edge
    a, b = np.array(a, float), np.array(b, float); up = abs(b[0] - a[0]) < .1
    for t in np.linspace(0, 1, 11): c = a + (b - a) * t; w = w0 + (w1 - w0) * t; h = max(th * (1 - .55 * t), .12); f.ell(tuple(c), (h if up else .5, w, .5 if up else h), k)
    for t, r in nick: c = a + (b - a) * t; w = w0 + (w1 - w0) * t; f.ell(tuple(c + (0, w * 1.02, 0)), (.4 if up else r, r * 1.5, r if up else .4), .05, cut=True)
fin((0, 1.5, 1.9), (0, 3.0, 4.5), 1.35, .3, .26, nick=((.52, .13), (.68, .08), (.3, .07))); fin((1.5, -1.4, -.5), (4.6, 1.0, -1.5), 1.15, .32, .24, nick=((.62, .1),)); fin((0, 6.7, .9), (0, 8.6, 3.9), .75, .28, .22, nick=((.7, .14),)); fin((0, 6.7, .8), (0, 8.0, -1.5), .65, .26, .22); fin((.7, 3.7, -.4), (1.7, 4.7, -1.1), .5, .2, .16)
f.ell((0, -5.35, -.55), (1.5, 1.35, .52), .12, cut=True); f.ell((1.05, -4.7, -.28), (.55, .9, .42), .15, cut=True)                                                            # the grin, corners turned up
GY = [-2.75 + i * .4 for i in range(5)]
for i, y in enumerate(GY): h = .92 - .07 * abs(i - 1.5); f.ell((2.02 - .02 * i, y, .3), (.34, .055, h), .05, cut=True); f.ell((1.93 - .015 * i, y - .17, .3), (.2, .11, h * .95), .1)          # five gills, each a flap over a slit
f.ell((1.3, -5.4, 1.02), (.33, .5, .5), .2)                    # soft rim round the eye
f.ell((.5, -7.02, .5), (.12, .1, .05), .06, cut=True)                                                                                                                       # nostril
GREY, DARK, BELLY, PINK, GUM = lin(92, 132, 160), lin(50, 82, 110), lin(238, 242, 240), lin(168, 66, 82), lin(214, 122, 128)
# old scratches, drawn on the side of the snout and the shoulder (side, y and z of a line)
SCAR = [(s, arc([(0, y + dy, z + dz) for y, z in L], 9)) for s, dy, dz in ((1, 0, 0), (-1, .12, -.06)) for L in (((-6.55, 1.02), (-6.2, .62), (-5.95, .3)), ((-6.35, 1.12), (-6.0, .74), (-5.76, .42)), ((-6.12, 1.12), (-5.86, .86)), ((-4.3, 1.55), (-3.8, 1.2), (-3.2, 1.05)), ((-1.0, .9), (-.5, .55), (.1, .5)))]
inmouth = lambda v: ((((v[:, 0] / 1.62) ** 2 + ((v[:, 1] + 5.35) / 1.47) ** 2 + ((v[:, 2] + .55) / .62) ** 2) < 1) | ((((np.abs(v[:, 0]) - 1.05) / .63) ** 2 + ((v[:, 1] + 4.7) / .98) ** 2 + ((v[:, 2] + .28) / .5) ** 2) < 1))
def scars(v): return np.max([np.exp(-(dist_line(v * (0, 1, 1), L) / .042) ** 2) * (v[:, 0] * s > .3) for s, L in SCAR], 0)
def pores(v): a, b = S.cells(mir(v), 5.5, 7); return np.exp(-(a / .16) ** 2) * step(-5.6, -6.3, v[:, 1]) * step(.0, .5, v[:, 2])
def push(v): g = S.noise(v, 5.2) + .7 * S.noise(v, 10.5, 2); return np.where(inmouth(v), .012 * S.noise(v, 3), .011 * g - .05 * scars(v) - .03 * pores(v) - .018 * np.exp(-((v[:, 2] - .62 - .05 * v[:, 1]) / .06) ** 2) * step(-1.0, -.4, v[:, 1]) * step(6.5, 5, v[:, 1]))
def skin(v):
    x, y, z = v.T; tear = (.26 * S.noise(v * (1, 1, .6), 1.7) + .17 * S.noise(v * (1, 1, .5), 4.2, 3) + .09 * S.noise(v * (1, 1, .5), 9, 4)) * step(-6.0, -4.6, y); line = -.05 + .22 * np.sin(y * 1.1) + tear; u = np.clip((z - line) / .09 + .5, 0, 1)
    back = mix(GREY, DARK, step(.9, 2.6, z)); blotch = S.noise(v, 1.1, 8) + .6 * S.noise(v, 2.7, 9); back = back * (1 + .09 * np.clip(blotch, -1, 1) + .09 * S.noise(v, 10.5, 2))[:, None]; back = mix(back, GREY * 1.25, .22 * step(.35, .9, S.noise(v * (1, .55, 1), 4.6, 11)))
    c = mix(BELLY * (1 + .035 * S.noise(v, 3, 6))[:, None], back, u); c = mix(c, lin(206, 214, 214), .35 * step(-1.0, -1.9, z) * (1 - u)); tip = np.max([step(3.6, 4.7, np.abs(x)), step(3.5, 4.6, z) * (y < 4), step(3.0, 4.0, z) * (y > 6)], 0); c = mix(c, DARK * .7, .5 * tip)
    c = mix(c, lin(214, 226, 230), .8 * scars(v)); c = mix(c, DARK * .5, .7 * pores(v)); g = np.max([np.exp(-((y - q - .015) / .07) ** 2) for q in GY], 0) * step(1.6, 1.8, np.abs(x)) * step(1.25, 1.05, np.abs(z - .3)); c = mix(c, lin(26, 38, 52), .92 * g)
    m = mir(v); c = mix(c, DARK * .4, np.clip(2.2 * near(m, (1.6, -5.6, 1.02), (.42, .44, .42)), 0, .9)); c = mix(c, DARK * .3, 2 * near(m, (.5, -7.02, .5), (.17, .16, .09)))
    lip = np.clip(1.6 - np.abs(np.sqrt((x / 1.6) ** 2 + ((y + 5.3) / 1.45) ** 2 + ((z + .5) / .62) ** 2) - 1) / .07, 0, 1) * (y < -3.9); k = inmouth(v); deep = step(-6.2, -4.2, y); c = np.where(k[:, None], mix(mix(GUM, PINK, step(.08, .25, np.minimum(np.abs(z + .12), np.abs(z + 1.0)))), lin(84, 24, 38), deep * .85), mix(c, DARK * .8, lip * .45 * u)); return c
B.skin(f, skin, 2, push)
W, W2 = lin(252, 250, 240), lin(226, 218, 196)
for s in (1, -1):                                                             # eye: big dark iris, a thin pale rim, a catch light
    B.ball((s * 1.43, -5.47, 1.02), (.33, .36, .36), lin(244, 246, 240), 24, 16); B.ball((s * 1.51, -5.58, 1.02), (.27, .285, .3), lin(36, 62, 84), 24, 16); B.ball((s * 1.565, -5.65, 1.02), (.225, .235, .25), lin(12, 14, 20), 24, 16); B.ball((s * 1.70, -5.80, 1.13), (.05, .05, .06), W, 12, 8)
    f = S.Field((s * 1.43 - .55, -6.05, .45), (s * 1.43 + .55, -4.9, 1.6), .035); f.ell((s * 1.42, -5.46, 1.02), (.4, .43, .43), .02, mirror=False); f.ell((s * 1.62, -5.75, .72), (.75, .72, .52), .03, cut=True, mirror=False); B.skin(f, lambda v: mix(DARK, GREY, step(1.1, 1.4, v[:, 2])) * (1 + .08 * S.noise(v, 9))[:, None], 1)      # upper lid, sleepy third
def tooth(c, t, nrm, h, w, d, col):                                           # a curved triangle with a gum at its root
    m = 6; H = np.linspace(0, 1, m); L = np.array([c + np.array((0, 0, d * h * u)) - nrm * .1 * u * u for u in H]); ww = w * (1 - H) * .54 + .004; th = .06 * (1 - H) + .008; v = np.concatenate([[p + t * a, p + nrm * b, p - t * a, p - nrm * b] for p, a, b in zip(L, ww, th)]); q = np.array([(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(m - 1) for j in range(4)])
    k = v[q]; q = q if (np.cross(k[:, 2] - k[:, 0], k[:, 3] - k[:, 1]) * (k.mean(1) - L.mean(0))).sum() > 0 else q[:, ::-1]; B.add(v, q, mix(col * lin(255, 226, 216), col, np.repeat(H * 3, 4)))
for row, zz, d in ((0, -.16, -1), (1, -.98, 1)):
    for back, n, h, w in ((0, 15, .44, .27), (1, 14, .3, .22)):
        for k in range(n):
            a = np.pi * (.06 + .88 * k / (n - 1)); r = 1 - .13 * back; big = .8 + .3 * np.sin(a); cx, cy = (1.3 if row == 0 else 1.2) * r * np.cos(a), (-5.15 - .98 * r * np.sin(a)) if row == 0 else (-4.6 - (.62) * r * np.sin(a)); t = unit(np.array((-np.sin(a), np.cos(a) * -.9, 0))); nrm = np.array((np.cos(a), -np.sin(a), 0))
            tooth(np.array((cx, cy, zz + .02 * d)), t, nrm, h * big * (1 if row == 0 else .8) * (.92 + .16 * ((k * 7) % 5) / 5), w * big, d, W2 if back else W)
for zz, rx, y0, ry in ((-.13, 1.31, -5.15, .98), (-1.04, 1.21, -4.6, .62)):               # gums: one soft band the teeth stand in, scalloped between them
    a = np.linspace(.04, .96, 70) * np.pi; B.tube(np.c_[rx * np.cos(a), y0 - ry * np.sin(a), np.full(70, zz)], .075 + .014 * np.cos(a / np.pi * 28 * np.pi), GUM * .8, 10)
B.save(sys.argv[-1], "shark")
