"""A smoother Spiral Man for the boss fight: players stand at his feet, and at 16x size the 15,000-triangle game model looks blocky.
Same bones, weights and picture; seams welded, one round of subdivision.   blender -b -P blender/boss_mesh.py -> blender/out/boss/SK_SpiralordBoss.fbx"""
import bpy, os
HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(HERE, '..', 'meshy', 'sharp', 'spiralord', 'Spiralord_Meshy_Walk.fbx'))
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); me = next(o for o in bpy.data.objects if o.type == 'MESH')
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
arm.animation_data_clear()
for p in arm.pose.bones: p.matrix_basis.identity()
bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = me; me.select_set(True); n0 = len(me.data.vertices), len(me.data.polygons)
if me.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-5 / max(1e-9, me.matrix_world.to_scale().x)); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); n1 = len(me.data.vertices)
m = me.modifiers.new('Sub', 'SUBSURF'); m.levels = 1; m.uv_smooth = 'PRESERVE_BOUNDARIES'; m.boundary_smooth = 'PRESERVE_CORNERS'; m.use_limit_surface = False
bpy.ops.object.modifier_move_to_index(modifier='Sub', index=0); bpy.ops.object.modifier_apply(modifier='Sub'); bpy.ops.object.shade_smooth()
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
bare = sum(1 for v in me.data.vertices if sum(g.weight for g in v.groups) < .99); assert bare == 0, f'{bare} points without a bone'
arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.fbx(filepath=os.path.join(HERE, 'out', 'boss', 'SK_SpiralordBoss.fbx'), use_selection=True, add_leaf_bones=False, bake_anim=False, mesh_smooth_type='FACE')
print('MESH', n0, 'welded to', n1, '->', len(me.data.vertices), 'points', sum(len(p.vertices) - 2 for p in me.data.polygons), 'triangles')
