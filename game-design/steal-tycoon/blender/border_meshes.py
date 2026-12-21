"""Border wall pieces at real size with UVs in metres, so the lab tile/metal textures keep their scale (the old engine
cubes stretched one texture over a 10 m x 3.5 m face and a 15.7 m pillar: zaiyh 2026-12-21 "glitchy wall textures").
blender.exe -b -P border_meshes.py -- <out_dir>
SM_BorderWall_<cm>: one wall segment <cm> long along X, pivot bottom centre: base, 4 tile sections with trim joints, cap.
SM_BorderPillar: 1.2 x 1.2 x 15.7 m post + glow cap. Slots Shell/Trim/Accent/Glow (mapped to MI_Lab_* on import).
Sizes match uefn/build_border.py (H 1500, T 60); change both together."""
import bpy, bmesh, sys, os, math
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
MATS = {n: bpy.data.materials.new(n) for n in ('Shell', 'Trim', 'Accent', 'Glow')}
def box(x0, x1, y0, y1, z0, z1, m):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = ((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0))
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(MATS[m])
    o = bpy.data.objects.new('b', me); sc.collection.objects.link(o); return o
def finish(name, parts):
    for o in bpy.data.objects: o.select_set(o in parts)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = name
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.verify()
    for f in bm.faces:                                   # planar UVs in metres along the dominant axis
        ax = max(range(3), key=lambda k: abs(f.normal[k]))
        for l in f.loops:
            c = l.vert.co; l[uv].uv = (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
    bm.to_mesh(o.data); bm.free()
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, name + '.fbx'), use_selection=True, apply_unit_scale=True,
                             mesh_smooth_type='FACE', add_leaf_bones=False)   # same settings as lab_props.py
    bpy.data.objects.remove(o, do_unlink=True)
H, T, NB = 15.0, 0.60, 4
for cm in (920, 925, 1014, 1038, 1133):                 # every segment length build_border.py makes (L / k, rounded)
    sl = cm / 100; a, b = -sl / 2, sl / 2; hb = (H - 0.8) / NB
    p = [box(a, b, -(T + .16) / 2, (T + .16) / 2, 0, 0.5, 'Trim')]                       # dark base
    p.append(box(a, b, -T / 2, T / 2, 0.5, 0.5 + NB * hb, 'Shell'))                       # white tile body
    for j in range(1, NB):
        z = 0.5 + j * hb; p.append(box(a + .02, b - .02, -(T + .12) / 2, (T + .12) / 2, z - .06, z + .06, 'Trim'))  # joint lines
    p.append(box(a, b, -(T + .16) / 2, (T + .16) / 2, H - 0.3, H, 'Accent'))            # teal cap
    finish(f'SM_BorderWall_{cm}', p)
finish('SM_BorderPillar', [box(-.6, .6, -.6, .6, 0, H + .7, 'Trim'), box(-.45, .45, -.45, .45, H + .7, H + .88, 'Glow')])
print('BORDER done')
