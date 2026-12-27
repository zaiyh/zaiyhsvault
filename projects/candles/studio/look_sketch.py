"""Candles: colour sketches for the stage 2 look page (signature images, one staging test, cast as black shapes). NOT the look: Studio makes the picture.
blender -b -P projects/candles/studio/look_sketch.py -- <out folder> [names]      Lights, cakes and props come from cake_test.py."""
import sys
from pathlib import Path
_a = sys.argv[sys.argv.index("--") + 1:]; _want = _a[1:]; sys.argv = sys.argv[:sys.argv.index("--") + 1] + [_a[0], "nothing"]
_f = Path(__file__).resolve().parent / "cake_test.py"; exec(compile(_f.read_text(encoding="utf-8"), str(_f), "exec"), globals())
SK, RED, GOWN, CREAM, YEL, PLUM, LILAC, WHITE = (240, 200, 168), (190, 48, 46), (138, 30, 36), (232, 222, 202), (240, 192, 50), (112, 62, 84), (176, 150, 196), (244, 242, 236)
BROWN, DARK = (92, 62, 42), (74, 48, 36)
def fig(who, x, y, z, yaw=0, face="u", ra=(0, 0), la=(0, 0), lean=0, down=0, morning=False, night=False, step=0, turn=0):
    """yaw 0 faces the lens (-Y). ra/la = (up toward the front, out to the side) in degrees; z = floor."""
    k = {"Boy": .75, "F1": .75, "F2": .72, "Gran": .88}.get(who, 1.0); top, leg, hair = {"Boy": ((CREAM if night else GOWN) if (night or morning) else RED, CREAM if (night or morning) else (70, 60, 66), BROWN), "Mum": (YEL, PLUM, DARK), "Baker": ((150, 140, 132), (72, 66, 68), (130, 126, 122)), "Gran": (LILAC, (96, 84, 100), WHITE), "F1": ((104, 140, 96), (76, 70, 70), (60, 44, 36)), "F2": ((206, 120, 96), (84, 74, 78), (150, 104, 62)), "Old": ((120, 100, 84), (80, 72, 70), WHITE), "N1": ((150, 104, 92), (78, 70, 74), (70, 50, 40)), "N2": ((118, 126, 104), (78, 70, 74), (112, 80, 54))}[who]
    B = T((x, y, z)) @ R("Z", yaw); H = B @ T((0, 0, 2 * k)) @ R("X", lean); q = lambda M, s, c, **o: box(M, tuple(v * k for v in s), c, **o); t = lambda a, b, c: T((a * k, b * k, c * k))
    q(H @ t(0, 0, 1), (2, 1, 2), top)
    for s in (-1, 1): q(B @ t(s * .5, 0, 2) @ R("X", s * step) @ t(0, 0, -1), (.96, .96, 2), leg)
    for s, (up, out) in ((-1, ra), (1, la)):
        A = H @ t(s * 1.5, 0, 1.8) @ R("Y", -s * out) @ R("X", -up); q(A @ t(0, 0, -.75), (.94, .94, 1.9), top); q(A @ t(0, 0, -1.72), (.8, .8, .2), SK)
        if who == "Mum": q(A @ t(0, 0, -1.45), (1.02, 1.02, .4), WHITE)
        if night and who == "Boy": [q(A @ t(0, 0, -.3 - .45 * i), (.97, .97, .05), (206, 120, 108)) for i in range(3)]
    if who == "Boy" and (night or morning): [q(H @ t(s * .27, -.52, 1.86) @ R("Y", s * -50), (.2, .1, .56), RED) for s in (-1, 1) if night]; [q(H @ t(s * .97, -.02, 1), (.08, 1.02, 2.02), RED) for s in (-1, 1) if night]
    if who == "Boy" and morning: q(H @ t(0, -.5, 1.35), (.5, .05, 1.3), CREAM)
    h = H @ t(0, 0, 2.62) @ R("Z", turn) @ R("X", down); q(h, (1.24, 1.24, 1.24), SK, ball=True)
    if who != "Old": q(h @ t(0, .18, .24), (1.46, 1.36, 1.2), hair, ball=True)
    else: [q(h @ t(s * .58, .2, .0), (.4, .7, .6), hair, ball=True) for s in (-1, 1)]
    dk = (30, 26, 26); f = .6
    for s in (-1, 1): q(h @ t(s * .24, -f + .03, .02), (.18, .1, .32 if face in "oO" else .25), dk, ball=True); q(h @ t(s * .25, -f + .03, .29) @ R("Y", s * {"o": 14, "O": 8, "n": 16, "u": 4, "-": 6}[face]), (.3, .08, .07), dk)
    if face in "oO": q(h @ t(0, -f + .05, -.27), (.2, .1, .22) if face == "o" else (.42, .12, .34), dk, ball=True)
    elif face == "-": q(h @ t(0, -f + .04, -.27), (.32, .07, .07), dk)
    else: [q(h @ t(s * .1, -f + .04, -.27) @ R("Y", s * (-24 if face == "u" else 24)), (.24, .07, .07), dk) for s in (-1, 1)]
    if who == "Boy" and not (night or morning): crown(h @ t(0, .12, .62), .74 * k, .3 * k, .42 * k)
    if who == "Mum": q(h @ t(0, .1, 1.0), (.75, .75, .6), hair, ball=True); q(B @ t(0, 0, 1.45), (2.3, 1.3, 1.3), PLUM); q(B @ t(0, 0, 1.0), (2.7, 1.6, .7), PLUM)
    if who == "Baker": q(H @ t(0, -.3, .75), (2.5, 1.7, 2.0), top, ball=True); q(H @ t(0, -1.05, .3), (1.8, .2, 2.7), WHITE); q(H @ t(0, -.2, -.4), (2.7, 1.5, 1.1), WHITE); q(h @ t(0, -.1, .62), (1.7, 1.75, .36), WHITE, ball=True); q(h @ t(0, -.62, -.12), (.62, .16, .2), (170, 168, 164), ball=True)
    if who == "Gran": q(B @ t(0, 0, 1.0), (2.5, 1.5, 2.0), leg); q(B @ t(0, 0, .5), (3.0, 1.8, 1.0), leg); q(H @ t(0, 0, 1.1), (3.1, 1.5, 1.2), LILAC, ball=True); q(H @ t(0, -.1, .3) @ R("Y", 45), (1.5, 1.2, 1.5), LILAC); q(h @ t(0, .5, .62), (.7, .7, .6), WHITE, ball=True)
    if who in ("F1", "F2"): cone(h @ t(0, 0, 1.15), .42 * k, 1.05 * k, (214, 96, 88) if who == "F1" else (120, 164, 120))
    if who == "Old": q(H @ t(-.5, -.56, 1.35), (.95, .14, .95), (196, 60, 60), ball=True); q(B @ t(2.55, -.4, 1.3), (.2, .2, 2.6), (90, 64, 48)); q(B @ t(2.3, -.4, 2.6), (.7, .2, .2), (90, 64, 48)); 
