"""End of the conveyor (zaiyh 2026-12-21, playtest 4 at 4:44: "extend the conveyor belt to the wall and add something more
decent than whatever this is"). A small sibling of SM_TheMachine: panelled body, glowing mouth, strip curtain the monsters
slide through, slime tanks, pipes, beacons. Metres, origin = floor centre of the mouth, +X into the wall.
blender -b -P belt_end_mesh.py -- <outdir>"""
import bpy, bmesh, sys, os, math
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
MATS = {n: bpy.data.materials.new(n) for n in ('Shell', 'Trim', 'Accent', 'Glow', 'Hazard', 'Slime', 'Lamp')}
parts = []
def add(bm, m):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        ax = max(range(3), key=lambda k: abs(f.normal[k]))
        for l in f.loops:
            c = l.vert.co; l[uv].uv = (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(MATS[m])
    o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); parts.append(o)
def box(x0, x1, y0, y1, z0, z1, m, bev=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = ((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0))
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=2, profile=0.5, affect='EDGES')
    add(bm, m)
def both(x0, x1, y0, y1, z0, z1, m, bev=0.0):
    box(x0, x1, y0, y1, z0, z1, m, bev); box(x0, x1, -y1, -y0, z0, z1, m, bev)
def arch(hw, h, r, t, x0, x1, m, square=False, z0=0.0, seg=10):
    """Doorway frame: inner half-width hw, inner height h, corner radius r, thickness t; square = square outer outline."""
    pts = [((hw, z0), (hw + t, z0))]
    for side in (1, -1):
        for i in range(seg + 1):
            a = math.pi / 2 * (i if side > 0 else seg - i) / seg; c, s = math.cos(a), math.sin(a)
            d = (r + t) / max(c, s) if square else r + t
            pts.append(((side * (hw - r + r * c), h - r + r * s), (side * (hw - r + d * c), h - r + d * s)))
    pts.append(((-hw, z0), (-hw - t, z0)))
    bm = bmesh.new(); V = [[bm.verts.new((x, *p)) for p in pr for x in (x0, x1)] for pr in pts]   # in-front, in-back, out-front, out-back
    for a, b in zip(V, V[1:]):
        for i, j in ((0, 1), (1, 3), (3, 2), (2, 0)): bm.faces.new((a[i], a[j], b[j], b[i]))
    for e in (V[0], V[-1]): bm.faces.new((e[0], e[1], e[3], e[2]))
    add(bm, m)
def cyl(x, y, z0, z1, r, m, r2=None, seg=20):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=z1 - z0)
    for v in bm.verts: v.co = (v.co.x + x, v.co.y + y, v.co.z + (z0 + z1) / 2)
    add(bm, m)
