"""Nebula picture for the boss event's universe sky (uefn/build_universe.py): T_Universe, 4096x2048, wraps round the dome.
Noise is read from a 3D block, so there is no seam and no pinch at the top. python uefn/make_universe_tex.py"""
import numpy as np
from PIL import Image
W, H, N = 4096, 2048, 192; rs = np.random.RandomState(11)
f = np.fft.fftfreq(N) * N; k = np.sqrt(f[:, None, None] ** 2 + f[None, :, None] ** 2 + f[None, None, :] ** 2)
def block(slope, lo=1.0):                                          # wrapping 3D cloud noise
    n = np.fft.ifftn(np.fft.fftn(rs.randn(N, N, N)) * np.where(k >= lo, np.maximum(k, 1) ** -slope, 0)).real; return (n / n.std()).astype('f4')
A, B, Cn = block(2.25), block(2.25), block(1.9, 4)
lon, lat = np.meshgrid((np.arange(W) + .5) / W * 2 * np.pi, np.pi / 2 - (np.arange(H) + .5) / H * np.pi)
P = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)]).astype('f4')
def read(b, q):                                                    # smooth lookup in the wrapping block
    q = q * N; i = np.floor(q).astype('i4'); t = (q - i).astype('f4'); t = t * t * (3 - 2 * t); i %= N; j = (i + 1) % N; out = 0
    for c in range(8):
        a = [(j if c >> x & 1 else i)[x] for x in range(3)]; w = 1
        for x in range(3): w = w * (t[x] if c >> x & 1 else 1 - t[x])
        out = out + b[a[0], a[1], a[2]] * w
    return out
def at(b, scale, off=0): return read(b, P * .5 * scale + off)
wx, wy = at(A, .55, .13), at(B, .55, .37)                          # bend the clouds so they swirl
def warped(b, scale, amt): return read(b, P * .5 * scale + np.stack([wx, wy, wx - wy]) * amt)
n1, n2, n3 = warped(A, .8, .045), warped(B, .9, .05), warped(Cn, 1.0, .05)
thread = np.exp(-np.abs(warped(Cn, .7, .09)) * 5) * .6 + np.exp(-np.abs(warped(B, 1.7, .08)) * 6) * .5                  # thin gas threads
axis = np.array([.35, -.45, .82]); axis /= np.linalg.norm(axis); d = np.tensordot(axis, P, 1) + .07 * n1      # the milky band is a tilted ring
band = np.exp(-(d / .30) ** 2); core = np.exp(-(d / .11) ** 2)
s = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
col = lambda *c: np.array(c, 'f4')[:, None, None]
g1, g2 = s(n1, .15, 2.1), s(n2, .3, 2.2); fine = .45 + .55 * s(n3, -1.2, 1.6) + .9 * thread
out = col(.0015, .0012, .007) + col(.010, .003, .030) * s(n2, -1.2, 1.6)
out = out + col(.26, .020, .42) * (g1 * fine * (.22 + 1.0 * band))                                          # violet clouds
out = out + col(.015, .13, .50) * (g2 * fine * (.25 + 1.0 * band))                                          # blue clouds
out = out + col(1.0, .10, .34) * (s(n1 + .5 * n3, 1.0, 3.0) * fine * (.15 + band))                          # hot pink hearts
out = out + col(.02, .50, .48) * (s(n2 - n1 * .5, 1.5, 3.2) * fine * .5)                                    # teal wisps
out = out + col(.62, .34, .95) * (core * (.05 + .30 * s(n3, -.3, 2.2) + .22 * thread))                      # glow along the band
dust = s(n3 + .7 * n2, .2, 1.6) * np.exp(-(d / .15) ** 2); out = out * (1 - .9 * dust)                      # dark dust lanes
out = 1 - np.exp(-out * 1.5)
img = (np.clip(out, 0, 1) ** (1 / 2.2) * 255 + rs.rand(3, H, W) - .5).clip(0, 255).astype('u1').transpose(1, 2, 0)  # noise hides colour steps
assert np.abs(img[:, 0].astype(int) - img[:, -1]).mean() < 4, 'seam'
Image.fromarray(img).save('uefn/tex/T_Universe.png'); print(img.shape, img.mean((0, 1)).round())
# T_UniStars, 2048, tiles: R small stars, G big stars with a cross of light, B soft noise for the twinkle.
M = 2048; S = np.zeros((M, M, 3), 'f4')
for c, cnt, size in ((0, 1500, 1.7), (1, 34, 7.0)):
    for _ in range(cnt):
        x, y, g0 = rs.randint(M), rs.randint(M), .25 + .75 * rs.rand() ** 2.2; z = size * (.7 + .7 * g0); w = int(z * (3 if c == 0 else 11))
        gy, gx = np.mgrid[-w:w + 1, -w:w + 1]; g = np.exp(-(gx ** 2 + gy ** 2) / z ** 2)
        if c: g = np.maximum(g, .8 * np.exp(-np.abs(gx) / (z * 2.6) - np.abs(gy) / (z * .22)) + .8 * np.exp(-np.abs(gy) / (z * 2.6) - np.abs(gx) / (z * .22)))
        iy, ix = np.arange(y - w, y + w + 1) % M, np.arange(x - w, x + w + 1) % M; S[np.ix_(iy, ix, [c])] = np.maximum(S[np.ix_(iy, ix, [c])], (g * g0)[..., None])
q = np.hypot(np.fft.fftfreq(M)[:, None], np.fft.fftfreq(M)[None]) * M; n = np.fft.ifft2(np.fft.fft2(rs.randn(M, M)) * np.exp(-((q - 14) / 7) ** 2)).real; S[..., 2] = np.clip(.5 + .22 * n / n.std(), 0, 1)
Image.fromarray((S.clip(0, 1) * 255).astype('u1')).save('uefn/tex/T_UniStars.png'); print('stars', S.mean((0, 1)))