def crown(M, r, band, pt, n=8):
    v, fc = [], []; N = n * 2
    for i in range(N): a = 2 * math.pi * i / N; c_, s_ = r * math.cos(a), r * math.sin(a); v += [(c_, s_, 0), (c_ * 1.06, s_ * 1.06, band + (pt if i % 2 else 0))]
    fc = [(2 * i, 2 * ((i + 1) % N), 2 * ((i + 1) % N) + 1, 2 * i + 1) for i in range(N)]
    me = bpy.data.meshes.new("crown"); me.from_pydata(v, [], fc); me.materials.append(mat(WHITE)); o = bpy.data.objects.new("crown", me); sc.collection.objects.link(o); o.matrix_world = M; o.modifiers.new("s", "SOLIDIFY").thickness = .05; TMP.append(o)
def cone(M, r, h, c):
    bpy.ops.mesh.primitive_cone_add(radius1=r, depth=h, vertices=20); o = bpy.context.active_object; o.matrix_world = M; o.data.materials.append(mat(c)); TMP.append(o)
def words(s, M, size, c, em=0):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = s; cu.align_x, cu.align_y = "CENTER", "CENTER"; cu.size = size; cu.materials.append(mat(c, em)); o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); o.matrix_world = M @ R("X", 90); TMP.append(o)
def cake_at(M, kind, lit=True, fallen=False):
    prop("ca_cake" if kind in ("one", "forty") else "ca_cake_holes", M); up = BOARD + RAD
    if kind == "forty": [(prop("ca_candle_yellow", M @ T((p[0], p[1], p[2] - .04))), prop("ca_flame", M @ T((p[0], p[1], p[2] + .46)))) for p in spots()]
    else:
        prop("ca_candle_blue", M @ T((0, 0, up - .03)))
        if lit: prop("ca_flame", M @ T((0, 0, up + .56)))
    if fallen: prop("ca_stub", M @ T((.44, -1.30, .145)) @ R("Y", 88) @ R("X", -8))
