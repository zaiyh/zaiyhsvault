"""Monster Lab base ("lab pod"), built headless. Metres (FBX -> UE x100 cm).
blender.exe -b -P lab_pod.py -- <out_dir>
Origin = centre of the FRONT face at ground level. +Y runs into the lab, so the door faces -Y (the carpet).
Footprint 20.48 wide x 16.0 deep. Floor 1 top z=0.30, floor 2 top z=4.30, roof top z=8.50.
Material slots: Shell, Interior, Trim, Accent (per-lab colour in UE), Glow, Lamp, Glass, Hazard, Floor.
UVs are planar per face in metres (1 UV = 1 m) so UE detail textures tile at real size.
"""
import bpy, bmesh, sys, os, math
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = ARGS[0] if ARGS else os.path.dirname(__file__)
GLASS = '--glass' in ARGS   # zaiyh 2026-12-21: lab almost all windows, pillars between, so people can see in
os.makedirs(OUT, exist_ok=True)
W = 20.48; D = 16.0; T = 0.40; R = 1.6          # outer width/depth, wall thickness, corner radius
H = 9.0                                            # wall top (parapet top)
F1, F2, RF = 0.30, 4.30, 8.50                      # floor-1 top, floor-2 top, roof top
HOLE = (7.0, 9.84, 9.6, 15.6)                     # stair hole x0,x1,y0,y1 on floor 2 (back-right), pill-window lab only
# Glass lab (zaiyh 2026-12-22): no inside stairs; open steps outside on the right (+x) up to a landing and a floor-2 door.
DY, DW, DH = 9.6, 2.6, 3.1                        # side door: centre along y, opening width, height above floor 2
ST_X0, ST_X1 = W / 2 + 0.02, W / 2 + 3.0          # stairs/landing span in x
ST_Y0, ST_Y1, ST_Y2 = 0.9, 7.9, 11.3              # first step, top of the flight = landing start, landing end

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

MATS = {}
def mat(name, rgb, emit=0.0):
    m = bpy.data.materials.new(name); m.diffuse_color = (*rgb, 1)
    m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    if emit: b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m; return m
mat('Shell', (0.86, 0.88, 0.90)); mat('Trim', (0.16, 0.18, 0.21)); mat('Accent', (0.10, 0.75, 0.30))
mat('Glow', (0.2, 1.0, 0.55), 4.0); mat('Floor', (0.30, 0.32, 0.35))
mat('Interior', (0.55, 0.60, 0.66)); mat('Lamp', (1.0, 0.95, 0.85), 2.0); mat('Glass', (0.10, 0.22, 0.30)); mat('Hazard', (0.95, 0.75, 0.05))

def obj_from_bm(name, bm, material):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    me.materials.append(MATS[material]); return o

