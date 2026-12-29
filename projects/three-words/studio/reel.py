"""Three Words: frames for the timed reel (stage 3), all 41 shots in plain blocks. NOT the look: judges order, pace and who is in frame.
blender -b -P projects/three-words/studio/reel.py -- s1 s2 ...   (none = all)  -> out/three-words/reel/<shot>_<n>.png   then: scripts/reel.py three-words --sheet
Block helpers come from projects/pie/studio/reel.py. Heading 0 = +Y, 90 = +X; yaw = the way a person faces. Lake: jetty ends at y 0, ice runs to +Y."""
import sys, re, time, math, random
from pathlib import Path
WANT = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; sys.argv = sys.argv[:1] + ["--", "none"]
_r = Path(__file__).resolve().parents[3]; __file__ = str(_r / "projects/pie/studio/reel.py")
exec(compile(Path(__file__).read_text(encoding="utf-8").split("\nALL = ")[0], __file__, "exec"), globals())
for _k in [k for k in globals() if re.fullmatch(r"s\d+b?", k)]: del globals()[_k]
out = _r / "out/three-words/reel"; out.mkdir(parents=True, exist_ok=True)
GOLD, DEAD = (255, 190, 40), (120, 124, 134); GRN, MUS, GRY, RED = (52, 84, 66), (206, 156, 60), (120, 124, 134), (206, 30, 38)
HB, HD, HM = (58, 40, 30), (70, 48, 34), (120, 74, 40); NUM = []
def num(t, at, size=.5, c=GOLD): NUM.append((t, Vector(at), size, c))
DRY = "dry" in WANT; WANT = [k for k in WANT if k != "dry"]
PLAIN = {"s8", "s13"}                       # a sign or a note: a plain slow creep, no arc
WIDE = {"s3", "s6", "s14", "s22", "s25", "s27", "s29", "s30", "s33", "s37"}
def cam_at(at, aim, fov, roll=0, push=None, sun=2.2):
    """The camera rule of 2026-12-29 (lab/reports/gneef-camera.md): creep in AND arc, even speed, the framing given here is the MIDDLE of the move, the next shot goes the other way."""
    i = int(NAME[1:]); e = U - .5; near = .10 if NAME in WIDE else .14; arc = 0 if NAME in PLAIN else (12 if NAME in WIDE else 16) * (1 if i % 2 else -1); climb = {0: .5, 1: 0, 2: -.4}[i % 3] if NAME not in PLAIN else 0
    A_, L_ = Vector(at), Vector(aim); p = L_ + (R("Z", arc * e).to_3x3() @ (A_ - L_)) * (1 - near * e) + Vector((0, 0, climb * e)); at = tuple(p); roll = roll * (1 - U) if NAME == "s1" else roll; q = (L_ - p).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    if N == 1: d = L_ - A_; print(f"[dir] {NAME} {(math.degrees(math.atan2(d.x, d.y)) + TURN.get(NAME, 0)) % 360:.0f} {math.degrees(math.asin(d.normalized().z)):.0f} {d.length:.1f} {fov}")
    if DRY: NUM.clear(); [bpy.data.objects.remove(o) for o in TMP]; TMP.clear(); return
    for t, a, s, c in NUM:
        cu = bpy.data.curves.new("t", "FONT"); cu.body = t; cu.align_x = cu.align_y = "CENTER"; cu.size = s; cu.offset = s * .025; cu.materials.append(mat(c, 2.2 if c == GOLD else 0)); o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); o.matrix_world = Matrix.Translation(a) @ q; TMP.append(o)
        if c == GOLD: lamp(a + (p - a).normalized() * .3, 14 * s, (1, .75, .3))
    NUM.clear(); shoot("", at, aim, fov, roll, sun_e=sun, push=0)
def hand(e, i, up=.55): return e[i][0].to_translation() + Vector((0, 0, up))
def alf(at, yaw, **k):
    s = k.pop("s", .8); k.setdefault("hair", HB); e = person(at, yaw, GRY, s, **k); B = T(*at) @ R("Z", -yaw) @ Matrix.Scale(s, 4); box(B @ T(0, 0, 4.0), (1.5, 1.3, .4), RED); box(B @ T(.5, -.62, 3.1), (.5, .14, 1.8), RED); return e
