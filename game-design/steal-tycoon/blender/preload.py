# SM_Preload (2026-12-22): one tiny triangle per material slot. It sits under the map holding every material the game switches to in play, so they load with
# the level; loading MI_Belt_Toxic in the middle of a game was the one stutter in the 12-22 play log. blender -b -P preload.py -- <abs out folder> <slots>
import bpy, sys
out, n = sys.argv[sys.argv.index('--') + 1:]; n = int(n); bpy.ops.wm.read_factory_settings(use_empty=True)
me = bpy.data.meshes.new('SM_Preload'); me.from_pydata([p for i in range(n) for p in ((i * .02, 0, 0), (i * .02 + .01, 0, 0), (i * .02, 0, .01))], [], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)]); me.uv_layers.new(name='UVMap')
for i in range(n): me.materials.append(bpy.data.materials.new(f'P{i:02d}')); me.polygons[i].material_index = i
ob = bpy.data.objects.new('SM_Preload', me); bpy.context.scene.collection.objects.link(ob); ob.select_set(True); bpy.context.view_layer.objects.active = ob
bpy.ops.export_scene.fbx(filepath=out + '/SM_Preload.fbx', use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', add_leaf_bones=False, path_mode='STRIP'); print('PRELOAD slots', len(me.materials))
