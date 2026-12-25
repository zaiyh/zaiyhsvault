"""Cut-outs for the thumbnails: one monster, posed, lit like a poster, transparent background.
blender -b -P publish/thumb_render.py -- <out dir> <width> <height> <shot> [<shot> ...]     shots are in SHOTS below.
Spiral Lord uses the pose tools of blender/boss_anims.py (same skeleton), the others stand as they are."""
import bpy, math, os, sys
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
A = sys.argv[sys.argv.index('--') + 1:]; OUT, W, H, WANT = A[0], int(A[1]), int(A[2]), A[3:]
src = open(os.path.join(ROOT, 'blender', 'boss_anims.py'), encoding='utf-8').read()
src = src[:src.index("CLIPS = {}")]                                          # skeleton, q(), pose(), both(), REST, ROAR
G = {'__file__': os.path.join(ROOT, 'blender', 'boss_anims.py')}
# shot: (monster, pose, turn of the monster, camera height, look-at height, distance, lens, rim colour)   heights are parts of the monster's height
def shots(pose=None, both=None, ROAR=None):
    body = dict(s1=[('x', 12), ('z', 10)], s2=[('x', 8), ('z', 6)], nk=[('x', -8), ('z', -8)], hd=[('x', -8), ('z', -8)])
    grab = both and pose(crouch=8, la=[('y', -38), ('z', -74)], lf=[('z', -8)], lh=[('x', -30)], ra=[('y', 58), ('x', -20)], rf=[('y', 40), ('x', -20)], **body)          # his left claw comes at the viewer
    palm = both and pose(crouch=8, la=[('y', -28), ('z', -62)], lf=[('x', -24)], lh=[('y', -80), ('x', -10)], ra=[('y', 58), ('x', -20)], rf=[('y', 40), ('x', -20)], **body)  # open hand, holds the mini universe
    wide = both and pose(crouch=6, **both([('y', -52), ('x', -26)], [('y', -30), ('x', -24)], [('x', -10)]), s1=[('x', 8)], s2=[('x', 6)], nk=[('x', -4)], hd=[('x', -4)])
    return {'A': ('spiralord', wide, 4, .66, .74, 1.0, 34), 'B': ('spiralord', grab, 4, .60, .70, .98, 30), 'C': ('spiralord', wide, -10, .74, .80, .92, 36), 'grab': ('spiralord', grab, 0, .74, .76, 1.05, 26), 'grablow': ('spiralord', grab, 14, .50, .70, 1.15, 24), 'palm': ('spiralord', palm, 0, .74, .76, 1.05, 26), 'wide': ('spiralord', wide, 0, .60, .66, 1.45, 40),
            'roar': ('spiralord', ROAR, 8, .28, .58, 1.7, 34), 'bust': ('spiralord', wide, -14, .80, .84, .75, 40),
            'gloop': ('gloop', None, -14, .50, .50, 2.3, 60), 'gloopback': ('gloop', None, 30, .55, .50, 2.3, 60), 'paw': ('slap_paw', None, 0, .5, .5, 2.4, 60), 'spiralhand': ('Hand_Spiral', None, 0, .62, .5, 2.4, 60), 'spiralhand2': ('Hand_Spiral', None, -28, .70, .5, 2.4, 60), 'voidhand': ('Hand_Void', None, 0, .62, .5, 2.4, 60), 'spiralpalm': ('Hand_Spiral', None, 180, .55, .5, 2.4, 60)}
