"""Three-legged round stool, seat at 2 studs."""
import math
from kit import T, R


def make(k):
    H = 2.0
    k.cyl(0.85, 0.22, "wood", T(0, 0, H - 0.11), segs=32, bevel=0.06, grain="X")
    for i in range(3):
        a = math.radians(i * 120 + 90); top = (0.5 * math.cos(a), 0.5 * math.sin(a), H - 0.2)
        foot = (0.85 * math.cos(a), 0.85 * math.sin(a), 0.0)
        k.rod(foot, top, 0.1, "wood", segs=10, bevel=0.02)
        mid = [f + (t - f) * 0.35 for f, t in zip(foot, top)]
        a2 = math.radians((i + 1) * 120 + 90)
        mid2 = [0.85 * math.cos(a2) + (0.5 * math.cos(a2) - 0.85 * math.cos(a2)) * 0.35,
                0.85 * math.sin(a2) + (0.5 * math.sin(a2) - 0.85 * math.sin(a2)) * 0.35, mid[2]]
        k.rod(mid, mid2, 0.06, "darkwood", segs=8, bevel=0.0)
