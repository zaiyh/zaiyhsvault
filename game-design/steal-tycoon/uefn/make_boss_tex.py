"""T_SpiralordHD.png: the galaxy of Meshy's original picture with every gold pixel (trim and the gold filler between the pieces) replaced by the
nearest galaxy colour, so no gold bleeds into the purple when the picture is blurry. The gold itself is on the model's points (boss_mesh_hd.py)."""
import os, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'meshy', 'raw', 'spiralord'); c = cv2.imread(os.path.join(D, 'spiralord.png'))[..., :3].astype(np.float32) / 255; m = cv2.imread(os.path.join(D, 'spiralord_metallic.png'), 0).astype(np.float32) / 255
gold = (c[..., 2] > c[..., 0] * 1.12) & (c[..., 2] > .42) & (m > .28); keep = cv2.erode((~gold).astype(np.uint8), np.ones((3, 3))).astype(np.float32)
def fill(c, k):                                            # push-pull: average down, then fill the holes back up
    if c.shape[0] <= 2: return c / np.maximum(k, 1e-6)[..., None]
    h = c.shape[0] // 2; s = lambda a: a.reshape(h, 2, h, 2, -1).mean((1, 3)); low = fill(s(c), s(k)[..., 0]); up = cv2.resize(low, c.shape[:2], interpolation=cv2.INTER_LINEAR); kk = np.minimum(k, 1)[..., None]
    return np.where(kk > .5, c / np.maximum(kk, 1e-6), up)
out = fill(c * keep[..., None], keep); cv2.imwrite(os.path.join(H, 'tex', 'T_SpiralordHD.png'), (out.clip(0, 1) * 255).round().astype(np.uint8)); print('gold share', gold.mean().round(3), 'left', float(((out[..., 2] > out[..., 0] * 1.12) & (out[..., 2] > .42)).mean().round(3)))
