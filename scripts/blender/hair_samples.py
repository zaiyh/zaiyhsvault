"""Blender hair samples (zaiyh, 2026-12-08: "make 2 girl and 2 boy hairstyles, but use Blender").

Real strand hair (Blender hair curves, rendered in Cycles with the Principled Hair BSDF) on our blocky avatar:
the head is the engine's rounded cylinder (r 0.6, 1.2 tall) and the body uses BODY_W = 0.82.
Guide locks grow from the scalp with gravity and collide with the head and shoulders (the same rules as
src/engine/avatar/flowHair.ts), then each guide gets a clump of child strands whose tips gather into points.

Run (Blender as a Python module, see lab/lessons.md):
  <venv>/bin/python scripts/blender/hair_samples.py [style ...]
Writes out/blender/<style>.png, the sheet out/blender/hair_blender.png and, for the video engine, public/hair/<engine style>.bin
(HAIR_EXPORT_ONLY=1 skips the renders).
Maths is in the engine's head space (Y up, face +Z, character's left +X); Blender is Z up, so B = (x, -z, y).
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "out", "blender")
BODY_W = 0.82
PROF = [(0, 1.2), (0.32, 1.2), (0.48, 1.16), (0.57, 1.06), (0.6, 0.92), (0.6, 0.3), (0.59, 0.18), (0.52, 0.06), (0.36, 0), (0, 0)]
ARC = [0.0]
for i in range(1, len(PROF)):
    ARC.append(ARC[-1] + math.dist(PROF[i - 1], PROF[i]))


def seg_normal(i):  # outward normal of profile segment i (from PROF[i] to PROF[i+1])
    (r0, y0), (r1, y1) = PROF[i], PROF[i + 1]
    L = math.hypot(r1 - r0, y1 - y0)
    return (-(y1 - y0) / L, (r1 - r0) / L)


def b(v):  # engine head space -> Blender
    return Vector((v.x, -v.z, v.y))


def surf(az, a, off=0.0):
    """point and outward normal on the scalp: az degrees (0 = front), a = arc length from the crown centre"""
    a = max(0.0, min(a, ARC[-2]))
    i = max(k for k in range(len(ARC) - 1) if ARC[k] <= a)
    i = min(i, len(PROF) - 2)
    t = (a - ARC[i]) / (ARC[i + 1] - ARC[i])
    r = PROF[i][0] + (PROF[i + 1][0] - PROF[i][0]) * t
    y = PROF[i][1] + (PROF[i + 1][1] - PROF[i][1]) * t
    n0 = seg_normal(i)
    n1 = seg_normal(i + 1) if i + 1 < len(PROF) - 1 else n0
    nr, ny = n0[0] + (n1[0] - n0[0]) * t, n0[1] + (n1[1] - n0[1]) * t
    s, c = math.sin(math.radians(az)), math.cos(math.radians(az))
    n = Vector((nr * s, ny, nr * c)).normalized()
    return Vector((r * s, y, r * c)) + n * off, n


def arc_at_side(y):  # arc length where the side of the head is at height y
    for i in range(len(PROF) - 1):
        (r0, y0), (r1, y1) = PROF[i], PROF[i + 1]
        if y1 <= y <= y0 and y0 != y1:
            return ARC[i] + (ARC[i + 1] - ARC[i]) * (y0 - y) / (y0 - y1)
    return ARC[-2]


def r_head(y):
    for i in range(3, len(PROF) - 1):
        (r0, y0), (r1, y1) = PROF[i], PROF[i + 1]
        if y1 <= y <= y0:
            return r0 + (r1 - r0) * (y0 - y) / (y0 - y1 or 1)
    return 0.0


def collide_head(p, m):
    """push p out of the head (plus margin m); returns the push normal or None"""
    rho = math.hypot(p.x, p.z)
    if p.y < -m or p.y > 1.2 + m or rho > 0.6 + m:
        return None
    inside = 0 <= p.y <= 1.2 and rho <= r_head(p.y)
    best = None
    for i in range(len(PROF) - 1):
        (r0, y0), (r1, y1) = PROF[i], PROF[i + 1]
        dr, dy = r1 - r0, y1 - y0
        t = max(0.0, min(1.0, ((rho - r0) * dr + (p.y - y0) * dy) / (dr * dr + dy * dy)))
        cr, cy = r0 + dr * t, y0 + dy * t
        d = math.hypot(rho - cr, p.y - cy)
        if best is None or d < best[0]:
            best = (d, cr, cy, i)
    d, cr, cy, i = best
    if not inside and d >= m:
        return None
    nr, ny = seg_normal(i) if (inside or d < 1e-6) else ((rho - cr) / d, (p.y - cy) / d)
    nr_, ny_ = cr + nr * m, cy + ny * m
    ux, uz = (p.x / rho, p.z / rho) if rho > 1e-6 else (0.0, -1.0)
    p.x, p.y, p.z = ux * max(nr_, 0.0), ny_, uz * max(nr_, 0.0)
    return Vector((ux * nr, ny, uz * nr)).normalized()


BX, BZ, TOP = 2 * BODY_W, 0.5 * BODY_W, 0.04


def collide_body(p, m):
    if p.y < TOP + m and abs(p.x) < BX + m and abs(p.z) < BZ + m:
        pen = [TOP + m - p.y, BZ + m - p.z, p.z + BZ + m, BX + m - abs(p.x)]
        k = pen.index(min(pen))
        if k == 0:
            p.y = TOP + m
            return Vector((0, 1, 0))
        if k == 1:
            p.z = BZ + m
            return Vector((0, 0, 1))
        if k == 2:
            p.z = -BZ - m
            return Vector((0, 0, -1))
        p.x = math.copysign(BX + m, p.x)
        return Vector((math.copysign(1, p.x), 0, 0))
    return None


def in_face(p):
    return p.z > 0.25 and abs(p.x) < 0.44 and 0.08 < p.y < 0.82


def grow(root, n, want, L, seg, lift, grav, out, cover_face=False, fz=None, d0=None):
    """a guide lock from the scalp: start along `want` (laid on the scalp), then gravity, collisions and drape;
    with `d0` it starts in that direction instead (a tail hanging from a tie)"""
    t = want - n * want.dot(n)
    if t.length < 1e-4:
        t = Vector((0, -1, 0)) - n * (-n.y)
    d = d0.normalized() if d0 is not None else (t.normalized() + n * lift).normalized()
    p = root.copy()
    pts = [p.copy()]
    ds = L / seg
    z0 = y0 = None
    for i in range(1, seg + 1):
        d.y -= grav * ds * 1.6 * (0.4 + i / seg)
        d.normalize()
        prev = p.copy()
        p += d * ds
        m = out * min(1.0, 0.35 + (i / seg) * 2)
        if p.y < 0.9 and abs(p.x) < BX:  # settle onto the chest or the back on smooth S-curves
            side = fz if fz is not None else (1 if p.z > 0 else -1)
            if z0 is None:
                z0, y0 = p.z, p.y
            if side * z0 > BZ + 0.1:  # hanging behind the back (or in front): ease in gently, never touching the body
                tz, y1 = side * (BZ + 0.1), -0.9
            else:  # over the shoulder: move to the chest or the back before reaching it
                tz, y1 = side * (BZ + out + 0.012), 0.12
            if side * z0 > side * tz or y1 > 0:
                u = min(1.0, max(0.0, (y0 - p.y) / max(0.35, y0 - y1)))
                p.z = z0 + (tz - z0) * u * u * (3 - 2 * u)
                d = (p - prev).normalized()
        if not cover_face and in_face(p):
            break
        for hit in (collide_head(p, m), collide_body(p, m)):
            if hit is not None:
                into = d.dot(hit)
                if into < 0:
                    d -= hit * into
                if hit.y > 0.9 and p.y < 0.3:
                    d.z += math.copysign(0.5, p.z if abs(p.z) > 1e-3 else -1)
                d.normalize()
        pts.append(p.copy())
    return pts if len(pts) >= 3 else None


def frames(pts, n0):
    ts = [(pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(len(pts))]
    N = (n0 - ts[0] * n0.dot(ts[0])).normalized()
    out = []
    for t in ts:
        N = (N - t * N.dot(t))
        N = N.normalized() if N.length > 1e-6 else Vector((0, 1, 0))
        out.append((t, N, t.cross(N)))
    return out


def wave_guide(pts, amp, wl, start_y=0.75, phase=0.0):
    fr = frames(pts, Vector((0, 1, 0)))
    s, res = 0.0, [pts[0].copy()]
    for i in range(1, len(pts)):
        s += (pts[i] - pts[i - 1]).length
        ramp = max(0.0, min(1.0, (start_y - pts[i].y) / 0.4))
        res.append(pts[i] + fr[i][2] * math.sin(s / wl * 2 * math.pi + phase) * amp * ramp)
    return res


# ---------------------------------------------------------------- styles
def hairline(table, az):
    a = abs(((az + 180) % 360) - 180)
    for (a0, y0), (a1, y1) in zip(table, table[1:]):
        if a0 <= a <= a1:
            return y0 + (y1 - y0) * (a - a0) / (a1 - a0)
    return table[-1][1]


GIRL_LINE = [(0, 1.04), (30, 0.98), (60, 0.78), (90, 0.66), (130, 0.5), (180, 0.38)]
BOY_LINE = [(0, 1.02), (30, 0.97), (55, 0.84), (90, 0.74), (130, 0.5), (180, 0.36)]


def roots(rng, line, count, a_min=0.0):
    res = []
    while len(res) < count:
        az, a = rng.uniform(-180, 180), rng.uniform(a_min, 1.4)
        y = hairline(line, az)
        if a > (arc_at_side(y) if y < 0.92 else a_for_top(y)):
            continue
        p, n = surf(az, a)
        if rng.random() > max(math.hypot(p.x, p.z), 0.05) / 0.6:
            continue
        res.append((az, a, p, n))
    return res


def a_for_top(y):  # arc length where the rounded top edge is at height y (y above 0.92)
    for i in range(0, 4):
        (r0, y0), (r1, y1) = PROF[i], PROF[i + 1]
        if y1 <= y <= y0 and y0 != y1:
            return ARC[i] + (ARC[i + 1] - ARC[i]) * (y0 - y) / (y0 - y1)
    return ARC[1]


def girl_long(rng, wavy):
    guides = []
    for az, a, p, n in roots(rng, GIRL_LINE, 420):
        side = math.copysign(1, p.x) if abs(p.x) > 0.015 else rng.choice((-1, 1))
        front = max(0.0, math.cos(math.radians(az)))
        crown = max(0.0, 1 - a / 0.45)
        want = Vector((side * (1.2 * front + 0.9 * front * crown + 0.5 * crown * (1 - front) * (abs(az) < 115)), -1, -0.15 * (1 - front)))
        L = 2.55 - 0.3 * front + rng.uniform(-0.08, 0.08)
        fz = 1 if (front > 0.35 or (front > 0.1 and rng.random() < 0.5)) else -1
        g = grow(p + n * 0.004, n, want, L, 30, 0.0, 1.9, 0.016 + rng.random() * 0.01, fz=fz)
        if g:
            if wavy:
                g = wave_guide(g, 0.045 + rng.uniform(-0.01, 0.01), 0.62 * rng.uniform(0.85, 1.15), phase=rng.uniform(0, 6.28))
            guides.append((g, n))
    if wavy:  # curtain bangs: parted in the middle, sweeping out over the brows to the cheekbones
        for k in range(40):
            side = -1 if k % 2 else 1
            az = side * rng.uniform(4, 38)
            p, n = surf(az, a_for_top(hairline(GIRL_LINE, az)) - rng.uniform(0.02, 0.1))
            g = grow(p + n * 0.004, n, Vector((side * 1.1, -1, 0.25)), 0.95 + rng.uniform(-0.08, 0.08), 18, 0.06, 1.4, 0.03, cover_face=True)
            if g:
                guides.append((wave_guide(g, 0.025, 0.5, 0.95, rng.uniform(0, 6.28)), n))
    return guides


def curl_guide(pts, amp, wl, phase=0.0, start_y=0.85):
    """springy curls: the lock winds round its own path (a helix) from below `start_y`"""
    fr = frames(pts, Vector((0, 1, 0)))
    s, res = 0.0, [pts[0].copy()]
    for i in range(1, len(pts)):
        s += (pts[i] - pts[i - 1]).length
        ramp = max(0.0, min(1.0, (start_y - pts[i].y) / 0.3))
        w = s / wl * 2 * math.pi + phase
        res.append(pts[i] + (fr[i][1] * math.cos(w) + fr[i][2] * math.sin(w)) * amp * ramp)
    return res


def tuck(pts, amount):
    """ends turned under towards the neck (a bob's tips)"""
    res, n = [], len(pts)
    for i, p in enumerate(pts):
        t = max(0.0, (i / (n - 1) - 0.7) / 0.3)
        q = p.copy()
        k = 1 - amount * 0.35 * t * t
        q.x, q.z = q.x * k, q.z * k
        q.y += amount * 0.08 * t * t
        res.append(q)
    return res


def bangs(rng, kind, guides, line=None):
    """full bangs to the brows, curtain bangs parted in the middle, or a side-swept fringe"""
    line = line or GIRL_LINE
    n = {"full": 46, "curtain": 40, "side": 36}[kind]
    for k in range(n):
        if kind == "full":
            az = rng.uniform(-50, 50)
            p, nn = surf(az, a_for_top(hairline(line, az)) - rng.uniform(0.02, 0.16))
            g = grow(p + nn * 0.004, nn, Vector((az / 120, -1, 0.5)), 0.66 + rng.uniform(-0.06, 0.06), 14, 0.07, 1.4, 0.03)
        elif kind == "curtain":
            side = -1 if k % 2 else 1
            az = side * rng.uniform(4, 38)
            p, nn = surf(az, a_for_top(hairline(line, az)) - rng.uniform(0.02, 0.1))
            g = grow(p + nn * 0.004, nn, Vector((side * 1.1, -1, 0.25)), 0.95 + rng.uniform(-0.08, 0.08), 18, 0.06, 1.4, 0.03, cover_face=True)
            if g:
                g = wave_guide(g, 0.025, 0.5, 0.95, rng.uniform(0, 6.28))
        else:
            az = rng.uniform(-15, 55)
            p, nn = surf(az, a_for_top(hairline(line, az)) - rng.uniform(0.02, 0.14))
            g = grow(p + nn * 0.004, nn, Vector((-1.7, -0.3, 0.3)), 1.0 + rng.uniform(-0.1, 0.1), 18, 0.1, 0.9, 0.035)
        if g:
            guides.append((g, nn))


def girl_hair(rng, L=2.55, part=0.0, wave=0.0, curl=0.0, fringe=None, tip_in=0.0, layered=0.0, n=420, line=None, end_y=None):
    """long or medium hair from a part (`part` = degrees towards the character's left), optionally wavy, curly,
    layered, with the ends tucked under, and with bangs"""
    line = line or GIRL_LINE
    px = 0.6 * math.sin(math.radians(part))
    guides = []
    for az, a, p, nn in roots(rng, line, n):
        x_part = px * max(0.0, p.z) / 0.6
        side = math.copysign(1, p.x - x_part) if abs(p.x - x_part) > 0.015 else rng.choice((-1, 1))
        front = max(0.0, math.cos(math.radians(az)))
        crown = max(0.0, 1 - a / 0.45)
        sweep = 1.2 * front + 0.9 * front * crown + 0.5 * crown * (1 - front) * (abs(az) < 115)
        want = Vector((side * sweep, -1, -0.15 * (1 - front)))
        if end_y is not None:  # a blunt cut: every lock ends at the same height (a bob at the jaw)
            L = (p.y - end_y) * 1.05 + max(0.0, 0.75 - a) * 0.6
        Ls = (L - min(0.3, L * 0.12) * front * (end_y is None)) * (1 - layered * rng.random()) + rng.uniform(-0.06, 0.06)
        fz = 1 if (front > 0.35 or (front > 0.1 and rng.random() < 0.5)) else -1
        seg = max(12, min(30, int(Ls * 12)))
        g = grow(p + nn * 0.004, nn, want, Ls, seg, 0.0, 1.9, 0.016 + rng.random() * 0.01 + curl * 0.6, fz=fz)
        if not g:
            continue
        if wave:
            g = wave_guide(g, wave + rng.uniform(-0.01, 0.01), 0.85 * rng.uniform(0.85, 1.15), phase=rng.uniform(0, 6.28))
        if curl:
            g = curl_guide(g, curl * rng.uniform(0.8, 1.2), 0.3 * rng.uniform(0.85, 1.15), rng.uniform(0, 6.28))
        if tip_in:
            g = tuck(g, tip_in)
        guides.append((g, nn))
    if fringe:
        bangs(rng, fringe, guides, line)
    return guides


def boy_hair(rng, top, side, back, flow="whorl", lift=0.03, up=0.0, messy=0.0, grav=1.5, out=0.012, n=520,
             region=None, clip_y=None, curl=0.0, line=None):
    """short and medium hair: `top`, `side` and `back` lengths; the top combed by `flow` (whorl: out from the crown;
    back: slicked back; side: swept to the character's right; forward); `up` stands the top up, `messy` scatters it,
    `region(az, a, p)` keeps only some roots (a mohawk), `clip_y` cuts the top flat (a flat top)"""
    line = line or BOY_LINE
    W, _ = surf(180, 0.3)
    guides = []
    for az, a, p, nn in roots(rng, line, n):
        if region and not region(az, a, p):  # outside a mohawk's strip: shaved
            continue
        shaved = False
        front = max(0.0, math.cos(math.radians(az)))
        backness = max(0.0, -math.cos(math.radians(az)))
        topw = max(0.0, 1 - a / 0.75)
        L = side + (top - side) * topw
        if a > 0.75:
            L += (back - side) * backness
        if flow == "whorl":
            want = (p - W).normalized()
        elif flow == "back":
            want = Vector((0, -0.2, -1))
        elif flow == "up":
            want = Vector((0, 1, 0)) if topw > 0.05 else Vector((0, -1, 0))
        elif flow == "side":
            want = Vector((-1, -0.25, 0.25 * front - 0.3 * backness))
        else:
            want = Vector((0, -0.2, 1))
        # the sides comb down; at the front hairline a slicked-back, side or up style keeps its direction
        want = want.lerp(Vector((0, -1, 0)), (1 - topw) * 0.85 * (1 - front if flow in ("back", "side", "up") else 1))
        if messy:
            want += Vector((rng.uniform(-1, 1), rng.uniform(-0.5, 0.5), rng.uniform(-1, 1))) * messy
        lt = lift * topw + up * topw
        if shaved:
            want, L, lt = Vector((0, -1, 0)), 0.05, 0.0
        g = grow(p + nn * 0.004, nn, want, L * rng.uniform(0.88, 1.1), max(8, min(28, int(L * 16))), lt,
                 grav * (1 - 0.85 * min(1.0, up) * topw), out * (0.6 + topw))
        if not g:
            continue
        if clip_y is not None:
            g = [q for q in g if q.y <= clip_y and math.hypot(q.x, q.z) < 0.66] or g[:2]
            if len(g) < 3:
                continue
        if curl:
            g = curl_guide(g, curl, 0.16 * rng.uniform(0.85, 1.15), rng.uniform(0, 6.28), start_y=2)
        guides.append((g, nn, clip_y))
    return guides


def flat_top(rng, top_y=1.56):
    """a flat top: the top stands straight up and is cut level at `top_y`, with tight short sides"""
    guides = []
    for az, a, p, nn in roots(rng, BOY_LINE, 760):
        if p.y > 0.86:
            k = 1.0 + 0.06 * min(1.0, a / 0.6)
            end = Vector((p.x * k, top_y + rng.uniform(-0.015, 0.015), p.z * k))
            mid = p + nn * 0.05
            pts = [p + nn * 0.004, mid] + [mid.lerp(end, t / 8) for t in range(1, 9)]
            guides.append((pts, nn))
        else:
            g = grow(p + nn * 0.004, nn, Vector((0, -1, 0)), 0.07, 6, 0.0, 0.6, 0.002)
            if g:
                guides.append((g, nn))
    return guides


# ---------------------------------------------------------------- updos (batch 3)
C_HEAD = Vector((0, 0.55, 0))


def head_inside(q):
    return 0 <= q.y <= 1.2 and math.hypot(q.x, q.z) <= r_head(q.y) if q.y < 1.2 else False


def on_head(q, off):
    """q pushed out (from the head's centre) to `off` above the scalp, if it is closer than that"""
    d = q - C_HEAD
    L = d.length
    if L < 1e-5:
        return q.copy()
    d /= L
    lo, hi = 0.0, 1.3
    for _ in range(20):
        m = (lo + hi) / 2
        c = C_HEAD + d * m
        inside = 0 <= c.y <= 1.2 and math.hypot(c.x, c.z) <= (r_head(c.y) if c.y <= 0.92 else top_r(c.y))
        lo, hi = (m, hi) if inside else (lo, m)
    return C_HEAD + d * (lo + off) if L < lo + off else q.copy()


def to_scalp(q, off):
    """q moved along the line from the head's centre to `off` above the scalp (in or out)"""
    return on_head(C_HEAD + (q - C_HEAD).normalized() * 0.01, off)


def top_r(y):  # radius of the rounded top at height y (0.92..1.2)
    for i in range(0, 4):
        (r0, y0), (r1, y1) = PROF[i], PROF[i + 1]
        if y1 <= y <= y0:
            return r0 + (r1 - r0) * (y0 - y) / ((y0 - y1) or 1)
    return 0.6


def gather(rng, to, keep=lambda az, a, p: True, n=360, line=None, off=0.02):
    """hair combed tight over the scalp from the roots to a tie at `to`"""
    guides = []
    for az, a, p, nn in roots(rng, line or GIRL_LINE, n):
        if not keep(az, a, p):
            continue
        end = to + Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))) * 0.04
        o = off * rng.uniform(0.8, 1.6)
        pts = [p + nn * 0.004] + [on_head(p.lerp(end, k / 12), 0.004 + o * min(1, k / 5)) for k in range(1, 12)] + [end]
        guides.append((pts, nn, None, 0.2))  # combed flat: the clump hardly thickens off the scalp
    return guides