def box(name, x0, x1, y0, y1, z0, z1, material, round_axis=None, r=0.0, seg=9, round_edges=None):
    """Axis-aligned box; optionally round the 4 edges parallel to round_axis ('X','Y','Z') with radius r."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0)))
    if round_axis and r > 0:
        ax = 'XYZ'.index(round_axis)
        es = [e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co)[ax]) > 1e-4]
        if round_edges == 'top':   # only the upper two edges (arch top)
            zmax = max(v.co.z for v in bm.verts); es = [e for e in es if all(abs(v.co.z - zmax) < 1e-4 for v in e.verts)]
        bmesh.ops.bevel(bm, geom=es, offset=r, segments=seg, affect='EDGES', profile=0.5, clamp_overlap=True)
    return obj_from_bm(name, bm, material)

def boolean(target, cutter, op='DIFFERENCE', keep=False):
    m = target.modifiers.new('b', 'BOOLEAN'); m.object = cutter; m.operation = op; m.solver = 'EXACT'
    bpy.context.view_layer.objects.active = target; bpy.ops.object.modifier_apply(modifier=m.name)
    if not keep: bpy.data.objects.remove(cutter, do_unlink=True)

def ring(name, z0, z1, grow, material):
    """Band hugging the outside of the shell."""
    o = box(name, -W / 2 - grow, W / 2 + grow, -grow, D + grow, z0, z1, material, 'Z', R + grow)
    boolean(o, box('c', -W / 2 + 0.05, W / 2 - 0.05, 0.05, D - 0.05, z0 - 1, z1 + 1, material, 'Z', R))
    return o

def stadium(name, cx, cy, cz, w, h, depth, axis, material):
    """Pill-shaped solid (glass lab: rectangle with small rounded corners): w wide, h tall, 'depth' through the wall."""
    r = 0.16 if GLASS else min(w, h) / 2 * 0.98
    if axis == 'Y': return box(name, cx - w / 2, cx + w / 2, cy - depth / 2, cy + depth / 2, cz - h / 2, cz + h / 2, material, 'Y', r)
    return box(name, cx - depth / 2, cx + depth / 2, cy - w / 2, cy + w / 2, cz - h / 2, cz + h / 2, material, 'X', r)

# ---- windows: (face, along, z_centre, w, h) ; face F=front(y=0) B=back(y=D) L=x-  R=x+
WIN = [('F', -6.4, 2.25, 4.4, 2.4), ('F', 6.4, 2.25, 4.4, 2.4), ('F', -6.4, 6.4, 4.4, 2.4), ('F', 0.0, 6.4, 5.6, 2.4), ('F', 6.4, 6.4, 4.4, 2.4),
       ('B', -5.0, 2.25, 4.6, 2.4), ('B', 5.0, 6.4, 4.6, 2.4), ('B', -5.0, 6.4, 4.6, 2.4)]   # big windows: rivals can see in to steal
for f in 'LR':
    for y in (3.6, 8.0, 12.4):
        WIN.append((f, y, 2.25, 3.4, 2.4)); WIN.append((f, y, 6.4, 3.4, 2.4))
# glass lab: full-height panes in bays between pillars, both floors (floor 1 z 0.65-3.85, floor 2 z 5.05-8.10)
SX, SY = W / 2 - R, D - R                          # straight wall runs: x -8.64..8.64, y 1.6..14.4
BAYS = {'F1': [-SX, -SX / 2 - 1.7, -3.4, 3.4, SX / 2 + 1.7, SX], 'F2': [-SX + k * SX * 2 / 5 for k in range(6)],
        'B': [-SX + k * SX * 2 / 5 for k in range(6)], 'S': [R + k * (SY - R) / 4 for k in range(5)]}
if GLASS:
    WIN = []
    def bays(face, edges, z, h, skip=()):
        for a0, a1 in zip(edges, edges[1:]):
            if (a0, a1) in skip: continue
            WIN.append((face, (a0 + a1) / 2, z, a1 - a0 - 0.62, h))
    bays('F', BAYS['F1'], 2.25, 3.2, skip=((-3.4, 3.4),))       # the door bay stays solid
    bays('F', BAYS['F2'], 6.575, 3.05)
    for z, h in ((2.25, 3.2), (6.575, 3.05)):
        bays('B', BAYS['B'], z, h)
        for f in 'LR':
            bays(f, BAYS['S'], z, h, skip=((BAYS['S'][2], BAYS['S'][3]),) if f == 'R' and z > 5 else ())   # the side door's bay
def win_pos(face, a):
    if face == 'F': return (a, 0.0, 'Y')
    if face == 'B': return (a, D, 'Y')
    return ((-W / 2 if face == 'L' else W / 2), a, 'X')
NRM = {'F': (0, -1), 'B': (0, 1), 'L': (-1, 0), 'R': (1, 0)}
def at(face, a, off):
    """Point on the face's wall plane pushed 'off' metres outward (negative = into the wall)."""
    x, y, ax = win_pos(face, a); nx, ny = NRM[face]; return x + nx * off, y + ny * off, ax

