"""The Mystery Jar (zaiyh 2026-12-23): a goo jar with "?" eyes, crooked teeth, bat wings and a rattling lid. Its goo takes the rarity's colour in UEFN.
Reference: Steal a Brainrot's Lucky Blocks (a block with "?" eyes, a mouth, wings, one colour per tier). Rules: refs/MODEL-RULES.md.
Three clips, 30 fps: Idle 2.4 s loop, Walk 0.6 s loop (hops), Open 3.6 s: shakes harder and harder, bursts at BURST = 2.5 s (also JarBurstAt in verse/monster_lab_game.verse).
blender -b -P blender/mystery_jar.py [-- preview]   -> blender/out/jar/SK_MysteryJar.fbx, A_Jar_<clip>.fbx, T_Jar_Color.png, T_Jar_Mask.png (R = takes the rarity colour, G = glows)"""
import bpy, bmesh, math, os, random, sys
import numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out', 'jar'); os.makedirs(OUT, exist_ok=True); FPS = 30; BURST = 2.5; TEX = 2048; random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = FPS; S.unit_settings.scale_length = .01                    # 1 unit = 1 cm: no x100 on the root bone in UEFN
N = 3.2                                                                                                                                             # body cross-section: between a circle (2) and a square
def se(r, a, n=N): c, s = math.cos(a), math.sin(a); return r * math.copysign(abs(c) ** (2 / n), c), r * math.copysign(abs(s) ** (2 / n), s)
PROF = [(6, 0), (6, 28), (8, 38), (13, 43.5), (22, 46), (35, 47), (50, 47), (62, 46), (71, 43.5), (78, 39), (83, 34.5), (87, 32.5), (92, 32.5)]
def rad(z):
    for (z0, r0), (z1, r1) in zip(PROF[1:], PROF[2:]):
        if z0 <= z <= z1: return r0 + (r1 - r0) * (z - z0) / max(1e-6, z1 - z0)
    return 30
