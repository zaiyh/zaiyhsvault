"""Extra pieces for the store bulldog (100530811833168), whose own mesh stays as it is: a wet nose with nostrils, a glint in each eye, the roll over the nose, a worn brass tag, a string of drool.
In the dog's own frame at its first size (2.714 tall, feet at z 0, faces -Y); Wear.dog() puts them on. Measured by eye from the front and the side: Studio may not read that mesh.
blender -b -P scripts/blender/props/dog_bits.py -- <dog_bits.blend>"""
import sys, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S; from animal_kit import *
INK, SHEEN, WHITE, SHADE, FUR, DEEP, BRASS, OLD = lin(34, 26, 26), lin(92, 82, 84), lin(250, 250, 250), lin(206, 196, 192), lin(172, 92, 52), lin(118, 56, 30), lin(206, 158, 72), lin(120, 84, 40)
B = Build(); f = S.Field((-.3, -2.62, 1.5), (.3, -2.1, 2.05), .008)
# nose: broad leather, two commas for nostrils, a cleft down the middle, pebbled
f.ell((0, -2.345, 1.83), (.15, .10, .095), .02); f.ell((.075, -2.375, 1.80), (.075, .08, .075), .03); f.ell((0, -2.36, 1.735), (.06, .07, .05), .03)
for s in (1, -1): f.path([(s * .07, -2.47, 1.80), (s * .105, -2.44, 1.785), (s * .13, -2.38, 1.80)], [.026, .022, .012], .012, cut=True, mirror=False)
f.path([(0, -2.47, 1.79), (0, -2.46, 1.73), (0, -2.44, 1.68)], [.007] * 3, .01, cut=True, mirror=False)
def ncol(v): c = mix(INK, SHEEN, .75 * step(1.83, 1.92, v[:, 2])); hole = np.max([near(v, (s * .1, -2.44, 1.79), (.05, .06, .035)) for s in (1, -1)], 0); return mix(c, INK * .25, hole)
B.skin(f, ncol, 1, lambda v: .0022 * S.noise(v, 70))
for s in (1, -1): B.ball((s * .298 + .018, -2.262, 2.005), (.016, .012, .016), WHITE, 10, 8)     # the glint in the eye
B.mat = 1                                                                                           # the fold: a soft roll that starts and ends inside the skin (brow folds of the same kind looked stuck on)
def roll(P, r, c): B.tube(arc(P, 21), r * np.sin(np.linspace(.12, np.pi - .12, 21)) ** .7, c, 14)
roll([(-.19, -2.255, 1.85), (-.13, -2.297, 1.945), (0, -2.313, 1.975), (.13, -2.297, 1.945), (.19, -2.255, 1.85)], .038, WHITE * .95)
B.mat = 2                                                                                           # tag: a worn disc on a ring, below the collar
B.tube([(.045 * np.sin(a), -1.86, 1.0 + .045 * np.cos(a)) for a in np.linspace(0, 2 * np.pi, 19)], .012, OLD * 1.3, 8)
t = S.Field((-.2, -1.98, .68), (.2, -1.76, 1.0), .0075); t.ell((0, -1.865, .84), (.125, .026, .125), .01); t.ell((0, -1.865, .955), (.035, .02, .035), .02); t.path([(0, -1.90, .955), (0, -1.83, .955)], [.012] * 2, .004, cut=True, mirror=False)
def bone(v): return np.minimum(dist_line(v * (1, 0, 1), np.array([(-.045, 0, .84), (.045, 0, .84)])) - .012, np.min([np.linalg.norm(v[:, (0, 2)] - (x, z), axis=1) for x in (-.055, .055) for z in (.822, .858)], 0) - .02)
B.skin(t, lambda v: mix(mix(BRASS, OLD, step(.085, .12, np.hypot(v[:, 0], v[:, 2] - .84))), OLD * .55, np.maximum(step(.012, .0, bone(v)), .5 * step(.1, .5, S.noise(v, 30)))), 1, lambda v: -.008 * step(.012, -.002, bone(v)))
B.mat = 3                                                                                           # drool, from the near and the far lip
for s, L in ((1, .34), (-1, .2)): P = [(s * .3, -2.13, 1.40), (s * .305, -2.14, 1.40 - .5 * L), (s * .3, -2.145, 1.40 - L)]; B.tube(arc(P, 14), np.interp(np.linspace(0, 1, 14), (0, .15, .6, .85, .95, 1), (.03, .014, .008, .02, .024, .004)), lin(232, 242, 248), 10)
B.save(sys.argv[-1], "dog_bits", "nose", "fold", "tag", "drool")