# ---- shell
shell = box('Shell', -W / 2, W / 2, 0, D, 0, H, 'Shell', 'Z', R)
boolean(shell, box('c', -W / 2 + T, W / 2 - T, T, D - T, F1, H + 1, 'Shell', 'Z', R - T))
boolean(shell, box('door', -2.1, 2.1, -1, 1, F1, F1 + 3.7, 'Shell', 'Y', 1.2, round_edges='top'))
for face, a, z, w, h in WIN:
    x, y, ax = win_pos(face, a); boolean(shell, stadium('w', x, y, z, w, h, 2.0, ax, 'Shell'))
if GLASS: boolean(shell, box('door2', W / 2 - 1, W / 2 + 1, DY - DW / 2, DY + DW / 2, F2, F2 + DH, 'Shell', 'X', 0.5, round_edges='top'))

parts = [shell]
# window assembly: outer frame with a stepped inner lip, reveal lining the wall cut, tinted glass, sill, inner trim
for i, (face, a, z, w, h) in enumerate(WIN):
    x, y, ax = at(face, a, 0.06)
    fr = stadium(f'Frame{i}', x, y, z, w + 0.44, h + 0.44, 0.14, ax, 'Trim')
    boolean(fr, stadium('h', x, y, z, w + 0.10, h + 0.10, 1.0, ax, 'Trim')); parts.append(fr)
    x, y, ax = at(face, a, 0.10)
    lip = stadium(f'Lip{i}', x, y, z, w + 0.12, h + 0.12, 0.08, ax, 'Accent')
    boolean(lip, stadium('h', x, y, z, w - 0.02, h - 0.02, 1.0, ax, 'Accent')); parts.append(lip)
    x, y, ax = at(face, a, -T / 2)
    rv = stadium(f'Reveal{i}', x, y, z, w + 0.02, h + 0.02, T + 0.02, ax, 'Trim')
    boolean(rv, stadium('h', x, y, z, w - 0.10, h - 0.10, 1.0, ax, 'Trim')); parts.append(rv)
    parts.append(stadium(f'Glass{i}', x, y, z, w - 0.08, h - 0.08, 0.04, ax, 'Glass'))
    x, y, ax = at(face, a, -T - 0.03)
    inn = stadium(f'Inner{i}', x, y, z, w + 0.24, h + 0.24, 0.06, ax, 'Trim')
    boolean(inn, stadium('h', x, y, z, w - 0.06, h - 0.06, 1.0, ax, 'Trim')); parts.append(inn)
    sx, sy, ax = at(face, a, 0.12); sw = w * 0.42
    if ax == 'Y': parts.append(box(f'Sill{i}', sx - sw, sx + sw, sy - 0.12, sy + 0.12, z - h / 2 - 0.30, z - h / 2 - 0.20, 'Trim', 'Y', 0.04))
    else: parts.append(box(f'Sill{i}', sx - 0.12, sx + 0.12, sy - sw, sy + sw, z - h / 2 - 0.30, z - h / 2 - 0.20, 'Trim', 'X', 0.04))
# door frame: chunky arch surround
df = box('DoorFrame', -2.6, 2.6, -0.22, 0.30, F1, F1 + 4.25, 'Trim', 'Y', 1.6, round_edges='top')
boolean(df, box('c', -2.1, 2.1, -1, 1, F1 - 0.5, F1 + 3.7, 'Trim', 'Y', 1.2, round_edges='top')); parts.append(df)
dg = box('DoorGlow', -2.75, 2.75, -0.26, -0.18, F1, F1 + 4.40, 'Glow', 'Y', 1.75, round_edges='top')
boolean(dg, box('c', -2.6, 2.6, -1, 1, F1 - 0.5, F1 + 4.25, 'Glow', 'Y', 1.6, round_edges='top')); parts.append(dg)
dr = box('DoorReveal', -2.12, 2.12, -0.02, T + 0.02, F1, F1 + 3.72, 'Trim', 'Y', 1.22, round_edges='top')
boolean(dr, box('c', -2.0, 2.0, -1, 1, F1 - 0.5, F1 + 3.6, 'Trim', 'Y', 1.1, round_edges='top')); parts.append(dr)
for k in range(9):                                   # hazard threshold plate
    x = -1.9 + k * 0.45
    parts.append(box(f'Thr{k}', x, x + 0.22, -0.55, T, F1, F1 + 0.03, 'Hazard'))
