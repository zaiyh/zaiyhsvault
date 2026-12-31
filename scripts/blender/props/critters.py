"""Small animals for jokes (Scaredy-Cat s1, s5-s8, s100, s101). Second version (2026-12-31; zaiyh: "The animal models do need a bit of help also"); same sizes, places and facing as the first.
bird: a plump brown and yellow songbird, 1.3 tall, faces -Y, feet at z 0; laid feathers. fish: a sea bream 2.8 long along X, flopped on its side for a head, eye up front (-Y); scales, rayed fins. wasp: 1.3 long, faces -Y, middle at 0; joined body, veined wings (material "wing": give it Transparency .3), six legs. No red, no frost blue.
Studied on Commons: Dendroica-aestiva-001, Sparus aurata Sardegna, Vespula germanica.   blender -b -P scripts/blender/props/critters.py -- <bird.blend> <fish.blend> <wasp.blend>"""
import sys, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import *
R = np.random.default_rng(3); BROWN, DUSK, SUN, OLIVE, CREAM, INK, GOLD, WHITE = lin(132, 94, 60), lin(74, 52, 38), lin(250, 202, 70), lin(214, 160, 56), lin(252, 238, 200), lin(26, 20, 20), lin(222, 140, 52), lin(252, 252, 248); one = lambda n, c: np.broadcast_to(c, (n, 3))
def surf(v, n, p): p = np.asarray(p, float); i = np.array([np.argmin(((v - q) ** 2).sum(1)) for q in p]); return v[i], n[i]
# ---------------------------------------------------------------- bird
B = Build(); f = S.Field((-.6, -1.0, 0), (.6, .75, 1.45), .03); f.ell((0, .02, .55), (.37, .47, .37), .1); f.ell((0, .3, .55), (.24, .34, .24), .1); f.ell((0, -.3, .98), (.295, .285, .275), .16)
def coatc(v): y, z = v[:, 1], v[:, 2]; c = mix(mix(CREAM, SUN, step(.25, .6, z)), OLIVE, step(.0, .35, y + (z - .6) * .7) * .8); return mix(c, BROWN, step(.2, .5, y + (z - .75) * .7) * .75)
# breast and back: rows of small rounded feathers pressed into the skin (single loose ones looked like peeling paint)
def quill(v, k=13): th = np.arctan2(v[:, 0], -v[:, 1] + .15); u = th * k * .42; w = (v[:, 2] - .55 * np.maximum(0, v[:, 1])) * k; j = np.floor(w); a = u + .5 * (j % 2); a = a - np.round(a); return w - j, a, S._h(np.stack([np.round(u + .5 * (j % 2)), j, j * 0], -1), 6)
def qpush(v): w, a, h = quill(v); tip = np.sqrt(np.clip(1 - (a * 1.9) ** 2, 0, 1)) * .55; face = step(-.5, -.38, v[:, 1]); return .011 * (np.clip(1 - (w + .55 - tip), 0, 1) ** 1.0 - .4) * (.35 + .65 * step(1.0, .7, v[:, 2])) * face + .004 * S.noise(v * (30, 12, 12), 1)
def qcol(v): w, a, h = quill(v); s = step(.1, .2, np.abs(v[:, 0])) * step(.68, .56, v[:, 2]) * step(.25, .0, v[:, 1]) * (h > .62) * np.exp(-(a / .16) ** 2) * step(.9, .5, w); c = coatc(v) * (1 + (h - .5) * .1 + .06 * S.noise(v * (34, 12, 12), 1) - .1 * step(.75, .98, w) * step(1.05, .8, v[:, 2]))[:, None]; return mix(c, lin(176, 104, 44), .7 * s)
B.skin(f, qcol, 1, qpush); fl = lambda t: np.interp(t, (0, .15, .4, .75, .92, 1), (.15, .7, 1, .95, .55, .1))
def feather(L, n, w, col, edge, tk=.016, vane=lambda t: np.interp(t, (0, .15, .7, .93, 1), (.5, .9, 1, .6, .15))):                        # one long feather: pale edge under, dark vane over, a quill down the middle
    L, n = np.array(L, float), unit(np.array(n, float)); B.locks([L], [n], w, tk, one(1, edge), one(1, edge * 1.05), 9, 6, .7, vane); B.locks([L + n * .009], [n], w * .8, tk, one(1, col * .8), one(1, col), 9, 6, .7, vane); B.tube(arc(L + n * .02, 8), np.linspace(.008, .003, 8), edge * .8, 4)