def front(x, z, off=0): r = rad(z); return -r * max(0, 1 - abs(x / r) ** N) ** (1 / N) - off                                                       # y of the jar's front surface
# ---------- paint: every material is a colour and a mask, baked one after the other
MATS = {}
def mat(name, col, tint=0, glow=0, ao=.5, kind=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; n = t.nodes; n.clear(); L = t.links.new; em = n.new('ShaderNodeEmission'); o = n.new('ShaderNodeOutputMaterial'); L(em.outputs[0], o.inputs[0])
    def rgb(c): e = n.new('ShaderNodeRGB'); e.outputs[0].default_value = (*c, 1); return e.outputs[0]
    def math_(op, a, b=0.0, c=0.0, clamp=False):
        e = n.new('ShaderNodeMath'); e.operation = op; e.use_clamp = clamp
        for i, v in enumerate((a, b, c)):
            if isinstance(v, (int, float)): e.inputs[i].default_value = v
            else: L(v, e.inputs[i])
        return e.outputs[0]
    def mix(f, a, b, mode='MIX'):
        e = n.new('ShaderNodeMix'); e.data_type = 'RGBA'; e.blend_type = mode; [L(v, e.inputs[k]) if not isinstance(v, (int, float)) else setattr(e.inputs[k], 'default_value', v) for k, v in ((0, f), (6, a), (7, b))]; return e.outputs[2]
    def soft(v, lo, hi): e = n.new('ShaderNodeMapRange'); e.interpolation_type = 'SMOOTHSTEP'; L(v, e.inputs[0]); e.inputs[1].default_value, e.inputs[2].default_value = lo, hi; return e.outputs[0]
    g = n.new('ShaderNodeNewGeometry'); xyz = n.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'], xyz.inputs[0]); x, y, z = xyz.outputs
    c = rgb(col); k = rgb((tint, glow, 0))
    if kind == 'jar':                                                                                                                                # goo below a wavy line, thin glass above it, bubbles, painted highlights
        wave = math_('ADD', z, math_('MULTIPLY', math_('SINE', math_('MULTIPLY', math_('ADD', x, y), .16)), 2.2)); goo = math_('SUBTRACT', 1.0, soft(wave, 69.0, 70.5)); lip = math_('MULTIPLY', goo, soft(wave, 65.5, 69.0))
        c = mix(soft(z, 8, 66), rgb((1, 1, 1)), rgb((.34, .34, .34))); vo = n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = .085; vo.inputs['Randomness'].default_value = .9; L(g.outputs['Position'], vo.inputs['Vector'])
        size = n.new('ShaderNodeSeparateColor'); L(vo.outputs['Color'], size.inputs[0]); r = math_('MULTIPLY_ADD', size.outputs[0], 0.30, .03); d = vo.outputs['Distance']                                           # bubbles of mixed size with a bright edge
        bub = math_('SUBTRACT', 1.0, soft(math_('DIVIDE', d, r), .86, 1.0)); edge = math_('MULTIPLY', bub, soft(math_('DIVIDE', d, r), .55, .86)); c = mix(math_('MULTIPLY', bub, .30), c, rgb((1, 1, 1))); c = mix(math_('MULTIPLY', edge, .75), c, rgb((1, 1, 1)))
        c = mix(math_('MULTIPLY', lip, .8), c, rgb((1, 1, 1))); c = mix(goo, rgb((.16, .15, .20)), c); front_ = math_('SUBTRACT', 1.0, soft(y, -30, -20))
        def bar(x0, x1, z0, z1): return math_('MULTIPLY', math_('MULTIPLY', math_('MULTIPLY', soft(x, x0, x0 + 1.6), math_('SUBTRACT', 1.0, soft(x, x1 - 1.6, x1))), math_('MULTIPLY', soft(z, z0, z0 + 3), math_('SUBTRACT', 1.0, soft(z, z1 - 3, z1)))), front_)
        hi = math_('MAXIMUM', math_('MULTIPLY', bar(-41, -34.5, 16, 64), .85), math_('MULTIPLY', bar(-32.5, -30, 40, 62), .6)); hi = math_('MAXIMUM', hi, math_('MULTIPLY', bar(35.5, 38.5, 14, 34), .5))
        c = mix(hi, c, rgb((1, 1, 1))); keep = math_('SUBTRACT', 1.0, hi); cmb = n.new('ShaderNodeCombineColor'); L(math_('MULTIPLY', math_('MAXIMUM', goo, .55), keep), cmb.inputs[0]); L(math_('MULTIPLY', math_('MULTIPLY', goo, keep), math_('MULTIPLY_ADD', math_('SUBTRACT', 1.0, soft(z, 8, 66)), .75, .25)), cmb.inputs[1]); k = cmb.outputs[0]
    elif kind == 'metal':
        no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .16; no.inputs['Detail'].default_value = 5; c = mix(soft(no.outputs[0], .52, .72), c, mix(.35, c, rgb((1, 1, 1)))); up = n.new('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], up.inputs[0]); c = mix(math_('MULTIPLY', soft(up.outputs[2], .3, 1), .22), c, rgb((1, 1, 1)))
    elif kind == 'eye': c = mix(soft(z, 52, 70), c, rgb((.52, .50, .66)))                                                                          # in the shade of its lid
    elif kind == 'skin': up = n.new('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], up.inputs[0]); c = mix(soft(up.outputs[2], -.7, .8), rgb((.20, .20, .20)), rgb((.62, .62, .62)))
    elif kind == 'tooth': c = mix(soft(z, 36, 45), rgb(col), rgb((.62, .42, .17)))
    if ao: a = n.new('ShaderNodeAmbientOcclusion'); a.samples = 12; a.inputs['Distance'].default_value = 16; c = mix(math_('MULTIPLY_ADD', a.outputs['AO'], ao, 1 - ao), rgb((.02, .01, .04)), c)
    MATS[name] = (m, em, c, k); L(c, em.inputs[0]); return m
JAR = mat('Jar', (1, 1, 1), kind='jar', ao=.45); METAL = mat('Metal', (.10, .075, .16), kind='metal', ao=.6); GOLD = mat('Gold', (.95, .52, .07), kind='metal', ao=.5); EYE = mat('Eye', (.97, .97, .92), 0, .22, ao=0, kind='eye')
INK = mat('Ink', (.035, .012, .06), ao=0); GUM = mat('Gum', (.10, .008, .035), ao=.2); TOOTH = mat('Tooth', (.96, .88, .62), kind='tooth', ao=0); TONGUE = mat('Tongue', (.95, .26, .40), ao=0)
SKIN = mat('Skin', (.42, .42, .42), 1, .05, ao=0, kind='skin'); DRIP = mat('Drip', (1, 1, 1), 1, .55, ao=0); BONE = mat('Bone', (.13, .06, .20), ao=.5); GLASS = mat('Shard', (.88, .94, 1.0), .55, .35, ao=0); BLOB = mat('Blob', (1, 1, 1), 1, .7, ao=0)
PARTS = []
def part(bm, bone, m, smooth=True, M=None):
    if M is not None: bm.transform(M)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(bone); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(bone, me); S.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    o.vertex_groups.new(name=bone).add(range(len(me.vertices)), 1, 'REPLACE'); PARTS.append(o); return o
def lathe(prof, seg, n=2.0, ridge=0, cap=True):
    bm = bmesh.new(); rings = []
    for z, r in prof:
        rings.append([bm.verts.new((0, 0, z))] if r == 0 else [bm.verts.new((*se(r * (1 + (ridge if i % 4 < 2 else 0)), 2 * math.pi * i / seg, n), z)) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg; v = [a[0], b[i], b[j]] if len(a) == 1 else [a[i], a[j], b[0]] if len(b) == 1 else [a[i], a[j], b[j], b[i]]; bm.faces.new(v)
    if cap and len(rings[-1]) > 1: bm.faces.new(rings[-1])
    return bm
def ball(r, at, sc=(1, 1, 1), seg=20, cut=None, rot=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    if cut is not None: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, cut * r), plane_no=(0, 0, 1), clear_inner=True)
    bm.transform(Matrix.Translation(at) @ (rot or Matrix()) @ Matrix.Diagonal((*sc, 1))); return bm
def tube(pts, r, seg=8, caps=True):
    bm = bmesh.new(); rings = []; P = [Vector(p) for p in pts]; R = r if isinstance(r, (list, tuple)) else [r] * len(P); up = Vector((0, 1, .01)).normalized()
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = d.cross(up).normalized(); b = d.cross(a).normalized(); rings.append([bm.verts.new(p + (a * math.cos(2 * math.pi * k / seg) + b * math.sin(2 * math.pi * k / seg)) * R[i]) for k in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    if caps: bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    return bm
rot = lambda ax, d: Matrix.Rotation(math.radians(d), 4, ax)
# ---------- the jar
part(lathe(PROF, 56, N), 'Body', JAR)
part(lathe([(86, 34), (86, 38.5), (87.5, 40), (90.5, 40), (92, 38.5), (92, 34)], 48, 2.3, cap=False), 'Lid', GOLD)
part(lathe([(91.5, 0), (91.5, 36), (92.5, 37.6), (102, 37.6), (104.5, 36)], 72, 2.3, ridge=.035, cap=False), 'Lid', METAL); part(lathe([(104, 36.8), (106, 34.5), (107.5, 28), (108, 0)], 48, 2.3), 'Lid', METAL)
part(lathe([(107, 12), (109.5, 12), (111, 10.5), (111.4, 0)], 6), 'Lid', GOLD, False)
for i, (a, l, w) in enumerate(((-97, 15, 3.4), (-70, 24, 4.2), (-128, 22, 3.8), (-38, 13, 3.2), (20, 20, 4), (95, 26, 4.2), (150, 14, 3.4), (190, 21, 3.8))):                                    # goo running down from under the lid
    a = math.radians(a); pts = []
    for k in range(9): z = 86 - l * k / 8; x, y = se(rad(z) - w * .35, a); pts.append((x, y, z))
    part(tube(pts, [w * (1.25 - .55 * math.sin(math.pi * k / 8 * .75)) for k in range(9)], 10), 'Body', DRIP); part(ball(w * 1.25, pts[-1], (1, 1, 1.3), 14), 'Body', DRIP)
def qmark(at, s, tilt):                                                                                                                              # a chunky "?", drawn here
    arc = [(-6.2, 5.2), (-5.6, 9.2), (-2.6, 12), (1.4, 12.2), (4.9, 10), (5.9, 6.4), (4.3, 3.2), (1.4, .9), (0, -1.6), (0, -4.0)]; M = Matrix.Translation(at) @ rot('X', 4) @ rot('Y', tilt) @ Matrix.Scale(s, 4)
    part(tube([(x, 0, z) for x, z in arc], 2.35, 8), 'Eyes', INK, M=M @ Matrix.Diagonal((1, .55, 1, 1))); part(ball(2.35, arc_end := (-6.2, 0, 5.2), seg=10), 'Eyes', INK, M=M @ Matrix.Diagonal((1, .55, 1, 1))); part(ball(2.9, (0, 0, -9.2), seg=12), 'Eyes', INK, M=M @ Matrix.Diagonal((1, .55, 1, 1)))
for x, z, r, lid, tilt, s in ((-17.5, 57, 16.5, .30, -8, .93), (18.5, 55, 12.8, .58, 10, .72)):                                                      # lopsided: one big eye with a droopy lid, one small
    y = front(x, z) + 3; part(ball(r, (x, y, z), (1, .62, 1), 28), 'Body', EYE); qmark((x + 1, y - r * .62 + .2, z - 2.4), s, tilt); part(ball(r * 1.09, (x, y, z), (1, .66, 1), 28, cut=lid, rot=rot('Y', tilt)), 'Body', SKIN)
bm = bmesh.new(); top, low = [], []                                                                                                                  # crooked grin, laid on the glass
up_ = lambda u: 33 + 6.5 * u * u + 2.2 * u; dn_ = lambda u: up_(u) - 13.5 * (1 - abs(u) ** 2.4) - .4; HW = 25
for i in range(25): u = -1 + i / 12; x = u * HW; top.append(bm.verts.new((x, front(x, up_(u), 1.0), up_(u)))); low.append(bm.verts.new((x, front(x, dn_(u), 1.0), dn_(u))))
for i in range(24): bm.faces.new((top[i], top[i + 1], low[i + 1], low[i]))
part(bm, 'Body', GUM); part(tube([v for v in [(-HW + 2 * HW * i / 24, front(-HW + 2 * HW * i / 24, up_(-1 + i / 12), .6), up_(-1 + i / 12)) for i in range(25)]], 1.5), 'Body', SKIN); part(tube([(-HW + 2 * HW * i / 24, front(-HW + 2 * HW * i / 24, dn_(-1 + i / 12), .6), dn_(-1 + i / 12)) for i in range(25)], 1.5), 'Body', SKIN)
part(ball(8, (3, front(3, 22, -2.2), 21.5), (1.25, .5, .62), 16), 'Body', TONGUE)
for u, w, h, t in ((-.72, 4.2, 6.5, -6), (-.36, 5.4, 9.5, 5), (.1, 4.4, 6, -4), (.62, 5.6, 8.8, 7)):                                                 # few, big, uneven, gaps between
    x = u * HW; z = up_(u); part(lathe([(1, 0), (1, w * .56), (-h * .5, w * .52), (-h * .86, w * .34), (-h, 0)], 10), 'Body', TOOTH, M=Matrix.Translation((x, front(x, z, 1.4), z)) @ rot('Y', t) @ Matrix.Diagonal((1, .6, 1, 1)))
part(lathe([(1, 0), (1, 2.6), (5.2, 2.2), (7, 0)], 10), 'Body', TOOTH, M=Matrix.Translation((-4.5, front(-4.5, 20.5, 1.4), 19.4)) @ rot('Y', 5) @ Matrix.Diagonal((1, .6, 1, 1)))
for sx in (-1, 1): part(ball(15, (sx * 21, -27, 7), (1, 1.35, .62), 20), 'Body', SKIN); [part(ball(3.6, (sx * 21 + dx, -45.5 + abs(dx) * .3, 5), (1, 1.15, .95), 10), 'Body', TOOTH) for dx in (-8, 0, 8)]
for sx, b in ((1, 'WingL'), (-1, 'WingR')):                                                                                                          # bat wings, one a bit torn
    hand = [(44, 56), (62, 80), (92, 84)]; tips = [(92, 84), (90, 58), (78, 43), (62, 38), (45, 40)]; edge = []
    for (x0, z0), (x1, z1) in zip(tips, tips[1:]):
        dip = 6.5 if sx > 0 else 5; edge += [(x0 + (x1 - x0) * t - dip * math.sin(math.pi * t) * .55, z0 + (z1 - z0) * t + dip * math.sin(math.pi * t) * .8) for t in (0, .2, .4, .6, .8)]
    edge.append(tips[-1]); edge += hand[:2]; bm = bmesh.new(); f = bm.faces.new([bm.verts.new((sx * x, 8, z)) for x, z in edge]); bmesh.ops.triangulate(bm, faces=[f]); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1)
    for v in bm.verts: v.co.y += .0035 * (abs(v.co.x) - 44) ** 2
    g_ = bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=1.6); part(bm, b, SKIN, False); bend = lambda p: (sx * p[0], 8.8 + .0035 * (p[0] - 44) ** 2, p[1])
    part(tube([bend(p) for p in ((40, 52), (52, 68), (62, 80), (76, 84.5), (93, 84))], [4, 3.4, 3.2, 2.6, 1.2]), b, BONE)
    for tx, tz in tips[1:4]: part(tube([bend((62 + (tx - 62) * t, 80 + (tz - 80) * t)) for t in (0, .5, 1)], [2.4, 1.9, .9]), b, BONE)
    part(lathe([(0, 0), (0, 2.4), (6, 1.4), (9, 0)], 8), b, TOOTH, M=Matrix.Translation(bend((62, 80))) @ rot('Y', sx * 12))
SH = []
for i in range(24):                                                                                                                                  # what flies when it bursts: glass and goo, waiting inside the jar
    at = Vector((random.uniform(-22, 22), random.uniform(-22, 22), random.uniform(25, 65))); b = f'Sh{i}'; SH.append((b, at))
    if i % 7 < 4:
        k = random.uniform(13, 23); bm = bmesh.new(); vs = [bm.verts.new((k * math.cos(a) * random.uniform(.7, 1.1), 0, k * math.sin(a) * random.uniform(.7, 1.1))) for a in (0, 1.9, 3.3, 4.8)][:3 + i % 2]; bm.faces.new(vs); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=1.8); part(bm, b, GLASS, False, Matrix.Translation(at) @ rot('Z', random.uniform(0, 360)))
    else: part(ball(random.uniform(8, 15), at, (1, 1, 1.2), 12), b, BLOB)
bpy.ops.object.select_all(action='DESELECT')
for o in PARTS: o.select_set(True)
bpy.context.view_layer.objects.active = PARTS[0]; bpy.ops.object.join(); me = bpy.context.object; me.name = 'SK_MysteryJar'; me.data.name = 'SK_MysteryJar'
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=.003); bpy.ops.object.mode_set(mode='OBJECT')
MF = os.path.join(OUT, 'mesh.blend')                               # Blender orders the faces differently on every run, so a preview reuses the painted mesh itself
if 'nobake' in sys.argv:
    with bpy.data.libraries.load(MF) as (a, b): b.meshes = a.meshes
    for i, m in enumerate(me.data.materials): b.meshes[0].materials[i] = m
    me.data = b.meshes[0]
else: bpy.data.libraries.write(MF, {me.data})
print('JAR', len(me.data.vertices), 'points', len(me.data.polygons), 'triangles')
S.render.engine = 'CYCLES'; S.cycles.samples = 24; S.cycles.use_denoising = False; S.render.bake.margin = 10
def bake(name, which):
    img = bpy.data.images.new(name, TEX, TEX); img.colorspace_settings.name = 'sRGB' if which == 2 else 'Non-Color'
    for m, em, *out in MATS.values(): t = m.node_tree; t.links.new(out[which - 2], em.inputs[0]); i = t.nodes.new('ShaderNodeTexImage'); i.image = img; t.nodes.active = i
    bpy.ops.object.bake(type='EMIT'); img.filepath_raw = os.path.join(OUT, name + '.png'); img.file_format = 'PNG'; img.save(); return img
if 'nobake' in sys.argv: COL, MSK = (bpy.data.images.load(os.path.join(OUT, f'T_Jar_{n}.png')) for n in ('Color', 'Mask')); MSK.colorspace_settings.name = 'Non-Color'
else: COL, MSK = bake('T_Jar_Color', 2), bake('T_Jar_Mask', 3)
one = bpy.data.materials.new('M_MysteryJar'); me.data.materials.clear(); me.data.materials.append(one)
for p in me.data.polygons: p.material_index = 0
# ---------- bones: all hang off Root, each clip gives every bone a move D in jar space
BN = {'Body': (0, 0, 6), 'Lid': (0, 0, 88), 'Eyes': (0, -40, 56), 'WingL': (42, 8, 56), 'WingR': (-42, 8, 56), **{b: tuple(at) for b, at in SH}}
arm = bpy.data.objects.new('Armature', bpy.data.armatures.new('Armature')); S.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
e = arm.data.edit_bones.new('Root'); e.head, e.tail = (0, 0, 0), (0, 0, 6); root = e
for b, at in BN.items(): e = arm.data.edit_bones.new(b); e.head = at; e.tail = Vector(at) + Vector((0, 0, 8)); e.parent = root
bpy.ops.object.mode_set(mode='OBJECT'); me.parent = arm; md = me.modifiers.new('Armature', 'ARMATURE'); md.object = arm; T = Matrix.Translation
def about(p, *Ms):                                                                                                                                   # turn / scale around a point
    M = T(p)
    for m in Ms: M = M @ m
    return M @ T(-Vector(p))
sc = lambda x, y, z: Matrix.Diagonal((x, y, z, 1)); smooth = lambda a, b, v: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (v - a) / (b - a)))); FLY = {b: (Vector((at.x, at.y, 0)).normalized() * random.uniform(90, 330) + Vector((0, 0, random.uniform(120, 420))), random.uniform(-900, 900), random.choice('XYZ'), random.uniform(.75, 1.0)) for b, at in SH}
CLIPS = {'Idle': (2.4, True), 'Walk': (.6, True), 'Open': (3.6, False)}; GONE = sc(.001, .001, .001)
def moves(clip, t):
    w = 2 * math.pi; D = {b: about(at, GONE) for b, at in SH}; base = (0, 0, 0); flap = 0; look = 0; lid = Matrix()
    if clip == 'Idle':
        s = math.sin(w * t / 1.2); r = smooth(1.35, 1.45, t) * (1 - smooth(1.85, 1.98, t)); j = math.sin(w * t * 5)                                   # something bumps the lid from inside
        B = about(base, rot('Y', 2.2 * r * j), sc(1 - .014 * s, 1 - .014 * s, 1 + .028 * s + .02 * r)); lid = T((0, 0, 4.5 * r * abs(j))) @ about(BN['Lid'], rot('Y', 6 * r * j), rot('X', 4 * r * math.cos(w * t * 5))); flap = 13 * math.sin(w * t / 1.2 + .8) + 8 * r * j
        look = 2.6 * (smooth(.3, .42, t) - 2 * smooth(.95, 1.1, t) + smooth(2.1, 2.3, t))
    elif clip == 'Walk':
        u = t / .6; h = max(0, math.sin(math.pi * min(1, u / .72))) if u < .72 else 0; sq = math.sin(math.pi * (u - .72) / .28) if u >= .72 else 0                                                       # hop, then squash on landing
        B = T((0, 0, 17 * h)) @ about(base, rot('X', 4 - 8 * math.cos(w * u)), sc(1 + .09 * sq - .04 * h, 1 + .09 * sq - .04 * h, 1 - .13 * sq + .06 * h)); lid = T((0, 0, 3.5 * max(0, math.sin(math.pi * min(1, max(0, (u - .3) / .5)))))); flap = 34 * math.cos(w * u)
    else:
        a = min(1, t / BURST); A = 1.2 + 11 * a ** 2.2; j, j2 = math.sin(w * (5 * t + 1.3 * t * t)), math.sin(w * (4.3 * t + 1.1 * t * t) + 1); fat = 1 + .17 * a ** 3 + .02 * j2 * a
        if t < BURST: B = T((0, 0, 7 * a ** 2 * abs(j))) @ about(base, rot('Y', A * j), rot('X', .7 * A * j2), sc(fat, fat, 1 + .06 * a * j)); lid = T((0, 0, 9 * a * abs(j2))) @ about(BN['Lid'], rot('Y', A * j2)); flap = 30 * j * (.4 + a); look = 3 * j2 * a
        else:
            q = t - BURST; B = about((0, 0, 45), sc(*[1.25 * max(.0008, 1 - q / .07)] * 3)); fade = max(.001, 1 - smooth(.72, 1.05, q)); D['Lid'] = T((22 * q, 14 * q, 430 * q - 490 * q * q)) @ about(BN['Lid'], rot('X', 620 * q), rot('Y', 240 * q), sc(fade, fade, fade))
            for b, at in SH: v, spin, ax, k = FLY[b]; f = k * max(.001, 1 - smooth(.55, 1.05, q)); D[b] = T(v * q + Vector((0, 0, -490 * q * q))) @ about(at, rot(ax, spin * q), sc(f, f, f))
    D['Body'] = B; D.setdefault('Lid', B @ lid); D['Eyes'] = B @ T((look, 0, 0)); D['WingL'] = B @ about(BN['WingL'], rot('Y', flap), rot('Z', flap * .35)); D['WingR'] = B @ about(BN['WingR'], rot('Y', -flap), rot('Z', -flap * .35)); return D
