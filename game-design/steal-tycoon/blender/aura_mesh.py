"""SM_Aura: open cylinder (r 1 m, h 1 m) + floor disc, origin at the floor centre. UV V carries the fade the
M_Aura material uses (alpha = (1 - V)^2): cylinder V 0 at the floor -> 1 at the top; disc V 0 at the rim -> 0.6 at
the centre, so the floor ring is brightest at the edge where it meets the column.
blender.exe -b -P aura_mesh.py -- <out.fbx>"""
import bpy, bmesh, math, sys

OUT = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bm = bmesh.new()
uv = bm.loops.layers.uv.new('UV')
SEG = 48
bot = [bm.verts.new((math.cos(2 * math.pi * i / SEG), math.sin(2 * math.pi * i / SEG), 0.0)) for i in range(SEG)]
top = [bm.verts.new((v.co.x, v.co.y, 1.0)) for v in bot]
for i in range(SEG):
    j = (i + 1) % SEG
    f = bm.faces.new((bot[i], bot[j], top[j], top[i]))
    for lp, (u, w) in zip(f.loops, ((i / SEG, 0), ((i + 1) / SEG, 0), ((i + 1) / SEG, 1), (i / SEG, 1))):
        lp[uv].uv = (u, w)
c = bm.verts.new((0, 0, 0.005))
rim = [bm.verts.new((v.co.x, v.co.y, 0.005)) for v in bot]
for i in range(SEG):
    j = (i + 1) % SEG
    f = bm.faces.new((c, rim[i], rim[j]))
    for lp, w in zip(f.loops, (0.6, 0.0, 0.0)):
        lp[uv].uv = (0.5, w)
# bright floor ring (Fortnite loot style): flat band r 0.85..1.08, V 0 = full glow after UE's V flip
ri = [bm.verts.new((0.85 * v.co.x, 0.85 * v.co.y, 0.01)) for v in bot]
ro = [bm.verts.new((1.08 * v.co.x, 1.08 * v.co.y, 0.01)) for v in bot]
for i in range(SEG):
    j = (i + 1) % SEG
    f = bm.faces.new((ri[i], ri[j], ro[j], ro[i]))
    for lp in f.loops:
        lp[uv].uv = (0.0, 0.0)
me = bpy.data.meshes.new('SM_Aura')
bm.to_mesh(me)
ob = bpy.data.objects.new('SM_Aura', me)
bpy.context.scene.collection.objects.link(ob)
ob.select_set(True)
bpy.ops.export_scene.fbx(filepath=OUT, use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE')
print('DONE', OUT)