def tail(rng, at, d, L, n=90, spread=0.08, grav=1.6, wave=0.0, curl=0.0, fz=-1, jitter=0.25):
    """a tail hanging from a tie: locks start round `at` going along `d`, then fall"""
    guides = []
    for k in range(n):
        r, ang = spread * math.sqrt(rng.random()), rng.uniform(0, 6.28)
        u = d.orthogonal().normalized()
        v = d.cross(u)
        st = at + u * (math.cos(ang) * r) + v * (math.sin(ang) * r)
        dd = d + Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))) * jitter
        Ls = L * rng.uniform(0.85, 1.05)
        g = grow(st, dd.normalized(), dd, Ls, max(10, int(Ls * 12)), 0, grav, 0.02, fz=fz, d0=dd)
        if not g:
            continue
        if wave:
            g = wave_guide(g, wave, 0.7, phase=rng.uniform(0, 6.28), start_y=at.y)
        if curl:
            g = curl_guide(g, curl, 0.28 * rng.uniform(0.85, 1.15), rng.uniform(0, 6.28), start_y=at.y + 0.1)
        guides.append((g, dd.normalized()))
    return guides


def bun(rng, at, r, n=160, messy=0.0):
    """a bun: locks wound round a ball at `at`"""
    guides = []
    for k in range(n):
        u = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
        v = u.orthogonal().normalized()
        w = u.cross(v)
        t0, span, rr = rng.uniform(0, 6.28), rng.uniform(2.0, 3.5), r * rng.uniform(0.9, 1.02)
        pts = []
        for i in range(16):
            t = t0 + span * i / 15
            q = at + (v * math.cos(t) + w * math.sin(t)) * rr
            if messy:
                q += Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))) * messy * (i / 15)
            pts.append(q)
        guides.append((pts, u))
    return guides


