"""House kit: plank wall with a doorway (4.4 x 7.6), 10 x 10. The door is a separate piece (door.py) so it can open."""
import wallkit


def make(k):
    wallkit.plank_wall(k, holes=[(-2.2, 2.2, 0.0, 7.6)])
    wallkit.opening_frame(k, -2.2, 2.2, 0.5, 7.6, sill=False)
    k.box((5.4, 1.4, 0.3), "stone", wallkit.T(0, -0.45, 0.15), bevel=0.06)     # door step
