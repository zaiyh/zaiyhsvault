"""Star Side lane (zaiyh 2026-12-21: copy STB's clover lane, yellow star theme): an L-shaped carpet from the star gate
at the back right of the dispenser, forward along +X, then a turn into the main belt. Pivot = world (-2450, 1750, 1152).
Carpet UV is in metres with U = travel direction on both legs, so one panning material moves both the right way.
blender -b -P star_lane_mesh.py -- <outdir>"""
import bpy, bmesh, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
MATS = {n: bpy.data.materials.new(n) for n in ('Carpet', 'Trim')}
P0X, P0Y = -2450.0, 1750.0
def L(wx, wy): return (wx - P0X) / 100.0, -(wy - P0Y) / 100.0   # FBX import mirrors Y into UE
def box(wx0, wx1, wy0, wy1, z0, z1, m, uvf=None):
    (x0, y0), (x1, y1) = L(wx0, wy0), L(wx1, wy1); y0, y1 = min(y0, y1), max(y0, y1)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = ((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0))
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        ax = max(range(3), key=lambda k: abs(f.normal[k]))
        for l in f.loops:
            c = l.vert.co
            l[uv].uv = uvf(c) if (uvf and ax == 2) else (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(MATS[m])
    o = bpy.data.objects.new('b', me); sc.collection.objects.link(o); return o
CT, TT, TW = 0.08, 0.30, 25.0          # carpet top, trim top (m), trim width (cm)
parts = [
    box(-2450, 680, 1490, 2010, 0, CT, 'Carpet', lambda c: (c.x, c.y)),        # leg A + corner: travel +X = +U
    box(160, 680, 412, 1490, 0, CT, 'Carpet', lambda c: (c.y, c.x)),           # leg B: travel -Y (Blender +y) = +U
    box(-2450, 680 + TW, 2010, 2010 + TW, 0, TT, 'Trim'),                       # outer rail along A
    box(-2450, 160, 1490 - TW, 1490, 0, TT, 'Trim'),                            # inner rail along A, stops at the turn
    box(680, 680 + TW, 412, 2010, 0, TT, 'Trim'),                               # outer rail along B + corner
    box(160 - TW, 160, 412, 1490 - TW, 0, TT, 'Trim'),                          # inner rail along B
    box(-2450 - TW, -2450, 1490 - TW, 2010 + TW, 0, TT, 'Trim'),                # back cap under the gate
]
for o in bpy.data.objects: o.select_set(o in parts)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = 'SM_StarLane'
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_StarLane.fbx'), use_selection=True, apply_unit_scale=True,
                         mesh_smooth_type='FACE', add_leaf_bones=False)
print('exported', OUT)
