"""Bump-map spots that point into the model (blue under half) are made flat, fading in up to 0.6. The bake ray hit the far side of a thin
layer there. UEFN drops the blue channel, so it reads such a spot as a wrong tilt, not as backwards: patchy light in game.
.venv python flat_backwards.py <x_normal.png> ...   Overwrites the file. bake_check.py says 0% afterwards by design: judge by picture."""
import sys
import numpy as np
from PIL import Image


def flat(a):
    w = np.clip((a[..., 2:3] / 255. - .5) / .1, 0, 1); n = a[..., :3] / 127.5 - 1; n = n * w + np.array([0, 0, 1.]) * (1 - w)
    b = a.copy(); b[..., :3] = np.round((n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6) + 1) * 127.5); return np.where(w < 1, b, a)


if __name__ == '__main__':
    t = flat(np.array([[[128, 128, 255], [250, 128, 40], [200, 128, 230]]], 'u1')); assert t[0, 0].tolist() == [128, 128, 255] and t[0, 1, 2] == 255 and t[0, 2].tolist() == [200, 128, 230], t
    for p in sys.argv[1:]:
        im = Image.open(p); assert im.mode in ('RGB', 'RGBA'), (p, im.mode); a = np.array(im); b = flat(a); Image.fromarray(b, im.mode).save(p)
        print(p.replace('\\', '/').split('/')[-1], f'{100 * (a[..., 2] < 127).mean():.2f}% of the picture was backwards, now {100 * (b[..., 2] < 127).mean():.2f}%')
