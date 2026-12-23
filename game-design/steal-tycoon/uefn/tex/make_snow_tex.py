"""T_Snow (colour) and T_Snow_N (normal, DirectX green) for the DEEP FREEZE event: 2048 px, repeats every 4 m without a seam.
Soft wind ripples, fine grain and a few sunken pock marks. Run with the vault's python."""
import numpy as np, os
from PIL import Image
N = 2048; rng = np.random.default_rng(7); here = os.path.dirname(os.path.abspath(__file__)); f = np.fft.fftfreq(N) * N; kx, ky = f[None], f[:, None]; k = np.hypot(kx, ky)
def band(lo, hi, stretch=1.0):
    q = np.hypot(kx * stretch, ky); n = np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * np.exp(-(q / hi) ** 2) * (1 - np.exp(-(q / lo) ** 2))).real; return n / n.std()
soft, ripple, lump, grain = band(1.5, 5), band(8, 22, 3.2), band(20, 60), band(180, 520)
h = soft * 3.2 + ripple * .85 + lump * .42 - np.clip(band(14, 40) - 1.9, 0, 2) * 2.2 + grain * .10
gx, gy = np.roll(h, -1, 1) - np.roll(h, 1, 1), np.roll(h, -1, 0) - np.roll(h, 1, 0); s = .95; n = np.stack([-gx * s, -gy * s, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
Image.fromarray(((n * .5 + .5) * 255).round().astype(np.uint8)).save(here + '/T_Snow_N.png')
v = np.clip(.5 + .16 * soft + .08 * ripple + .10 * lump, 0, 1)[..., None]; c = np.array([.70, .79, .92]) * (1 - v) + np.array([.93, .95, .98]) * v; c = c * (1 + .022 * grain[..., None])
Image.fromarray((np.clip(c, 0, 1) * 255).round().astype(np.uint8)).save(here + '/T_Snow.png'); print('colour mean', c.mean((0, 1)).round(3), 'normal tilt', np.degrees(np.arccos(n[..., 2])).mean().round(1), 'deg')
