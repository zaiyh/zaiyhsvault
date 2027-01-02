"""Painted dawn for the city (Studio's own sky has no gold) -> out/f-class/pics/dawn_n.png (glow in the middle, behind the palace) and dawn.png (the other three sides). Both run on into each other at the edges."""
import numpy as np, cv2; from pathlib import Path
W, H = 1024, 512; rg = np.random.RandomState(3); fx, fy = np.fft.fftfreq(W)[None], np.fft.fftfreq(H)[:, None]
g = lambda a, b: (lambda q: q / q.std())(np.real(np.fft.ifft2(np.fft.fft2(rg.randn(H, W)) * np.exp(-2 * np.pi ** 2 * ((fx * a) ** 2 + (fy * b) ** 2)))))
e = 1 - np.linspace(0, 1, H)[:, None] * np.ones((1, W)); x = np.linspace(-1, 1, W)[None] * np.ones((H, 1))      # e: 0 at the horizon, 1 at the top
K = [0, .06, .13, .23, .4, .7]; C = np.array([(255, 214, 158), (255, 198, 150), (250, 172, 160), (206, 152, 184), (140, 136, 194), (92, 112, 180)], float); base = np.stack([np.interp(e, K, C[:, i]) for i in range(3)], 2)
c = .6 * g(70, 7) + .35 * g(26, 3.4) + .2 * g(9, 1.8); m = np.clip((c - .35) / 1.1, 0, 1) * np.clip(e / .1, 0, 1) * np.clip((.8 - e) / .4, 0, 1); lit = np.clip(.5 + .5 * np.roll(c, -5, 0) - .5 * c, 0, 1)[:, :, None]
cl = np.array([176, 130, 160.]) * (1 - lit) + np.array([255, 206, 170.]) * lit; side = base * (1 - .7 * m[:, :, None]) + cl * .7 * m[:, :, None]
glow = (np.exp(-(x / .42) ** 2 - ((e - .13) / .18) ** 2) * np.clip((1 - np.abs(x)) / .3, 0, 1))[:, :, None]; north = side + (np.array([255, 232, 180.]) - side) * glow * .8
o = Path("out/f-class/pics"); o.mkdir(parents=True, exist_ok=True)
for n, a in (("dawn", side), ("dawn_n", north)): cv2.imwrite(str(o / f"{n}.png"), np.clip(a + rg.uniform(-1, 1, a.shape), 0, 255).astype(np.uint8)[:, :, ::-1]); print(n, a.mean().round())