def dad(at, yaw, **k): k.setdefault("hair", HD); s = k.get("s", 1.08); e = person(at, yaw, GRN, **{**k, "s": s}); box(hd(at, yaw, s) @ T(0, .56, .12), (1.0, .2, .34), HD) if not k.get("bend") else None; return e
def mum(at, yaw, **k): k.setdefault("hair", HM); e = person(at, yaw, MUS, 1.0, **k); box(hd(at, yaw, 1.0) @ T(0, -.75, -.3), (.6, .3, 2.0), HM); return e
def mouth(at, yaw, s, w=.4, h=.34): box(hd(at, yaw, s) @ T(0, .63, .24), (w, .05, h), (70, 14, 18))
def snow(n=60, c=(0, 0, 4), r=9): rn = random.Random(N); [box(T(c[0] + rn.uniform(-r, r), c[1] + rn.uniform(-r, r), c[2] + rn.uniform(-4, 7)), (.09, .09, .09), (255, 255, 255), .6) for _ in range(n)]
TURN = {"s2": 45, "s4": 45, "s5": -55, "s7": 60, "s12": -40, "s13": 45, "s15": -50}     # the place turned behind the actors, so neighbouring shots look a new way
def turned(f):
    def g(*a):
        k = len(TMP); f(*a)
        for o in TMP[k:]: o.matrix_world = R("Z", TURN.get(NAME, 0)) @ o.matrix_world
    return g
def ground(c): box(T(0, 0, -.1), (400, 400, .2), c)
W_ = lambda n: (24, -24) if n % 2 else (-24, 24)
@turned
def street():
    bg((.10, .15, .30), 1.0); ground((150, 170, 214))
    for i in range(6):
        for sd in (-1, 1):
            c = ((92, 84, 112), (76, 92, 122), (110, 92, 100))[i % 3]; box(T(sd * 13, -14 + i * 12, 6), (8, 11, 12), c); box(T(sd * 13, -14 + i * 12, 12.4), (9, 11.6, 1), (226, 234, 250)); box(T(sd * 8.95, -14 + i * 12, 2.8), (.1, 4, 3), (255, 200, 110), 1.6)
def crowd(ps, tick=0):
    rn = random.Random(4)
    for i, (x, y, yaw) in enumerate(ps):
        e = person((x, y, 0), yaw, [(150, 74, 70), (70, 104, 150), (120, 92, 140), (150, 120, 80)][i % 4], .95, arms=((-.4, .7, .1), None), legrot=W_(N + i) if tick else (0, 0), hair=[(40, 32, 30), (150, 100, 50), (96, 60, 40)][i % 3]); num(str(rn.randint(10 ** 6, 9 * 10 ** 6) - N * 3), hand(e, 0), .5)
