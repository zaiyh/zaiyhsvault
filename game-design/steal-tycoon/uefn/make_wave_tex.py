"""T_WaveFlow for the mutation wave (uefn/build_wave_show.py), seamless 1024: R = streaks running up the wave, G = foam, B = soft clouds."""
import numpy as np
from PIL import Image
N = 1024; rng = np.random.default_rng(11); fy, fx = np.meshgrid(np.fft.fftfreq(N) * N, np.fft.fftfreq(N) * N, indexing='ij'); yy, xx = np.mgrid[0:N, 0:N]
def ns(kx, ky): f = np.exp(-(np.abs(fx) / kx) ** 2 - (np.abs(fy) / ky) ** 2) * (np.hypot(fx, fy) > .5); n = np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * f).real; return n / n.std()
def warp(a, dx, dy): x, y = (xx + dx) % N, (yy + dy) % N; i, j = x.astype(int), y.astype(int); p, q = x - i, y - j; i2, j2 = (i + 1) % N, (j + 1) % N; return (a[j, i] * (1 - p) + a[j, i2] * p) * (1 - q) + (a[j2, i] * (1 - p) + a[j2, i2] * p) * q
w1, w2 = ns(4, 4), ns(5, 5)
s = np.exp(-np.abs(warp(ns(26, 4), w1 * 34, w2 * 20)) * 2.6) * .6 + np.exp(-np.abs(warp(ns(60, 7), w1 * 40, 0)) * 2.6) * .4; s = ((s - .12) / .75).clip(0, 1) ** 1.25
r = np.minimum(np.abs(warp(ns(12, 10), w2 * 26, w1 * 26)), np.abs(warp(ns(20, 17), w1 * 22, w2 * 22)) * 1.3); foam = np.exp(-r * 4.2); foam = (foam * .8 + .25 * (ns(70, 70) * .3 + .5)).clip(0, 1)
c = (.5 + .27 * ns(5, 5)).clip(0, 1)
Image.fromarray((np.stack([s, foam, c], -1) * 255).astype('u1')).save('uefn/tex/T_WaveFlow.png')