for s in (1, -1):
    lead, tip = arc([(-.02, .33), (-.24, .44), (-.27, .6), (-.13, .74), (.12, .8)], 41), np.array((.86, .46)); xw = lambda y, z: .44 - .16 * min(1.2, (min(0, y - .05) / .33) ** 2 + ((z - .57) / .24) ** 2 * np.interp(y, (.1, .5), (1, .2))) - .1 * min(1, (max(0, y - .05) / .46) ** 2) - .42 * max(0, y - .42)   # sinks into the body at the wing's front, top and bottom edge
    w = S.Field((min(0, s * .7), -.5, .2), (max(0, s * .7), .75, 1.0), .025); w.ell((s * .33, .04, .57), (.115, .33, .235), .05, mirror=False); B.skin(w, BROWN * .8, 1)
    for row, (s0, s1, n, wd, col, edge) in enumerate(((.3, 1.0, 9, .125, DUSK * 1.05, lin(196, 164, 112)), (.2, .52, 9, .12, BROWN * .62, lin(214, 176, 104)), (.1, .37, 10, .105, BROWN * .82, lin(214, 172, 96)), (.02, .25, 11, .088, BROWN * 1.02, lin(200, 152, 92)), (-.03, .15, 11, .072, BROWN * 1.25, lin(196, 146, 92)))):   # every feather aims at the wing tip, so the rows fan
        for i in range(n):
            u = (i + .5 * (row % 2)) / (n - .5); a = lead[int(u * 40)]; e = tip + ((.0, .0) if row else (-.3 * abs(u - .25) ** 1.3, .1 * u - .03)); P3 = [a + (e - a) * q for q in (s0, (s0 + s1) / 2, s1)]; h = .012 + .009 * row + .004 * i / n
            feather([(s * (xw(*q) + h + g), *q) for q, g in zip(P3, (0, .012, 0))], (s, .05, .3), wd * (1.05 - .3 * s0) * (.9 if row else .75), col * R.uniform(.92, 1.08), edge, .012, fl if row else (lambda t: np.interp(t, (0, .3, .75, .95, 1), (.7, 1, .9, .5, .12))))
    B.ball((s * .222, -.5, 1.05), (.05, .062, .07), CREAM * .9, 18, 12); B.ball((s * .238, -.512, 1.05), (.045, .055, .062), INK, 18, 12); B.ball((s * .272, -.55, 1.078), (.014, .015, .017), WHITE, 8, 6)
    B.tube(arc([(s * .12, -.02, .3), (s * .145, .0, .17), (s * .14, -.05, .04)], 8), np.array((.05, .034, .026, .024, .023, .023, .025, .03)), GOLD * .85, 8)
    for a, k in ((-28, 1), (0, 1.12), (28, 1), (180, .75)): d = np.array((np.sin(np.radians(a + 10 * s)), -np.cos(np.radians(a + 10 * s)), 0)); q = np.array((s * .14, -.05, .028)); B.tube(arc([q, q + d * .08 * k + (0, 0, .02), q + d * .16 * k], 7), np.array((.024, .021, .024, .019, .022, .018, .012)), GOLD * .9, 7); B.tube(arc([q + d * .155 * k, q + d * .19 * k + (0, 0, .004), q + d * .215 * k - (0, 0, .018)], 4), np.array((.012, .01, .006, .002)), INK * 2, 5)
