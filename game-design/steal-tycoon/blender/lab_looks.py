"""Lab look kits (zaiyh 2026-12-20): one overlay mesh per theme, in the SAME local frame as lab_pod.py, so it is placed
with the pod's transform and fits every lab. No collision in UE (the kit sits 3.5 cm over the real floor).
blender.exe -b -P lab_looks.py -- <out_dir>
Per theme: floor-1 + floor-2 rug, a glowing floor pattern, inner wainscot + glow strip, outer mid band, parapet glow,
door arch glow. Slots: Rug, Glow, Wall, Band, Stripe. Hero props (Meshy) are added as components in UE.
"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, Matrix

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
GLASS = '--glass' in ARGS          # fits lab_pod.py --glass (full-height panes between pillars)
ARGS = [a for a in ARGS if a != '--glass']
OUT = os.path.abspath(ARGS[0] if ARGS else os.path.dirname(__file__))
os.makedirs(OUT, exist_ok=True)
W, D, T, R, H = 20.48, 16.0, 0.40, 1.6, 9.0
F1, F2 = 0.30, 4.30
RF = 8.5
HOLE = (7.0, 9.84, 9.6, 15.6)
CX, CY = 0.0, 8.5                     # floor pattern centre (middle of the plinth rows)
RUG = 0.035                           # rug thickness over the real floor
COL = {'Rug': (0.3, 0.3, 0.3), 'Glow': (1, 1, 1), 'Wall': (0.4, 0.4, 0.4), 'Band': (0.5, 0.5, 0.5), 'Stripe': (0.9, 0.75, 0.05), 'Skin': (0.6, 0.5, 0.7)}


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global MATS; MATS = {}
    for n, c in COL.items():
        m = bpy.data.materials.new(n); m.diffuse_color = (*c, 1); MATS[n] = m


def obj(name, bm, material):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(MATS[material]); return o


def box(name, x0, x1, y0, y1, z0, z1, material, r=0.0, seg=8):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0)))
    if r > 0:
        es = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 1e-4]
        bmesh.ops.bevel(bm, geom=es, offset=r, segments=seg, affect='EDGES', profile=0.5, clamp_overlap=True)
    return obj(name, bm, material)


def cut(target, cutter):
    m = target.modifiers.new('b', 'BOOLEAN'); m.object = cutter; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
    bpy.context.view_layer.objects.active = target; bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.data.objects.remove(cutter, do_unlink=True); return target


def strip(name, pts, w, z0, z1, material):
    """Flat ribbon of width w along a 2D polyline, z0..z1 thick."""
    bm = bmesh.new(); prev = None
    for i, p in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * w / 2, dx / L * w / 2
        q = [bm.verts.new((p[0] + nx, p[1] + ny, z0)), bm.verts.new((p[0] - nx, p[1] - ny, z0)),
             bm.verts.new((p[0] - nx, p[1] - ny, z1)), bm.verts.new((p[0] + nx, p[1] + ny, z1))]
        if prev:
            for k in range(4): bm.faces.new((prev[k], prev[(k + 1) % 4], q[(k + 1) % 4], q[k]))
        else: bm.faces.new(q[::-1])
        prev = q
    bm.faces.new(prev)
    return obj(name, bm, material)


def disc(name, cx, cy, r, z0, z1, material, n=28, wobble=0.0, rnd=None):
    bm = bmesh.new()
    rr = [r * (1 + (rnd.uniform(-wobble, wobble) if rnd else 0)) for _ in range(n)]
    lo = [bm.verts.new((cx + rr[i] * math.cos(2 * math.pi * i / n), cy + rr[i] * math.sin(2 * math.pi * i / n), z0)) for i in range(n)]
    hi = [bm.verts.new((v.co.x, v.co.y, z1)) for v in lo]
    bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(n): bm.faces.new((lo[i], lo[(i + 1) % n], hi[(i + 1) % n], hi[i]))
    return obj(name, bm, material)


def ring_xy(name, cx, cy, r, w, z0, z1, material, n=64):
    pts = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    return strip(name, pts, w, z0, z1, material)


def shell_band(name, z0, z1, grow, material, inner=False):
    """Band hugging the pod walls: outside (grow > 0 past the outer face) or inside (inner=True, liner on the inner face)."""
    if inner:
        o = box(name, -W / 2 + T - 0.001, W / 2 - T + 0.001, T - 0.001, D - T + 0.001, z0, z1, material, R - T)
        return cut(o, box('c', -W / 2 + T + grow, W / 2 - T - grow, T + grow, D - T - grow, z0 - 1, z1 + 1, material, R - T - grow))
    o = box(name, -W / 2 - grow, W / 2 + grow, -grow, D + grow, z0, z1, material, R + grow)
    return cut(o, box('c', -W / 2 + 0.02, W / 2 - 0.02, 0.02, D - 0.02, z0 - 1, z1 + 1, material, R))


def common(parts, wall_glow=True):
    # rugs: floor 1 (over the old runner) and floor 2 (with the stair hole)
    parts.append(box('Rug1', -W / 2 + T, W / 2 - T, T, D - T, F1, F1 + RUG, 'Rug', R - T))
    r2 = box('Rug2', -W / 2 + T, W / 2 - T, T, D - T, F2, F2 + RUG, 'Rug', R - T)
    parts.append(r2 if GLASS else cut(r2, box('h', HOLE[0], HOLE[1] + 1, HOLE[2], HOLE[3] + 1, F2 - 1, F2 + 1, 'Rug')))   # the glass lab has no inside stairs
    z = F1 + RUG
    for sx in (-1, 1):   # themed runner edges from the door to the lock pad
        parts.append(box('RunEdge', sx * 1.05 - 0.07, sx * 1.05 + 0.07, T, 13.4, z, z + 0.01, 'Glow'))
    # rug border line on both floors
    for zf in (F1 + RUG, F2 + RUG):
        b = box('Border', -W / 2 + T + 0.30, W / 2 - T - 0.30, T + 0.30, D - T - 0.30, zf, zf + 0.01, 'Glow', R - T - 0.3)
        parts.append(cut(b, box('c', -W / 2 + T + 0.42, W / 2 - T - 0.42, T + 0.42, D - T - 0.42, zf - 1, zf + 1, 'Glow', R - T - 0.42)))
    # inner wainscot + glow strip on both floors, door gap on floor 1
    for zf, door in ((F1, True), (F2, False)):
        wh = 0.25 if GLASS else 0.65   # stays under the windows (glass panes start 0.35 m over floor 1)
        wa = shell_band('Wainscot', zf, zf + wh, 0.05, 'Wall', inner=True)
        ws = shell_band('WallGlow', zf + wh, zf + wh + 0.06, 0.07, 'Glow', inner=True) if wall_glow else None
        for o in (wa, ws):
            if o and door: cut(o, box('d', -2.15, 2.15, -1, T + 0.5, zf - 1, zf + 3, 'Wall'))
            if o and GLASS and not door: cut(o, box('d2', *DOOR2[:4], zf - 1, zf + 3, 'Wall'))
            if o: parts.append(o)
    # outside: themed band over the mid accent band, parapet glow, door arch glow
    ob = shell_band('OutBand', 3.90, 4.62, 0.12, 'Band')
    parts.append(cut(ob, box('d2', *DOOR2, 'Band')) if GLASS else ob)   # it ran across the open upstairs door (playtest 5)
    parts.append(shell_band('OutBandGlow', 3.86, 3.92, 0.15, 'Glow'))
    parts.append(shell_band('ParapetGlow', H + 0.18, H + 0.26, 0.18, 'Glow'))
    arch = box('Arch', -2.95, 2.95, -0.36, -0.27, F1, F1 + 4.60, 'Glow')
    bm_r = 1.9
    for o in (arch,):
        m = bmesh.new(); m.from_mesh(o.data)
        es = [e for e in m.edges if abs(e.verts[0].co.y - e.verts[1].co.y) > 1e-4 and all(abs(v.co.z - (F1 + 4.60)) < 1e-4 for v in e.verts)]
        bmesh.ops.bevel(m, geom=es, offset=bm_r, segments=10, affect='EDGES', profile=0.5, clamp_overlap=True); m.to_mesh(o.data); m.free()
    a2 = box('ArchCut', -2.55, 2.55, -1, 1, F1 - 1, F1 + 4.20, 'Glow')   # wide enough to hide the pod's own DoorGlow
    m = bmesh.new(); m.from_mesh(a2.data)
    es = [e for e in m.edges if abs(e.verts[0].co.y - e.verts[1].co.y) > 1e-4 and all(abs(v.co.z - (F1 + 4.20)) < 1e-4 for v in e.verts)]
    bmesh.ops.bevel(m, geom=es, offset=1.55, segments=10, affect='EDGES', profile=0.5, clamp_overlap=True); m.to_mesh(a2.data); m.free()
    parts.append(cut(arch, a2))
    parts.append(box('AwningGlow', -3.06, 3.06, -1.26, -0.99, F1 + 4.37, F1 + 4.395, 'Glow'))   # under the pod's own awning strip
    for sx in (-1, 1): parts.append(box('PillarGlow', sx * 3.05 - 0.09, sx * 3.05 + 0.09, -0.53, -0.43, 0.56, F1 + 4.24, 'Glow'))


WIN = [('F', -6.4, 2.25, 4.4, 2.4), ('F', 6.4, 2.25, 4.4, 2.4), ('F', -6.4, 6.4, 4.4, 2.4), ('F', 0.0, 6.4, 5.6, 2.4), ('F', 6.4, 6.4, 4.4, 2.4),
       ('B', -5.0, 2.25, 4.6, 2.4), ('B', 5.0, 6.4, 4.6, 2.4), ('B', -5.0, 6.4, 4.6, 2.4)]   # big windows: rivals can see in to steal
for _f in 'LR':
    for _y in (3.6, 8.0, 12.4): WIN += [(_f, _y, 2.25, 3.4, 2.4), (_f, _y, 6.4, 3.4, 2.4)]   # same list as lab_pod.py
if GLASS:   # same bays as lab_pod.py --glass
    SX, SY = W / 2 - R, D - R
    BAYS = {'F1': [-SX, -SX / 2 - 1.7, -3.4, 3.4, SX / 2 + 1.7, SX], 'F2': [-SX + k * SX * 2 / 5 for k in range(6)],
            'B': [-SX + k * SX * 2 / 5 for k in range(6)], 'S': [R + k * (SY - R) / 4 for k in range(5)]}
    WIN = []
    def _bays(face, edges, z, h, skip=()):
        for a0, a1 in zip(edges, edges[1:]):
            if (a0, a1) not in skip: WIN.append((face, (a0 + a1) / 2, z, a1 - a0 - 0.62, h))
    _bays('F', BAYS['F1'], 2.25, 3.2, skip=((-3.4, 3.4),)); _bays('F', BAYS['F2'], 6.575, 3.05)
    for _z, _h in ((2.25, 3.2), (6.575, 3.05)):
        _bays('B', BAYS['B'], _z, _h)
        for _f in 'LR': _bays(_f, BAYS['S'], _z, _h, skip=((BAYS['S'][2], BAYS['S'][3]),) if _f == 'R' and _z > 5 else ())   # the upstairs door is there
DOOR2 = (W / 2 - 1.2, W / 2 + 1.2, 9.6 - 1.66, 9.6 + 1.66, F2 + 0.05, F2 + 3.5)   # upstairs door with its frame (lab_pod.py DY, DW, DH)


def pill(cx, cy, cz, w, h, depth, axis, material='Rug'):
    """Pill cutter through a wall: axis 'Y' (front/back walls) or 'X' (side walls)."""
    if axis == 'Y': x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - depth / 2, cy + depth / 2
    else: x0, x1, y0, y1 = cx - depth / 2, cx + depth / 2, cy - w / 2, cy + w / 2
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), cz + v.co.z * h))
    ax = 1 if axis == 'Y' else 0
    es = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co)[ax]) > 1e-4]
    bmesh.ops.bevel(bm, geom=es, offset=0.16 if GLASS else min(w, h) / 2 * 0.98, segments=4 if GLASS else 10, affect='EDGES', profile=0.5, clamp_overlap=True)
    return obj('pill', bm, material)


def skin(parts):
    """Themed outer skin over the pod's walls, windows + door cut out, so the whole building changes colour."""
    sk = shell_band('Skin', 0.45, H, 0.09, 'Skin')   # pod corners bulge ~6 cm past a true R arc
    cutters = []
    for face, a, z, w, h in WIN:
        if face in 'FB': cutters.append(pill(a, 0.0 if face == 'F' else D, z, w + 0.40, h + 0.40, 2.0, 'Y'))
        else: cutters.append(pill(-W / 2 if face == 'L' else W / 2, a, z, w + 0.40, h + 0.40, 2.0, 'X'))
    door = box('door', -2.65, 2.65, -1, 1, 0, F1 + 4.3, 'Rug')
    cutters.append(door)
    if GLASS: cutters.append(box('door2', *DOOR2, 'Rug'))
    for o in bpy.data.objects: o.select_set(o in cutters)
    bpy.context.view_layer.objects.active = cutters[0]; bpy.ops.object.join()
    parts.append(cut(sk, bpy.context.active_object))