def dining(wall, floor, cloth, morning):
    box(T((0, 11, 5)), (34, .3, 14), wall); box(T((0, 0, -.1)), (34, 40, .2), floor); box(T((0, 1, TABLE - .1)), (4.6, 5.4, .2), cloth); box(T((0, 1, TABLE / 2 - .1)), (4.2, 5.0, TABLE - .2), tuple(int(v * .86) for v in cloth))
    cols = [(206, 92, 84), (124, 160, 116), (236, 228, 210)]
    for i in range(15): z = 6.9 - .5 * math.sin(math.pi * (i % 7) / 6) - (max(0, i - 7) * .42 if morning else 0); box(T((-5.2 + i * .75, 10.6, z)), (.52, .1, .4), cols[i % 3])
    if not morning: box(T((-.45, 10.4, 8.3)), (5.4, .12, 1.25), (226, 214, 190)); words("TEN TODAY", T((-.45, 10.3, 8.3)), .88, (120, 34, 38))
    if morning: box(T((-2.9, 10.8, 6.8)), (3.6, .1, 5.2), (240, 220, 178), em=.35); [box(T((-2.9 + d, 10.7, 6.8)), (.16, .1, 5.2), (214, 200, 180)) for d in (-1.7, 0, 1.7)]
def s1():
    dining((136, 88, 62), (84, 56, 44), (210, 196, 178), False); cake_at(T((0, 0, TABLE + .10)) @ R("Y", 3), "one"); fig("Boy", 0, 2.6, 1.2, face="O", ra=(4, 8), la=(4, 8)); fig("F1", -1.85, 3.9, .75, 14, "-"); fig("F2", 1.9, 4.1, .75, -14, "o"); fig("Mum", 1.45, 7.6, 1.5, -10, "u"); fig("Gran", -1.5, 7.4, 1.8, 10, "o")
    box(T((-1.95, -.5, 2.42)) @ R("Y", 12), (1.5, .62, .55), WHITE); box(T((-1.12, -.5, 2.22)) @ R("Y", 12), (.2, .58, .5), SK)
    light("POINT", (0, -.25, 4.1), 26, WARM, .05); light("AREA", (-3.4, -2.5, 8.5), 330, WARM, 2.5, (0, 2.5, 4)); light("AREA", (4, 5, 9), 170, WARM, 2, (0, 8, 4)); look((0, -6.3, 3.95), (0, 2, 3.8), 46); cam.data.shift_y = .05; roll(11)
def roll(d): cam.matrix_world = Matrix.LocRotScale(cam.location, cam.rotation_euler, None) @ Matrix.Rotation(math.radians(d), 4, "Z")
def kitchen(wall, tile, top):
    box(T((0, 9, 5)), (30, .3, 14), wall); box(T((0, 0, -.1)), (30, 30, .2), tuple(int(v * .7) for v in wall)); box(T((0, 0, TABLE - .1)), (5.2, 3.2, .2), top)
    for i in range(-5, 6):
        for j in range(5): box(T((i * 1.2 + (.6 if j % 2 else 0), 8.8, 2 + j * 1.05)), (1.1, .1, .95), tuple(int(v * (1 + .05 * ((i * 3 + j) % 3 - 1))) for v in tile))
def s28blue(): s28(((44, 54, 84), (72, 84, 118), (96, 104, 128)), (.55, .68, 1))
def s28(k=((58, 68, 60), (96, 108, 96), (126, 104, 82)), c=(.86, 1, .88)):
    kitchen(*k); cake("mum"); fig("Boy", 0, 1.75, 1.2, face="o", lean=14, down=-10, night=True)
    light("SPOT", (-1.9, -1.7, 3.6), 210, (1, .90, .72), .04, (0, .3, 3.7), 50); light("AREA", (6, 3, 8), 120, c, 3, (0, 0, 3)); light("AREA", (0, -6, 6), 34, c, 4, (0, 0, 3)); look((0, -2.9, 3.35), (0, 1, 3.75), 40)
