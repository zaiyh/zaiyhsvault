"""Candles: his own cake at night (s19): one slice gone toward the lens (-Y), sponge and jam showing. Burnt stubs are put in by the set script, except in the gap."""
import math, bmesh, bpy, candles_kit as c
from kit import T, R
from mathutils import Matrix
def make(k):
    k.cyl(1.42, 0.08, "plate", T(0, 0, 0.04), segs=48); k.torus(1.40, 0.035, "platerim", T(0, 0, 0.07), segs=48)
    lo, hi = math.radians(-90 + 22), math.radians(270 - 22); us = [lo + (hi - lo) * i / 50 for i in range(51)]; vs = [math.radians(a) for a in range(0, 91, 6)]
    P = lambda a, e: (c.RAD * math.cos(e) * math.cos(a), c.RAD * math.cos(e) * math.sin(a), c.BOARD + c.RAD * math.sin(e))
    k.surface(us, vs, P, "icing")
    for a, flip in ((lo, True), (hi, False)):
        for r0, r1, m in ((0, .42, "cainside"), (.42, .5, "cajam"), (.5, .93, "cainside"), (.93, 1, "icing")):       # cut face in layers from the board up
            def face(u, v, a=a, r0=r0, r1=r1): z = c.RAD * (r0 + (r1 - r0) * v); w = math.sqrt(max(c.RAD ** 2 - z * z, 0)); return (w * u * math.cos(a), w * u * math.sin(a), c.BOARD + z)
            k.surface([i / 10 for i in range(11)], [i / 4 for i in range(5)], face, m, down=flip)
    for i in range(26):
        a = 2 * math.pi * i / 26 - math.pi / 2
        if abs((a + math.pi / 2 + math.pi) % (2 * math.pi) - math.pi) < math.radians(26): continue
        k.ball(0.115, "icingshade" if i % 2 else "icing", T(1.12 * math.cos(a), 1.12 * math.sin(a), 0.15), sub=2, squash=(1, 1, 0.85))