NRM = {'F': (0, -1), 'B': (0, 1), 'L': (-1, 0), 'R': (1, 0)}


def accents(parts, pedestal):
    """Cover every per-lab Accent piece of the pod (window lips, side pipes, sign face) so no lab colour shows through."""
    for face, a, z, w, h in WIN:
        nx, ny = NRM[face]; off = 0.10
        x, y = (a, 0.0 if face == 'F' else D) if face in 'FB' else (-W / 2 if face == 'L' else W / 2, a)
        x, y, ax = x + nx * off, y + ny * off, ('Y' if face in 'FB' else 'X')
        lip = pill(x, y, z, w + 0.18, h + 0.18, 0.11, ax, 'Band')
        parts.append(cut(lip, pill(x, y, z, w - 0.06, h - 0.06, 1.0, ax, 'Band')))
    for sx in ((-1, 1) if not GLASS else ()):   # the glass pod has no side pipes
        for py in (5.8, 10.2):
            bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.135, depth=8.44, location=(sx * (W / 2 + 0.22), py, 4.5))
            pp = bpy.context.active_object; pp.name = 'PipeSleeve'; pp.data.materials.append(MATS['Band']); parts.append(pp)
    parts.append(box('SignFace', -4.18, 4.18, -0.44, -0.29, H + 0.03, H + 1.37, 'Band', 0.35))
    parts.append(box('SignGlow', -4.25, 4.25, -0.47, -0.43, H + 1.40, H + 1.47, 'Glow'))
    parts.append(box('SignGlowB', -4.25, 4.25, -0.47, -0.43, H - 0.07, H, 'Glow'))
    # entry lane in front of the door (5 SM_LaneTile, 2 m each, Blender y -10..0): themed floor, arrows, edge glow
    parts.append(box('LaneFloor', -1.31, 1.31, -10.0, 0.0, 0.076, 0.082, 'Rug'))
    for sx in (-1, 1): parts.append(box('LaneEdge', sx * 1.41 - 0.05, sx * 1.41 + 0.05, -10.0, 0.0, 0.16, 0.168, 'Glow'))
    for k in range(5):
        yc = -9.0 + 2.0 * k
        for sx in (-1, 1):   # chevron pointing +Y (into the lab), same shape as the tile's own arrow
            ar = box('Arrow', -0.07, 0.07, -0.45, 0.45, 0.082, 0.092, 'Glow')
            m = bmesh.new(); m.from_mesh(ar.data)
            bmesh.ops.rotate(m, verts=m.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(sx * math.radians(50), 3, 'Z'))
            bmesh.ops.translate(m, verts=m.verts, vec=(sx * 0.33, yc, 0)); m.to_mesh(ar.data); m.free(); parts.append(ar)
    if pedestal:   # raises the roof crown clear of the front sign (crown sits on top at RF + 2.2)
        parts.append(box('Pedestal', -3.6, 3.6, 1.0, 3.5, H - 0.5, RF + 2.2, 'Skin', 0.3))
        parts.append(box('PedGlow', -3.7, 3.7, 0.9, 3.6, RF + 2.1, RF + 2.2, 'Glow', 0.35))