parts.append(box('ThrPlate', -2.0, 2.0, -0.6, T + 0.05, F1 - 0.01, F1 + 0.015, 'Trim'))
aw = box('Awning', -3.2, 3.2, -1.3, 0.05, F1 + 4.45, F1 + 4.70, 'Trim', 'Y', 0.12)    # canopy over the door
parts.append(aw); parts.append(box('AwningGlow', -3.0, 3.0, -1.2, -1.05, F1 + 4.40, F1 + 4.46, 'Glow'))
for sx in (-1, 1):                                   # side pillars with light strips
    parts.append(box(f'Pillar{sx}', sx * 3.05 - 0.3, sx * 3.05 + 0.3, -0.45, 0.02, 0.0, F1 + 4.45, 'Trim', 'Z', 0.12))
    parts.append(box(f'PillarGlow{sx}', sx * 3.05 - 0.06, sx * 3.05 + 0.06, -0.48, -0.44, 0.6, F1 + 4.2, 'Glow'))
# glass lab: a pillar with a light strip at every bay edge (except the door pillars that already exist)
if GLASS:
    def pillar(face, a):
        x, y, ax = win_pos(face, a); nx, ny = NRM[face]; o0, o1 = -0.02, 0.34
        if ax == 'Y':
            ya, yb = sorted((y + ny * o0, y + ny * o1))
            parts.append(box('GPillar', x - 0.26, x + 0.26, ya, yb, 0.0, H + 0.05, 'Trim', 'Z', 0.08))
            g0 = y + ny * (o1 + 0.005); parts.append(box('GPillarGlow', x - 0.06, x + 0.06, min(g0, g0 + ny * 0.04), max(g0, g0 + ny * 0.04), 0.7, H - 0.5, 'Glow'))
        else:
            xa, xb = sorted((x + nx * o0, x + nx * o1))
            parts.append(box('GPillar', xa, xb, y - 0.26, y + 0.26, 0.0, H + 0.05, 'Trim', 'Z', 0.08))
            g0 = x + nx * (o1 + 0.005); parts.append(box('GPillarGlow', min(g0, g0 + nx * 0.04), max(g0, g0 + nx * 0.04), y - 0.06, y + 0.06, 0.7, H - 0.5, 'Glow'))
    for a in BAYS['F2']: pillar('F', a)
    for a in BAYS['B']: pillar('B', a)
    for f in 'LR':
        for a in BAYS['S']: pillar(f, a)
# vertical pipe runs with brackets on both side walls (pill-window lab only)
for sx in ((-1, 1) if not GLASS else ()):
    for py in (5.8, 10.2):
        px = sx * (W / 2 + 0.22)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.11, depth=8.4, location=(px, py, 4.5))
        pp = bpy.context.active_object; pp.name = 'Pipe'; pp.data.materials.append(MATS['Accent']); parts.append(pp)
        for bz in (1.2, 4.5, 7.8):
            parts.append(box('Bracket', min(sx * W / 2, px) - 0.02, max(sx * W / 2, px) + 0.02, py - 0.08, py + 0.08, bz - 0.06, bz + 0.06, 'Trim'))
