"""Shop pieces built from clean shapes and solid colours, no colour texture at all (zaiyh, playtest 5: "I'd rather you just make it yourself").
His Fortnite runs Textures LOW, where a 4K sheet loads at a few hundred pixels; shapes and flat colours stay sharp on every setting.
Soft shadows are baked into the vertex colours. Front = -Y (= +Y in Unreal). Slots = colour names, see uefn/import_crisp.py.
blender.exe -b -P crisp_props.py -- <out_dir> [LabStore|Keypad ...]"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:]; OUT = os.path.abspath(A[0]); ONLY = A[1:]; os.makedirs(OUT, exist_ok=True)
COL = {'Purple': (.22, .035, .50), 'Violet': (.48, .13, .85), 'Night': (.045, .02, .11), 'Teal': (.02, .42, .42), 'Brass': (.80, .43, .07), 'Steel': (.30, .33, .40), 'Cream': (.90, .83, .68),
       'Red': (.75, .05, .05), 'Orange': (.95, .28, .02), 'Leaf': (.10, .55, .05), 'GGreen': (.25, 1, .10), 'GPink': (1, .12, .65), 'GCyan': (.08, .75, 1), 'GGold': (1, .62, .10), 'GCream': (1, .93, .78), 'Glass': (.6, .85, .95)}
FONT = None; PARTS = []; M4 = Matrix.Identity(4)

def reset():
    global FONT
    bpy.ops.wm.read_factory_settings(use_empty=True); PARTS.clear(); random.seed(5); FONT = bpy.data.fonts.load('C:/Windows/Fonts/impact.ttf')
    for n, c in COL.items():
        m = bpy.data.materials.new(n); m.diffuse_color = (*c, 1); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = .45
        if n[0] == 'G' and n[1].isupper(): b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = 2.5
        if n == 'Glass': b.inputs['Alpha'].default_value = .25
def add(bm, mat, smooth=True, M=None):
    if M: bm.transform(M)
    bm.transform(M4); me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o)
    me.materials.append(bpy.data.materials[mat]); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); PARTS.append(o); return o
def rbox(x0, x1, y0, y1, z0, z1, mat, r=.04, seg=2, M=None, corner=0, axis=1):   # corner: big rounding of the edges along `axis`
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0)))
    if corner: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs((e.verts[0].co - e.verts[1].co)[axis]) > 1e-5], offset=corner, segments=5, affect='EDGES', profile=.5, clamp_overlap=True)
    r = min(r, .45 * min(x1 - x0, y1 - y0, z1 - z0))
    if r > 0: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .6], offset=r, segments=seg, affect='EDGES', profile=.5, clamp_overlap=True)
    return add(bm, mat, M=M)
def lathe(prof, mat, at=(0, 0, 0), n=20, M=None):   # prof = [(radius, z)...]
    bm = bmesh.new(); R = []
    for r, z in prof: R.append([bm.verts.new((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z)) for k in range(n)] if r > 1e-4 else [bm.verts.new((0, 0, z))])
    for a, b in zip(R, R[1:]):
        for k in range(n):
            q = [a[k % len(a)], a[(k + 1) % len(a)], b[(k + 1) % len(b)], b[k % len(b)]]; q = list(dict.fromkeys(q))
            if len(q) > 2: bm.faces.new(q)
    for e, flip in ((R[0], 1), (R[-1], 0)):
        if len(e) > 1: bm.faces.new(e[::-1] if flip else e)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); T = Matrix.Translation(at); return add(bm, mat, M=T @ M if M else T)
def cyl(r, z0, z1, mat, at=(0, 0, 0), n=20, b=.02, M=None): return lathe([(r - b, z0), (r, z0 + b), (r, z1 - b), (r - b, z1)], mat, at, n, M)
def ball(r, mat, at, n=12, sq=1): q = 4 if r < .06 else 8; return lathe([(r * math.sin(math.pi * k / q), -r * sq * math.cos(math.pi * k / q)) for k in range(q + 1)], mat, at, min(n, 8) if r < .06 else n)
def tube(pts, r, mat, n=10):
    bm = bmesh.new(); prev = None; P = [Vector(p) for p in pts]
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = d.orthogonal().normalized() if prev is None else (u - d * u.dot(d)).normalized(); v = d.cross(u)
        q = [bm.verts.new(p + r * (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n))) for k in range(n)]
        if prev: [bm.faces.new((prev[k], prev[(k + 1) % n], q[(k + 1) % n], q[k])) for k in range(n)]
        else: bm.faces.new(q[::-1])
        prev = q
    bm.faces.new(prev); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return add(bm, mat)
def arc(a, b, c, n=8): a, b, c = map(Vector, (a, b, c)); return [(1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for t in (k / n for k in range(n + 1))]
def text(s, h, depth, mat, M, grow=0.0, res=3):   # stands on the XZ plane facing -Y, centred
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.font = FONT; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.size = h / .79; c.extrude = depth / 2; c.offset = grow - min(.008, h * .025); c.bevel_depth = min(.012, h * .03); c.bevel_resolution = 1; c.resolution_u = res
    o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh().copy(); bpy.data.objects.remove(o)
    bm = bmesh.new(); bm.from_mesh(me); return add(bm, mat, smooth=False, M=M @ Matrix.Rotation(math.pi / 2, 4, 'X'))
T = lambda x, y, z: Matrix.Translation((x, y, z))

def flask(x, y, z, s, liquid):   # round-bottomed potion with glowing liquid
    lathe([(.05 * s, 0), (.30 * s, .03 * s), (.34 * s, .12 * s), (.30 * s, .26 * s), (.12 * s, .52 * s), (.10 * s, .56 * s)], liquid, (x, y, z), 16)
    lathe([(.10 * s, .55 * s), (.10 * s, .74 * s), (.145 * s, .76 * s), (.145 * s, .81 * s), (.10 * s, .82 * s)], 'Cream', (x, y, z), 14); cyl(.085 * s, .80 * s, .93 * s, 'Brass', (x, y, z), 12, .015 * s)
def jar(x, y, z, s, liquid):     # straight jar, brass lid, a small eye looking out
    cyl(.24 * s, 0, .07 * s, 'Steel', (x, y, z), 16, .02 * s); cyl(.215 * s, .06 * s, .56 * s, liquid, (x, y, z), 16, .03 * s); cyl(.25 * s, .55 * s, .68 * s, 'Brass', (x, y, z), 16, .025 * s); ball(.05 * s, 'Purple', (x, y, z + .72 * s))
    ball(.10 * s, 'Cream', (x, y - .17 * s, z + .32 * s), 12); ball(.055 * s, 'Night', (x, y - .245 * s, z + .32 * s), 10)
def gift(x, y, z, w, h, mat, rib):
    rbox(x - w / 2, x + w / 2, y - w / 2, y + w / 2, z, z + h * .8, mat, .02); rbox(x - w * .55, x + w * .55, y - w * .55, y + w * .55, z + h * .76, z + h, mat, .02)
    for a in (1, 0): rbox(x - (w * .565 if a else w * .09), x + (w * .565 if a else w * .09), y - (w * .09 if a else w * .565), y + (w * .09 if a else w * .565), z - .001, z + h * 1.015, rib, .01)
    for sx in (-1, 1): tube([(x, y, z + h), (x + sx * w * .16, y, z + h * 1.28), (x + sx * w * .34, y, z + h * 1.22), (x + sx * w * .22, y, z + h * 1.05), (x, y, z + h)], w * .05, rib, 8)

def labstore():
    rnd = random.Random(2)
    # floor, back and side walls
    rbox(-3.85, 3.85, -2.45, 2.45, 0, .16, 'Steel', .05, corner=.35, axis=2); rbox(-3.7, 3.7, -2.3, 2.3, .15, .22, 'Purple', .02, corner=.3, axis=2)
    rbox(-3.45, 3.45, 1.75, 2.05, .2, 3.45, 'Purple', .05)
    for sx in (-1, 1):
        rbox(sx * 3.45 - .13, sx * 3.45 + .13, -.35, 2.05, .2, 3.45, 'Purple', .05); rbox(sx * 3.60 - .06, sx * 3.60 + .06, -.1, 1.75, .75, 2.95, 'Teal', .03, corner=.18, axis=0)
        rbox(sx * 3.64 - .06, sx * 3.64 + .06, .05, 1.6, .9, 2.8, 'Violet', .03, corner=.14, axis=0)
        for z in (.3, 3.3): tube([(sx * 3.6, -.3, z), (sx * 3.6, 2.02, z)], .06, 'Brass')
    # the back, seen from the grass: framed panels, a door, pipes and a fan
    for x, w in ((-2.35, 1.7), (2.35, 1.7)): rbox(x - w / 2 - .09, x + w / 2 + .09, 2.0, 2.10, .55, 3.05, 'Brass', .03, corner=.2); rbox(x - w / 2, x + w / 2, 2.03, 2.14, .64, 2.96, 'Teal', .03, corner=.16)
    rbox(-.75, .75, 2.0, 2.12, .2, 2.6, 'Brass', .03, corner=.25); rbox(-.62, .62, 2.05, 2.16, .2, 2.47, 'Violet', .03, corner=.2); ball(.07, 'Brass', (.44, 2.2, 1.25)); rbox(-.35, .35, 2.12, 2.18, 1.65, 2.15, 'GCyan', .02, corner=.1)
    rot = Matrix.Rotation(-math.pi / 2, 4, 'X'); lathe([(.62, 0), (.62, .10), (.50, .12), (.48, .04)], 'Brass', (-2.35, 2.12, 1.95), 28, rot); [rbox(-.09, .09, .02, .46, .02, .06, 'Steel', .01, M=T(-2.35, 2.12, 1.95) @ rot @ Matrix.Rotation(k * math.pi / 3, 4, 'Z')) for k in range(6)]; ball(.12, 'Brass', (-2.35, 2.2, 1.95))
    for z, m in ((1.2, 'Brass'), (1.55, 'Steel'), (1.9, 'GGreen'), (2.25, 'Steel')): tube([(1.7, 2.22, z), (3.0, 2.22, z)], .07, m)
    for x in (1.7, 3.0): tube([(x, 2.22, .8), (x, 2.22, 2.7)], .10, 'Brass')
    # inside: lit shelves full of stock
    rbox(-3.3, 3.3, 1.70, 1.77, .3, 3.35, 'Violet', .01)
    for i, z in enumerate((1.25, 1.95, 2.65)):
        rbox(-3.2, 3.2, 1.05, 1.75, z, z + .09, 'Cream', .02); rbox(-3.2, 3.2, 1.02, 1.07, z - .02, z + .11, 'Brass', .01); rbox(-3.1, 3.1, 1.66, 1.71, z + .50, z + .55, 'GGold', .01)
        for k in range(9):
            x = -2.8 + k * .7; c = ('GGreen', 'GPink', 'GCyan', 'GGold')[(k + i) % 4]; kind = (k + 2 * i) % 3
            if kind == 0: flask(x, 1.38, z + .09, .62, c)
            elif kind == 1: jar(x, 1.38, z + .09, .74, c)
            else: gift(x, 1.38, z + .09, .36, .34, ('Violet', 'Teal', 'Red')[(k + i) % 3], 'Brass')
    # counter
    rbox(-3.45, 3.45, -2.0, -1.25, .2, 1.05, 'Purple', .05); rbox(-3.7, 3.7, -2.25, -1.05, 1.03, 1.19, 'Cream', .06, 3); rbox(-3.62, 3.62, -2.18, -1.12, .97, 1.05, 'Brass', .03); rbox(-3.55, 3.55, -2.1, -1.2, .2, .34, 'Steel', .03)
    for k in range(5):
        x = -2.72 + k * 1.36; rbox(x - .60, x + .60, -2.07, -1.95, .40, .93, 'Brass', .02, corner=.12); rbox(x - .53, x + .53, -2.11, -1.95, .46, .87, 'Teal' if k % 2 else 'Violet', .02, corner=.09)
        if k == 2: text('OPEN', .27, .05, 'GGold', T(x, -2.13, .665))
        else: ball(.13, ('GGreen', 'GPink', 0, 'GCyan', 'GGold')[k], (x, -2.09, .665), 14)
    # tube columns with glowing slime, front corners
    for sx, c in ((-1, 'GGreen'), (1, 'GPink')):
        x = sx * 3.32; cyl(.33, 1.18, 1.38, 'Brass', (x, -1.65, 0), 24); cyl(.21, 1.36, 2.75, c, (x, -1.65, 0), 20, .06); cyl(.27, 1.36, 3.05, 'Glass', (x, -1.65, 0), 24); cyl(.33, 3.0, 3.42, 'Brass', (x, -1.65, 0), 24)
        for z in (1.9, 2.45): lathe([(.27, z), (.31, z + .02), (.31, z + .08), (.27, z + .10)], 'Steel', (x, -1.65, 0), 24)
        tube([(sx * 3.45, 1.9, 3.3), (sx * 3.45, -1.65, 3.3)], .08, 'Brass')
    # stock on the counter: big jars left, till in the middle, gifts right
    for x, s, c in ((-2.7, 1.05, 'GPink'), (-2.08, .82, 'GCyan'), (-1.55, 1.0, 'GGreen')): jar(x, -1.62, 1.19, s, c)
    rbox(-.45, .45, -1.85, -1.3, 1.19, 1.45, 'Violet', .04); rbox(-.40, .40, -1.42, -1.28, 1.42, 1.86, 'Violet', .04, corner=.08); rbox(-.32, .32, -1.45, -1.40, 1.50, 1.78, 'GGreen', .01, corner=.05)
    [rbox(-.33 + .17 * i, -.21 + .17 * i, -1.80 + .15 * j, -1.70 + .15 * j, 1.44, 1.49, 'Cream' if i < 3 else 'Orange', .015) for i in range(4) for j in range(2)]
    gift(1.35, -1.62, 1.19, .46, .42, 'Violet', 'Brass'); gift(2.0, -1.62, 1.19, .62, .56, 'Teal', 'Brass'); gift(2.62, -1.6, 1.19, .42, .38, 'Red', 'Cream')
    # roof and awning: curved stripes with round ends
    rbox(-3.75, 3.75, -1.35, 2.25, 3.42, 3.60, 'Night', .05); rbox(-3.82, 3.82, -1.42, 2.32, 3.56, 3.68, 'Brass', .04)
    n = 12; w = 7.8 / n; prof = [(-1.30 - 1.28 * math.sin(t * math.pi / 2 / 8 * 1.0), 3.66 - .82 * (1 - math.cos(t * math.pi / 2 / 8)) - .10 * t / 8) for t in range(9)]
    for k in range(n):
        x0, x1 = -3.9 + k * w, -3.9 + (k + 1) * w; bm = bmesh.new(); up = [[bm.verts.new((x, y, z)) for x in (x0, x1)] for y, z in prof]; y, z = prof[-1]
        for a, b in zip(up, up[1:]): bm.faces.new((a[0], b[0], b[1], a[1]))
        sc = [bm.verts.new((x0 + w / 2 - w / 2 * math.cos(math.pi * j / 10), y - .01, z - .27 * math.sin(math.pi * j / 10) - .06)) for j in range(11)]; bm.faces.new([up[-1][0]] + sc + [up[-1][1]])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g = bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=.05); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); add(bm, 'Cream' if k % 2 else 'Violet')
    for x in (-2.2, 0, 2.2): tube([(x, -1.75, 3.35), (x, -1.75, 2.98)], .02, 'Night'); lathe([(.05, .30), (.10, .24), (.24, .06), (.26, 0), (.22, 0)], 'Brass', (x, -1.75, 2.72)); ball(.14, 'GGold', (x, -1.75, 2.72))
    # sign
    rbox(-2.95, 2.95, -1.42, -1.10, 3.62, 4.98, 'Brass', .05, corner=.34); rbox(-2.80, 2.80, -1.47, -1.15, 3.76, 4.84, 'Night', .03, corner=.26)
    text('LAB  STORE', 1.0, .10, 'Violet', T(.04, -1.48, 4.26), grow=.05); text('LAB  STORE', 1.0, .14, 'GCream', T(0, -1.52, 4.30))
    P = [(-2.55 + 5.1 * k / 14, 4.915) for k in range(15)] + [(-2.55 + 5.1 * k / 14, 3.69) for k in range(15)]
    for x, z in P: ball(.045, 'GGold', (x, -1.45, z), 8)
    for sx, c in ((-1, 'GGreen'), (1, 'GPink')): rbox(sx * 3.25 - .27, sx * 3.25 + .27, -1.1, -.56, 3.66, 3.78, 'Steel', .03); flask(sx * 3.25, -.83, 3.78, 1.25, c)
    for sx in (-1, 1): tube(arc((sx * 1.2, .9, 3.6), (sx * 1.2, .9, 4.4), (sx * .5, .9, 4.4)), .13, 'Steel', 12); cyl(.18, 3.64, 3.76, 'Brass', (sx * 1.2, .9, 0))
    cyl(.55, 3.66, 3.80, 'Brass', (0, .9, 0), 28); cyl(.46, 3.78, 4.75, 'GCyan', (0, .9, 0), 24, .08); lathe([(.55, 4.7), (.55, 4.82), (.30, 5.02), (0, 5.08)], 'Purple', (0, .9, 0), 28)

def keypad():
    global M4
    lathe([(.95, 0), (1.05, .04), (1.05, .14), (.98, .18)], 'Steel', n=36); lathe([(.90, .16), (.90, .26), (.55, .40), (.42, .44)], 'Purple', n=36); lathe([(.92, .15), (.96, .19), (.92, .23)], 'Brass', n=36)
    for k in range(8): ball(.05, 'Brass', (.76 * math.cos(k * math.pi / 4 + .39), .76 * math.sin(k * math.pi / 4 + .39), .335), 10)
    cyl(.34, .40, 1.35, 'Steel', n=28); cyl(.42, .52, .68, 'Teal', n=28); cyl(.39, .78, .84, 'GGreen', n=28, b=.01); cyl(.42, .94, 1.10, 'Teal', n=28)
    for sx in (-1, 1): tube(arc((sx * .30, .10, .5), (sx * .85, .25, .7), (sx * .62, .22, 1.5)), .06, 'Brass')
    M4 = T(0, .05, 1.22) @ Matrix.Rotation(math.radians(-16), 4, 'X')
    rbox(-.98, .98, -.17, .20, 0, 2.62, 'Brass', .05, 3, corner=.24); rbox(-.90, .90, -.24, .10, .08, 2.54, 'Purple', .05, 3, corner=.20); rbox(-.70, .70, .10, .30, .35, 2.2, 'Teal', .05, corner=.15)
    rbox(-.76, .76, -.29, -.15, 1.92, 2.40, 'Steel', .03, corner=.08); rbox(-.70, .70, -.305, -.15, 1.98, 2.34, 'Night', .015, corner=.06)
    for k in range(4): text('*', .30, .02, 'GGreen', T(-.45 + .30 * k, -.315, 2.11))
    K = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'DEL', '0', 'OK']
    for i, s in enumerate(K):
        x, z = -.50 + .50 * (i % 3), 1.60 - .435 * (i // 3); m = {'DEL': 'Orange', 'OK': 'Leaf'}.get(s, 'Cream'); rbox(x - .215, x + .215, -.27, -.15, z - .185, z + .185, 'Night', .02, corner=.07); rbox(x - .185, x + .185, -.35, -.20, z - .155, z + .155, m, .035, 3, corner=.06)
        text(s, .21 if len(s) == 1 else .135, .03, 'Cream' if len(s) > 1 else 'Night', T(x, -.355, z))
    for sx in (-1, 1):
        for z in (.18, 2.44): ball(.045, 'Brass', (sx * .80, -.245, z), 10)
    tube([(0, .02, 2.6), (0, .02, 2.86)], .035, 'Steel'); ball(.11, 'GGreen', (0, .02, 2.95), 14); M4 = Matrix.Identity(4)

for name, fn in (('LabStoreStall', labstore), ('KeypadStand', keypad)):
    if ONLY and name not in ONLY: continue
    reset(); fn(); bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in PARTS]; bpy.context.view_layer.objects.active = PARTS[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = 'SM_' + name; me = o.data
    bpy.ops.object.transform_apply(); t = o.modifiers.new('t', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
    me.uv_layers.new(name='UVMap'); C = me.color_attributes.new('AO', 'BYTE_COLOR', 'CORNER'); me.color_attributes.active_color = C; S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = 48; S.cycles.device = 'CPU'
    S.world = bpy.data.worlds.new('w'); S.world.light_settings.distance = .7
    bpy.ops.object.bake(type='AO', target='VERTEX_COLORS'); v = [0.0] * (4 * len(C.data)); C.data.foreach_get('color', v); print('CP', name, 'tris', len(me.polygons), 'size', [round(d, 2) for d in o.dimensions], 'shade', round(min(v[::4]), 2), round(sum(v[::4]) / len(C.data), 2), 'slots', [m.name for m in me.materials])
    bpy.ops.export_scene.fbx(filepath=f'{OUT}/SM_{name}.fbx', use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE', use_triangles=True, colors_type='LINEAR', bake_space_transform=False)
    S.world.use_nodes = True; S.world.node_tree.nodes['Background'].inputs[0].default_value = (.45, .6, .9, 1); S.world.node_tree.nodes['Background'].inputs[1].default_value = .8
    L = bpy.data.lights.new('l', 'SUN'); L.energy = 3; L.angle = .1; l = bpy.data.objects.new('l', L); l.rotation_euler = (.8, .2, -.5); bpy.context.collection.objects.link(l); cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); bpy.context.collection.objects.link(cam); S.camera = cam
    S.view_settings.view_transform = 'Standard'; S.cycles.samples = 24; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = 900, 640; big = max(o.dimensions); H = o.dimensions.z
    for i, ang in enumerate((-18, 200)):
        d = big * 1.75; e = Vector((d * math.sin(math.radians(ang)), -d * math.cos(math.radians(ang)), H * .62)); cam.location = e; cam.rotation_euler = (Vector((0, 0, H * .47)) - e).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = 42
        S.render.filepath = f'{OUT}/{name}_{i}.png'; bpy.ops.render.render(write_still=True)
