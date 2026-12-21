"""Lit MONSTER LAB sign for the main machine (look plan 5: the first frame a player sees). Logo colours: green over pink.
Metres, origin = floor centre, front faces +X (down the belt). blender -b -P title_sign_mesh.py -- <outdir>"""
import bpy, sys, os
from mathutils import Matrix
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
M = {n: bpy.data.materials.new(n) for n in ('Green', 'Pink', 'Trim', 'Glow')}
F = bpy.data.fonts.load('C:/Windows/Fonts/impact.ttf'); parts = []
FACE = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # text plane XY -> YZ, normal +X
def text(s, h, z, x, depth, m, fat=0.0):
    c = bpy.data.curves.new(s, 'FONT'); c.body = s; c.font = F; c.align_x = 'CENTER'; c.size = h / 0.79; c.extrude = depth / 2
    c.offset = fat; c.resolution_u = 3; c.space_character = 1.14
    o = bpy.data.objects.new(s, c); sc.collection.objects.link(o)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    me.transform(FACE); me.transform(Matrix.Translation((x, 0, z))); me.materials.clear(); me.materials.append(M[m])
    if not me.uv_layers: me.uv_layers.new()
    o = bpy.data.objects.new(s, me); sc.collection.objects.link(o); parts.append(o)
def box(x0, x1, y0, y1, z0, z1, m):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.active_object
    o.scale = (x1 - x0, y1 - y0, z1 - z0); bpy.ops.object.transform_apply(location=True, rotation=False, scale=True); o.data.materials.append(M[m]); parts.append(o)
for s, h, z, m in (('LAB', 3.3, 0.55, 'Pink'), ('MONSTER', 3.0, 4.35, 'Green')):
    text(s, h, z, 0.0, 0.5, m); text(s, h, z, -0.4, 0.35, 'Trim', 0.16)
box(-0.55, 0.35, -6.4, 6.4, 0, 0.3, 'Trim'); box(0.3, 0.4, -6.1, 6.1, 0.08, 0.2, 'Glow')
for y in (-4.6, 4.6): box(-0.75, -0.5, y - 0.15, y + 0.15, 0, 7.0, 'Trim')
for z in (3.95, 7.0): box(-0.8, -0.55, -5.6, 5.6, z - 0.12, z + 0.12, 'Trim')
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = 'SM_TitleSign'
v = [q.co for q in o.data.vertices]; o.data.calc_loop_triangles()
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_TitleSign.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False)
print('exported', len(o.data.loop_triangles), 'tris', [round(f(getattr(q, a) for q in v), 2) for a in 'xyz' for f in (min, max)])