for i, x in enumerate((0, .06, -.06, .12, -.12, .17, -.17)): feather([(x * .5, .42, .56 - .012 * i), (x * .9, .74, .66 - .012 * i), (x * 1.25, 1.06 - .03 * i, .755 - .014 * i)], (x, -.2, 1), .13, BROWN * .62, CREAM * .75)
B.tube(arc([(0, -.52, .985), (0, -.66, .985), (0, -.815, .925)], 9), np.array((.085, .08, .07, .06, .048, .036, .024, .013, .003)), GOLD, 10); B.tube(arc([(0, -.52, .925), (0, -.65, .925), (0, -.765, .915)], 7), np.array((.06, .056, .048, .038, .026, .013, .003)), GOLD * .7, 10)
B.save(sys.argv[-3], "bird")
# ---------------------------------------------------------------- fish
SILVER, SEA, DEEP = lin(214, 222, 208), lin(84, 142, 120), lin(46, 88, 84); f = S.Field((-1.9, -.6, -.75), (1.6, .6, .75), .03)
f.path([(-1.1, 0, .0), (-.4, 0, .04), (.4, 0, .02), (1.0, 0, 0)], [.27, .46, .34, .12], .12, mirror=False); f.ell((-1.2, 0, -.03), (.36, .24, .24), .1, mirror=False); f.ell((-1.5, 0, -.07), (.16, .13, .1), .06, mirror=False); f.ell((-1.6, 0, -.1), (.16, .2, .03), .025, cut=True, mirror=False)                      # body, face, open mouth
for s in (1, -1): f.path([tuple(p) for p in arc([(-.72, s * .5, .34), (-.55, s * .52, .05), (-.7, s * .48, -.28)], 9)], [.03] * 9, .05, cut=True, mirror=False)           # behind the gill cover
def scale(v, k=8.5): u, w = v[:, 0] * k, v[:, 2] * k * 1.25; j = np.round(w); i = np.round(u - .5 * (j % 2)); a, b = u - .5 * (j % 2) - i, w - j; return a, b, S._h(np.stack([i, j, i * 0], -1), 4)
def on(v): return step(-.62, -.5, v[:, 0]) * step(1.05, .9, v[:, 0])
def fpush(v): a, b, h = scale(v); return .03 * on(v) * (np.clip(.62 - a - np.abs(b) * .7, 0, 1) - .3)
def fcol(v):
    a, b, h = scale(v); x, y, z = v.T; c = mix(mix(CREAM, SILVER, step(-.32, -.12, z)), SEA, step(.02, .2, z)); c = mix(c, DEEP, step(.24, .46, z)); c = mix(c, lin(236, 196, 92), .5 * np.exp(-((z - .06) / .035) ** 2) * on(v)); edge = step(.24, .46, np.abs(a - .18) * .6 + np.abs(b) * .62)
    c = c * (1 + on(v) * ((h - .5) * .26 - .32 * edge))[:, None]; m = v * np.c_[np.ones(len(v)), np.sign(y), np.ones(len(v))]; c = mix(c, DEEP * .5, .9 * np.exp(-(dist_line(m * (1, 0, 1), arc([(-.72, 0, .34), (-.55, 0, .05), (-.7, 0, -.28)], 9)) / .035) ** 2)); c = mix(c, lin(236, 196, 92), .8 * near(v, (-.98, 0, .33), (.12, .6, .08))); return mix(c, lin(150, 90, 84), 1.6 * near(v, (-1.58, 0, -.1), (.13, .16, .06)))
