"""Which way up is each normal map? A bump map must be a real surface, so d(slope x)/dy = d(slope y)/dx. That only comes out right with one sign of
green: OpenGL (+ up, Blender and Meshy) or DirectX (+ down, what Unreal wants). OpenGL files need flip_green_channel on. Found 2026-12-23.
python normal_direction_check.py normals.json   (json = [[asset, flip, png], ...])"""
import sys, json, os, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
def test(row):
    a, flip, f = row
    if not f or not os.path.exists(f): return a, flip, None
    im = Image.open(f).convert('RGB'); n = np.asarray(im.resize((1024, 1024), Image.BOX) if im.width > 1024 else im, np.float32) / 127.5 - 1
    z = np.maximum(n[..., 2], .2); x, y = n[..., 0] / z, n[..., 1] / z; u = (np.roll(x, -1, 0) - np.roll(x, 1, 0)).ravel(); v = (np.roll(y, -1, 1) - np.roll(y, 1, 1)).ravel()
    k = (np.abs(u) < .8) & (np.abs(v) < .8); u, v = u[k], v[k]; return a, flip, float((u * v).sum() / (np.sqrt((u * u).sum() * (v * v).sum()) + 1e-9))
if __name__ == '__main__':
    r = list(ThreadPoolExecutor(4).map(test, json.load(open(sys.argv[1])))); bad = 0
    for a, flip, c in sorted(r, key=lambda q: (q[2] is None, q[2] or 0)):
        kind = 'no file' if c is None else 'flat/unclear' if abs(c) < .05 else 'OpenGL' if c < 0 else 'DirectX'; wrong = (kind == 'OpenGL' and not flip) or (kind == 'DirectX' and flip); bad += wrong
        if wrong or kind in ('no file', 'flat/unclear') or '-v' in sys.argv: print(f"{'WRONG ' if wrong else '      '}{a.split('/StealTycoon/')[-1]:62} flip {str(flip):5} {kind:12} {'' if c is None else round(c, 2)}")
    print('checked', len(r), 'wrong', bad)
