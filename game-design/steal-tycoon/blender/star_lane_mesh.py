"""Star Side lane (zaiyh 2026-12-21: copy STB's clover lane, yellow star theme). v2 same day (playtest 4): the gate stands
beside the main machine facing down the belt (gate centre x = GX), a short lane forward, then a ROUNDED curve into the main belt. Pivot = world (-2450, 1750, 1152).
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
GX = -300.0                             # gate centre (world x); the lane starts under the gate
import math
def arc(r0, r1, z1, m, seg=24, uvf=None):
    """Quarter ring around the corner centre C=(160,1490): angle 0 points +wy (end of leg A), 90 deg points +wx (start of leg B)."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.verify(); ring = []
    for i in range(seg + 1):
        a = math.pi / 2 * i / seg; row = []
        for r in (r0, r1):
            wx, wy = 160 + r * math.sin(a), 1490 + r * math.cos(a); x, y = L(wx, wy)
            row.append((bm.verts.new((x, y, 0)), bm.verts.new((x, y, z1 / 1.0)), a, r))
        ring.append(row)
    for i in range(seg):
        (a0b, a0t, a0, r0_), (a1b, a1t, _, r1_) = ring[i]; (b0b, b0t, b1a, _), (b1b, b1t, _, _) = ring[i + 1]
        for vs, top in (((a0t, a1t, b1t, b0t), True), ((a1b, a1t, b1t, b1b), False), ((a0b, b0b, b0t, a0t), False)):
            f = bm.faces.new(vs if top else vs)
            for l in f.loops:
                for row in ring:
                    for (vb, vt, aa, rr) in row:
                        if l.vert in (vb, vt): l[uv].uv = uvf(aa, rr) if (uvf and top) else (aa * rr / 100.0, l.vert.co.z)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new('a'); bm.to_mesh(me); bm.free(); me.materials.append(MATS[m])
    o = bpy.data.objects.new('a', me); sc.collection.objects.link(o); return o
UA = (160 - P0X) / 100.0                 # carpet U (m) where leg A ends
UB = UA + 2.6 * math.pi / 2 - 2.6        # offset so leg B's centre line continues the curve's U
parts = [
    box(GX, 160, 1490, 2010, 0, CT, 'Carpet', lambda c: (c.x, c.y)),                       # leg A: travel +X = +U
    arc(0, 520, CT, 'Carpet', uvf=lambda a, r: (UA + a * r / 100.0, r / 100.0)),            # rounded corner
    box(160, 680, 412, 1490, 0, CT, 'Carpet', lambda c: (c.y + UB, c.x)),                  # leg B: travel -Y (Blender +y) = +U
    box(GX, 160, 2010, 2010 + TW, 0, TT, 'Trim'),                                          # outer rail along A
    arc(520, 520 + TW, TT, 'Trim'),                                                        # outer rail round the curve
    box(680, 680 + TW, 412, 1490, 0, TT, 'Trim'),                                          # outer rail along B
    box(GX, 160, 1490 - TW, 1490, 0, TT, 'Trim'),                                          # inner rail along A
    box(160 - TW, 160, 412, 1490 - TW, 0, TT, 'Trim'),                                     # inner rail along B
    box(GX - TW, GX, 1490 - TW, 2010 + TW, 0, TT, 'Trim'),                                 # back cap under the gate
]
for o in bpy.data.objects: o.select_set(o in parts)
bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = 'SM_StarLane'
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_StarLane.fbx'), use_selection=True, apply_unit_scale=True,
                         mesh_smooth_type='FACE', add_leaf_bones=False)
print('exported', OUT)