def spiral(parts):
    z = F1 + RUG; pts = []
    for i in range(400):
        t = i / 399; a = t * 3.5 * 2 * math.pi; r = 0.5 + 6.0 * t
        pts.append((CX + r * math.cos(a), CY + 0.78 * r * math.sin(a)))
    parts.append(strip('Spiral', pts, 0.24, z, z + 0.012, 'Glow'))
    parts.append(disc('Eye', CX, CY, 0.45, z, z + 0.012, 'Glow'))


def bloodmoon(parts):
    z = F1 + RUG
    parts.append(ring_xy('MoonRing', CX, CY, 5.6, 0.30, z, z + 0.012, 'Glow'))
    parts.append(ring_xy('MoonRing2', CX, CY, 4.9, 0.10, z, z + 0.012, 'Glow'))
    parts.append(disc('Moon', CX, CY, 1.6, z, z + 0.008, 'Band'))
    rnd = random.Random(7)
    for k in range(10):   # jagged cracks running out of the ring
        a = 2 * math.pi * k / 10 + 0.2; r = 5.8; pts = [(CX + r * math.cos(a), CY + 0.8 * r * math.sin(a))]
        for s in range(4):
            r += rnd.uniform(0.5, 0.9); a += rnd.uniform(-0.12, 0.12)
            pts.append((CX + r * math.cos(a), CY + 0.8 * r * math.sin(a)))
        pts = [(max(-9.3, min(9.3, x)), max(0.8, min(15.2, y))) for x, y in pts]
        parts.append(strip('Crack', pts, 0.12, z, z + 0.012, 'Glow'))


