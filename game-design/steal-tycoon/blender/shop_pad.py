"""SM_ShopPad: square paving under a hub shop (zaiyh 2026-12-23, map choice D). 10.0 x 9.4 m, top 5 cm above the lawn, pivot = centre of the
underside. Big slabs with open joints, a dark kerb with cut corners and a thin glowing line. Material slots = the walkway tile's.
blender.exe -b -P shop_pad.py -- <out_dir>"""
import bpy, bmesh, sys, os
OUT = sys.argv[sys.argv.index('--') + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
HX, HY, CUT = 5.0, 4.7, 0.9
SLOTS = ('Floor', 'Trim', 'Glow', 'Accent')
bm = bmesh.new()
def octagon(inset, z):
    x, y, c = HX - inset, HY - inset, CUT - inset * 0.5858   # keeps every band the same width round the cut corners
    return [Vert for Vert in ((x, -y + c, z), (x, y - c, z), (x - c, y, z), (-x + c, y, z), (-x, y - c, z), (-x, -y + c, z), (-x + c, -y, z), (x - c, -y, z))]
def ring(a, b, m):
    va, vb = [bm.verts.new(p) for p in a], [bm.verts.new(p) for p in b]
    for i in range(8):
        j = (i + 1) % 8; bm.faces.new((va[i], va[j], vb[j], vb[i])).material_index = m
def slab(x0, x1, y0, y1, z0, z1, m, bev=0.025):
    b = [bm.verts.new((x, y, z0)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    s = [bm.verts.new((x, y, z1 - bev)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    t = [bm.verts.new((x, y, z1)) for x, y in ((x0 + bev, y0 + bev), (x1 - bev, y0 + bev), (x1 - bev, y1 - bev), (x0 + bev, y1 - bev))]
    for lo, hi in ((b, s), (s, t)):
        for i in range(4): bm.faces.new((lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i])).material_index = m
    bm.faces.new(t).material_index = m
# kerb: outside wall, bevel, top band, glowing line (raised 6 mm), top band, inside wall down to the joint bed
ring(octagon(0, -0.10), octagon(0, 0.06), 1); ring(octagon(0, 0.06), octagon(0.03, 0.09), 1)
ring(octagon(0.03, 0.09), octagon(0.13, 0.09), 1); ring(octagon(0.13, 0.09), octagon(0.13, 0.096), 2)
ring(octagon(0.13, 0.096), octagon(0.21, 0.096), 2); ring(octagon(0.21, 0.096), octagon(0.21, 0.09), 2)
ring(octagon(0.21, 0.09), octagon(0.34, 0.09), 1); ring(octagon(0.34, 0.09), octagon(0.34, 0.02), 1)
bm.faces.new([bm.verts.new(p) for p in octagon(0.34, 0.02)]).material_index = 1        # dark bed seen in the joints
# slabs: 5 x 5, 4 cm joints; the four corner ones are left out where the kerb is cut, a small accent diamond marks each inner crossing
IX, IY, N, J = HX - 0.36, HY - 0.36, 5, 0.04
W, D = 2 * IX / N, 2 * IY / N
for i in range(N):
    for j in range(N):
        x0, y0 = -IX + i * W + J / 2, -IY + j * D + J / 2; x1, y1 = x0 + W - J, y0 + D - J
        if i in (0, N - 1) and j in (0, N - 1):          # corner slab: cut along the kerb
            sx, sy = (1 if i else -1), (1 if j else -1); c = CUT - 0.36 * 0.5858 + 0.02
            ox, oy = (x1 if i else x0), (y1 if j else y0); ix, iy = (x0 if i else x1), (y0 if j else y1)
            pts = [(ix, iy), (ox, iy), (ox, oy - sy * c), (ox - sx * c, oy), (ix, oy)]
            if sx * sy < 0: pts.reverse()
            lo, hi = [bm.verts.new((*p, 0.0)) for p in pts], [bm.verts.new((*p, 0.05)) for p in pts]
            for k in range(5): bm.faces.new((lo[k], lo[(k + 1) % 5], hi[(k + 1) % 5], hi[k])).material_index = 0
            bm.faces.new(hi).material_index = 0
        else: slab(x0, x1, y0, y1, 0.0, 0.05, 0)
for i in range(1, N):
    for j in range(1, N):
        x, y, r = -IX + i * W, -IY + j * D, 0.13
        lo, hi = [[bm.verts.new((x + a * r, y + b * r, z)) for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))] for z in (0.02, 0.056)]
        for k in range(4): bm.faces.new((lo[k], lo[(k + 1) % 4], hi[(k + 1) % 4], hi[k])).material_index = 3
        bm.faces.new(hi).material_index = 3
bmesh.ops.triangulate(bm, faces=bm.faces[:], quad_method='BEAUTY', ngon_method='BEAUTY')
uv = bm.loops.layers.uv.verify()
for f in bm.faces:                                       # planar UVs in metres, like every other map piece
    n = f.normal; f.normal_update(); n = f.normal; ax = max(range(3), key=lambda k: abs(n[k]))
    for l in f.loops: c = l.vert.co; l[uv].uv = (c.y, c.z) if ax == 0 else (c.x, c.z) if ax == 1 else (c.x, c.y)
down = [f for f in bm.faces if f.normal.z < -0.01]; assert not down, f'{len(down)} faces look down'
me = bpy.data.meshes.new('SM_ShopPad'); bm.to_mesh(me); o = bpy.data.objects.new('SM_ShopPad', me); bpy.context.scene.collection.objects.link(o)
COL = {'Floor': (0.33, 0.30, 0.36), 'Trim': (0.10, 0.09, 0.13), 'Glow': (0.2, 1.0, 0.75), 'Accent': (0.55, 0.3, 0.9)}
for s in SLOTS: m = bpy.data.materials.new(s); m.diffuse_color = (*COL[s], 1); me.materials.append(m)
o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_ShopPad.fbx'), use_selection=True, object_types={'MESH'}, mesh_smooth_type='FACE', add_leaf_bones=False, apply_unit_scale=True)
print('PAD tris', len(me.polygons), 'size', [round(v, 2) for v in o.dimensions])
sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.color_type = 'MATERIAL'; sc.display.shading.show_cavity = True
sc.render.resolution_x, sc.render.resolution_y = 960, 540
from mathutils import Vector
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.location = (3, -11, 7); cam.data.lens = 30
cam.rotation_euler = (Vector((0, -0.4, 0)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = os.path.join(OUT, 'pad_preview.png'); bpy.ops.render.render(write_still=True)