def s1(): street(); e = dad((0, 0, 0), 180, arms=(None, (-.12, .75, .62))); num("3", (-1.2, -2.2, 5.2), 1.5); snow(40, (0, -2, 4), 5); cam_at((-.5, -8.6, 4.7), (-.55, 0, 4.7), 46, 12)
def s2(): street(); e = dad((0, 0, 0), 180, arms=(None, (.1, .8, -.3)), look=-14 * U, nod=6 * U, mood=1); num("3", hand(e, 1, .3) + Vector((0, -.4, 0)), .7); snow(40, (0, -2, 4), 5); person((3.4 - 2 * U, 9, 0), 270, (150, 74, 70), legrot=W_(N)); cam_at((-.6, -8.6, 4.4), (-.4, 0, 4.0), 48)
CR = [(-4.5, 1, 90), (-2.2, 1.6, 270), (4.4, 3, 270), (2.4, 4, 90), (-4.6, 9, 120), (5, 11, 230), (-1.6, 13, 180), (3, 17, 180)]
def s3(): street(); crowd(CR); e = dad((0, 0, 0), 180, mood=1); num("3", hand(e, 1, .1) + Vector((0, -.6, 0)), .8); snow(90, (0, 0, 6), 12); cam_at((-2, -20, 4.0), (0, 4, 5.4), 44)
def s4(): street(); box(T(3.2, 1.4, 1.6), (3.4, 1.6, 3.2), (130, 88, 60)); [prop("bread_loaf", T(2.4 + .9 * i, 1.2, 3.25)) for i in range(2)]; person((3.2, 3.4, 0), 250, (240, 232, 220), 1.0, hair=(96, 60, 40)); e = person((-1.4, .6, 0), 110, (110, 104, 120), .95, hair=(240, 240, 244), arms=(None, (-.1, .9, -.1 - .4 * (N == 2))), mood=-1 if N == 1 else 1); num("0", hand(e, 1, .6), .9, DEAD); cam_at((1.6, -9.4, 3.8), (.5, 1, 3.5), 50)
def s5(): street(); box(T(0, 0, 1.5), (2.2, 3.4, 1.2), (70, 84, 130)); box(T(0, -.2, 2.25), (1.9, 2.6, .5), (244, 240, 230)); box(T(0, .75, 2.9), (.9, .8, .8), SKIN); [box(T(x, .33, 2.95), (.13, .04, .2), (25, 22, 28)) for x in (-.2, .2)]; box(T(.62, -.1, 2.9) @ R("X", 18 * (N - 1)), (.3, .3, 1.0), SKIN); num("52,418,006", (-.15, -.6, 3.95), .4); person((0, 3.6, 0), 180, (150, 74, 110), 1.0, hair=(120, 74, 40), nod=16, arms=((.2, .8, -.5), (-.2, .8, -.5))); cam_at((-1.8, -6.4, 5.0), (0, .6, 3.3), 46)
def s6(): street(); crowd([(x * 3.4 - 5 + (y % 2) * 1.6 + U, y * 5 - 4, (90, 270)[(x + y) % 2]) for x in range(4) for y in range(5)], 1); snow(90, (0, 0, 10), 14); cam_at((-7, -19, 25), (0, 6, 0), 46)
def s7(): street(); box(T(0, -.6, 1.5), (5, 1.6, 3), (140, 80, 50)); [shp(BALL, T(-1.8 + .6 * i, -.7, 3.2), (.55, .55, .55), (200, 60, 40)) for i in range(7)]; e = person((0, 1.2, 0), 180, (176, 84, 60), 1.1, hair=(170, 100, 50), arms=((-.7, .5, (.5, .1, .8)[N]), (.6, .5, .2)), mood=-1); mouth((0, 1.2, 0), 180, 1.1); num(str(8204117 - 4 * N), (.9, -1, 6.1), .55); lamp((0, -2, 8), 500, (1, .8, .5)); cam_at((2.4, -10.5, 3.6), (0, .6, 3.8), 46)
def s8(): bg((.06, .07, .12), 1); box(T(-2.2, .8, 0) @ R("Y", 6), (5, 1.2, 1.2), (176, 84, 60)); box(T(1.4, .8, -.38) @ R("Y", 6), (2.4, 1.1, 1.1), SKIN); num("8,204,10", (-.25, -.5, .6), .58); num(("6", "6", "5")[N], (.98, -.5, .6 + (.25 if N == 1 else 0)), .58); [shp(BALL, T(1 + .06 * i, -.5, -.3 - 1.6 * U - .2 * i), (.14, .14, .14), GOLD, 3) for i in range(5)]; lamp((0, -4, 3), 200); cam_at((0, -9, .8), (0, 0, .2), 34, sun=.4)
def room(night=False):
    bg((.30, .20, .12) if not night else (.10, .07, .07), .9); box(T(0, 0, -.1), (24, 20, .2), (120, 78, 50)); w = (178, 126, 78); box(T(0, 9, 6), (24, .4, 12), w); box(T(-11, 0, 6), (.4, 20, 12), w); box(T(11, 0, 6), (.4, 20, 12), w); box(T(0, -9.6, 6), (24, .4, 12), w)
    box(T(-4, 8.7, 6), (4.2, .1, 3.6), (120, 160, 220), .8); box(T(6, 8.7, 3.6), (3.6, .1, 7.2), (86, 54, 36)); box(T(6, 8.6, 5.2), (2.2, .1, 2.4), (150, 186, 236), .9); box(T(-6, 7.6, 1.7), (8, 2, 3.4), (110, 70, 46)); lamp((0, 0, 9), 500 if not night else 60, (1, .78, .5))