def puff(rng, at, r, n=260):
    """an afro puff: coily locks springing out from the tie into a soft ball"""
    guides = []
    for k in range(n):
        d = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
        L = r * rng.uniform(0.75, 1.0)
        pts = [at + d * (L * i / 10) for i in range(11)]
        guides.append((curl_guide(pts, 0.035, 0.09, rng.uniform(0, 6.28), start_y=9), d))
    return guides


def ponytail(rng, at, d, L, **kw):
    return gather(rng, at) + tail(rng, at, d, L, **kw)


def pair(rng, at, make):
    """two of something (twin tails, space buns, puffs): each side's hair goes to its own tie; `at` is the left one"""
    gs = []
    for sx in (1, -1):
        tie = Vector((at.x * sx, at.y, at.z))
        gs += gather(rng, tie, keep=lambda az, a, p, sx=sx: p.x * sx > -0.01, n=200)
        gs += make(tie, sx)
    return gs


def half_up(rng):
    tie = Vector((0, 1.08, -0.6))
    top = gather(rng, tie, keep=lambda az, a, p: p.y > 1.0 and abs(az) < 150, n=200)
    down = [g for g in girl_hair(rng, 2.35, n=320) if g[0][0].y <= 1.02 or abs(g[0][0].z) < 0.2 and g[0][0].y < 1.1]
    return top + down + bun(rng, tie + Vector((0, 0.02, -0.08)), 0.14, n=40) + tail(rng, tie, Vector((0, -0.3, -1)), 1.4, n=30, spread=0.05)


