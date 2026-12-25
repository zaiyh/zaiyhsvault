"""Streetlight: the old unnamed switch's cobweb and dust, drawn as see-through textures (s38-s44, s64-s65: "covered in dust",
"cobweb to the wall", "the cobweb tears"). The first webs were five straight white sticks and a grey pane.

  Cobweb     a corner web: its hub in the picture's bottom-right corner, threads fanning up and left, sagging rungs between
             them, a few broken, dust caught where they cross
  DustFilm   a grey film of settled dust, thick along the bottom and the edges, thin and streaked in the middle

usage: python projects/streetlight/studio/cobweb.py   -> assets/roblox/talkfaces/streetlight/Cobweb.png, DustFilm.png
Upload with faces_upload.py (same folder, same ids.json)."""
import os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "roblox", "talkfaces", "streetlight")
N, K = 1024, 3
SILK = (236, 234, 226)


def cobweb(seed=5):
    rng = np.random.default_rng(seed); L = Image.new("L", (N * K, N * K), 0); d = ImageDraw.Draw(L)
    hub = np.array([N - 14.0, N - 14.0])
    ang = np.radians(np.array([1, 11, 24, 38, 51, 66, 78, 89]) + rng.normal(0, 1.6, 8))     # from "left" round to "up"
    reach = np.array([990, 930, 1010, 1130, 1160, 1000, 940, 985]) * rng.uniform(0.96, 1.0, 8)
    ray = lambda i, r: hub + r * np.array([-np.cos(ang[i]), -np.sin(ang[i])])

    def thread(a, b, sag, w, al, cut=None):                    # sag pulls the middle toward the hub, as a rung hangs between two rays
        t = np.linspace(0, 1, 60)[:, None]; m = hub - (a + b) / 2; m = m / max(np.hypot(*m), 1e-6)
        p = a + (b - a) * t + m * sag * (1 - (2 * t - 1) ** 2)
        if cut: p = p[int(cut[0] * 60):int(cut[1] * 60)]
        d.line([tuple(q * K) for q in p], fill=al, width=max(1, int(w * K)), joint="curve")

    for i in range(8): thread(hub, ray(i, reach[i]), 0, 3.4, 235)
    rungs = 110 * 1.24 ** np.arange(10)                       # the gaps widen away from the hub
    for k, r in enumerate(rungs):
        for i in range(7):
            ra, rb = r * rng.uniform(0.96, 1.04), r * rng.uniform(0.96, 1.04)
            if ra > reach[i] * 0.97 or rb > reach[i + 1] * 0.97: continue
            u = rng.random()
            if u < 0.09: continue                              # a gap
            thread(ray(i, ra), ray(i + 1, rb), 0.10 * r, 2.3, 190, (0, rng.uniform(0.35, 0.6)) if u < 0.16 else None)
    for _ in range(3):                                         # loose ends hanging straight down off the outer rays
        i = int(rng.integers(1, 5)); a = ray(i, reach[i] * rng.uniform(0.55, 0.9)); thread(a, a + np.array([rng.uniform(-14, 14), rng.uniform(70, 150)]), 0, 1.8, 150)
    for _ in range(70):                                        # dust caught at the crossings
        i = int(rng.integers(0, 8)); r = float(rng.choice(rungs[:9])); q = ray(i, min(r, reach[i])) + rng.normal(0, 4, 2); s = rng.uniform(2.5, 7)
        d.ellipse([(q[0] - s) * K, (q[1] - s) * K, (q[0] + s) * K, (q[1] + s) * K], fill=int(rng.uniform(120, 220)))
    a = L.resize((N, N), Image.LANCZOS); glow = a.filter(ImageFilter.GaussianBlur(5))
    al = np.clip(np.asarray(a, np.float32) + 0.35 * np.asarray(glow, np.float32), 0, 255)
    return np.dstack([np.full((N, N, 3), SILK, np.uint8), al.astype(np.uint8)])


def dust(seed=3):
    rng = np.random.default_rng(seed); n = 512
    noise = lambda s: cv2.GaussianBlur(rng.normal(0, 1, (n, n)).astype(np.float32), (0, 0), s)
    z = lambda a: (a - a.mean()) / a.std()
    cloud = z(noise(26)) * 0.6 + z(noise(7)) * 0.4; speck = z(noise(1.1))
    y, x = np.mgrid[0:n, 0:n] / (n - 1.0)
    edge = np.minimum.reduce([x, 1 - x, y, 1 - y]); lie = np.clip((y - 0.55) / 0.45, 0, 1) ** 1.6     # it settles low and in the corners
    streak = z(cv2.GaussianBlur(rng.normal(0, 1, (n, n)).astype(np.float32), (0, 0), sigmaX=3, sigmaY=60)) * 0.5
    a = 0.34 + 0.13 * cloud + 0.05 * streak + 0.30 * lie + 0.34 * np.exp(-edge / 0.05) + 0.05 * speck
    a = np.clip(a, 0, 0.92); g = np.clip(172 + 10 * cloud + 9 * speck, 120, 215)[:, :, None]
    return np.dstack([np.clip(g * np.array([1.0, 0.965, 0.885]), 0, 255), a * 255]).astype(np.uint8)


if __name__ == "__main__":
    made = {"Cobweb": cobweb(), "DustFilm": dust()}
    for k, v in made.items(): Image.fromarray(v, "RGBA").save(os.path.join(D, k + ".png"))
    s = Image.new("RGB", (1030, 512), (20, 20, 20))
    for i, v in enumerate(made.values()):
        im = Image.fromarray(v, "RGBA").resize((512, 512), Image.LANCZOS); bg = Image.new("RGBA", (512, 512), (96, 58, 34, 255)); s.paste(Image.alpha_composite(bg, im).convert("RGB"), (i * 518, 0))
    os.makedirs("out/streetlight/peek", exist_ok=True); s.save("out/streetlight/peek/cobweb_preview.jpg", quality=88); print("wrote", ", ".join(made))