# bands: base plinth, mid accent band, roof glow line, parapet cap
parts.append(ring('BasePlinth', 0.0, 0.45, 0.10, 'Trim'))
mid = ring('MidBand', 3.95, 4.55, 0.06, 'Accent')
for face, a, z, w, h in (WIN if not GLASS else ()):   # glass panes stop below the band
    x, y, ax = win_pos(face, a); boolean(mid, stadium('w', x, y, z, w + 0.4, h + 0.4, 2.0, ax, 'Accent'))
if GLASS: boolean(mid, box('d2', W / 2 - 1, W / 2 + 1, DY - DW / 2 - 0.3, DY + DW / 2 + 0.3, 3, 6, 'Accent'))
parts.append(mid)
parts.append(ring('RoofGlow', 8.62, 8.72, 0.04, 'Glow'))
cap = box('ParapetCap', -W / 2 - 0.12, W / 2 + 0.12, -0.12, D + 0.12, H, H + 0.18, 'Trim', 'Z', R + 0.12)
boolean(cap, box('c', -W / 2 + T + 0.05, W / 2 - T - 0.05, T + 0.05, D - T - 0.05, H - 1, H + 1, 'Trim', 'Z', R - T)); parts.append(cap)
# a door cut through the base plinth too
boolean(parts[-4], box('d', -2.1, 2.1, -1, 1, -0.1, F1 + 3.7, 'Trim'))

# ---- floors
parts.append(box('Floor1', -W / 2 + 0.2, W / 2 - 0.2, 0.2, D - 0.2, 0.0, F1, 'Floor', 'Z', R - 0.2))
f2 = box('Floor2', -W / 2 + 0.2, W / 2 - 0.2, 0.2, D - 0.2, F2 - 0.30, F2, 'Floor', 'Z', R - 0.2)
if not GLASS: boolean(f2, box('hole', HOLE[0], HOLE[1] + 1, HOLE[2], HOLE[3] + 1, F2 - 1, F2 + 1, 'Floor')); parts.append(f2)
parts.append(box('Roof', -W / 2 + 0.2, W / 2 - 0.2, 0.2, D - 0.2, RF - 0.30, RF, 'Trim', 'Z', R - 0.2))
# runner carpet from the door to the back wall
parts.append(box('Runner', -1.0, 1.0, 0.3, D - 1.2, F1, F1 + 0.02, 'Floor'))          # dark runner
for sx in (-1, 1): parts.append(box('RunnerEdge', sx * 1.0 - 0.06, sx * 1.0 + 0.06, 0.3, D - 1.2, F1, F1 + 0.025, 'Accent'))
# ceiling light panels (glow) under floor 2 and under the roof
for zc in (F2 - 0.32, RF - 0.32):
    for x in (-5.5, 0.0, 5.5):
        for y in (3.5, 8.0, 12.5):
            if zc < 5 and x == 5.5 and y == 12.5 and not GLASS: continue
            parts.append(box('LampHousing', x - 0.85, x + 0.85, y - 0.22, y + 0.22, zc - 0.06, zc, 'Trim', 'Z', 0.08))
            parts.append(box('Lamp', x - 0.75, x + 0.75, y - 0.12, y + 0.12, zc - 0.08, zc - 0.06, 'Lamp'))

# ---- stairs: rise from the back wall (z=F1) toward the front (z=F2) inside the hole strip
if not GLASS:
    n = 16; x0, x1 = HOLE[0] + 0.25, HOLE[1]; ys, ye = HOLE[3], HOLE[2]
    run = (ys - ye) / n; rise = (F2 - F1) / n
    for k in range(n):
        yb = ys - (k + 1) * run
        parts.append(box(f'Step{k}', x0, x1, yb, yb + run + 0.02, F1, F1 + (k + 1) * rise, 'Trim' if k % 2 else 'Floor'))
    # railing along the hole's inner edge on floor 2 and along the stairs' open side
    parts.append(box('Rail', HOLE[0], HOLE[0] + 0.15, HOLE[2], HOLE[3], F2, F2 + 1.05, 'Trim'))
    parts.append(box('RailGlow', HOLE[0] - 0.02, HOLE[0] + 0.17, HOLE[2], HOLE[3], F2 + 1.05, F2 + 1.12, 'Glow'))
