"""Lab skyline outside the border walls (look plan 2: hide the grey walls). Three 38 m wide pieces, laid out by hand, same
family as the main machine: panel towers with lit window strips, slime tanks, ringed chimneys, pipe bridges.
Metres, pivot = bottom centre, front faces -Y. blender -b -P skyline_mesh.py -- <outdir>"""
import bpy, bmesh, sys, os, math
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
M = {n: bpy.data.materials.new(n) for n in ('Tower', 'Trim', 'Window', 'Slime', 'Beacon')}; parts = []
def add(bm, m):
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(M[m])
    o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); parts.append(o)
def box(cx, cy, w, d, z0, z1, m):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = (cx + v.co.x * w, cy + v.co.y * d, (z0 + z1) / 2 + v.co.z * (z1 - z0))
    add(bm, m)
def cyl(cx, cy, r, z0, z1, m, r2=None, n=16):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=z1 - z0)
    for v in bm.verts: v.co = (cx + v.co.x, cy + v.co.y, (z0 + z1) / 2 + v.co.z)
    add(bm, m)
def tower(x, w, h, y=0, d=6, strips=2, rows=3):            # panel body, stepped roof, lit window strips on the front
    box(x, y, w, d, 6, h, 'Tower'); box(x, y, w + .5, d + .5, h - .5, h + .3, 'Trim'); box(x, y, w * .6, d * .6, h + .3, h + 2.2, 'Tower')
    for s in range(strips):
        sx = x + (s - (strips - 1) / 2) * w / strips
        for r in range(rows): box(sx, y - d / 2 - .06, w / strips * .5, .14, h - 3.4 - r * 3.2, h - 1.6 - r * 3.2, 'Window')
def tank(x, r, h, y=-1):                                    # slime tank on legs with a dome
    cyl(x, y, r, 8, h, 'Slime', n=20); cyl(x, y, r + .25, h - .3, h + .4, 'Trim', n=20); cyl(x, y, r + .25, 12.5, 13.2, 'Trim', n=20)
    cyl(x, y, r + .1, h + .4, h + 1.8, 'Tower', r * .35, 20); cyl(x, y, .3, h + 1.8, h + 3.2, 'Trim', n=8); cyl(x, y, .5, h + 3.2, h + 3.9, 'Beacon', n=10)
def stack(x, r, h, y=1):                                    # chimney with rings
    cyl(x, y, r * 1.25, 6, h, 'Tower', r); cyl(x, y, r + .3, h - .6, h + .3, 'Trim')
    for z in (h - 4, h - 8): cyl(x, y, r * 1.12, z, z + .7, 'Window')
def bridge(x0, x1, z, y=0):
    box((x0 + x1) / 2, y, x1 - x0, 1.1, z, z + 1.1, 'Trim'); box((x0 + x1) / 2, y - .6, x1 - x0, .1, z + .4, z + .7, 'Window')
def mast(x, z0, h, y=0): cyl(x, y, .16, z0, h, 'Trim', n=6); cyl(x, y, .4, h, h + .7, 'Beacon', n=8)
def A():
    tower(-13, 9, 27, strips=2); tank(-4.6, 3, 21); tower(5, 7, 34, y=1.5, strips=2, rows=4); mast(5, 36, 41, 1.5); bridge(-8.5, 1.5, 23); stack(11.8, 1.7, 29); tower(16, 5, 20, y=-1, strips=1, rows=2)
def B():
    stack(-16, 1.9, 32); stack(-11.5, 1.5, 27); tower(-4, 10, 23, strips=3, rows=2); tank(5.4, 3.6, 26); bridge(1, 13, 20.5, 1.5); tower(13.5, 8, 30, strips=2, rows=3); mast(13.5, 32, 37)
def C():
    tower(-15.5, 6, 21, strips=1, rows=2); tower(-7.5, 8, 38, y=1.5, strips=2, rows=5); mast(-7.5, 40, 46, 1.5); tank(1.6, 2.6, 19); tank(7.6, 2.6, 22.5); bridge(-3.5, 13, 17, 1.5); stack(15, 2, 26)
for name, f in (('SM_SkylineA', A), ('SM_SkylineB', B), ('SM_SkylineC', C)):
    parts.clear(); f(); bpy.ops.object.select_all(action='DESELECT')
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = name
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.verify()
    for fc in bm.faces:
        ax = max(range(3), key=lambda k: abs(fc.normal[k]))
        for l in fc.loops: c = l.vert.co; l[uv].uv = [(c.y / 3, c.z / 3), (c.x / 3, c.z / 3), (c.x / 3, c.y / 3)][ax]
    bm.to_mesh(o.data); bm.free(); o.data.calc_loop_triangles(); print('exported', name, len(o.data.loop_triangles), [round(q, 1) for q in o.dimensions])
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + '.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False)
    bpy.data.objects.remove(o, do_unlink=True)