def tab(): box(T(0, 0, 2.3), (3.6, 6.4, .25), (150, 98, 60)); [box(T(x, y, 1.1), (.3, .3, 2.2), (110, 70, 46)) for x in (-1.5, 1.5) for y in (-2.9, 2.9)]
def s9(): room(); e = mum((-1.5 + U, 3.6, 0), 200, arms=((-.8, .5, .1 + .2 * (N % 2)), (.3, .5, .85)), legrot=W_(N), mood=-1 if N % 2 else 0); [num(t, hand(e, 0, z) + Vector((-.3, -.5, 0)), .5) for t, z in (("7,31", .9), ("0,44", .4), (str(9 - N), -.1))]; box(T(-6, 7.2, 3.8), (1.4, 1.4, .8), (90, 90, 100)); cam_at((2.0, -8.4, 3.8), (-.2, 3.4, 3.4), 52)
def s10(): room(); tab(); alf((-3, -1, .5), 90, look=14, mood=1); e = dad((3, 1, 0), 270, arms=((.1, .9, .15), None)); box(T(.6, 1.1, 3.2), (.5, .5, .9), (240, 240, 236)); num("3", hand(e, 0, .8) + Vector((0, -.6, 0)), 1.0); [box(T(x, y, 2.55), (.9, .9, .15), (236, 230, 216)) for x, y in ((-1, -1), (1, 1))]; cam_at((-7.2, -4.2, 5.2), (1.2, .4, 3.4), 50)
def s11(): room(); s = (.42, .6, .8)[N]; box(T(6, 8.7, 3.6), (.4, .3, 7.4), (232, 214, 180)); [box(T(5.75, 8.4, 5 * q), (.7, .06, .08), (60, 40, 30)) for q in (.42, .6, .8)[:N + 1]]; alf((5.0, 7.0, 0), 200, s=s); e = dad((2.4, 6.6, 0), 120, arms=((.3, .9, 5 * s / 5 - .55), None), look=0); num("3", hand(e, 0, .9) + Vector((0, -.4, 0)), 1.0); box(T(-4, 8.6, 6), (4.2, .1, 3.6), ((150, 220, 150), (255, 226, 120), (200, 220, 250))[N], 1); cam_at((1.2, -6.2, 3.8), (3.4, 6.8, 3.4), 44, push=0)
@turned
def school(inside=True):
    bg((.62, .68, .78), .9); ground((226, 234, 246) if not inside else (150, 156, 160))
    if inside: box(T(0, 12, 6), (40, .4, 12), (190, 204, 206)); [box(T(x, 11.7, 7), (4, .1, 4), (230, 240, 255), 1) for x in (-9, -3, 3, 9)]
