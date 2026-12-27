"""Candles: his own cake at night (s19): one slice gone toward the lens (-Y), sponge, jam and cream showing. Burnt stubs are put in by the set script, except in the gap."""
import math, candles_kit as c
from kit import T
from mathutils import noise, Vector
CUT = math.radians(22)
def make(k):
    c.dome(k, cut=CUT); k.views, k.preview_res = [(0, -1.0, .30), (.75, -1.0, .62)], 700
    out = c.PATH[::-1]                                                   # outline from the board up
    def R_(z): return next((r0 + (r1 - r0) * (z - z0) / max(z1 - z0, 1e-6) for (r0, z0), (r1, z1) in zip(out, out[1:]) if z0 <= z <= z1), 0.0)
    for a, flip in ((c.FRONT + CUT, False), (c.FRONT - CUT, True)):
        side = Vector((-math.sin(a), math.cos(a), 0))
        for z0, z1, m, rough in ((.08, .30, "cainside", 1), (.30, .335, "cajam", .4), (.335, .385, "icing", .3), (.385, .62, "cainside", 1), (.62, .655, "cajam", .4), (.655, .705, "icing", .3), (.705, 1.12, "cainside", 1), (1.12, 1.155, "icing", 0)):
            def face(u, v, inner=True):
                z = z0 + (z1 - z0) * v; w = max(R_(z) - (.055 if inner else 0), 0); r = w * u; e = .016 * rough * noise.noise(Vector((r * 13, z * 13, a * 9))) if 0 < u < 1 else 0
                return tuple(Vector((r * math.cos(a), r * math.sin(a), z)) + side * e)
            def rim(u, v): z = z0 + (z1 - z0) * v; w = R_(z); r = max(w - .055, 0) + min(w, .055) * u; return (r * math.cos(a), r * math.sin(a), z)
            n = max(2, round((z1 - z0) / .03)); vs = [i / n for i in range(n + 1)]
            c.smooth(k.surface([i / 34 for i in range(35)], vs, face, m, down=flip)); k.surface([0, 1], vs, rim, "icing", down=flip)
    for i in range(9): a = c.FRONT + (i - 4) * .075; r = .55 + (i * 7 % 5) * .15; k.ball(.022 + .008 * (i % 3), "cainside", T(r * math.cos(a), r * math.sin(a), .095), sub=1)
