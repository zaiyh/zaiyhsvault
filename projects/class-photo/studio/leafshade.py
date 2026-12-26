"""Class Photo: soft shadows of leafy branches (three), laid over the door wall and the floor by V1Shots.lua. leafshade.py [--upload] (REC_STUDIO)"""
import importlib.util, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); D = os.path.join(R, "assets/roblox/class-photo")
N = 1024


def leaf(d, x, y, a, L):                                          # a pointed leaf on a short stalk
    t = np.linspace(0, 1, 22); w = L * .27 * np.sin(np.pi * t ** .8) ** .9; c, s = np.cos(a), np.sin(a)
    p = [(x + c * (L * .12 + L * u) - s * k, y + s * (L * .12 + L * u) + c * k) for u, k in zip(t, w)] + [(x + c * (L * .12 + L * u) + s * k, y + s * (L * .12 + L * u) - c * k) for u, k in zip(t[::-1], w[::-1])]
    d.polygon(p, fill=255); d.line([(x, y), (x + c * L * .2, y + s * L * .2)], fill=255, width=5)


def branch(seed):
    r = np.random.default_rng(seed); m = Image.new("L", (N, N), 0); d = ImageDraw.Draw(m)
    def limb(x, y, a, n, w):
        for i in range(n):
            nx, ny = x + np.cos(a) * 46, y + np.sin(a) * 46; d.line([(x, y), (nx, ny)], fill=255, width=max(3, int(w * (1 - i / n)))); x, y = nx, ny; a += r.normal(0, .1) + .015
            if i: leaf(d, x, y, a + .85 + r.normal(0, .2), r.uniform(74, 112)); leaf(d, x, y, a - .85 + r.normal(0, .2), r.uniform(74, 112))
        leaf(d, x, y, a, 104)
    limb(N * .5, 20, 1.57, 17, 15); limb(N * .5, 190, 2.25, 7, 9); limb(N * .5, 300, .85, 8, 9); limb(N * .52, 520, 2.3, 6, 7)
    return m.filter(ImageFilter.GaussianBlur(5))


if __name__ == "__main__":
    for i in range(3):
        a = branch(i + 3); im = Image.new("RGBA", (N, N), (58, 36, 26, 0)); im.putalpha(a.point(lambda v: int(v * .34))); im.save(os.path.join(D, f"leafshade{i}.png"), optimize=True)
    S = Image.new("RGB", (1200, 400), (236, 214, 160)); [S.paste(q := Image.open(os.path.join(D, f"leafshade{i}.png")).resize((400, 400)), (i * 400, 0), q) for i in range(3)]; S.save(os.path.join(R, "out/class-photo/v1/leaf.jpg"))
    if "--upload" in sys.argv:
        q = importlib.util.spec_from_file_location("raffle_faces", os.path.join(R, "projects/raffle/studio/faces.py")); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); m.send(D, [f"leafshade{i}" for i in range(3)])