def tube(path, r, m, seg=12):
    """Pipe in the YZ plane at fixed x."""
    bm = bmesh.new(); rings = []
    for i, (x, y, z) in enumerate(path):
        a, b = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]; ty, tz = b[1] - a[1], b[2] - a[2]; n = math.hypot(ty, tz); ty /= n; tz /= n
        rings.append([bm.verts.new((x + r * math.cos(k * math.tau / seg), y - tz * r * math.sin(k * math.tau / seg), z + ty * r * math.sin(k * math.tau / seg))) for k in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    add(bm, m)
D = 6.2                                                                  # depth: front at world x 13230, back against the wall
arch(4.4, 6.0, 1.2, 0.5, 0, D, 'Shell', square=True)                     # mouth
both(0, D, 4.9, 6.6, 0, 8.6, 'Shell', 0.12); box(0, D, -4.95, 4.95, 6.5, 8.6, 'Shell')
arch(4.4, 6.0, 1.2, 0.34, -0.26, 0.05, 'Glow'); arch(4.74, 6.34, 1.54, 0.3, -0.16, 0.05, 'Trim')
arch(4.15, 5.75, 1.1, 0.2, 2.6, 2.9, 'Glow'); box(5.7, 6.0, -4.4, 4.4, 0, 6.0, 'Trim')   # light + back wall inside
W = 8.8 / 13                                                             # strip curtain
for i in range(13):
    y = -4.4 + W * i; x = 0.62 + 0.07 * (i % 2); edge = i in (0, 12)
    top = 5.3 if edge else 5.98
    box(x, x + 0.06, y + 0.03, y + W - 0.03, 1.1, top, 'Trim'); box(x - 0.01, x + 0.07, y + 0.03, y + W - 0.03, 0.72, 1.1, 'Hazard')
both(-0.9, D, 4.55, 7.25, 0, 0.9, 'Trim', 0.1); both(-0.95, -0.85, 4.8, 7.0, 0.25, 0.65, 'Hazard')
both(-0.07, D - 0.2, 5.2, 6.68, 3.7, 4.5, 'Accent', 0.03)                # coloured band like the main machine
box(-0.55, D, -7.05, 7.05, 8.6, 9.3, 'Trim', 0.14); box(-0.6, -0.5, -6.5, 6.5, 8.86, 9.04, 'Glow')
box(0.9, D, -5.0, 5.0, 9.3, 10.3, 'Shell', 0.14); box(0.7, D, -5.2, 5.2, 10.3, 10.6, 'Trim', 0.08)
for s in (1, -1):
    cyl(3.2, 3.1 * s, 10.6, 12.7, 0.62, 'Trim'); cyl(3.2, 3.1 * s, 12.1, 12.4, 0.7, 'Glow'); cyl(3.2, 3.1 * s, 12.7, 12.95, 0.78, 'Trim')   # chimneys
    x, y = 2.6, 8.55 * s                                                 # slime tank + pipe into the body
    cyl(x, y, 0, 0.75, 1.3, 'Trim'); cyl(x, y, 0.75, 4.7, 1.0, 'Slime', seg=24); cyl(x, y, 4.7, 5.3, 1.3, 'Trim'); cyl(x, y, 5.3, 5.75, 1.15, 'Shell', 0.5)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2; cx, cy = x + 1.08 * math.cos(a), y + 1.08 * math.sin(a); box(cx - 0.1, cx + 0.1, cy - 0.1, cy + 0.1, 0.7, 4.75, 'Trim')
    cyl(x, y, 2.55, 2.8, 1.14, 'Glow', seg=24)
    bend = [(x, y - s * 0.8 * (1 - math.cos(a)), 6.7 + 0.8 * math.sin(a)) for a in (math.pi / 2 * i / 6 for i in range(7))]
    tube([(x, y, 5.6)] + bend + [(x, 6.5 * s, 7.5)], 0.36, 'Trim'); tube([(x, 6.95 * s, 7.5), (x, 6.6 * s, 7.5)], 0.52, 'Accent')
    box(-0.12, 0.02, 3.35 * s - 0.55, 3.35 * s + 0.55, 6.95, 8.05, 'Trim', 0.05)                                                         # beacons
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=0.4)
    for v in bm.verts: v.co = (-0.1 + v.co.x * 0.8, 3.35 * s + v.co.y, 7.5 + v.co.z)
    add(bm, 'Lamp')
for k in range(3):                                                       # three chasing arrows on the header
    a0 = k * math.tau / 3; bm = bmesh.new(); R0, R1, A = 0.5, 0.78, math.radians(78); n = 8
    prof = [(R1 * math.cos(a0 + A * i / n), R1 * math.sin(a0 + A * i / n)) for i in range(n + 1)]
    e = a0 + A; prof += [(0.98 * math.cos(e), 0.98 * math.sin(e)), (0.64 * math.cos(e + 0.55), 0.64 * math.sin(e + 0.55)), (0.3 * math.cos(e), 0.3 * math.sin(e))]
    prof += [(R0 * math.cos(a0 + A * i / n), R0 * math.sin(a0 + A * i / n)) for i in range(n, -1, -1)]
    f = [bm.verts.new((-0.14, u, 7.5 + v)) for u, v in prof]; b = [bm.verts.new((0.02, u, 7.5 + v)) for u, v in prof]
    bm.faces.new(f)
    for i in range(len(f)): j = (i + 1) % len(f); bm.faces.new((f[i], f[j], b[j], b[i]))
    add(bm, 'Glow')
for o in bpy.data.objects: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = 'SM_BeltEnd'
z = [v.co for v in o.data.vertices]; o.data.calc_loop_triangles()
assert max(v.x for v in z) <= D + 1e-3 and min(v.z for v in z) >= -1e-3, 'must not go through the wall or floor'
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_BeltEnd.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False)
print('exported', len(o.data.loop_triangles), 'tris', [m.name for m in o.data.materials])