def wisps(rng, n=16):
    """face-framing strands at the temples"""
    gs = []
    for k in range(n):
        sx = 1 if k % 2 else -1
        az = sx * rng.uniform(40, 70)
        p, nn = surf(az, a_for_top(hairline(GIRL_LINE, az)) - 0.03)
        g = grow(p + nn * 0.004, nn, Vector((sx * 0.3, -1, 0.2)), 0.9 + rng.uniform(-0.1, 0.1), 14, 0.04, 1.4, 0.03)
        if g:
            gs.append((wave_guide(g, 0.03, 0.4, 1.0, rng.uniform(0, 6.28)), nn))
    return gs


# ---------------------------------------------------------------- braids, cornrows, locs and the afro (batch 4)
def catmull(ctrl, n):
    """a smooth curve through the control points, n points long"""
    P = [ctrl[0]] + list(ctrl) + [ctrl[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        m = max(2, n // (len(ctrl) - 1))
        for j in range(m):
            t = j / m
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(ctrl[-1].copy())
    return out


def plait(rng, ctrl, w, up=None, brush=0.22, n=80):
    """a three-strand plait along the control points: each strand weaves side to side and over and under;
    the end is a short loose brush"""
    path = catmull(ctrl, n)
    fr = frames(path, up or Vector((0, 0, 1)))
    L = sum((path[i] - path[i - 1]).length for i in range(1, len(path)))
    turns, guides, s = L / (w * 2.3), [], 0.0
    strands = [[], [], []]
    for i, p in enumerate(path):
        if i:
            s += (path[i] - path[i - 1]).length
        taper = 1 - 0.35 * (s / L) ** 2
        _, N, B = fr[i]
        for k in range(3):
            ph = 2 * math.pi * turns * s / L + 2 * math.pi * k / 3
            strands[k].append(p + B * (w * math.sin(ph) * taper) + N * (w * 0.45 * math.sin(2 * ph) * taper))
    for k in range(3):
        guides.append((strands[k], fr[0][1], None, 0.5))
    t = fr[-1][0]
    for k in range(10):  # the brush below the tie
        d = (t + Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))) * 0.25).normalized()
        st = path[-1]
        guides.append(([st + d * (brush * j / 6) for j in range(7)], fr[-1][1], None, 0.5))
    return guides


def braid_pair(rng):
    """a middle part, the hair taken back behind the ears into two plaits that lie on the chest"""
    gs = []
    for sx in (1, -1):
        tie = Vector((sx * 0.6, 0.52, -0.12))
        gs += gather(rng, tie, keep=lambda az, a, p, sx=sx: p.x * sx > -0.01, n=230)
        gs += plait(rng, [tie, Vector((sx * 0.66, 0.1, 0.12)), Vector((sx * 0.62, -0.5, 0.5)), Vector((sx * 0.6, -1.35, 0.5))], 0.095)
    return gs


def side_braid(rng):
    tie = Vector((0.58, 0.55, -0.05))
    return gather(rng, tie, n=420) + plait(rng, [tie, Vector((0.68, 0.12, 0.16)), Vector((0.6, -0.5, 0.52)), Vector((0.55, -1.45, 0.52))], 0.125)


