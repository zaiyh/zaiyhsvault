"""Toby's chair (F Class, the story prop): a small handmade wooden chair, TOBY cut into the top board with a knife, a painted red heart beside it. Seat top 1.65, 4.5 tall, fits an R6 body.
blender -b -P scripts/blender/props/toby_chair.py -- <out.blend> [look.jpg]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); parts = []; OAK, PALE, DARK = lin(176, 118, 66), lin(198, 142, 86), lin(140, 88, 48); R = .032
def done(f, ax, base, seed, n=1, cut=.0):
    v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), n); w = v * 1.; w[:, ax] *= .12; N = S.normals(v, q)
    v = v + N * (.009 * S.noise(w, 15, seed) + .006 * S.noise(w, 28, seed + 1))[:, None]                     # grain you can feel
    if cut: z = v * 1.; z[:, ax] *= .55; a_, b_ = S.cells(z, 3.1, seed); v = v - N * (cut * (a_ ** 2))[:, None]    # flat faces left by the knife
    e = crease(v, q); c = wood(v, None, ax, base, seed, np.clip(e, 0, 1) * .45); c *= (1 + .5 * np.clip(e, -1, 0))[:, None]; parts.append((v, q, c)); return v, q, c
def leg(f, x, y, seed):                                                          # zaiyh: more detail on the bottom: turned rings, a collar, a scuffed foot
    Z = (.12, .8, 1.5); X = np.interp; F_ = (lambda z: (x * X(z, Z, (1.06, 1.03, .96)), y * X(z, Z, (1.06, 1.03, .96)), X(z, Z, (.105, .165, .15)))) if y < 0 else (lambda z: (x * X(z, (.12, 1.5), (1.06, 1.02)), X(z, (.12, 1.5), (1.0, .93)), X(z, (.12, 1.5), (.11, .165))))
    ring = lambda z, dr, w, cut: f.path([(F_(z)[0] + (F_(z)[2] + dr) * math.cos(a), F_(z)[1] + (F_(z)[2] + dr) * math.sin(a), z) for a in np.linspace(0, 2 * np.pi, 21)], [w] * 21, .02, cut=cut, mirror=False)
    ring(.36, .0, .055, False); [ring(z, .03, .045, True) for z in (.27, .46, 1.12, 1.24)]
    v, q, c = done(f, 2, OAK, seed, 0, .035); k = np.clip(1 - v[:, 2] / (.3 + .1 * S.noise(v, 6)), 0, 1)[:, None] ** .6; c[:] = c * (1 - .75 * k) + lin(214, 176, 128) * .75 * k * (.85 + .3 * np.clip(S.noise(v * (1, 1, .3), 22), 0, 1))[:, None]
# legs: cut by hand, so each leans a little and has flat knife faces; the back ones run up into posts
for i, (x, y) in enumerate(((-1, -.88), (1, -.88))):
    f = S.Field((x - .4, y - .4, -.05), (x + .4, y + .4, 1.62), R); f.path([(x * 1.06, y * 1.06, .12), (x * 1.03, y * 1.03, .8), (x * .96, y * .96, 1.5)], [.105, .165, .15], .03, mirror=False); rbox(f, (x * 1.06, y * 1.06, .08), (.12, .12, .08), .03, .05); leg(f, x, y, 3 + i)
for i, x in enumerate((-1, 1)):
    f = S.Field((x - .45, .5, -.05), (x + .45, 1.75, 4.62), R); f.path([(x * 1.06, 1.0, .12), (x * 1.02, .93, 1.5), (x * 1.02, 1.05, 2.9), (x * 1.05, 1.32, 4.25)], [.11, .165, .15, .12], .03, mirror=False); f.ell((x * 1.05, 1.34, 4.37), (.17, .17, .19), .04, mirror=False); rbox(f, (x * 1.06, 1.0, .08), (.12, .12, .08), .03, .05); leg(f, x, 1.0, 7 + i)
# seat: two boards with a gap, dished where you sit, pegs at the corners
for i, (y, hy) in enumerate(((-.48, .56), (.58, .48))):
    f = S.Field((-1.35, y - hy - .1, 1.35), (1.35, y + hy + .1, 1.8), R); rbox(f, (0, y, 1.56), (1.24, hy, .105), .05); f.ell((0, .0, 1.93), (1.0, .95, .31), .05, True); done(f, 0, PALE, 11 + i)
for x in (-1.0, 1.0):
    for y in (-.84, .86): f = S.Field((x - .2, y - .2, 1.5), (x + .2, y + .2, 1.8), .025); f.cap((x, y, 1.55), (x, y, 1.665), .075, k=.01, mirror=False); done(f, 2, DARK, 15)
# rungs, one of them mended with string
for i, (a, b) in enumerate((((-1.02, -.9, .62), (1.02, -.9, .6)), ((-1.03, .97, .82), (1.03, .97, .84)), ((-1.03, -.9, .78), (-1.03, .97, .8)), ((1.03, -.9, .8), (1.03, .97, .77)))):
    lo, hi = np.minimum(a, b) - .2, np.maximum(a, b) + .2; f = S.Field(lo, hi, R); m = (np.array(a) + b) / 2; f.path([a, tuple(m), b], [.07, .1, .07], .02, mirror=False); done(f, 0 if i < 2 else 1, DARK, 19 + i, 0)
f = S.Field((-.25, -1.1, .4), (.35, -.7, .85), .02)
for j in range(6): t = np.linspace(0, 2 * np.pi, 15); f.path([(-.06 + .05 * j + .02 * math.sin(a), -.9 + .115 * math.cos(a), .612 + .115 * math.sin(a)) for a in t], [.026] * 15, .008, mirror=False)
v, q = f.mesh(); parts.append((v, q, lin(232, 222, 196) * (1 + .12 * S.noise(v, 30))[:, None]))
# back: three spindles and a low rail, then the name board, which follows the lean of the posts
for i, x in enumerate((-.5, 0, .5)):
    f = S.Field((x - .2, .75, 1.55), (x + .2, 1.45, 3.45), R); f.path([(x, .93, 1.6), (x * 1.02, 1.0, 2.5), (x * 1.04, .96, 3.36)], [.065, .095, .065], .02, mirror=False); done(f, 2, DARK, 25 + i, 0)
r = .0135; f = S.Field((-1.35, -.2, -.62), (1.35, .2, .66), r); rbox(f, (0, 0, 0), (1.2, .1, .46), .05); f.ell((0, 0, .36), (1.02, .13, .22), .08, mirror=False); f.ell((0, -.0, -.62), (.9, .3, .2), .08, True)
zs = (-.19, -.235, -.2, -.17); x = -1.06; cuts = []
for ch, z, h in zip("TOBY", zs, (.47, .44, .49, .47)):
    for L in stroke(ch, x, z, h, -.112): cuts += list(zip(L[:-1], L[1:])); f.path(L, [.04 if len(L) < 4 else .037] * len(L), .01, cut=True, mirror=False)
    x += h * .62 + .12
hx, hz, hs = .9, .0, .17; v, q = (f.mesh()); hp = lambda p: (((p[:, 0] - hx) / hs) ** 2 + ((p[:, 2] - hz) / hs * 1.02 - .12 - .62 * np.sqrt(np.abs((p[:, 0] - hx) / hs))) ** 2)
H = hp(v) * .8; front = v[:, 1] < -.02; v[:, 1] += np.where(front & (H < 1), .03, 0); v = S.smooth(q, v.astype("f8"), 1)
e = crease(v, q, 4); c = wood(v, None, 0, PALE * 1.06, 31, np.clip(e, 0, 1) * .4); d = np.full(len(v), 9.)
vf = v * (1, 0, 1)
for a, b in cuts: a, b = np.array(a) * (1, 0, 1), np.array(b) * (1, 0, 1); t = np.clip(((vf - a) @ (b - a)) / ((b - a) @ (b - a) + 1e-9), 0, 1); d = np.minimum(d, np.linalg.norm(vf - a - t[:, None] * (b - a), axis=1))
sm = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)[:, None]; k = (1 - sm(d, .022, .046)) * front[:, None]; c = c * (1 - k) + DARK * .2 * k
k = (1 - sm(H + .05 * S.noise(v, 14), .84, 1.16)) * front[:, None]; c = c * (1 - k) + lin(206, 30, 34) * (1 + .09 * S.noise(v * (1, 1, 4), 8))[:, None] * k
a = math.radians(-11); ry = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); v = v @ ry.T + (0, .985, 3.74); parts.append((v, q, c))
P.add("toby_chair", parts, "wood"); P.save(A[0])
if len(A) > 1: look(A[1], (0, .3, 2.15), 9.5, yaw=-24, pitch=10, lens=62, sun=.16); 
if len(A) > 2: look(A[2], (0, 1.1, 3.72), 4.2, yaw=-10, pitch=5, lens=70, size=(1000, 667), sun=.16)
