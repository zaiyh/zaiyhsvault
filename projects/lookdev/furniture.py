"""Furniture and lights for "kings-taster", built from `props` blocks. Each function returns a list of items.
Seats are 1.5 studs high to match the `sit` clips. Place a seated actor at (x, z) and the chair at the same (x, z):
the backrest stands just behind the actor's back. yaw 0 = the sitter faces +Z. `owner` tags the items so
spacing_check.py does not count the chair against the person sitting in it."""
import math

def _rot(x, z, yaw):
    a = math.radians(yaw); c, s = math.cos(a), math.sin(a)
    return x * c + z * s, -x * s + z * c

def _place(items, x0, z0, yaw, owner):
    out = []
    for it in items:
        it = dict(it); px, py, pz = it["pos"]; rx, rz = _rot(px, pz, yaw)
        it["pos"] = [round(x0 + rx, 3), py, round(z0 + rz, 3)]
        it["rotY"] = it.get("rotY", 0) + yaw
        if owner: it["seatOf"] = owner
        out.append(it)
    return out

def B(pos, size, color, **kw): return {"shape": "box", "pos": list(pos), "size": list(size), "color": color, **kw}
def C(pos, r, h, color, r2=None, **kw):
    d = {"shape": "cyl", "pos": list(pos), "size": [r, h] + ([r2] if r2 is not None else []), "color": color}; d.update(kw); return d

def chair(x, z, yaw=0, owner=None, wood="#7a5232", dark="#5a3a22", cushion="#2f5a8a"):
    """A wooden castle chair: four turned legs, a seat with a cushion, a backrest with two posts, three slats and a top rail."""
    W, D, back_z = 2.6, 2.4, -0.75          # seat 2.6 wide; back edge 0.25 behind the sitter's back
    zc = back_z + D / 2
    it = []
    for sx in (-1, 1):
        for zz in (back_z + 0.25, back_z + D - 0.25):
            it.append(C((sx * (W / 2 - 0.25), 0.6, zz), 0.16, 1.2, dark))                  # legs
    it.append(B((0, 1.25, zc), (W, 0.22, D), wood))                                         # seat board
    it.append(B((0, 1.43, zc + 0.05), (W - 0.3, 0.14, D - 0.4), cushion))                   # cushion (top at 1.5)
    it.append(B((0, 1.32, zc - D / 2 + 0.06), (W, 0.12, 0.12), dark))                       # back apron
    for sx in (-1, 1):
        it.append(B((sx * (W / 2 - 0.18), 2.9, back_z - 0.05), (0.32, 3.2, 0.32), dark))    # back posts
        it.append(C((sx * (W / 2 - 0.18), 4.62, back_z - 0.05), 0.2, 0.25, wood))          # post caps
    for y in (2.2, 2.9, 3.6):
        it.append(B((0, y, back_z - 0.05), (W - 0.5, 0.22, 0.16), wood))                    # slats
    it.append(B((0, 4.4, back_z - 0.05), (W + 0.1, 0.34, 0.3), wood))                       # top rail
    return _place(it, x, z, yaw, owner)

def throne(x, z, yaw=0, owner=None, gold="#d4a62a", red="#9a1f34", stone="#8a8680"):
    """The king's throne: a stone step, gold frame, red cushion and back panel, armrests clear of the sitter's arms,
    gold finials and a small crown on top."""
    W, D, back_z = 3.4, 2.6, -0.75
    zc = back_z + D / 2
    it = [B((0, 0.07, zc + 0.3), (W + 2.4, 0.14, D + 1.6), stone),                         # step (low: a standing king may stand on its edge)
          B((0, 0.75, zc), (W, 0.9, D), gold),                                              # seat box
          B((0, 1.33, zc + 0.05), (W - 0.3, 0.26, D - 0.3), red),                           # cushion (top ~1.46)
          B((0, 0.75, zc + D / 2 + 0.02), (W - 0.6, 0.5, 0.06), red)]                       # front panel
    for sx in (-1, 1):
        ax = sx * 2.5                                                                       # arm outer face of the sitter is at 2.0
        it.append(B((ax, 1.1, zc), (0.5, 1.6, D), gold))                                    # armrest side
        it.append(B((ax, 2.0, zc + 0.1), (0.7, 0.22, D + 0.2), gold))                       # armrest top
        it.append(C((ax, 2.25, zc + D / 2), 0.22, 0.3, gold))                               # armrest knob
        it.append(B((sx * 2.0, 3.6, back_z - 0.25), (0.5, 7.2, 0.5), gold))                # back posts
        it.append(C((sx * 2.0, 7.45, back_z - 0.25), 0.3, 0.5, gold))                       # finials
        it.append(C((sx * 2.0, 7.85, back_z - 0.25), 0.12, 0.3, gold))
    it.append(B((0, 4.0, back_z - 0.3), (3.5, 5.0, 0.3), red))                              # back panel
    it.append(B((0, 6.75, back_z - 0.25), (4.4, 0.5, 0.5), gold))                           # top rail
    it.append(B((0, 1.55, back_z - 0.25), (4.4, 0.3, 0.5), gold))                           # bottom rail
    it.append(B((0, 7.25, back_z - 0.25), (1.6, 0.5, 0.4), gold))                           # crown base
    for px in (-0.6, 0, 0.6):
        it.append(B((px, 7.7, back_z - 0.25), (0.28, 0.5, 0.28), gold))                     # crown points
    it.append(C((0, 4.6, back_z - 0.1), 0.45, 0.08, gold, rotX=90))                         # emblem
    return _place(it, x, z, yaw, owner)

def chandelier(x, z, ceiling=11.5, drop=3.2, iron="#2a2624", candle="#f2ead8", flame="#ffc070", n=6, r=1.5):
    """A clean iron ring chandelier: a short chain, a ring, n candles with small warm flames, and a ceiling rose."""
    yr = ceiling - drop
    it = [C((x, ceiling - 0.08, z), 0.45, 0.16, iron),                                      # ceiling rose
          B((x, (ceiling + yr) / 2, z), (0.1, drop, 0.1), iron),                            # chain
          C((x, yr, z), r, 0.14, iron),                                                     # ring (solid disc reads as a tray)
          C((x, yr - 0.3, z), 0.22, 0.5, iron)]                                             # hub
    for k in range(n):
        a = 2 * math.pi * k / n; cx, cz = x + math.cos(a) * (r - 0.2), z + math.sin(a) * (r - 0.2)
        it.append(C((cx, yr + 0.35, cz), 0.13, 0.56, candle))
        it.append(C((cx, yr + 0.74, cz), 0.07, 0.22, flame, r2=0.11, glow=2.2))
    return it
