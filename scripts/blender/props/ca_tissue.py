"""Candles: the twist of tissue paper that hides the top of Mum's cake until s27. Origin = the top of the dome; it stands about 0.75 over it, and its foot stays inside the top ring of holes."""
import math
import candles_kit  # noqa: F401
def make(k):
    us = [i / 30 for i in range(31)]; vs = [0, .12, .26, .42, .56, .66, .74, .86, 1.0]; rad = [.25, .23, .20, .15, .10, .06, .05, .10, .16]
    def fn(u, v):
        j = min(range(len(vs)), key=lambda i: abs(vs[i] - v)); a = 2 * math.pi * u; fold = 1 + (.20 if j not in (5, 6) else .05) * math.sin(a * 6 + j * .5); r = rad[j] * fold
        return (r * math.cos(a), r * math.sin(a), -0.05 + v * .78 + (.05 * math.sin(a * 3) if j in (0, 8) else 0))
    k.surface(us, vs, fn, "tissue"); k.surface(us, vs, lambda u, v: tuple(c * .97 if i < 2 else c for i, c in enumerate(fn(u, v))), "tissue", down=True)
