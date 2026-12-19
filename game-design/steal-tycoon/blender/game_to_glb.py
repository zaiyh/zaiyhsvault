"""Game model (meshy/game/<n>/<Cap>_Meshy.fbx + _color.png) -> textured, unrigged GLB facing glTF +Z (Blender -Y),
the input Meshy's rigging API wants. blender.exe -b -P game_to_glb.py -- <fbx> <color.png> <out.glb>"""
import bpy, sys

FBX, COLOR, OUT = sys.argv[sys.argv.index('--') + 1:][:3]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=FBX)
me = [o for o in bpy.data.objects if o.type == 'MESH'][0]
for m in list(me.modifiers):
    me.modifiers.remove(m)
bpy.context.view_layer.objects.active = me
me.select_set(True)
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
for o in [o for o in bpy.data.objects if o.type != 'MESH']:
    bpy.data.objects.remove(o)
me.vertex_groups.clear()
mat = bpy.data.materials.new('Mon')
mat.use_nodes = True
nt = mat.node_tree
tex = nt.nodes.new('ShaderNodeTexImage')
tex.image = bpy.data.images.load(COLOR)
nt.links.new(tex.outputs['Color'], nt.nodes['Principled BSDF'].inputs['Base Color'])
me.data.materials.clear()
me.data.materials.append(mat)
z = [v.co.z for v in me.data.vertices]
print('HEIGHT', max(z) - min(z), 'TRIS', sum(len(p.vertices) - 2 for p in me.data.polygons))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True)