def dragon(parts):
    z = F1 + RUG; rnd = random.Random(11)
    def crack(x, y, a, n, w):
        pts = [(x, y)]
        for s in range(n):
            a += rnd.uniform(-0.6, 0.6); L = rnd.uniform(0.5, 1.1); x += L * math.cos(a); y += L * math.sin(a)
            if not (-9.2 < x < 9.2 and 0.9 < y < 15.1): break
            pts.append((x, y))
            if rnd.random() < 0.25 and w > 0.07: crack(x, y, a + rnd.choice((-1, 1)) * 0.9, n - s - 1, w * 0.6)
        if len(pts) > 1: parts.append(strip('Lava', pts, w, z, z + 0.012, 'Glow'))
    for k in range(9):
        crack(-6.5 + 6.5 * (k % 3) + rnd.uniform(-1.5, 1.5), 3.0 + 4.8 * (k // 3) + rnd.uniform(-1, 1), rnd.uniform(0, 2 * math.pi), 6, rnd.uniform(0.12, 0.2))
    for k in range(14):   # basalt tiles: darker raised slabs
        x, y = rnd.uniform(-8.5, 8.5), rnd.uniform(1.2, 14.8); s = rnd.uniform(0.5, 0.9)
        parts.append(disc('Slab', x, y, s, z, z + 0.006, 'Skin', n=6, wobble=0.15, rnd=rnd))


def toxic(parts):
    z = F1 + RUG; rnd = random.Random(5)
    # hazard stripes just inside the rug border (yellow blocks on the dark rug)
    x0, x1, y0, y1 = -W / 2 + T + 0.55, W / 2 - T - 0.55, T + 0.55, D - T - 0.55
    for x in [x0 + 0.8 * i for i in range(int((x1 - x0) / 0.8))]:
        for y in (y0, y1 - 0.35):
            if y < 1 and abs(x) < 2.6: continue
            parts.append(box('Haz', x, x + 0.4, y, y + 0.35, z, z + 0.012, 'Stripe'))
    for y in [y0 + 0.8 * i for i in range(int((y1 - y0) / 0.8))]:
        for x in (x0, x1 - 0.35):
            if x > 6.9 and y > 9.5: continue   # stairs
            parts.append(box('Haz', x, x + 0.35, y, y + 0.4, z, z + 0.012, 'Stripe'))
    spots = [(-3.0, 2.6), (3.2, 6.0), (-3.4, 10.2), (2.8, 12.6), (0.0, 8.0), (-8.6, 9.0), (8.6, 3.4)]
    for x, y in spots:   # glowing goo puddles, each with a few droplets
        parts.append(disc('Goo', x, y, rnd.uniform(0.55, 0.9), z, z + 0.014, 'Glow', n=20, wobble=0.25, rnd=rnd))
        for _ in range(3):
            a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(1.0, 1.5)
            parts.append(disc('Drop', x + d * math.cos(a), y + d * math.sin(a), rnd.uniform(0.1, 0.2), z, z + 0.014, 'Glow', n=10))


THEMES = {'Spiral': spiral, 'BloodMoon': bloodmoon, 'DragonForge': dragon, 'Toxic': toxic}


def build(name, fn):
    reset(); parts = []
    common(parts); skin(parts); accents(parts, name != 'DragonForge'); fn(parts)
    for o in bpy.data.objects: o.select_set(o.type == 'MESH')
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join()
    k = bpy.context.active_object; k.name = 'SM_Look_' + name
    bm = bmesh.new(); bm.from_mesh(k.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); uv = bm.loops.layers.uv.verify()
    outer = {i for i, m in enumerate(k.data.materials) if m.name.split('.')[0] in ('Skin', 'Band', 'Glow')}
    nflip = 0
    for f in bm.faces:   # recalc flips open bands' corners inward (invisible from outside): outside wall faces must face out
        n, c = f.normal, f.calc_center_median()
        if f.material_index not in outer or abs(n.z) > 0.3: continue
        q = Vector((max(-(W / 2 - R), min(W / 2 - R, c.x)), max(R, min(D - R, c.y)), c.z)); d = c - q
        if R - 0.3 < d.length < R + 0.6 and n.dot(d.normalized()) < -0.3: f.normal_flip(); nflip += 1
    print('FLIPPED', name, nflip)
    for f in bm.faces:
        n = f.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for l in f.loops:
            c = l.vert.co; l[uv].uv = (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
    bm.to_mesh(k.data); bm.free()
    tr = k.modifiers.new('tri', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='tri')
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, f'SM_Look_{name}.fbx'), use_selection=True, apply_unit_scale=True,
                             bake_space_transform=False, mesh_smooth_type='FACE', add_leaf_bones=False)
    print('LOOK', name, 'tris', len(k.data.polygons), 'mats', [m.name for m in k.data.materials])
    # top-down preview
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.color_type = 'MATERIAL'
    sc.render.resolution_x, sc.render.resolution_y = 512, 420
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = 22; cam.location = (0, 8, 3.9); cam.rotation_euler = (0, 0, 0)
    sc.render.filepath = os.path.join(OUT, f'look_{name}_top.png'); bpy.ops.render.render(write_still=True)


only = ARGS[1:]
for n, f in THEMES.items():
    if not only or n in only: build(n, f)