def crown_braid(rng):
    """a plait wrapped round the head like a crown; all the hair is taken up into it"""
    ring_y, ring = 0.95, []  # front 1.12 above the hairline, back 0.78
    for k in range(41):
        t = 2 * math.pi * k / 40
        q = Vector((math.sin(t) * 0.6, ring_y + 0.17 * math.cos(t), math.cos(t) * 0.6))
        ring.append(to_scalp(q, 0.05))
    gs = []
    for az, a, p, nn in roots(rng, GIRL_LINE, 420):
        t = math.radians(az)
        end = to_scalp(Vector((math.sin(t) * 0.6, ring_y + 0.17 * math.cos(t), math.cos(t) * 0.6)), 0.03)
        pts = [p + nn * 0.004] + [on_head(p.lerp(end, k / 8), 0.004 + 0.02 * min(1, k / 4)) for k in range(1, 9)]
        gs.append((pts, nn, None, 0.2))
    return gs + plait(rng, ring, 0.085, up=Vector((0, 0, 1)), brush=0.0, n=160)  # weave up and down, lying on the head


def cornrows(rng, rows=8):
    """tight plaits running along the scalp from the hairline to the nape, scalp showing between the rows"""
    gs = []
    for r in range(rows):
        x0 = -0.44 + 0.88 * r / (rows - 1)
        ctrl = []
        for k in range(9):
            th = math.radians(55 + 150 * k / 8)
            q = C_HEAD + Vector((x0 * 1.2, math.sin(th), math.cos(th))) * 0.8
            ctrl.append(to_scalp(q, 0.03))
        gs += plait(rng, ctrl, 0.035, up=Vector((0, 1, 0)), brush=0.1, n=60)
    return gs


def locs(rng):
    """locs: thick twisted ropes falling from the whole scalp"""
    gs = []
    for az, a, p, nn in roots(rng, GIRL_LINE, 95):
        front = max(0.0, math.cos(math.radians(az)))
        side = math.copysign(1, p.x) if abs(p.x) > 0.02 else 1
        want = Vector((side * (0.3 + 1.1 * front), -1, -0.2 * (1 - front)))
        g = grow(p + nn * 0.004, nn, want, 1.7 * rng.uniform(0.9, 1.05) - 0.3 * front, 24, 0.05, 1.7, 0.05,
                 fz=1 if front > 0.4 else -1)
        if g:
            gs.append((g, nn, None, 1.0, 9.0))  # twisted: the strands wind round the rope
    return gs


def afro(rng, centre=Vector((0, 0.95, -0.12)), R=0.98):
    """a round afro: tight coils springing straight out from the scalp to a soft ball"""
    gs = []
    for az, a, p, nn in roots(rng, BOY_LINE, 900):
        d = (p - centre).normalized()
        L = max(0.12, R - (p - centre).length)
        pts = [p + nn * 0.004 + d * (L * i / 10) for i in range(11)]
        gs.append((curl_guide(pts, 0.03, 0.09, rng.uniform(0, 6.28), start_y=9), nn))
    return gs


def boy_fringe(rng):
    """laid-down fluffy fringe: grows out from a crown whorl, the fringe lies on the forehead down to the brows"""
    W, _ = surf(180, 0.3)
    guides = []
    for az, a, p, n in roots(rng, BOY_LINE, 520):
        front = max(0.0, math.cos(math.radians(az)))
        want = (p - W).normalized()
        top = max(0.0, 1 - a / 0.75)
        want.y -= 0.25 + 0.6 * (1 - top)
        L = 0.3 + 0.32 * top + 0.12 * front + rng.uniform(-0.05, 0.05)
        g = grow(p + n * 0.004, n, want, L, 12, 0.03 * front * top, 1.5, 0.01 + 0.01 * top)
        if g:
            guides.append((g, n))
    return guides


def boy_sweep(rng):
    """side part on the character's left, the top swept across to the right with a little lift at the front"""
    guides = []
    for az, a, p, n in roots(rng, BOY_LINE, 520):
        y = p.y
        left = 35 < az < 150 and a > 0.25
        front = max(0.0, math.cos(math.radians(az)))
        if y < 0.95 and not left and abs(az) > 40:  # short sides and back
            want, L, lift, out = Vector((0, -1, 0)), 0.22 + rng.uniform(-0.03, 0.03), 0.0, 0.008
        elif left:
            want, L, lift, out = Vector((0.55, -1, 0)), 0.28 + rng.uniform(-0.04, 0.04), 0.0, 0.008
        else:
            want = Vector((-1.0, -0.25, -0.35 + 0.5 * front))
            L, lift, out = 0.45 + 0.1 * front + rng.uniform(-0.05, 0.05), 0.02 + 0.1 * front * (a < 0.45), 0.01
        g = grow(p + n * 0.004, n, want, L, 12, lift, 1.85, out)
        if g:
            guides.append((g, n))
    return guides