else:
    def slab(name, y0, z0, y1, z1, x0, x1, lo, hi, material):
        """Sloped beam from (y0, z0) to (y1, z1), z offsets lo..hi, between x0 and x1."""
        bm = bmesh.new(); q = [bm.verts.new(c) for x in (x0, x1) for c in ((x, y0, z0 + lo), (x, y1, z1 + lo), (x, y1, z1 + hi), (x, y0, z0 + hi))]
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): bm.faces.new([q[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj_from_bm(name, bm, material)
    n = 16; run = (ST_Y1 - ST_Y0) / n; rise = F2 / n
    for k in range(n):                                     # open steps, a light strip on every nose
        y, z = ST_Y0 + k * run, (k + 1) * rise
        parts.append(box(f'Step{k}', ST_X0, ST_X1, y, y + run + 0.10, z - 0.14, z, 'Floor'))
        parts.append(box(f'StepNose{k}', ST_X0 + 0.34, ST_X1 - 0.12, y - 0.03, y + 0.03, z - 0.09, z - 0.02, 'Glow'))
    parts.append(box('Landing', ST_X0 - 0.30, ST_X1, ST_Y1, ST_Y2, F2 - 0.30, F2, 'Floor'))
    parts.append(box('LandingEdge', ST_X0, ST_X1 + 0.06, ST_Y1 - 0.02, ST_Y2 + 0.06, F2 - 0.46, F2 - 0.30, 'Accent'))
    parts.append(box('LandingMat', ST_X0 + 0.35, ST_X0 + 1.6, DY - 1.1, DY + 1.1, F2, F2 + 0.02, 'Hazard'))
    for x in (ST_X0 + 0.34, ST_X1 - 0.12):                 # stringers under both ends of the steps
        parts.append(slab('Stringer', ST_Y0, rise, ST_Y1, F2, x, x + 0.12, -0.52, -0.12, 'Trim'))
    for y in (ST_Y1 + 0.2, ST_Y2 - 0.25):                  # landing legs
        parts.append(box('Leg', ST_X1 - 0.36, ST_X1 - 0.02, y - 0.17, y + 0.17, 0.0, F2 - 0.30, 'Trim', 'Z', 0.08))
        parts.append(box('LegGlow', ST_X1 - 0.03, ST_X1 + 0.01, y - 0.05, y + 0.05, 0.5, F2 - 0.6, 'Glow'))
    # outer railing: posts, a glass panel, a lit handrail; the landing also closes at the back
    rx0, rx1 = ST_X1 - 0.12, ST_X1
    for k in range(0, n + 1, 4): parts.append(box('Post', rx0, rx1, ST_Y0 + k * run, ST_Y0 + k * run + 0.12, k * rise, k * rise + 1.25, 'Trim'))
    parts.append(slab('RailGlass', ST_Y0, rise, ST_Y1, F2, rx0 + 0.04, rx1 - 0.04, 0.10, 0.95, 'Glass'))
    parts.append(slab('HandRail', ST_Y0, rise, ST_Y1, F2, rx0 - 0.02, rx1 + 0.02, 1.00, 1.10, 'Trim'))
    parts.append(slab('HandGlow', ST_Y0, rise, ST_Y1, F2, rx0 + 0.02, rx1 - 0.02, 1.10, 1.15, 'Glow'))
    for b in ((rx0, rx1, ST_Y1, ST_Y2), (ST_X0 + 0.34, ST_X1, ST_Y2 - 0.12, ST_Y2)):
        lx = b[1] - b[0] > 1
        parts.append(box('LRailGlass', b[0] + (0 if lx else .04), b[1] - (0 if lx else .04), b[2] + (.04 if lx else 0), b[3] - (.04 if lx else 0), F2 + 0.10, F2 + 0.95, 'Glass'))
        parts.append(box('LHandRail', b[0] - 0.02, b[1] + 0.02, b[2] - 0.02, b[3] + 0.02, F2 + 1.00, F2 + 1.10, 'Trim'))
        parts.append(box('LHandGlow', b[0] + 0.02, b[1] - 0.02, b[2] + 0.02, b[3] - 0.02, F2 + 1.10, F2 + 1.15, 'Glow'))
    for x, y in ((rx0, ST_Y2 - 0.12), (ST_X0 + 0.34, ST_Y2 - 0.12)): parts.append(box('Post', x, x + 0.12, y, y + 0.12, F2, F2 + 1.05, 'Trim'))
    # side door frame, lit like the front door, and a small canopy
    wx = W / 2
    fr = box('Door2Frame', wx - T - 0.05, wx + 0.24, DY - DW / 2 - 0.36, DY + DW / 2 + 0.36, F2, F2 + DH + 0.40, 'Trim', 'X', 0.7, round_edges='top')
    boolean(fr, box('c', wx - 2, wx + 2, DY - DW / 2 + 0.02, DY + DW / 2 - 0.02, F2 - 0.5, F2 + DH - 0.02, 'Trim', 'X', 0.5, round_edges='top')); parts.append(fr)
    gl = box('Door2Glow', wx + 0.22, wx + 0.29, DY - DW / 2 - 0.12, DY + DW / 2 + 0.12, F2, F2 + DH + 0.13, 'Glow', 'X', 0.55, round_edges='top')
    boolean(gl, box('c', wx - 2, wx + 2, DY - DW / 2, DY + DW / 2, F2 - 0.5, F2 + DH, 'Glow', 'X', 0.5, round_edges='top')); parts.append(gl)
    parts.append(box('Canopy2', wx, wx + 1.3, DY - 1.9, DY + 1.9, F2 + DH + 0.45, F2 + DH + 0.62, 'Trim', 'X', 0.05))
    parts.append(box('Canopy2Glow', wx + 1.27, wx + 1.33, DY - 1.75, DY + 1.75, F2 + DH + 0.50, F2 + DH + 0.57, 'Glow'))

# ---- roof dressing: dome, vents, antenna, front sign board
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=2.2, location=(-5.0, 10.0, RF))
dome = bpy.context.active_object; dome.name = 'Dome'
boolean(dome, box('half', -8, -2, 6, 14, RF - 3, RF, 'Shell')); dome.data.materials.append(MATS['Shell']); parts.append(dome)
parts.append(ring_d := box('DomeRing', -7.3, -2.7, 7.7, 12.3, RF, RF + 0.25, 'Glow', 'Z', 2.3))
boolean(ring_d, box('c', -7.15, -2.85, 7.85, 12.15, RF - 1, RF + 1, 'Glow', 'Z', 2.15))
for x, y in ((4.0, 11.5), (6.2, 11.5), (4.0, 5.0)):
    parts.append(box('Vent', x - 0.7, x + 0.7, y - 0.7, y + 0.7, RF, RF + 1.0, 'Trim', 'Z', 0.2))
    parts.append(box('VentTop', x - 0.8, x + 0.8, y - 0.8, y + 0.8, RF + 1.0, RF + 1.15, 'Shell', 'Z', 0.25))
parts.append(box('Antenna', -8.6, -8.45, 13.9, 14.05, RF, RF + 3.2, 'Trim'))
parts.append(box('AntennaTip', -8.65, -8.4, 13.85, 14.1, RF + 3.2, RF + 3.45, 'Glow'))
sign = box('Sign', -4.4, 4.4, -0.35, 0.05, H - 0.2, H + 1.6, 'Trim', 'Y', 0.5)
parts.append(sign)
sg = box('SignFace', -4.15, 4.15, -0.40, -0.30, H + 0.05, H + 1.35, 'Accent', 'Y', 0.35); parts.append(sg)

# ---- join, clean, UV, export
for o in bpy.data.objects: o.select_set(o.type == 'MESH')
bpy.context.view_layer.objects.active = shell
bpy.ops.object.join()
lab = bpy.context.active_object; lab.name = 'SM_LabPod'
bpy.ops.object.material_slot_remove_unused()
for i in reversed(range(len(lab.material_slots))):
    if lab.material_slots[i].material is None: lab.active_material_index = i; bpy.ops.object.material_slot_remove()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0005); bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode='OBJECT')