B.skin(f, fcol, 1, fpush)
def fan(root0, root1, tip0, tip1, n, w, col, tipc, nrm=(0, -1, 0), bow=0.):                                       # a fin: rays side by side, a dark ridge between them, ragged at the end
    P = []
    for u in np.linspace(0, 1, n): a, b = np.array(root0) * (1 - u) + np.array(root1) * u, np.array(tip0) * (1 - u) + np.array(tip1) * u; b = a + (b - a) * R.uniform(.92, 1.04); P.append((a, (a + b) / 2 + np.array(nrm) * bow, b))
    cc = one(n, col) * R.uniform(.88, 1.1, (n, 1)); B.locks(P, one(n, np.array(nrm, float)), w, .035, cc, one(n, tipc), 6, 6, .35, lambda t: np.interp(t, (0, .5, .9, 1), (.75, 1, 1, .35))); B.locks(np.array(P) + np.array(nrm) * .0, one(n, np.array(nrm, float)), .03, .07, cc * .55, one(n, tipc * .7), 6, 5, .3)
fan((.95, 0, .06), (.98, 0, .0), (1.6, .02, .64), (1.3, 0, .02), 8, .14, SEA, DEEP * .8); fan((.98, 0, .0), (.95, 0, -.06), (1.3, 0, -.02), (1.56, .02, -.62), 8, .14, SEA, DEEP * .8)
fan((-.55, 0, .42), (.7, 0, .2), (-.32, 0, .74), (.86, 0, .36), 15, .11, SEA, DEEP); fan((.2, 0, -.28), (.72, 0, -.14), (.42, 0, -.56), (.86, 0, -.26), 7, .1, CREAM * .85, SEA)
for s in (1, -1):
    fan((-.5, s * .44, .0), (-.46, s * .43, -.16), (.1, s * .62, .0), (.0, s * .56, -.28), 6, .1, CREAM, SEA, (0, s, 0), .04); fan((-.35, s * .1, -.38), (-.12, s * .1, -.38), (-.1, s * .2, -.66), (.1, s * .16, -.56), 5, .1, CREAM * .9, SEA, (0, s, -.2))
    B.ball((-.96, s * .315, .12), (.15, .07, .15), lin(238, 206, 96), 20, 12); B.ball((-.965, s * .335, .12), (.125, .075, .125), WHITE, 20, 12); B.ball((-.97, s * .358, .12), (.075, .065, .08), INK, 16, 10); B.ball((-1.0, s * .415, .155), (.02, .016, .022), WHITE, 8, 6)
B.save(sys.argv[-2], "fish")
# ---------------------------------------------------------------- wasp
YEL, YL = lin(250, 192, 34), lin(255, 214, 86); f = S.Field((-.3, -.7, -.35), (.3, .85, .35), .0125)
f.ell((0, -.17, .05), (.175, .21, .175), .03); f.ell((0, -.46, .03), (.165, .115, .155), .02); f.cap((0, -.36, .04), (0, -.3, .04), .06, .06, .04)                                     # chest, face, neck
f.cap((0, .0, .03), (0, .07, .02), .045, .05, .03); f.ell((0, .3, -.0), (.2, .26, .185), .02); f.ell((0, .5, -.06), (.13, .2, .115), .08); f.cap((0, .64, -.09), (0, .72, -.105), .045, .02, .04)     # the waist, then the striped tail
RING = [.13, .235, .345, .455, .56, .645]
def wpush(v): y = v[:, 1]; return np.where(y > .08, -.011 * np.max([np.exp(-((y - r) / .012) ** 2) for r in RING], 0), .003 * S.noise(v, 42))
def wcol(v):
    x, y, z = v.T; ax = np.abs(x); c = np.broadcast_to(INK, (len(v), 3)); band = np.zeros(len(v))
    for a, b in zip(RING, RING[1:] + [.72]): t = (y - a) / (b - a); band = np.maximum(band, step(.34 + .22 * np.exp(-(x / .05) ** 2) * (z > 0), .46 + .22 * np.exp(-(x / .05) ** 2) * (z > 0), t) * (t < 1))                  # yellow band with a black notch on the back
    c = mix(c, mix(YEL, YL, step(.1, -.1, z)), band * (y > .1)); c = mix(c, YEL, .95 * step(.05, .035, np.abs(ax - .1 - (y + .2) * .25)) * (y > -.32) * (y < -.05) * step(.05, .12, z)); c = mix(c, YEL, .95 * near(v, (0, -.55, -.03), (.13, .14, .12)) * 3); c = mix(c, YEL, step(.045, .03, np.abs(y - .0)) * (z > .02) * .9); return c * (1 + .1 * S.noise(v, 30))[:, None]