def detailed(arm, old):                                                      # the full Meshy model on the game model's bones (matching as in blender/boss_mesh_hd.py), so the gold is smooth up close
    import numpy as np
    from mathutils import Matrix
    arm.data.pose_position = 'REST'; have = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=os.path.join(ROOT, 'meshy', 'raw', 'spiralord', 'spiralord.fbx')); new = [o for o in bpy.data.objects if o not in have and o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in new]; bpy.context.view_layer.objects.active = raw = new[0]
    if len(new) > 1: bpy.ops.object.join()
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); bpy.context.view_layer.update()
    def box(o): a = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', a); M = np.array(o.matrix_world); a = a.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; return a.min(0), a.max(0)
    (a0, a1), (b0, b1) = box(old), box(raw); k = float((a1 - a0)[2] / (b1 - b0)[2]); raw.data.transform(Matrix.Translation(Vector((a1 + a0) / 2 - k * (b1 + b0) / 2)) @ Matrix.Scale(k, 4))
    raw.data.transform(old.matrix_world.inverted()); raw.matrix_world = old.matrix_world.copy(); [raw.vertex_groups.new(name=g.name) for g in old.vertex_groups]
    q = raw.modifiers.new('w', 'DATA_TRANSFER'); q.object = old; q.use_vert_data = True; q.data_types_verts = {'VGROUP_WEIGHTS'}; q.vert_mapping = 'POLYINTERP_NEAREST'; q.layers_vgroup_select_src = 'ALL'; q.layers_vgroup_select_dst = 'NAME'; bpy.ops.object.modifier_apply(modifier='w')
    bpy.ops.object.shade_smooth(); raw.parent = arm; raw.matrix_parent_inverse = old.matrix_parent_inverse.copy(); raw.matrix_world = old.matrix_world.copy(); bpy.data.objects.remove(old); raw.modifiers.new('Armature', 'ARMATURE').object = arm; arm.data.pose_position = 'POSE'; return raw
