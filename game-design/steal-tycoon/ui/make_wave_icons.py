# Frostbite (blue) and Void (purple) versions of the green Toxic bottle for the wave shop. Usage: make_wave_icons.py <green bottle png>
import sys
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGBA')
for name, hue, sat, val in (('frostbite', 218, 0.95, 1.25), ('void', 278, 0.85, 1.35)):
    hsv = np.asarray(im.convert('RGB').convert('HSV')).astype(float).copy()
    h = hsv[..., 0] * 360 / 255
    m = (h > 95) & (h < 175) & (hsv[..., 1] > 90)          # only the green liquid
    hsv[..., 0][m] = hue * 255 / 360
    hsv[..., 1][m] = np.clip(hsv[..., 1][m] * sat, 0, 255)
    hsv[..., 2][m] = np.clip(hsv[..., 2][m] * val, 0, 255)
    out = np.asarray(im).copy()
    out[..., :3] = np.where(m[..., None], np.asarray(Image.fromarray(hsv.astype('uint8'), 'HSV').convert('RGB')), out[..., :3])
    Image.fromarray(out).save(__file__.replace('make_wave_icons.py', f'wave_{name}.png'))
