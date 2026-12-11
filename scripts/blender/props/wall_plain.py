"""House kit: plain plank wall, 10 x 10, with diagonal timber braces."""
import wallkit


def make(k):
    wallkit.plank_wall(k, brace=True)