def s36():
    dining((206, 172, 142), (150, 118, 92), (240, 234, 222), True); cake_at(T((0, 0, TABLE)), "mum", lit=False, fallen=True); fig("Boy", .4, 2.1, 1.2, face="n", ra=(58, -36), la=(58, -30), down=6, morning=True); fig("Mum", -1.85, 4.7, .5, 8, "u", la=(82, -4), ra=(8, 30)); fig("Gran", 1.95, 7.2, .9, 24, "u", ra=(20, 50))
    box(T((.3, .42, 3.30)), (1.36, .5, 1.05), (236, 230, 216)); [prop("ca_stub", T((-.15 + .22 * i, .42 + .06 * (i % 2), 3.76 + .05 * (i % 2))) @ R("Y", i * 11 - 22)) for i in range(5)]
    light("SUN", (0, 0, 9), 2.0, (1, .95, .84), aim=(3, 5, 0)); light("AREA", (0, -6, 7), 150, (1, .97, .92), 4, (0, 0, 3)); look((0, -6.3, 3.95), (0, 2, 3.8), 46); cam.data.shift_y = .05
def carry(z):
    dining((136, 88, 62), (84, 56, 44), (210, 196, 178), False); fig("Mum", 0, -1.2, 0, 0, "-", ra=(64 if z > 2 else 44, -8), la=(64 if z > 2 else 44, -8)); cake_at(T((0, -2.75, z)), "one"); fig("Boy", 1.55, 4.2, 0, 0, "n"); fig("F1", -1.7, 5.5, 0, 0, "-")
    light("POINT", (0, -2.95, z + 2.0), 22, WARM, .05); light("AREA", (-3.4, -5.5, 8.5), 330, WARM, 2.5, (0, -1, 4)); light("AREA", (4, 3, 9), 170, WARM, 2, (0, 5, 4)); look((0, -7.4, 3.0), (0, -1, 3.0), 44)
def s11high(): carry(2.6)
def s11low(): carry(1.55)
LINE = [("Boy", "Boy"), ("Mum", "Mum"), ("Baker", "Baker"), ("Gran", "Gran"), ("F1", "Friend"), ("Old", "Old man")]
def lineup(black):
    for i, (w_, _) in enumerate(LINE): fig(w_, (i - 2.5) * 4.75, 0, 0, 0, "u", ra=(0, 6), la=(0, 6), lean=(12 if w_ == "Old" else 0))
    light("AREA", (-6, -14, 12), 2600, (1, .97, .92), 8, (0, 0, 3)); cam.data.type = "ORTHO"; cam.data.ortho_scale = 29.5; cam.location = (0, -30, 3.1); cam.rotation_euler = (math.radians(90), 0, 0); cam.data.shift_y = 0; sc.render.resolution_x, sc.render.resolution_y = 1200, 290; cam.data.sensor_fit = "HORIZONTAL"
    if black: k = bpy.data.materials.new("k"); k.use_nodes = True; b = k.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Roughness"].default_value = 1; b.inputs["Specular IOR Level"].default_value = 0; sc.view_layers[0].material_override = k
def cast(): lineup(False)
def shapes(): lineup(True)
BG = {"s28blue": ((.10, .13, .22), .5), "s28": ((.12, .15, .13), .5), "s36": ((.62, .56, .48), .7), "cast": ((.80, .77, .70), .8), "shapes": ((.80, .77, .70), 1.0)}
for n, f in (("s1", s1), ("s28", s28), ("s28blue", s28blue), ("s36", s36), ("s11high", s11high), ("s11low", s11low), ("cast", cast), ("shapes", shapes)):
    if _want and n not in _want: continue
    TMP = []; sc.view_layers[0].material_override = None; cam.data.type = "PERSP"; cam.data.shift_y = 0; cam.data.sensor_fit = "VERTICAL"; sc.render.resolution_x, sc.render.resolution_y = 540, 960
    c, e = BG.get(n, ((.30, .22, .18), .45)); bg.inputs[0].default_value = (*c, 1); bg.inputs[1].default_value = e; f(); bpy.context.view_layer.update(); sc.render.filepath = str(out / f"{n}.png"); bpy.ops.render.render(write_still=True); print("[look]", n, flush=True)
    for o in TMP: bpy.data.objects.remove(o)
