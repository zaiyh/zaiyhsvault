"""SM_IconPlane: 1 x 1 m quad facing +Z, centred, UV 0..1 (image up = +Y). For icons on the kiosk screens.
blender.exe -b -P icon_plane.py -- <out_dir>"""
import bpy, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_plane_add(size=1.0)
o = bpy.context.active_object; o.name = 'SM_IconPlane'
o.data.materials.append(bpy.data.materials.new('Icon'))
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_IconPlane.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE')
print('PLANE OK')