def kids(ps): [person((x, y, 0), yw, [(200, 90, 80), (80, 130, 190), (90, 160, 110), (220, 180, 80)][i % 4], .78, hair=[(40, 32, 30), (190, 140, 70), (120, 60, 40)][i % 3], arms=((-.5, .6, .3 * ((N + i) % 2)), None), mood=-1 if (N + i) % 2 else 0) for i, (x, y, yw) in enumerate(ps)]
def s12(): school(); box(T(0, 0, 2.1), (6, 2.4, .25), (180, 140, 96)); alf((0, 1.7, 0), 180, arms=((.2, .8, -.2), (-.2, .8, -.2)), nod=14, mood=0); box(T(0, 0, 2.5), (1.9, 1.2, .55), (60, 110, 180)); box(T(0, .6, 3.0) @ R("X", -20 * U), (1.9, .12, 1.0), (70, 124, 200)); box(T(.1, 0, 2.85), (.9, .6, .08), (252, 248, 232)); kids([(-3.4, 2.4, 150), (3.5, 2.6, 210), (-4.6, 6, 90), (4.5, 6.4, 270)]); cam_at((1.5, -9.4, 4.8), (0, .9, 3.2), 44)
def s13(): school(); box(T(0, 0, -.1), (12, 8, .2), (180, 140, 96)); M = T(0, .4, 1.6) @ R("X", -14); box(M, (3.6, .08, 3.9), (252, 248, 232)); words("Eat your\ncarrots.", M @ T(0, -.08, .85), .74, (40, 40, 70)); box(T(1.9 - 1.0 * U, -.8, .3) @ R("Y", 90 + 60 * U), (.4, .4, 1.8), (240, 130, 40)); cam_at((-.4, -7.4, 3.2), (0, .2, 1.5), 40)
def s14(): school(False); [box(T(sd * 5.5, 8, 3.5), (1.4, 1.4, 7), (150, 84, 70)) for sd in (-1, 1)]; box(T(0, 24, 7), (34, 6, 14), (164, 96, 78)); kids([(-2, 6 - 4 * U, 180), (2.4, 9 - 4 * U, 180), (4, 5 - 3 * U, 200)]); crowd([(-5.4, -2, 20), (5.4, -2.4, 340), (-6, 3, 60)]); e = dad((0, -3.5, 0), 0, arms=(None, (.35, .1, .95))); num("3", hand(e, 1, .5), .8); alf((0, 12 - 2 * U, 0), 180, legrot=W_(N), mood=1); snow(70, (0, 2, 5), 10); cam_at((-3.4, -21, 5.2), (0, 3, 4.6), 44)
def s15(): school(False); box(T(0, 24, 7), (34, 6, 14), (164, 96, 78)); alf((-.9, 0, 0), 178, look=-34, mood=1, legrot=(8, -8)); e = dad((2.0, 1.6, 0), 262, arms=(None, (.2, .7, .7 - 1.4 * U)), mood=1); num("3", hand(e, 1, .5), .7); snow(40, (0, 0, 4), 6); cam_at((-2.6, -8.4, 3.4), (.4, .6, 3.3), 48)
def cake(lit=1, M=(0, 0, 2.43)): shp(DISC, T(M[0], M[1], M[2] + .45), (1.9, 1.9, .9), (250, 236, 226)); [(box(T(M[0] + .55 * math.cos(i * .8), M[1] + .55 * math.sin(i * .8), M[2] + 1.15), (.1, .1, .5), (120, 170, 230)), shp(BALL, T(M[0] + .55 * math.cos(i * .8), M[1] + .55 * math.sin(i * .8), M[2] + 1.55), (.16, .16, .3), (255, 200, 80), 6) if i < 8 * lit else None) for i in range(8)]; lamp((M[0], M[1], M[2] + 2.0), 260 * lit, (1, .62, .25))
def s16(): room(True); tab(); cake(1, (0, 0, 3.4 - .97 * U)); alf((-2.5, 0, .5), 90); e = dad((2.6, .4, 0), 270, arms=((.45, .9, .1), (-.45, .9, .1))); num("3", hand(e, 0, .8), .8); mum((0, 4.6, 0), 180, arms=((.3, .9, -.2), (-.3, .9, -.2))); cam_at((-.5, -9.2, 7.0), (0, .8, 2.9), 68, sun=.2)
def shout_at(U_=0): room(True); tab(); cake(1, (.2, .5, 2.43))
def s17(): shout_at(); z = .5 - .5 * U; alf((-2.7, 0, z + .3 * U), 90, look=(0, 10, 16)[N], mood=1); box(T(-4.4 - .8 * U, 0, 1.6) @ R("Y", -50 * U), (1.4, 1.4, .3), (110, 70, 46)); cam_at((3.4, -2.6, 3.9), (-2.4, 0, 3.8), 40, sun=.2)
def s18(): room(True); tab(); cake(1, (.1, 2.2, 2.43)); A = (-2.0, 0, .3); alf(A, 100, arms=(None, (.1, 1, .05)), bend=10, mood=-1); mouth(A, 100, .8, .36, .34) if N % 2 == 0 else None; dad((3.4, 1.4, 0), 270, arms=((0, .9, -.1), None)); num("3", (1.35, -.6, 4.5), .9); cam_at((1.8, -7.0, 4.6), (-.2, .9, 3.8), 56, sun=.3)
def s19(): shout_at(); A = (-2.6, 0, .3); alf(A, 90, mood=-1); mouth(A, 90, .8, .42, (.4, .22, .1)[N]); [box(hd(A, 90) @ T(x, .64, .4 - .1 * N), (.09, .04, .4), (160, 214, 255), .8) for x in (-.3, .3)]; cam_at((1.4, -1.1, 4.1), (-2.3, 0, 3.95), 30, sun=.3)
def s20(): shout_at(); A = (3.2, 0, 0); dad(A, 270, bend=0, mood=0); mouth(A, 270, 1.08, .3, (.06, .16, .26)[N]); mum((2.2, 5.6, 0), 215, arms=((.3, .7, .7), (-.3, .7, .7))); cam_at((-3.0, -2.4, 4.6), (3.0, .5, 4.6), 44, sun=.2)
def s21(): shout_at(); A = (3.2, 0, 0); e = dad(A, 270, arms=((.25, .9, -.5 + .75 * U), None), nod=6 + 22 * U, mood=1); num("3", hand(e, 0, .7) + Vector((-.3, .3, 0)), .8); cam_at((-4.6, 1.0, 4.9), (2.7, -.7, 4.0), 48, sun=.2)
def s22(): room(True); tab(); cake((.9, .4, 0)[N], (0, 0, 2.43)); alf((-3.6, 0, 0), 90, mood=1); e = dad((4.2, .3, 0), 270, nod=26, mood=1); num("3", hand(e, 0, .4), .8); cam_at((-9.8, -4.2, 6.2), (1.0, .2, 3.2), 56, sun=.3)
def s23(): room(True); tab(); box(T(6, 8.4, 3.6), (3.4, .3, 7.0), (240, 248, 255), 2.2); box(T(4.4, 7.2, 3.5) @ R("Z", 70), (3.2, .2, 7.0), (86, 54, 36)); alf((5.8 + .3 * U, 4.2 + 3.4 * U, 0), 8, legrot=W_(N), arms=((-.4, .8, .3), (.5, -.6, 0))); lamp((6, 7, 5), 700, (.8, .9, 1)); snow(30, (6, 7, 3), 2); cam_at((2.6, -5.4, 3.6), (5.6, 6, 3.1), 48, sun=.3)
def lake(crack=0):
    bg((.80, .86, .94), 1.0); ground((214, 230, 246)); rn = random.Random(2); box(T(0, 150, 8), (400, 1, 34), (188, 204, 224), .3)
    for i in range(70): a = rn.uniform(-1.3, 1.3); d = rn.uniform(95, 125); h = rn.uniform(9, 18); box(T(d * math.sin(a), d * math.cos(a), h / 2), (h * .32, h * .32, h), (28, 48, 46))
    for i in range(14): box(T(0, -1 - i * 1.6, .95), (5, 1.45, .25), (120, 86, 62))
    [box(T(x, y, .3), (.5, .5, 2.6), (90, 64, 48)) for x in (-2.4, 2.4) for y in (-.6, -8, -15)]; prop("ms_rowboat", T(-14, 16, -.2) @ R("Z", 40)); box(T(0, -34, .4), (200, 26, 1.4), (244, 248, 255)); box(T(-16, -36, 6), (12, 10, 10), (150, 104, 74)); box(T(-16, -36, 11.4), (14, 12, 1.6), (246, 250, 255))
    if crack:
        rn = random.Random(7)
        for b in range(9):
            a = b * .7 + .2; p = Vector((0, 26, .03))
            for j in range(round(7 * crack)): q = p + Vector((math.sin(a), math.cos(a), 0)) * 1.5; rod([p, q], .22 - .02 * j, (14, 26, 40)); p = q; a += rn.uniform(-.6, .6)