for clip, (dur, loop) in CLIPS.items():
    if loop: a, b = moves(clip, 0), moves(clip, dur - 1e-6); assert all(max(abs(a[k][i][j] - b[k][i][j]) for i in range(4) for j in range(4)) < .35 for k in a), clip + ' jumps at the loop'
def key(clip, f):
    for b, D in moves(clip, f / FPS).items():
        p = arm.pose.bones[b]; R = arm.data.bones[b].matrix_local; p.rotation_mode = 'QUATERNION'; p.matrix_basis = R.inverted() @ D @ R; [p.keyframe_insert(c, frame=f) for c in ('location', 'rotation_quaternion', 'scale')]
def export(path, anim):
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); me.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, path), use_selection=True, add_leaf_bones=False, mesh_smooth_type='FACE', bake_anim=anim, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_simplify_factor=0)
export('SK_MysteryJar.fbx', False)
if 'preview' in sys.argv:
    t = one.node_tree or (setattr(one, 'use_nodes', True) or one.node_tree); one.use_nodes = True; t = one.node_tree; n = t.nodes; bs = n['Principled BSDF'] if 'Principled BSDF' in n else n.new('ShaderNodeBsdfPrincipled'); ic, im = n.new('ShaderNodeTexImage'), n.new('ShaderNodeTexImage'); ic.image, im.image = COL, MSK
    sp = n.new('ShaderNodeSeparateColor'); t.links.new(im.outputs[0], sp.inputs[0]); tint = n.new('ShaderNodeRGB'); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; t.links.new(sp.outputs[0], mx.inputs[0]); t.links.new(ic.outputs[0], mx.inputs[6]); t.links.new(tint.outputs[0], mx.inputs[7]); t.links.new(mx.outputs[2], bs.inputs['Base Color'])
    t.links.new(mx.outputs[2], bs.inputs['Emission Color']); gl = n.new('ShaderNodeMath'); gl.operation = 'MULTIPLY'; gl.inputs[1].default_value = 1.1; t.links.new(sp.outputs[1], gl.inputs[0]); t.links.new(gl.outputs[0], bs.inputs['Emission Strength']); bs.inputs['Roughness'].default_value = .28
    S.view_settings.view_transform = 'Standard'; S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (.42, .50, .72, 1); S.world.node_tree.nodes['Background'].inputs[1].default_value = .7
    sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 3.2; sun.data.angle = .1; sun.rotation_euler = (math.radians(48), 0, math.radians(-32)); S.collection.objects.link(sun); cam = bpy.data.objects.new('C', bpy.data.cameras.new('C')); S.collection.objects.link(cam); S.camera = cam; cam.data.clip_end = 5000; cam.data.lens = 60
    bpy.ops.mesh.primitive_plane_add(size=4000); gm = bpy.data.materials.new('g'); gm.use_nodes = True; gm.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.05, .13, .05, 1); bpy.context.object.data.materials.append(gm)
    def shot(name, clip, tm, yaw, col, far=330, z=62, res=(560, 620)):
        arm.animation_data_clear(); key(clip, round(tm * FPS)); S.frame_set(round(tm * FPS)); tint.outputs[0].default_value = (*col, 1); a = math.radians(yaw); cam.location = (far * math.sin(a), -far * math.cos(a), z + far * .16); cam.rotation_euler = (Vector((0, 0, z - 4)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); S.render.resolution_x, S.render.resolution_y = res; S.render.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True)
    S.cycles.samples = 40; S.cycles.use_denoising = True; TIER = {'Rare': (.06, .32, 1), 'Epic': (.52, .09, 1), 'Legendary': (1, .55, .02), 'Mythic': (1, .04, .07), 'Secret': (.05, .05, .075), 'Extraordinary': (1, .2, 0)}
    if 'tiers' in sys.argv: [shot('tier_' + k, 'Idle', .1, 18, c, res=(420, 480)) for k, c in TIER.items()]
    elif 'open' in sys.argv: [shot(f'open_{i}', 'Open', tm, 14, TIER['Epic'], 520, 95, (420, 480)) for i, tm in enumerate((1.0, 2.2, 2.47, 2.57, 2.75, 3.0))]
    else: [shot(f'look_{i}', c, tm, y, TIER['Epic']) for i, (c, tm, y) in enumerate((('Idle', .1, 0), ('Idle', 1.55, 32), ('Walk', .2, -55), ('Idle', .1, 180)))]
    sys.exit()
for clip, (dur, loop) in CLIPS.items():
    arm.animation_data_clear(); act = bpy.data.actions.new('A_Jar_' + clip); arm.animation_data_create().action = act; S.frame_start, S.frame_end = 0, round(dur * FPS); [key(clip, f) for f in range(S.frame_end + 1)]; export(f'A_Jar_{clip}.fbx', True); print('CLIP', clip, S.frame_end, 'frames'); arm.animation_data_clear(); bpy.data.actions.remove(act)