STYLES = {
    # name: (builder, colour root, colour tip, skin, shirt, children per guide, clump radius, tip gather, strand radius)
    "girlSleekLong": (lambda r: girl_long(r, False), "#0f0d10", "#2a2430", "#c8906a", "#e8e4dc", 30, 0.05, 0.55, 0.0042),
    "girlWavyCurtains": (lambda r: girl_long(r, True), "#5a2212", "#b5652e", "#f1c7a6", "#4a6a5a", 30, 0.05, 0.6, 0.0042),
    "boyFluffyFringe": (boy_fringe, "#1c120c", "#3d2a1c", "#f1c7a6", "#3a3f4a", 20, 0.038, 0.8, 0.0048),
    "boySidePart": (boy_sweep, "#7a5a2a", "#d9b56a", "#8a5a3a", "#7a2a2a", 20, 0.036, 0.75, 0.0048),
    # batch 1 (2026-12-08): the rest of the long and medium girl styles; keys are the engine's style names
    "long": (lambda r: girl_hair(r, 2.3, part=40, layered=0.18, fringe="side"), "#3a2418", "#6a4a30", "#f1c7a6", "#d8c8e0", 30, 0.05, 0.55, 0.0042),
    "longWavy": (lambda r: girl_hair(r, 2.35, wave=0.045), "#6a1e10", "#b84a2a", "#f1c7a6", "#3a3a40", 30, 0.05, 0.6, 0.0042),
    "wavyBangs": (lambda r: girl_hair(r, 2.5, wave=0.04, fringe="full"), "#2a1a12", "#5a3a24", "#c8906a", "#e0d0a0", 30, 0.05, 0.6, 0.0042),
    "bigCurls": (lambda r: girl_hair(r, 2.3, curl=0.07), "#14100e", "#3a2a20", "#6a4030", "#4a7a5a", 30, 0.045, 0.45, 0.0042),
    "bob": (lambda r: girl_hair(r, 1.0, tip_in=0.6, fringe="full", end_y=0.12), "#1a1418", "#3a3038", "#f1c7a6", "#e8a0b0", 28, 0.045, 0.5, 0.0044),
    "curtains": (lambda r: girl_hair(r, 1.3, wave=0.02, layered=0.1, fringe="curtain", end_y=-0.45), "#6a4a28", "#b88a50", "#e0b090", "#4a5a7a", 28, 0.045, 0.55, 0.0044),
    # batch 2 (2026-12-08): short and medium boy styles
    "animeMessy": (lambda r: boy_hair(r, 0.62, 0.36, 0.42, lift=0.18, messy=0.55, grav=1.2, out=0.02), "#16161c", "#2f6bff", "#c8906a", "#e8e4dc", 20, 0.04, 0.9, 0.0048),
    "messy": (lambda r: boy_hair(r, 0.5, 0.3, 0.34, lift=0.1, messy=0.45, out=0.016), "#4a3020", "#7a5a38", "#f1c7a6", "#5a7a4a", 20, 0.04, 0.8, 0.0048),
    "spikyTop": (lambda r: boy_hair(r, 0.42, 0.16, 0.16, up=1.0, messy=0.2, grav=0.6, out=0.01), "#2a1a10", "#4a3020", "#8a5a3a", "#3a5a8a", 18, 0.035, 0.95, 0.0048),
    "quiff": (lambda r: boy_hair(r, 0.62, 0.16, 0.18, flow="back", up=0.55, grav=1.0, out=0.01), "#3a2414", "#6a4a2a", "#f1c7a6", "#2a2d36", 20, 0.035, 0.75, 0.0048),
    "slickBack": (lambda r: boy_hair(r, 0.62, 0.2, 0.24, flow="back", lift=0.0, grav=1.8, out=0.004), "#121014", "#2a2630", "#e0b090", "#3a3f4a", 22, 0.03, 0.5, 0.0044),
    "swoop": (lambda r: boy_hair(r, 0.72, 0.24, 0.26, flow="side", lift=0.08, grav=1.4, out=0.012), "#5a3a1c", "#9a6a34", "#f1c7a6", "#7a4a8a", 20, 0.04, 0.75, 0.0048),
    "tufts": (lambda r: boy_hair(r, 0.34, 0.2, 0.2, lift=0.12, messy=0.35, grav=1.0, out=0.012), "#2a1a10", "#5a3a20", "#6a4030", "#c87a2a", 16, 0.05, 0.95, 0.005),
    "buzz": (lambda r: boy_hair(r, 0.07, 0.05, 0.05, flow="forward", lift=0.0, grav=0.6, out=0.002, n=900), "#1a1410", "#2a2018", "#8a5a3a", "#4a6a8a", 14, 0.03, 0.3, 0.0042),
    "flatTop": (flat_top, "#141010", "#2a2020", "#6a4030", "#c8b060", 18, 0.03, 0.2, 0.0048),
    "mohawk": (lambda r: boy_hair(r, 0.7, 0.05, 0.05, flow="up", up=0.7, messy=0.05, grav=0.25, out=0.004, n=3200, region=lambda az, a, p: abs(p.x) < 0.15 and (a < 0.75 or p.z < 0)), "#7a1a44", "#d03a7a", "#f1c7a6", "#2a2d36", 26, 0.03, 0.85, 0.0048),
    "mullet": (lambda r: boy_hair(r, 0.4, 0.28, 1.35, lift=0.06, messy=0.15, out=0.012), "#6a4422", "#a87a40", "#f1c7a6", "#3a6a7a", 22, 0.04, 0.7, 0.0046),
    "wolfCut": (lambda r: boy_hair(r, 0.58, 0.5, 0.85, lift=0.16, messy=0.35, grav=1.3, out=0.018), "#2a1a12", "#5a3a24", "#e0b090", "#6a6a6a", 22, 0.045, 0.85, 0.0046),
    "wolfLong": (lambda r: boy_hair(r, 0.75, 1.0, 1.55, lift=0.22, messy=0.3, grav=1.4, out=0.02), "#d8b870", "#f0dca0", "#8a5a3a", "#4a5a7a", 24, 0.045, 0.8, 0.0046),
    "pixie": (lambda r: boy_hair(r, 0.62, 0.22, 0.2, flow="side", lift=0.05, messy=0.1, grav=1.5, out=0.01, line=BOY_LINE), "#7a2a4a", "#b85a7a", "#f1c7a6", "#e8e4dc", 22, 0.035, 0.75, 0.0042),
    "curly": (lambda r: boy_hair(r, 0.42, 0.26, 0.28, lift=0.12, grav=0.9, out=0.03, curl=0.05), "#1a120c", "#3a2a1c", "#6a4030", "#e0a040", 18, 0.04, 0.5, 0.0048),
    # batch 3 (2026-12-08): ponytails, buns, pigtails, half-up and puffs
    "ponytail": (lambda r: ponytail(r, Vector((0, 0.95, -0.64)), Vector((0, -0.4, -1)), 1.7, wave=0.02), "#3a2418", "#7a5434", "#f1c7a6", "#e86a6a", 26, 0.045, 0.6, 0.0042),
    "highPony": (lambda r: ponytail(r, Vector((0, 1.28, -0.4)), Vector((0, 0.6, -1)), 1.9, grav=1.3, wave=0.03), "#141014", "#30282e", "#c8906a", "#7a5ac8", 26, 0.045, 0.6, 0.0042),
    "twinTails": (lambda r: pair(r, Vector((0.52, 1.0, -0.22)), lambda t, sx: tail(r, t, Vector((sx * 0.5, 0.1, -0.3)), 1.9, n=70, grav=1.8, wave=0.03, fz=0, jitter=0.15)), "#d8b0d8", "#f8e0f8", "#f1c7a6", "#4a4a6a", 26, 0.045, 0.6, 0.0042),
    "spaceBuns": (lambda r: pair(r, Vector((0.36, 1.3, -0.06)), lambda t, sx: bun(r, t + Vector((sx * 0.1, 0.12, 0)), 0.2)), "#141014", "#2a2028", "#8a5a3a", "#e8c040", 26, 0.04, 0.5, 0.0042),
    "bun": (lambda r: gather(r, Vector((0, 1.22, -0.5))) + bun(r, Vector((0, 1.32, -0.6)), 0.25, n=180), "#5a3a1c", "#8a6034", "#f1c7a6", "#c85a3a", 26, 0.04, 0.5, 0.0042),
    "wispyBun": (lambda r: gather(r, Vector((0, 1.38, -0.15))) + bun(r, Vector((0, 1.52, -0.18)), 0.23, n=150, messy=0.05) + wisps(r, 10) + girl_hair(r, 1, fringe="curtain", n=0), "#c09060", "#e8c890", "#f1c7a6", "#7aa0c8", 24, 0.04, 0.6, 0.0042),
    "halfUp": (half_up, "#2a1a10", "#6a4a2a", "#f1c7a6", "#5aa07a", 26, 0.045, 0.55, 0.0042),
    "curlyPigtails": (lambda r: pair(r, Vector((0.56, 0.72, -0.25)), lambda t, sx: tail(r, t, Vector((sx * 0.7, -0.2, -0.2)), 1.3, n=40, grav=1.3, curl=0.06, fz=0)), "#1a100c", "#3a281c", "#6a4030", "#e86aa0", 24, 0.04, 0.45, 0.0042),
    "manBun": (lambda r: gather(r, Vector((0, 1.28, -0.42)), line=BOY_LINE, n=420) + bun(r, Vector((0, 1.38, -0.5)), 0.2, n=80, messy=0.03), "#3a2414", "#6a4a2a", "#e0b090", "#4a5a3a", 24, 0.04, 0.5, 0.0044),
    "afroPuffs": (lambda r: pair(r, Vector((0.42, 1.22, -0.08)), lambda t, sx: puff(r, t + Vector((sx * 0.16, 0.16, 0)), 0.36)), "#1a120c", "#3a2a1c", "#6a4030", "#f0d060", 20, 0.035, 0.3, 0.0046),
    # batch 4 (2026-12-08): braids, cornrows, locs and the afro
    "braids": (braid_pair, "#2a1a10", "#5a3a20", "#f1c7a6", "#c8a0e0", 34, 0.05, 0.2, 0.0046),
    "sideBraid": (side_braid, "#b07a3a", "#e0b070", "#f1c7a6", "#5a7aa0", 34, 0.055, 0.2, 0.0046),
    "crownBraid": (crown_braid, "#c09050", "#e8c888", "#e0b090", "#a05a6a", 30, 0.05, 0.2, 0.0046),
    "cornrows": (cornrows, "#140e0a", "#2a1e16", "#6a4030", "#e05a3a", 24, 0.022, 0.15, 0.003),
    "locs": (locs, "#2a1a10", "#5a3a20", "#6a4030", "#d0c070", 40, 0.04, 0.12, 0.0045),
    "afro": (afro, "#120c08", "#2a1e16", "#6a4030", "#40a0a0", 14, 0.03, 0.3, 0.0048),
}
# the engine's style name each Blender style replaces (avatars with that hair.style load public/hair/<name>.bin)
ENGINE = {"girlSleekLong": "sleekLong", "girlWavyCurtains": "summerWaves", "boyFluffyFringe": "fluffyBoy", "boySidePart": "sidePart"}
HAIR_DIR = os.path.join(ROOT, "public", "hair")
NO_SCALP = {"mohawk"}  # the shaved sides show skin
GIRLS = {"girlSleekLong", "girlWavyCurtains", "long", "longWavy", "wavyBangs", "bigCurls", "bob", "curtains", "ponytail", "highPony", "twinTails", "spaceBuns", "bun", "wispyBun", "halfUp", "curlyPigtails", "afroPuffs", "braids", "sideBraid", "crownBraid", "locs"}  # scalp: GIRL_LINE