J = 1.08
def s24(): lake(); alf((.6, 8 + 13 * U, 0), 4, legrot=W_(N), arms=((-.8, .3, .4), (.8, -.3, .4)), bend=(0, 14, 4)[N]); snow(70, (0, 6, 5), 14); cam_at((-12, -3, 5.4), (1, 20, 5.0), 46, push=.02)
def s25(): lake(); e = dad((.3, -9 + 8 * U, J), 0, legrot=W_(N) if N < 2 else (0, 0), arms=((-.4, .7, .3), (.5, -.5, 0))); num("3", hand(e, 0, .7), .8); mum((-1.1, -14 + 9 * U, J), 0, legrot=W_(N + 1), arms=((-.5, .6, .3), (.5, -.5, 0))); alf((3.4, 24, 0), 4, legrot=W_(N)); cam_at((6.4, -25, 8.0), (1.5, 4, 3.0), 48)
def onj(n, look=0, **k): return mum((-1.3, -1.6, J), 10, look=look, **k)
def s26(): lake(); A = (-1.0, -1.2, J); e = mum(A, 12, arms=((-.35, .85, .45), (.95, .2, .1)), bend=0, mood=-1); mouth(A, 12, 1.0, .42, (.4, .2, .4)[N]); num(f"{7310391 - 3 * N:,}", (-.3, .8, 6.9), .42); dad((2.0, -2.2, J), 0, mood=1); cam_at((.9, 8.2, 5.2), (-.4, -1.2, 5.5), 46)
def s27(): lake(); mum((-1.3, -1.4, J), 0, arms=((-.6, .4, .7), (.6, .4, .7))); e = dad((1.3, -1.0, J), 0); num("3", hand(e, 1, .4), .7); alf((1.4, 27 + 4 * U, 0), 6, legrot=W_(N)); cam_at((-4.4, -19, 9.5), (.6, 12, 3.4), 44)
def s28(): lake(); alf((0, 26, 0), (30, 90, 147)[N], arms=((-.7, -.3, .3), (.7, -.3, .3)), bend=(-12, -8, 0)[N], legrot=(18, 26) if N < 2 else (0, 0), mood=0); [box(T(-.8 + .4 * i, 25.2, .15 + .2 * (i % 3)), (.14, .14, .14), (255, 255, 255)) for i in range(6)]; cam_at((5.4, 17.6, 2.4), (0, 26, 2.9), 46)
def ward(day=None, dig=0):
    bg((.05, .12, .12), 1.0); box(T(0, 0, -.1), (30, 30, .2), (60, 92, 90)); box(T(0, 9, 7), (30, .4, 14), (70, 112, 108)); box(T(-11, 0, 7), (.4, 30, 14), (62, 100, 98)); box(T(-5.4, 8.7, 7.4), (5.2, .1, 5), day or (40, 70, 110), 1.3 if day else .7)
    box(T(0, 3.6, 1.5), (4.8, 8.6, .8), (210, 222, 220)); box(T(0, 2.6, 2.1), (4.9, 6.4, .6), (120, 166, 176)); box(T(0, 7.9, 3), (4.8, .3, 4), (170, 184, 184)); box(T(0, 6.4, 2.3), (2.8, 1.8, .5), (244, 248, 246)); box(T(-3.6, 7.0, 4), (.14, .14, 8), (190, 200, 200)); box(T(-3.6, 7.0, 7.4), (.8, .3, 1.2), (200, 226, 236), .4)
    lamp((3.4, 5.4, 6.4), 420, (1, .72, .36)); box(T(4.9, 7, 5.4), (1.4, 1.4, 1.1), (255, 214, 140), 2)
