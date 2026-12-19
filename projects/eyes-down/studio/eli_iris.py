"""Eli's catalog face has red irises: shift them to brown (a normal schoolboy). Saturated reds in the eye band only."""
import sys
import numpy as np, cv2
from PIL import Image
p = sys.argv[1]
a = np.array(Image.open(p).convert("RGB")); H = a.shape[0]
hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(int)
m = ((hsv[..., 0] < 8) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 120) & (hsv[..., 2] > 30)
m[:int(H * 0.25)] = False; m[int(H * 0.62):] = False
assert 300 < m.sum() < 40000, m.sum()
hsv[..., 0] = np.where(m, 12, hsv[..., 0]); hsv[..., 1] = np.where(m, hsv[..., 1] * 0.8, hsv[..., 1]); hsv[..., 2] = np.where(m, hsv[..., 2] * 0.75, hsv[..., 2])
Image.fromarray(cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)).save(p); print("iris px", m.sum())