wv, wn = B.skin(f, wcol, 1, wpush)
i = R.choice(np.flatnonzero((wv[:, 1] < -.0) & (wv[:, 1] > -.52)), 520, replace=False); d = unit(wn[i] + (0, .7, 0)); B.locks(np.stack([wv[i], wv[i] + d * .025, wv[i] + d * .05], 1), wn[i], .008, .006, one(len(i), lin(120, 84, 34)), one(len(i), lin(236, 196, 110)), 3, 3, .8)                    # fuzz on the chest
for s in (1, -1):
    B.ball((s * .118, -.49, .06), (.058, .075, .1), lin(58, 34, 28), 18, 14); B.ball((s * .145, -.55, .1), (.012, .012, .016), WHITE, 8, 6)
    B.tube(arc([(s * .045, -.56, .12), (s * .1, -.66, .24), (s * .17, -.82, .2)], 10), np.linspace(.015, .011, 10), INK, 6); B.tube(arc([(s * .06, -.565, -.08), (s * .055, -.61, -.1), (s * .01, -.62, -.11)], 5), np.array((.024, .024, .02, .014, .004)), YEL * .6, 6)          # feeler, jaw
    for y0, y1, y2, r in ((-.26, -.36, -.5, .9), (-.17, -.12, -.08, 1.0), (-.08, .12, .34, 1.2)): kn = np.array((s * .3 * r, y1, -.05)); ft = np.array((s * .36 * r, y2, -.36)); B.tube(arc([(s * .1, y0, -.08), (s * .2 * r, (y0 + y1) / 2, -.03), kn], 7), np.linspace(.026, .019, 7), INK, 6); B.tube(arc([kn, (kn + ft) / 2 + (s * .025, 0, 0), ft, ft + (s * .04, -.03, -.015)], 9), np.linspace(.018, .008, 9), YEL * .9, 6)
    B.mat = 1; SKY, VEIN = lin(226, 236, 236), lin(116, 84, 48)
    for (y0, a, L_, w, z) in ((-.2, 24, .72, .27, .2), (-.1, 48, .5, .2, .18)):                                  # two wings a side, swept back, veins on top
        q = np.array((s * .1, y0, z)); g = np.array((s * np.cos(np.radians(a)), np.sin(np.radians(a)), .34)); g /= np.linalg.norm(g); side = unit(np.cross(g, (0, 0, 1))) * s; n = unit(np.cross(side, g)); n = n * np.sign(n[2]); line = lambda e0, e1, k=5: arc([q + g * L_ * t + side * w * e * np.interp(t, (0, .3, .7, 1), (.1, .75, 1, .55)) * .5 + n * .004 for t, e in zip(np.linspace(*e0, k), np.linspace(*e1, k))], 9)
        B.locks([[q, q + g * L_ * .5, q + g * L_]], [n], w, .012, one(1, SKY), one(1, SKY), 12, 8, .6, lambda t: np.interp(t, (0, .3, .7, .92, 1), (.1, .75, 1, .8, .3))); B.mat = 0
        for e0, e1, r in (((0, .98), (.96, .9), .011), ((0, .95), (.5, .35), .006), ((0, .9), (.1, -.35), .006), ((.05, .7), (-.3, -.85), .006), ((.45, .5), (.9, -.6), .005), ((.7, .74), (.9, -.1), .005)): B.tube(line(e0, e1), r, VEIN, 5)
        B.mat = 1
    B.mat = 0
B.save(sys.argv[-1], "wasp", "skin", "wing")