def tot(open_=0):   # a very small child lying on the pillow, face up and turned to the lens
    M = T(0, 6.2, 2.9) @ R("X", -38); box(M, (.95, .9, .95), SKIN); box(M @ T(0, .1, .42), (1.05, 1.0, .34), HB); box(M @ T(0, .42, .1), (1.05, .3, .9), HB)
    [box(M @ T(x, -.47, .04), (.15, .04, .24 if open_ else .05), (25, 22, 28)) for x in (-.21, .21)]; box(M @ T(0, -.47, -.26), (.24, .04, .06), (150, 70, 70))
def reader(yaw=290, beard=0, **k): A = (4.6, 2.4, 0); box(T(4.6, 2.4, 1.3), (2.2, 2.2, .3), (90, 60, 50)); e = person(A, yaw, GRN, 1.0, hair=HD, sit=True, arms=((.45, .85, -.2), (-.45, .85, -.2)), **k); box(hd(A, yaw, 1.0) @ T(0, .56, .1), (1.0, .2, .2 + .25 * beard), HD); box(T(*A) @ R("Z", -yaw) @ T(0, 1.75, 3.1) @ R("X", 28), (1.7, 1.2, .16), (250, 244, 224)); return e, A
def books(n): rn = random.Random(3); [box(T((7.4, -4.6, -6.6, 7.2)[i % 4], (3.4, 1.0, 3.6, -.6)[i % 4], .18 + .34 * (i // 4)) @ R("Z", rn.uniform(-20, 20)), (1.7, 1.2, .32), [(150, 70, 60), (70, 100, 140), (190, 150, 80), (90, 130, 100)][rn.randint(0, 3)]) for i in range(n)]
def s29(): ward(); tot(); box(T(4.6, 2.4, 1.3), (2.2, 2.2, .3), (90, 60, 50)); box(T(4.6, 3.6, 2.8), (2.2, .3, 2.8), GRN); cam_at((-1.6, -15, 8), (.4, 4, 4.2), 50, sun=.15)
def s30(): ward(((250, 190, 210), (255, 226, 120), (220, 120, 50))[N]); tot(); reader(290, N / 2, mood=1); books((8, 28, 52)[N]); cam_at((-9, -8, 7), (.8, 4, 4.0), 50, sun=.15, push=.03)
def s31(): ward(); tot(); box(T(-1.0, 2.6, 2.62 + .3 * (N == 1)) @ R("X", 24 * (N == 1)), (.5, 1.3, .5), SKIN); box(T(-1.0, 4.0, 2.6), (.56, 1.5, .56), (200, 214, 230)); cam_at((3.4, -1.2, 4.8), (-.8, 3.0, 2.6), 36, sun=.4)
def s32(): ward(); tot(); books(24); e, A = reader(290, 1, mood=0, nod=(16, 0, 6)[N]); mouth(A, 290, 1.0, .3, (.05, .2, .3)[N]); [num(str(random.Random(i + N).randint(0, 9)), (3.0 + .3 * (i % 3), 2.0 + .2 * i, 4.4 + .5 * i + .4 * U), .34) for i in range(5)]; cam_at((-3.0, -.6, 4.7), (4.2, 2.6, 3.9), 40, sun=.3)
def s33():
    ward(((40, 70, 110), (240, 230, 190), (30, 50, 90))[N]); tot(); books(56); reader((290, 300, 284)[N], 1, nod=(6, 14, 20)[N], mood=1); rn = random.Random(5); num(("2,904,116", "880,452", "14,207")[N], (3.0, 1.0, 5.6), .9)
    for i in range(46): num(str(rn.randint(0, 9)), (rn.uniform(-2.6, 3.8), rn.uniform(.5, 5), 2.7 + ((rn.uniform(0, 5) - 2.5 * U) % 5) * (.35 if i % 2 else 1)), .4)
    cam_at((-3.6, -14, 9), (.8, 3.4, 3.8), 50, sun=.15)
def s34(): ward(); tot(N > 0); [num(str(i), (-.75 + .42 * i, 5.0, 4.15 - .5 * U), .2) for i in range(4) if N < 2]; num("3", (.62, 5.0, 3.75), .32) if N == 2 else None; cam_at((2.2, 1.8, 5.4), (0, 6.1, 3.05), 33, sun=.5)
def s35(): lake(); A = (.2, -.8, J); e = dad(A, 0, arms=((.55, .7, .1), (.3, .2, -.6 + 1.5 * U)), mood=1); num("3", hand(e, 0, .3), .7); [box(hd(A, 0, 1.08) @ T(x, .64, .42), (.09, .04, .36), (160, 214, 255), .6) for x in (-.27, .27)]; mum((-3.0 + 1.0, -4.4, J), 0, mood=1); cam_at((1.4, 10.6, 3.8), (-.1, -1, 4.2), 44)
def s36(): lake(); [box(T(x, 26, .8), (.78, .8, 1.6), (60, 70, 100)) for x in (-.42, .42)]; [box(T(x, 26.1, .2), (.84, 1.2, .4), (90, 56, 40)) for x in (-.42, .42)]; n = (3, 7, 12)[N]; rod([(.5 * math.sin(i * 1.9) * .5, 21.6 + .7 * i, .03) for i in range(n)], .2, (14, 26, 40)); cam_at((-1.6, 19.4, 2.2), (0, 26, .5), 40)
def s37(): lake((.3, .65, 1)[N]); alf((0, 26, -.1 * N), 200, arms=((-1, .1, .25), (1, .1, .25)), bend=(0, 8, -10)[N], mood=-1); cam_at((10, 15, 20), (0, 26.5, 0), 46)
def s38(): lake(); A = (-1.0, -1.2, J); e = mum(A, 8, arms=((-.45, .45, .95), (.45, .45, .95)), mood=-1, bend=0); mouth(A, 8, 1.0, .46, .44); num("7,310,37" + str(2 - 0 * N), (-1.0, .6, 7.45), .44); cam_at((-2.4, 8.0, 4.8), (-.95, -1.2, 5.5), 46)
def s39():
    lake(.5); y, z, b = ((-.6, J, 14), (3.4, .9, 60), (8.0, -.9, 84))[N]; k = (0, y, z); person((0, y - (0, 1, 3.4)[N], z + (0, .2, .2)[N] - (0, 0, .4)[N]), 0, GRN, 1.08, hair=HD, bend=b if N < 2 else 88, arms=((-.3, .5, .95), (.3, .5, .95)), legrot=((20, -30), (-60, -66), (-88, -88))[N]); num("3", (-2.0, y + 1.4, z + (5.2, 4.4, 2.8)[N]), .8); mum((-1.6, -3.6, J), 0, mood=-1); cam_at((9, 15, 3.6), (0, 3.6, 2.6), 46)
def prone(yy, reach):    # lying on the ice, head up, one arm to the lens
    box(T(0, yy - 3.4, .62), (2.1, 2.4, 1.0), GRN); box(T(0, yy - 6, .5), (2, 2.4, .9), (60, 70, 100)); M = T(0, yy - 1.7, 1.55); box(M, (1.3, 1.3, 1.3), SKIN); box(M @ T(0, -.12, .6), (1.46, 1.4, .5), HD); box(M @ T(0, .56, -.45), (1.1, .24, .4), HD); [box(M @ T(x, .67, .12), (.18, .04, .32), (25, 22, 28)) for x in (-.29, .29)]; [box(M @ T(x, .68, .42) @ R("Y", a), (.34, .04, .09), (50, 34, 26)) for x, a in ((-.29, -18), (.29, 18))]
    P, Q = Vector((1.5, yy - 2.2, .7)), Vector((1.5 - .55 * reach, yy + 1.6 * reach, .75)); d = Q - P; box(Matrix.Translation(P + d * .4) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length * .8, 1.0, .9), GRN); box(Matrix.Translation(P + d * .92) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), (d.length * .3, .95, .85), SKIN); return M, Q
def s40(): lake(.4); M, Q = prone(10 + 1.0 * U, .55); num("3", Q + Vector((0, 0, 1.0)), .8); cam_at((-5, 16.5, 2.9), (.9, 9.2, 1.9), 46)
def s41():
    lake(.6); M, Q = prone(12, 1); box(M @ T(0, .69, -.32), (.46, .05, (.34, .24, .5)[N]), (70, 14, 18)); num("210"[N], Q + Vector((.1, .1, .95)), 1.3, GOLD if N < 2 else DEAD); snow(30, (0, 12, 3), 5); cam_at((1.0, 19.8, 2.6), (.65, 10, 1.8), 42, push=.10)
ALL = sorted([k for k in globals() if re.fullmatch(r"s\d+", k)], key=lambda k: int(k[1:])); t0 = time.time()
for NAME in [k for k in ALL if not WANT or k in WANT]:
    for N in range(3): U = N / 2; globals()[NAME]()
    print(f"[reel] {NAME} {time.time() - t0:.0f}s", flush=True)
