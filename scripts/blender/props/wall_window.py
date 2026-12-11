"""House kit: plank wall with a lit cross-paned window and open shutters, 10 x 10."""
from kit import T, R
import wallkit

X0, X1, Z0, Z1 = -1.6, 1.6, 3.6, 7.0


def make(k):
    wallkit.plank_wall(k, holes=[(X0, X1, Z0, Z1)])
    wallkit.opening_frame(k, X0, X1, Z0, Z1)
    k.box((X1 - X0, 0.08, Z1 - Z0), "glass", T(0, 0.05, (Z0 + Z1) / 2), bevel=0)
    k.box((0.16, 0.2, Z1 - Z0), "darkwood", T(0, -0.02, (Z0 + Z1) / 2), bevel=0.03, seg=2)        # mullions
    k.box((X1 - X0, 0.2, 0.16), "darkwood", T(0, -0.02, (Z0 + Z1) / 2), bevel=0.03, seg=2)
    sw = (X1 - X0) / 2
    for s in (-1, 1):                          # shutters swung open, three boards and a Z batten each
        hx = X1 + 0.35 if s > 0 else X0 - 0.35
        M = T(hx, -0.35, 0) @ R("Z", s * -25) @ T(s * sw / 2, 0, 0)
        for i in range(3):
            k.box((sw / 3 - 0.04, 0.14, Z1 - Z0 + 0.3), "wood", M @ T((i - 1) * sw / 3, 0, (Z0 + Z1) / 2), bevel=0.04, seg=2)
        for z in (Z0 + 0.5, Z1 - 0.5):
            k.box((sw, 0.1, 0.24), "darkwood", M @ T(0, -0.1, z), bevel=0.03, seg=2)