def light(kind, loc, col, power, size):
    d = bpy.data.lights.new('L', kind); d.color = col; d.energy = power; d.size = size; o = bpy.data.objects.new('L', d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector((0, 0, .55 * HT)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
for name in WANT:
    who = shots()[name][0] if name in shots() else name
    if who == 'spiralord': exec(compile(src, 'boss_anims', 'exec'), G); arm = G['arm']; meshes = [detailed(arm, G['me'])]; _, po, turn, ch, lh, dist, lens = shots(G['pose'], G['both'], G['ROAR'])[name]
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True); _, po, turn, ch, lh, dist, lens = shots()[name]; bpy.ops.import_scene.fbx(filepath=os.path.join(ROOT, 'blender', 'out', 'hands', 'SM_' + who + '.fbx') if who.startswith('Hand') else os.path.join(ROOT, 'meshy', 'raw', who, who + '.fbx')); meshes = [o for o in bpy.data.objects if o.type == 'MESH']; arm = None
    S = bpy.context.scene; bpy.context.view_layer.update()
    if po:
        SC = G['SC']; hip = po.get('hip'); loc = po['loc']
        for e, at, rot in G['FEET'].values(): e.location = at + Vector((0, loc.y, po['feet'].z)); e.rotation_quaternion = rot
        for b, v in po.items():
            if b == 'feet': continue
            if b == 'loc': p = arm.pose.bones['Hips']; p.location = arm.data.bones['Hips'].matrix_local.to_3x3().inverted() @ (v / SC)
            else: p = arm.pose.bones[G['BONES'][b]]; R = arm.data.bones[G['BONES'][b]].matrix_local.to_3x3(); p.rotation_quaternion = (R.inverted() @ v.to_matrix() @ R).to_quaternion()
        bpy.context.view_layer.update()
    pts = [m.matrix_world @ Vector(c) for m in meshes for c in m.bound_box]; HT = max(p.z for p in pts) - min(p.z for p in pts); lo = min(p.z for p in pts); mid = Vector(((max(p.x for p in pts) + min(p.x for p in pts)) / 2, (max(p.y for p in pts) + min(p.y for p in pts)) / 2, 0)) if not arm else Vector((0, 0, 0))
    if who.startswith('Hand'):                                               # the shop hands: skin and gold bits, each with a colour and a glow picture (blender/hands.py)
        for m in meshes:
            for sl in m.material_slots:
                mt = sl.material; mt.use_nodes = True; nt = mt.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .3; b.inputs['Emission Strength'].default_value = .12 if who == 'Hand_Spiral' else 1.0; pre = 'T_HandBits_' if 'Bits' in mt.name else 'T_Hand_'
                for suf, inp in (('_C', 'Base Color'), ('_E', 'Emission Color')): t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(ROOT, 'blender', 'out', 'hands', pre + who[5:] + suf + '.png')); nt.links.new(t.outputs[0], b.inputs[inp])
        skip = True
    else: skip = False
    base = os.path.join(ROOT, 'meshy', 'raw', who, who)
    mat = bpy.data.materials.new('T'); mat.use_nodes = True; nt = mat.node_tree; N, L = nt.nodes, nt.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .45
    def tex(p, data=False):
        t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(p); t.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return t
    if skip: base = os.path.join(ROOT, 'meshy', 'raw', 'slap_paw', 'slap_paw')
    c = tex(base + '.png'); L.new(c.outputs['Color'], b.inputs['Base Color']); L.new(c.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .12
    if who == 'spiralord':                                                   # only the blue / violet galaxy glows, the gold trim is lit like metal
        sp = N.new('ShaderNodeSeparateColor'); L.new(c.outputs['Color'], sp.inputs[0]); mt = N.new('ShaderNodeMath'); mt.operation = 'SUBTRACT'; L.new(sp.outputs[2], mt.inputs[0]); L.new(sp.outputs[1], mt.inputs[1])
        mr = N.new('ShaderNodeMapRange'); L.new(mt.outputs[0], mr.inputs[0]); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .10; mr.inputs[3].default_value = 0; mr.inputs[4].default_value = 1.3; L.new(mr.outputs[0], b.inputs['Emission Strength'])
        gd = N.new('ShaderNodeMix'); gd.data_type = 'RGBA'; gd.blend_type = 'MULTIPLY'; L.new(c.outputs['Color'], gd.inputs['A']); gd.inputs['B'].default_value = (1, .66, .22, 1)
        iv = N.new('ShaderNodeMapRange'); L.new(mt.outputs[0], iv.inputs[0]); iv.inputs[1].default_value = -.06; iv.inputs[2].default_value = .02; iv.inputs[3].default_value = 1; iv.inputs[4].default_value = 0; L.new(iv.outputs[0], gd.inputs['Factor']); L.new(gd.outputs['Result'], b.inputs['Base Color'])
    n = tex(base + '_normal.png', True); nm = N.new('ShaderNodeNormalMap'); L.new(n.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs['Normal'], b.inputs['Normal'])
    for m in meshes if not skip else []: m.data.materials.clear(); m.data.materials.append(mat)
    a = math.radians(turn); D = dist * HT; cam = bpy.data.objects.new('C', bpy.data.cameras.new('C')); S.collection.objects.link(cam); S.camera = cam; cam.data.lens = lens
    cam.location = mid + Vector((D * math.sin(a), -D * math.cos(a), lo + ch * HT)); look = mid + Vector((0, 0, lo + lh * HT)); cam.rotation_euler = (look - cam.location).to_track_quat('-Z', 'Y').to_euler()
    k = HT * HT; light('AREA', mid + Vector((-1.4 * HT, -2.0 * HT, 1.7 * HT)), (1, .95, .88), 60 * k, HT); light('AREA', mid + Vector((1.8 * HT, -1.2 * HT, .5 * HT)), (.65, .7, 1), 30 * k, HT)
    light('AREA', mid + Vector((-1.5 * HT, 1.5 * HT, 1.1 * HT)), (.25, .75, 1), 210 * k, HT * .7); light('AREA', mid + Vector((1.5 * HT, 1.5 * HT, 1.1 * HT)), (1, .25, .9), 210 * k, HT * .7)
    S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (.35, .3, .5, 1); S.world.node_tree.nodes['Background'].inputs[1].default_value = .7
    S.render.engine = 'CYCLES'; S.cycles.samples = 48; S.cycles.use_denoising = True
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in pr.devices]; S.cycles.device = 'GPU'
    S.render.film_transparent = True; S.render.resolution_x, S.render.resolution_y = W, H; S.view_settings.view_transform = 'Standard'; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
    S.render.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True); print('DONE', name, 'height', round(HT, 2))