def line_of(name):
    return GIRL_LINE if name in GIRLS else BOY_LINE


def export_engine(name, guides, per, R, gather, rad, seed, line):
    """the engine's copy: a quarter of the strands at twice the width, so it renders fast.
    Format (little endian): b"RIH1", uint32 strands, uint32 points, uint16 points per strand, int16 xyz * 8000
    (engine head space), uint8 radius * 20000 per point, uint8 shade per strand (0..255 -> 0.82..1.18),
    then the scalp under the roots: uint16 columns, uint16 rows, int16 xyz * 8000 per vertex (column-major, wraps around)"""
    import struct
    rng = random.Random(seed + 101)
    game = children(rng, guides, max(6, per // 4), R, gather, rad * 2.2)
    cnts, pos, rads, shade = [], [], [], []
    for pts, radii in game:
        keep = list(range(0, len(pts), 2 if len(pts) > 32 else 1))
        if keep[-1] != len(pts) - 1:
            keep.append(len(pts) - 1)
        cnts.append(len(keep))
        for i in keep:
            pos += [max(-32767, min(32767, round(c * 8000))) for c in pts[i]]
            rads.append(max(1, min(255, round(radii[i] * 20000))))
        shade.append(rng.randrange(256))
    os.makedirs(HAIR_DIR, exist_ok=True)
    with open(os.path.join(HAIR_DIR, ENGINE.get(name, name) + ".bin"), "wb") as fh:
        fh.write(b"RIH1" + struct.pack("<II", len(cnts), len(rads)))
        fh.write(struct.pack(f"<{len(cnts)}H", *cnts))
        fh.write(struct.pack(f"<{len(pos)}h", *pos))
        fh.write(bytes(rads) + bytes(shade))
        if fh.tell() % 2:
            fh.write(b"\0")
        S, Rr = (0, 0) if name in NO_SCALP else (72, 40)
        sg = scalp_grid(line, S, Rr, 0.008)
        fh.write(struct.pack("<HH", S, Rr + 1))
        fh.write(struct.pack(f"<{len(sg) * 3}h", *[round(c * 8000) for v in sg for c in v]))
    import json
    styles = sorted(f[:-4] for f in os.listdir(HAIR_DIR) if f.endswith(".bin"))
    json.dump({"styles": styles}, open(os.path.join(HAIR_DIR, "index.json"), "w"))
    print(name, "->", ENGINE.get(name, name), len(cnts), "engine strands", file=sys.stderr)


# ---------------------------------------------------------------- strands
def children(rng, guides, per, R, gather, rad):
    strands = []
    for entry in guides:
        g, n0 = entry[0], entry[1]
        clip = entry[2] if len(entry) > 2 else None  # a flat top: child strands are cut at the same height
        depth = entry[3] if len(entry) > 3 else 0.6  # how far a clump spreads off the scalp
        twist = entry[4] if len(entry) > 4 else 0.0  # turns of the strands round the clump (locs)
        fr = frames(g, n0)
        for c in range(per):
            ang, rr = rng.uniform(0, 2 * math.pi), R * math.sqrt(rng.random())
            u, v = math.cos(ang) * rr, math.sin(ang) * rr * depth
            cut = len(g) if c < per * 0.4 else max(3, int(len(g) * rng.uniform(0.7, 1.0)))
            pts = []
            for i in range(cut):
                t = i / (len(g) - 1)
                f = 1 - gather * t ** 1.3
                _, N, B = fr[i]
                if twist:
                    tw = twist * t * 2 * math.pi
                    u, v = rr * math.cos(ang + tw), rr * math.sin(ang + tw)
                q = g[i] + B * (u * f) + N * (v * f) + Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))) * 0.002 * t
                if q.y > -0.1 and math.hypot(q.x, q.z) < 0.7:
                    collide_head(q, 0.004)
                # the body: slide to the guide's own side (chest or back), never up onto the shoulder, so no ridge forms
                if q.y < TOP + 0.004 and abs(q.x) < BX and abs(q.z) < BZ + 0.004:
                    q.z = math.copysign(BZ + 0.004, g[i].z if abs(g[i].z) > 1e-3 else q.z)
                if clip is not None and q.y > clip:
                    break
                pts.append(q)
            if len(pts) < 3:
                continue
            cut = len(pts)
            radii = [rad * (1 - 0.7 * (i / (cut - 1)) ** 1.5) for i in range(cut)]
            strands.append((pts, radii))
    return strands


# ---------------------------------------------------------------- scene
def hexcol(h, a=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    return (*lin, a)


def flat_mat(name, col, rough=0.6):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = hexcol(col)
    bsdf.inputs["Roughness"].default_value = rough
    return m


def hair_mat(root, tip):
    m = bpy.data.materials.new("hair")
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        if nd.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(nd)
    out = next(nd for nd in nt.nodes if nd.type == "OUTPUT_MATERIAL")
    info = nt.nodes.new("ShaderNodeHairInfo")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = hexcol(root)
    ramp.color_ramp.elements[1].position = 0.85
    ramp.color_ramp.elements[1].color = hexcol(tip)
    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    mth = nt.nodes.new("ShaderNodeMath")
    mth.operation = "MULTIPLY_ADD"
    mth.inputs[1].default_value = 0.35
    mth.inputs[2].default_value = 0.82
    hb = nt.nodes.new("ShaderNodeBsdfHairPrincipled")
    hb.parametrization = "COLOR"
    hb.inputs["Roughness"].default_value = 0.32
    hb.inputs["Radial Roughness"].default_value = 0.4
    nt.links.new(info.outputs["Intercept"], ramp.inputs["Fac"])
    nt.links.new(info.outputs["Random"], mth.inputs[0])
    nt.links.new(ramp.outputs["Color"], hsv.inputs["Color"])
    nt.links.new(mth.outputs[0], hsv.inputs["Value"])
    nt.links.new(hsv.outputs["Color"], hb.inputs["Color"])
    nt.links.new(hb.outputs[0], out.inputs["Surface"])
    return m


def mesh_obj(name, verts, faces, mat, coll, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(b(Vector(v))) for v in verts], [], faces)
    me.update()
    if smooth:
        me.shade_smooth()
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    return ob


