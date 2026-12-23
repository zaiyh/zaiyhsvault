"""Paints back what Meshy drops from the scary monsters of 2026-12-23 and makes their glow textures: Crickneck's red crack, Gutterling's
throat, Gravelynx's bones and eyes, Hollowsuit's grin. Keeps the untouched colour in <Cap>_Meshy_color_clean.png, so it is safe to run again.
python paint_details.py <steal-tycoon dir> <folder with map_<low>.npz from texel_map.py> <Cap> ..."""
import os, shutil, sys
import numpy as np
from PIL import Image
G, MAPS, *N = sys.argv[1:]
EYES = [(.238, .478), (.349, .478)]   # Gravelynx, x and height
EYE = (-.079, -.045, .845, .024)   # Lockergeist, as given to add_eye.py
BULBS = [((x - 260) / 1400, (260 - y) / 1400) for x, y in ((277, 158), (170, 207), (363, 220), (262, 263), (170, 314), (350, 326), (256, 376))]   # Blinkless, on the lamp face
OLD = (0.035, 0.112, 0.889, 0.031)   # Meshy's own dull eyeball at the back of the locker: painted black


def seg(P, X, Z):   # distance from every pixel to a zigzag line, in model heights
    d = np.full(X.shape, 9.0, 'f4')
    for (a, b), (c, e) in zip(P, P[1:]):
        t = np.clip(((X - a) * (c - a) + (Z - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2), 0, 1); d = np.minimum(d, np.hypot(X - a - t * (c - a), Z - b - t * (e - b)))
    return d


for n in N:
    f = f'{G}/meshy/sharp/{n.lower()}/{n}_Meshy_color'; m = np.load(f'{MAPS}/map_{n.lower()}.npz'); p, nr, hit = m['pos'], m['nrm'], m['hit']; X, Y, Z = p[..., 0], p[..., 1], p[..., 2]
    if not os.path.exists(f + '_clean.png'): shutil.copy(f + '.png', f + '_clean.png')
    c = np.asarray(Image.open(f + '_clean.png').convert('RGB')).astype('f4'); e = np.zeros_like(c); mix = lambda k, col: k[..., None] * np.array(col, 'f4')
    if n == 'Crickneck':
        on = hit & (np.abs(X + .2) < .16) & (Y < -.5) & (nr[..., 1] < -.05) & (Z > .27) & (Z < .68)
        d = np.where(on, seg([(-.245, .645), (-.236, .60), (-.215, .565), (-.225, .535), (-.188, .505), (-.21, .47), (-.178, .435), (-.19, .405), (-.165, .365), (-.15, .315)], X, Z), 9)
        core, halo = np.clip(1.6 - d / .0065, 0, 1), np.exp(-(d / .022) ** 2) * (d < 5)
        c = c * (1 - .55 * halo[..., None]) + mix(.55 * halo, (150, 10, 5)); c = c * (1 - core[..., None]) + mix(core, (255, 70, 40)); e = mix(core, (255, 60, 30)) + mix(.35 * halo * (1 - core), (255, 20, 8))
    if n == 'Gutterling':
        r = np.hypot(X + .43, Z - .80); deep = np.clip((Y + 1.0) / .06, 0, 1) * np.clip((.115 - r) / .05, 0, 1) * hit * (Y < -.6)
        lum = c.max(2) / np.percentile(c.max(2)[deep > .5], 95); k = deep * np.clip(.12 + .95 * lum ** 1.6, 0, 1) * np.clip(1.25 - r / .10, .15, 1)   # the throat's own ridges stay visible
        e = mix(k, (60, 235, 45)); c = c * (1 - .6 * deep[..., None]) + .6 * e
    if n == 'Gravelynx':
        k = np.clip(((c[..., 2] - c[..., 0]) / (c.max(2) + 20) - .22) / .2, 0, 1) * np.clip((c.max(2) - 70) / 80, 0, 1) * hit; e = mix(k * np.clip(c.max(2) / 210, 0, 1) ** 1.3, (45, 140, 255))
        for ex, ez in EYES: d = np.hypot(X - ex, Z - ez) * np.where(hit & (Y < -.6), 1, 99); q = np.clip(1.5 - d / .0085, 0, 1); g = np.exp(-(d / .02) ** 2) * .5; c = c * (1 - q[..., None]) + mix(q, (215, 245, 255)); e = np.maximum(e, mix(q, (190, 235, 255)) + mix(g * (1 - q), (30, 120, 255)))
    if n == 'Lockergeist':   # the eyeball of add_eye.py: small black pupil, burning white ring, dark towards the edge
        v = p - np.array(EYE[:3], 'f4'); v[..., 1] = -abs(v[..., 1]); L = np.linalg.norm(v, axis=2); on = hit & (abs(L - EYE[3]) < EYE[3] * .06); th = np.degrees(np.arccos(np.clip((v @ np.array((-.17, -.98, -.06), 'f4')) / np.maximum(L, 1e-6), -1, 1)))
        k = np.clip((th - 10) / 4, 0, 1) * np.clip((62 - th) / 22, 0, 1); old = hit & ~on & (np.hypot(X - OLD[0], Z - OLD[2]) < OLD[3]) & (Y > -.05) & (Y < .15); c = np.where(old[..., None], np.minimum(c, 16), c); c = np.where(on[..., None], mix(k, (255, 250, 240)) + 14, c); e = mix(k * on, (255, 248, 235))
    if n == 'Hollowsuit':   # a grin of 15 long teeth low on the left of the visor, like its picture
        A, M, C = np.array((-.012, .905)), np.array((.006, .795)), np.array((.092, .846)); t = np.linspace(0, 1, 401)[:, None]; P = (1 - t) ** 2 * A + 2 * t * (1 - t) * M + t * t * C
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; on = hit & (Y < -.12) & (np.hypot((X - .055), Z - .882) < .092) & (c.max(2) < 120); k = np.zeros(X.shape, 'f4'); gl = k.copy(); T = 15
        for i in range(T):
            u = (i + .5) / T; q = np.array([np.interp(u * s[-1], s, P[:, j]) for j in (0, 1)]); w = np.array([np.interp(min(u + .02, 1) * s[-1], s, P[:, j]) - np.interp(max(u - .02, 0) * s[-1], s, P[:, j]) for j in (0, 1)]); w /= np.linalg.norm(w)
            hl = .0035 + .0155 * np.sin(np.pi * min(1, u * .92 + .06)) ** .8; hw = s[-1] / T * .45; a, b = (X - q[0]) * w[0] + (Z - q[1]) * w[1], -(X - q[0]) * w[1] + (Z - q[1]) * w[0]; d = np.sqrt((a / hw) ** 2 + (b / hl) ** 2)
            k = np.maximum(k, np.clip((1.12 - d) / .3, 0, 1)); gl = np.maximum(gl, np.exp(-(np.maximum(d - 1, 0) / 1.6) ** 2) * .22)
        k *= on; gl *= on * (1 - k); c = c * (1 - k[..., None]) + mix(k, (255, 238, 200)) + mix(gl, (255, 150, 50)); e = mix(k, (255, 226, 170)) + mix(gl, (255, 140, 40))
    if n == 'Blinkless':   # the seven bulbs of its lamp are eyes: black pupil, burning white, dark rim. Lamp face = centre + two axes
        ax, C0 = np.array((-.078, -.783, -.617), 'f4'), np.array((-.133, -.656, .371), 'f4'); u, v = np.array((-.995, .099, 0), 'f4'), np.array((-.061, -.614, .787), 'f4')
        U, Q, on = (p - C0) @ u, (p - C0) @ v, hit & (nr @ ax > .15) & (np.abs(p @ ax - .297) < .025); k = np.zeros(X.shape, 'f4'); eye = k.copy(); face = on & (np.hypot(U, Q) < .115)
        for a, b in BULBS: d = np.where(on, np.hypot(U - a, Q - b), 9) / .031; k = np.maximum(k, np.clip((d - .27) / .06, 0, 1) * np.clip((1.02 - d) / .22, 0, 1)); eye = np.maximum(eye, np.clip((1.05 - d) / .05, 0, 1))
        c = c * (1 - .37 * np.clip((c.max(2) - 70) / 110, 0, 1))[..., None]   # worn grey metal, or the housing outshines the eyes
        c = np.where(face[..., None], c * .45, c); c = c * (1 - eye[..., None]) + mix(k, (240, 248, 255)); e = mix(k, (225, 240, 255)) + mix(face * (1 - eye), (16, 20, 26))
    c = np.clip(c, 0, 255).astype('uint8'); e = np.clip(e, 0, 255).astype('uint8'); print(n, 'glow pixels', int((e.max(2) > 60).sum()))
    Image.fromarray(c).save(f + '.png'); Image.fromarray(e).save(f.replace('_color', '_emissive') + '.png')
