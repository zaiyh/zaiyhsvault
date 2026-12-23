"""Lab trap (2026-12-21): a 1.4 m slime snare pad - brass rim with 8 brass teeth leaning in, bubbling slime pool, hazard
stripe band. 3 material slots: 0 slime (MI_Lab_Slime), 1 brass (MI_Lab_Trim), 2 hazard (MI_Lab_Hazard).
blender -b -P trap_mesh.py -> out/SM_Trap.fbx (pivot centre bottom, cm-scale via apply_unit_scale)."""
import bpy, math, os
bpy.ops.wm.read_factory_settings(use_empty=True)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)
mats = [bpy.data.materials.new(n) for n in ('Slime', 'Brass', 'Hazard')]
parts = []
def add(o, slot):
    o.data.materials.append(mats[slot]); parts.append(o)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.62, depth=0.06, location=(0, 0, 0.065)); add(bpy.context.object, 0)   # its top 1.5 cm over the hazard disc: level with it they flickered
bpy.ops.mesh.primitive_torus_add(major_radius=0.66, minor_radius=0.07, major_segments=48, minor_segments=12, location=(0, 0, 0.09)); add(bpy.context.object, 1)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.74, depth=0.08, location=(0, 0, 0.04)); add(bpy.context.object, 2)
for i in range(8):
    a = i * math.pi / 4
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.07, radius2=0.0, depth=0.26,
                                    location=(0.56 * math.cos(a), 0.56 * math.sin(a), 0.2), rotation=(0, -0.55, a))
    o = bpy.context.object; o.rotation_mode = 'ZYX'; o.rotation_euler = (0, -0.55, a); add(o, 1)
for i, (r, x, y) in enumerate([(0.09, 0.15, 0.1), (0.06, -0.2, 0.18), (0.07, -0.05, -0.25), (0.05, 0.28, -0.15)]):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=r, location=(x, y, 0.08)); o = bpy.context.object
    o.scale.z = 0.6; add(o, 0)
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.object.join()
o = bpy.context.object; o.name = 'SM_Trap'
# planar UVs so the slime/hazard textures tile
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=1.4)
bpy.ops.object.mode_set(mode='OBJECT')
for p in o.data.polygons: p.use_smooth = True
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_Trap.fbx'), use_selection=True, apply_unit_scale=True,
                         mesh_smooth_type='FACE', add_leaf_bones=False)
print('SLOTS', [m.name for m in o.data.materials], 'BOUNDS', [round(v, 2) for v in o.dimensions])