lab.data.materials.append(MATS['Interior'])
names = [m.name for m in lab.data.materials]; i_shell, i_int = names.index('Shell'), names.index('Interior')
def depth_inside(x, y):            # how far (x,y) is inside the outer rounded footprint
    qx, qy = abs(x) - (W / 2 - R), abs(y - D / 2) - (D / 2 - R)
    out = math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - R
    return -out
n_int = 0
for p in lab.data.polygons:        # inner faces of the shell get the darker interior panel material
    inside = depth_inside(p.center.x, p.center.y) > T * 0.5 and p.center.z < RF - 0.05
    if inside and (p.material_index == i_shell or (p.normal.z < -0.9 and names[p.material_index] in ('Floor', 'Trim'))):
        p.material_index = i_int; n_int += 1      # inner walls + ceilings
bm = bmesh.new(); bm.from_mesh(lab.data); uv = bm.loops.layers.uv.verify()
for f in bm.faces:                 # planar UVs in metres along the dominant axis
    n = f.normal; ax = max(range(3), key=lambda k: abs(n[k]))
    for l in f.loops:
        c = l.vert.co; l[uv].uv = (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
bm.to_mesh(lab.data); bm.free()
tr = lab.modifiers.new('tri', 'TRIANGULATE'); tr.quad_method = 'BEAUTY'; tr.ngon_method = 'BEAUTY'   # UE mis-fills concave boolean n-gons
bpy.ops.object.modifier_apply(modifier='tri')
es = lab.modifiers.new('es', 'EDGE_SPLIT'); es.split_angle = math.radians(30)
bpy.context.view_layer.objects.active = lab; bpy.ops.object.modifier_apply(modifier='es'); bpy.ops.object.shade_smooth()
print('interior faces', n_int)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_LabPod.fbx'), use_selection=True, apply_unit_scale=True,
                         bake_space_transform=False, mesh_smooth_type='FACE', add_leaf_bones=False)
print('LABPOD tris', sum(len(p.vertices) - 2 for p in lab.data.polygons), 'mats', [m.name if m else None for m in lab.data.materials])

# ---- previews (workbench, material colours)
sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.color_type = 'MATERIAL'; sc.display.shading.light = 'STUDIO'
sc.display.shading.show_cavity = True; sc.display.shading.show_shadows = True
sc.render.resolution_x, sc.render.resolution_y = 640, 400
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 7, 0)); g = bpy.context.active_object
gm = bpy.data.materials.new('G'); gm.diffuse_color = (0.35, 0.6, 0.3, 1); g.data.materials.append(gm)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
def look(loc, tgt, lens=24):
    cam.location = loc; cam.data.lens = lens
    cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
views = [((16, -18, 8), (4, 7, 3.5)), ((18, 28, 16), (0, 7, 4)), ((0, -1.0, 2.0), (0, 12, 2.0)), ((6.5, 1.5, 6.0), (0, 10, 4.3))]
for i, (l, t) in enumerate(views):
    look(l, t, 24 if i < 2 else 14); sc.render.filepath = os.path.join(OUT, f'labpod_view{i}.png'); bpy.ops.render.render(write_still=True)
print('LABPOD done', OUT)
