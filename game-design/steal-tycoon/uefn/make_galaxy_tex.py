"""Pictures for the moving galaxy (blender/star_galaxy.py, uefn/import_star_galaxy.py): T_Galaxy_Arms (gold spiral arms, 2048) and
T_Galaxy_Stars (R small stars, G big four-point sparkles, B soft noise for the twinkle). python uefn/make_galaxy_tex.py"""
import numpy as np
from PIL import Image
N = 2048; rs = np.random.RandomState(7); y, x = np.mgrid[0:N, 0:N]; X, Y = (x + .5) / N * 2 - 1, (y + .5) / N * 2 - 1; r = np.hypot(X, Y) + 1e-4; th = np.arctan2(Y, X)
NT, NR = 4096, 1024; ft, fr = np.meshgrid(np.fft.fftfreq(NT) * NT, np.fft.fftfreq(NR) * NR, indexing='ij')
def streak(kt, kr):                                               # noise wrapped round the circle, long along the arms
    n = np.fft.ifft2(np.fft.fft2(rs.randn(NT, NR)) * np.exp(-((np.abs(ft) - kt) / (kt * .45)) ** 2 - (fr / kr) ** 2)).real; return n / n.std()
lr = np.log(r + .035); SW = 2.1                                    # how tightly the arms wind
def polar(n):
    t = ((th - SW * lr) / (2 * np.pi)) % 1 * NT; q = np.clip((lr - np.log(.035)) / (np.log(1.45) - np.log(.035)), 0, 1) * (NR - 1)
    a, b = t.astype(int) % NT, np.minimum(q.astype(int), NR - 2); f, g = t % 1, q - b
    return (n[a, b] * (1 - f) + n[(a + 1) % NT, b] * f) * (1 - g) + (n[a, b + 1] * (1 - f) + n[(a + 1) % NT, b + 1] * f) * g
arms = .5 + .5 * np.cos(3 * (th - SW * lr) + .5 * polar(streak(4, 4)))
fine = np.exp(-np.abs(polar(streak(26, 5))) * 2.2) * .55 + np.exp(-np.abs(polar(streak(60, 7))) * 2.4) * .45; fine2 = np.exp(-np.abs(polar(streak(130, 9))) * 2.2)
fall = np.exp(-r * 1.15); v = (arms ** 1.6 * .75 + .18) * (fine * .95 + fine2 * .45) * fall * 1.55 + .75 * np.exp(-(r / .085) ** 2) + .32 * np.exp(-(r / .24) ** 2); v = np.clip(v, 0, 1.25)
R = np.array([[0, .070, .030, .085], [.16, .250, .085, .050], [.38, .780, .340, .030], [.62, 1.0, .680, .130], [.85, 1.0, .910, .480], [1.25, 1.0, 1.0, .90]])
C = np.stack([np.interp(v, R[:, 0], R[:, k + 1]) for k in range(3)], -1)
Image.fromarray((C.clip(0, 1) * 255).astype('u1')).save('uefn/tex/T_Galaxy_Arms.png')
S = np.zeros((N, N, 3)); L = lambda a: np.maximum(S[..., a[0]][a[1]], a[2])
for k, cnt, size in ((0, 900, 5.0), (1, 60, 20.0)):
    for _ in range(cnt):
        a, q = rs.rand() * 6.283, np.sqrt(rs.rand()) * .95; cx, cy = (np.cos(a) * q + 1) * N / 2, (np.sin(a) * q + 1) * N / 2; s = size * (.6 + .9 * rs.rand() ** 2); w = int(s * (4 if k == 0 else 9)); i, j = int(cx), int(cy)
        if min(i, j) < w + 1 or max(i, j) > N - w - 2: continue
        gy, gx = np.mgrid[j - w:j + w + 1, i - w:i + w + 1]; dx, dy = gx - cx, gy - cy; d = np.hypot(dx, dy)
        g = np.exp(-(d / s) ** 2) if k == 0 else np.clip(np.exp(-np.abs(dx) / (s * 2.2) - np.abs(dy) / (s * .16)) + np.exp(-np.abs(dy) / (s * 2.2) - np.abs(dx) / (s * .16)) + .8 * np.exp(-(d / (s * .7)) ** 2), 0, 1) * np.clip(1 - d / w, 0, 1)
        p = S[j - w:j + w + 1, i - w:i + w + 1, k]; np.maximum(p, g * (.45 + .55 * rs.rand()), out=p)
f = np.hypot(np.fft.fftfreq(N)[:, None], np.fft.fftfreq(N)[None]) * N; n = np.fft.ifft2(np.fft.fft2(rs.randn(N, N)) * np.exp(-((f - 9) / 5) ** 2)).real; S[..., 2] = np.clip(.5 + n / n.std() * .28, 0, 1)
Image.fromarray((S.clip(0, 1) * 255).astype('u1')).save('uefn/tex/T_Galaxy_Stars.png')