def head_mesh(skin, coll):
    rings = []
    a, steps = 0.0, 60
    for k in range(steps + 1):
        rings.append(surf(0, ARC[-2] * k / steps)[0])
    verts, faces, S = [], [], 48
    for p in rings:
        r = math.hypot(p.x, p.z)
        for j in range(S):
            t = 2 * math.pi * j / S
            verts.append((r * math.sin(t), p.y, r * math.cos(t)))
    for k in range(steps):
        for j in range(S):
            faces.append((k * S + j, (k + 1) * S + j, (k + 1) * S + (j + 1) % S, k * S + (j + 1) % S))
    mesh_obj("head", verts, faces, skin, coll)


def scalp_grid(line, S, R, off):
    verts = []
    for j in range(S):
        az = -180 + 360 * j / S
        y = hairline(line, az)
        amax = (arc_at_side(y) if y < 0.92 else a_for_top(y)) - 0.02
        for k in range(R + 1):
            verts.append(tuple(surf(az, amax * k / R, off)[0]))
    return verts


def scalp_mesh(line, col, coll):
    """the scalp under the roots painted the hair's root colour, so no skin shows between strands"""
    S, R, faces = 96, 64, []
    verts = scalp_grid(line, S, R, 0.005)
    for j in range(S):
        for k in range(R):
            j2 = (j + 1) % S
            faces.append((j * (R + 1) + k, j2 * (R + 1) + k, j2 * (R + 1) + k + 1, j * (R + 1) + k + 1))
    mesh_obj("scalp", verts, faces, flat_mat("scalp", col, 0.9), coll)


def box(name, c, size, mat, coll):
    hx, hy, hz = (s / 2 for s in size)
    vs = [(c[0] + sx * hx, c[1] + sy * hy, c[2] + sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    fs = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    mesh_obj(name, vs, fs, mat, coll, smooth=False)


def blob(name, c, s, mat, coll):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12)
    ob = bpy.context.active_object
    for cl in ob.users_collection:
        cl.objects.unlink(ob)
    coll.objects.link(ob)
    ob.location = b(Vector(c))
    ob.scale = (s[0], s[2], s[1])
    ob.data.materials.append(mat)
    ob.data.shade_smooth()


def face(coll):
    white, black = flat_mat("eyeW", "#ffffff", 0.3), flat_mat("ink", "#111111", 0.4)
    for sx in (-1, 1):
        blob("eye", (sx * 0.2, 0.62, 0.585), (0.1, 0.12, 0.03), white, coll)
        blob("pupil", (sx * 0.2, 0.6, 0.61), (0.045, 0.055, 0.015), black, coll)
    blob("mouth", (0, 0.3, 0.592), (0.11, 0.04, 0.012), black, coll)


def build(name, seed=7):
    builder, root, tip, skin, shirt, per, R, gather, rad = STYLES[name]
    rng = random.Random(seed)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    av = bpy.data.collections.new("avatar")
    skin_m = flat_mat("skin", skin, 0.55)
    head_mesh(skin_m, av)
    face(av)
    if name not in NO_SCALP:
        scalp_mesh(line_of(name), root, av)
    shirt_m = flat_mat("shirt", shirt, 0.8)
    box("torso", (0, -0.96, 0), (2 * BODY_W, 2, BODY_W), shirt_m, av)
    for sx in (-1, 1):
        box("arm", (sx * 1.5 * BODY_W, -0.96, 0), (BODY_W * 0.98, 2, BODY_W), shirt_m, av)
    guides = builder(rng)
    strands = children(rng, guides, per, R, gather, rad)
    if True:  # every style goes to the engine
        export_engine(name, guides, per, R, gather, rad, seed, line_of(name))
    if os.environ.get("HAIR_EXPORT_ONLY"):
        return
    hc = bpy.data.hair_curves.new("hair")
    hc.add_curves([len(s[0]) for s in strands])
    hc.attributes["position"].data.foreach_set("vector", [c for s in strands for q in s[0] for c in b(q)])
    rad_a = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT")
    rad_a.data.foreach_set("value", [r for s in strands for r in s[1]])
    hc.materials.append(hair_mat(root, tip))
    av.objects.link(bpy.data.objects.new("hair", hc))
    print(name, len(strands), "strands", file=sys.stderr)
    # three views: front, three-quarter, back
    for i, ang in enumerate((0, 40, 180)):
        e = bpy.data.objects.new(f"view{i}", None)
        e.instance_type, e.instance_collection = "COLLECTION", av
        e.location = ((i - 1) * 3.5, 0, 0)
        e.rotation_euler = (0, 0, math.radians(ang))
        sc.collection.objects.link(e)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type, cam.data.ortho_scale = "ORTHO", 9.6
    cam.location, cam.rotation_euler = (0, -20, 0.1), (math.radians(90), 0, 0)
    sc.collection.objects.link(cam)
    sc.camera = cam
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy, sun.data.angle = 3.2, math.radians(8)
    sun.rotation_euler = (math.radians(50), 0, math.radians(-35))
    sc.collection.objects.link(sun)
    rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "SUN"))
    rim.data.energy = 1.2
    rim.rotation_euler = (math.radians(-60), 0, math.radians(160))
    sc.collection.objects.link(rim)
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = hexcol("#a9c1e0")
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
    sc.world = w
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 40
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1000, 340
    sc.view_settings.view_transform = "Standard"
    sc.render.filepath = os.path.join(OUT, f"{name}.png")
    if os.environ.get("HAIR_ZOOM"):  # close-up of the crown of the front view, for checking
        back = os.environ["HAIR_ZOOM"] == "back"  # HAIR_ZOOM=back: the shoulders of the back view
        cam.data.ortho_scale, cam.location = (2.6, (3.5, -20, 0.2)) if back else (2.0, (-3.5, -20, 1.0))
        sc.render.resolution_x, sc.render.resolution_y, sc.cycles.samples = 600, 400, 16
        sc.render.filepath = os.path.join(OUT, "zoom.png")
    bpy.ops.render.render(write_still=True)


def sheet(names, file="hair_blender.png"):
    from PIL import Image, ImageDraw
    ims = [Image.open(os.path.join(OUT, f"{n}.png")) for n in names]
    W, H = ims[0].size
    out = Image.new("RGB", (W, H * len(ims)), "white")
    for i, (n, im) in enumerate(zip(names, ims)):
        out.paste(im, (0, i * H))
        ImageDraw.Draw(out).text((12, i * H + 10), n, fill=(20, 20, 30))
    out.save(os.path.join(OUT, file))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    names = [a for a in sys.argv[1:] if a in STYLES] or list(STYLES)
    for n in names:
        build(n)
    if not os.environ.get("HAIR_EXPORT_ONLY"):
        sheet(names, "hair_blender.png" if len(names) == len(STYLES) else f"sheet_{names[0]}.png")
