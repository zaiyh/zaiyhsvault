"""Transparent 560 px renders for the Item Shop icons: slime hand and the slime trap. Then uefn-side icon finish: ui/make_shop_icons.py.
blender -b -P shop_icons.py -- <SM_SlapPaw.fbx> <slap_paw.png> <SM_Trap.fbx> <outdir>"""
import bpy, sys, math
from mathutils import Vector
PAW, TEX, TRAP, OUT = sys.argv[sys.argv.index('--') + 1:]
def scene(fbx, view, name, tex=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.ops.import_scene.fbx(filepath=fbx); o = [x for x in bpy.data.objects if x.type == 'MESH'][0]; bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    print('ICON', name, [m.name for m in o.data.materials], [round(v, 2) for v in o.dimensions])
    pal = {0: (.10, .09, .16), 1: (.25, 1, .08), 2: (.9, .6, .1), 3: (.6, .15, .9)}
    for i in range(max(1, len(o.data.materials))):
        m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .3; n = o.data.materials[i].name.lower() if i < len(o.data.materials) and o.data.materials[i] else ''
        if tex: t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex); m.node_tree.links.new(t.outputs[0], b.inputs[0])
        else:
            c = {'slime': (.25, 1, .08), 'brass': (.95, .50, .06), 'hazard': (.09, .07, .13)}.get(n.split('.')[0], pal[i % 4]); b.inputs[0].default_value = (*c, 1)
            if c[1] == 1: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = .5
        if i < len(o.data.materials): o.data.materials[i] = m
        else: o.data.materials.append(m)
    sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (.5, .52, .6, 1)
    l = bpy.data.lights.new('s', 'SUN'); l.energy = 3.2; q = bpy.data.objects.new('s', l); q.rotation_euler = (.7, .4, .3); sc.collection.objects.link(q)
    bb = [Vector(v) for v in o.bound_box]; mid = sum(bb, Vector()) / 8; S = max(o.dimensions); cam = bpy.data.cameras.new('c'); cam.angle = math.radians(30); c = bpy.data.objects.new('c', cam); sc.collection.objects.link(c); sc.camera = c
    c.location = mid + Vector(view).normalized() * S * 2.5; c.rotation_euler = (mid - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.render.resolution_x = sc.render.resolution_y = 560; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = f'{OUT}/raw_{name}.png'; bpy.ops.render.render(write_still=True)
scene(PAW, (.35, -2.4, .55), 'Slime', TEX); scene(TRAP, (.5, -1.6, 1.3), 'Trap')
