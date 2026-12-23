"""Puts a small eyeball inside a monster and gives it its own free square of the texture (Lockergeist: Meshy left the eye in the gap out).
blender.exe -b -P add_eye.py -- <sharp model.fbx> <map.npz from texel_map.py> x y z radius    in model heights. Overwrites the fbx;
run it on a fresh rebake_sharp.py model, then texel_map.py again so paint_details.py can find the eye."""
import bpy, sys
import numpy as np
f, mp, *q = sys.argv[sys.argv.index('--') + 1:]; x, y, z, rad = map(float, q)
hit = np.load(mp)['hit']; R = hit.shape[0]; K = 112; c = np.pad(hit.astype('i8').cumsum(0).cumsum(1), ((1, 0), (1, 0))); s = c[K:, K:] - c[:-K, K:] - c[K:, :-K] + c[:-K, :-K]
r0, c0 = np.unravel_index(s.argmin(), s.shape); assert s.min() == 0, f'no free {K} px square'; u0, v0, w = (c0 + 8) / R, 1 - (r0 + K - 8) / R, (K - 16) / R
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]; M = me.matrix_world; H = max((M @ v.co).z for v in me.data.vertices)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=rad * H, location=(x * H, y * H, z * H)); e = bpy.context.object; bpy.ops.object.shade_smooth()
e.data.uv_layers.active.name = me.data.uv_layers.active.name; e.data.materials.append(me.data.materials[0])
for l in e.data.loops:   # flat from the front; the back half (never seen) shares it
    p = e.data.vertices[l.vertex_index].co / (rad * H); e.data.uv_layers.active.data[l.index].uv = (u0 + w * (p.x + 1) / 2, v0 + w * (p.z + 1) / 2)
for g in me.vertex_groups[:1]: e.vertex_groups.new(name=g.name).add(range(len(e.data.vertices)), 1, 'REPLACE')
bpy.ops.object.select_all(action='DESELECT'); e.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = me; bpy.ops.object.join(); bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=f, use_selection=True, apply_unit_scale=True, object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, bake_anim=True, path_mode='STRIP'); print('EYE at pixel', c0, r0, 'tris', len(me.data.polygons))
