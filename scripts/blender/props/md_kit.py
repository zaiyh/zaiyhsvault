"""Monster Dad story props that must read without words: the crushed town clock, a rounded leg cast, crisps and their bowl.
Stub modules (town_clock_broken.py, leg_cast.py, crisp_a.py ...) let run.py build them by name. Studs, front -Y."""
import bmesh, math, random
from mathutils import Vector, Matrix, noise
import kit
from kit import T, R
from town_kit import clock, hand, plate, turned
from living_kit import cushion, loop
for n, v in {"mdhole": ("SmoothPlastic", (30, 26, 34)), "mdsteel": ("Metal", (120, 122, 130)), "mdcast": ("SmoothPlastic", (240, 236, 226)), "mdwrap": ("SmoothPlastic", (222, 215, 200)), "mdskin": ("SmoothPlastic", (234, 184, 146)),
             "mdcrisp": ("SmoothPlastic", (246, 216, 132)), "mdcrisp2": ("SmoothPlastic", (222, 164, 78)), "mdbowl": ("SmoothPlastic", (74, 128, 150)), "mdbowl2": ("SmoothPlastic", (240, 232, 212))}.items():
    kit.ROBLOX[n] = v; kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)

def crush(p):
    """What the giant's hand does to a point of the dial (x across, z up, front -y): bites in the rim, then the lower right third folds out along a slanted line."""
    x, y, z = p; r = math.hypot(x, z); a = math.degrees(math.atan2(z, x))
    for at, wide, deep in ((158, 24, .34), (100, 15, .20), (-150, 16, .22)):      # where fingers closed on the rim
        d = (a - at + 180) % 360 - 180; r2 = 1 - deep * math.exp(-(d / wide) ** 2) * min(1, r / 2.2) ** 2; x *= r2; z *= r2; y -= .35 * math.exp(-(d / wide) ** 2) * min(1, r / 2.6) ** 2
    y += .10 * noise.noise(Vector((x * .9, z * .9, 3))) * min(1, r / 1.5)
    n = Vector((.78, 0, -.62)).normalized(); s = x * n.x + z * n.z - .75                                    # past this line it is folded toward us
    if s > 0:
        t = math.radians(74) * min(1, s / .35); k = s * math.cos(t); q = s * math.sin(t); x += n.x * (k - s); z += n.z * (k - s); y -= q
    return Vector((x, y, z))

def cut(ob, step=.22):
    """Enough edges for a fold: long ones are split until none is longer than step."""
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.triangulate(bm, faces=bm.faces)
    for _ in range(5):
        L = [e for e in bm.edges if e.calc_length() > step]
        if not L: break
        bmesh.ops.subdivide_edges(bm, edges=L, cuts=1); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    bm.to_mesh(ob.data); bm.free()

def clock_broken(k):
    clock(k); face = [p for p in k.pieces]
    for p in face:
        big = max(p.dimensions) > 1.2
        if big: cut(p, .3)
        M = p.matrix_world.copy(); inv = M.inverted()
        for v in p.data.vertices: v.co = inv @ crush(M @ v.co)
        p.data.update()
    rnd = random.Random(4); F = lambda x, z, y=-.27: crush((x, y, z))
    def crack(pts, w):      # a dark jagged split lying just on the face
        for i in range(len(pts) - 1):
            a, b = F(*pts[i]), F(*pts[i + 1]); q = w * (1 - i / len(pts)); k.beam(a, b, q, .07, "mdhole", bevel=0, seg=1)
    for a0, n in ((35, 6), (80, 6), (150, 6), (205, 6), (265, 6), (310, 5)):
        P, a = [(0.1, 0.1)], a0
        for i in range(1, n + 1): a += rnd.uniform(-15, 15); P.append((i * .4 * math.cos(math.radians(a)), i * .4 * math.sin(math.radians(a))))
        crack(P, .22)
    # a shard gone from the middle: black hole, wheels showing, a spring hanging out
    H = [(-.2, .25), (.55, .75), (1.05, .35), (.8, -.35), (.1, -.75), (-.6, -.45), (-.85, .1)]; plate(k, H, .1, "mdhole", T(-.15, -.3, .1))
    for x, z, r, y in ((-.25, .15, .42, -.45), (.45, -.05, .3, -.56)):
        k.cyl(r, .1, "tcbrass", T(x, y, z) @ R("X", 90), segs=24, bevel=.01); k.cyl(r * .3, .16, "mdsteel", T(x, y - .03, z) @ R("X", 90), segs=12, bevel=.01)
        for i in range(12): k.box((r * .26, .1, r * .26), "tcbrass", T(x, y, z) @ R("Y", i * 30) @ T(0, 0, r * 1.06), bevel=0, seg=1)
    loop(k, [(.1 + .2 * math.cos(t) + .5 * t / 38, -.62 - .016 * t, -.2 + .2 * math.sin(t) - .042 * t) for t in [i * .5 for i in range(76)]], .035, "mdsteel", T(0, 0, 0), closed=False, seg=6)
    # chunks knocked out of the stone hoop leave dark gaps, broken pieces lean in them
    for a in (158, -150, 100):
        c = Vector((2.5 * math.cos(math.radians(a)), -.42, 2.5 * math.sin(math.radians(a)))); k.rock(.42, T(*c), "mdhole", (1, .5, 1)); k.rock(.26, T(c.x * 1.1, -.62, c.z * 1.1 - .2), "tcstone", (1, .8, .8))

def leg_cast(k):      # drawn round an R6 leg: z +1 hip, -1 sole, toes to -Y. The tube, a heel and foot in one soft shape, wrap ridges, five toes
    us, vs = [i / 48 for i in range(49)], [i / 40 for i in range(41)]
    def tube(u, v):
        a = u * math.tau; z = .98 - 1.75 * v; r = .80 - .10 * v + .055 * (1 if v < .06 else 0) + .022 * math.sin((v * 9 + u) * math.tau); return r * math.cos(a), r * math.sin(a), z
    k.surface(us, vs, tube, "mdcast", down=True); k.pieces[-1].data.shade_smooth()
    loop(k, [(.80 * math.cos(a), .80 * math.sin(a), .98) for a in [i / 40 * math.tau for i in range(40)]], .085, "mdcast", T(0, 0, 0), seg=10); k.cyl(.74, .06, "mdwrap", T(0, 0, .97), segs=40, bevel=0)
    cushion(k, (1.42, 2.25, .98), "mdcast", T(0, -.42, -.80), n=14, power=3.2, wrinkle=.02); k.ball(.78, "mdcast", T(0, -.02, -.52), sub=4)
    for i in range(5): t = i / 4 - .5; loop(k, [((.785 - .062 * i / 4) * math.cos(a), (.785 - .062 * i / 4) * math.sin(a), .62 - i * .27 + .10 * math.sin(a + i)) for a in [j / 40 * math.tau for j in range(40)]], .028, "mdwrap", T(0, 0, 0))
    for y in (-.75, -1.05): loop(k, [(.685 * math.copysign(abs(math.cos(a)) ** .62, math.cos(a)), y + .05 * math.sin(a * 2), -.80 + .475 * math.copysign(abs(math.sin(a)) ** .62, math.sin(a))) for a in [j / 40 * math.tau for j in range(40)]], .028, "mdwrap", T(0, 0, 0))
    for i, (x, r) in enumerate(((-.46, .25), (-.13, .19), (.12, .175), (.34, .16), (.53, .145))): k.ball(r, "mdskin", T(x, -1.56 + .035 * i, -.70 - .02 * i), sub=3, squash=(1, 1.35, 1.05))

def crisp(seed):      # a thin fried slice: uneven edge, bent like a saddle, browned rim
    def make(k):
        rnd = random.Random(seed); ph = [rnd.uniform(0, 6) for _ in range(4)]; us, vs = [i / 28 for i in range(29)], [i / 7 for i in range(8)]
        def f(off, u, v, r1=1):
            a = u * math.tau; r = (.30 + .035 * math.sin(3 * a + ph[0]) + .02 * math.sin(5 * a + ph[1])) * (.001 + v * r1); x, y = r * 1.25 * math.cos(a), r * math.sin(a)
            return x, y, 1.15 * x * x - 1.5 * y * y + .018 * math.sin(16 * x + ph[2]) + .012 * math.sin(19 * y + ph[3]) + off
        for off, down in ((.014, False), (-.014, True)): k.surface(us, vs, lambda u, v: f(off, u, v), "mdcrisp", down=down); k.pieces[-1].data.shade_smooth()
        loop(k, [f(0, i / 36, 1) for i in range(36)], .02, "mdcrisp2", T(0, 0, 0), seg=6)
        for _ in range(3): u, v = rnd.random(), rnd.uniform(.3, .75); k.ball(.03, "mdcrisp2", T(*f(.012, u, v)), sub=1, squash=(1, 1, .35))
    return make

def bowl(k):      # 1.8 wide, .85 high, open top, two cream stripes; bottom at z = 0
    k.lathe([(.01, .0), (.44, .0), (.46, .07), (.40, .1), (.62, .22), (.82, .5), (.90, .85), (.94, .88), (.90, .91), (.84, .87), (.76, .52), (.56, .26), (.01, .2)], "mdbowl", T(0, 0, 0), segs=48)
    for z, r in ((.5, .80), (.68, .85)): loop(k, [(r * math.cos(a), r * math.sin(a), z) for a in [j / 48 * math.tau for j in range(48)]], .04, "mdbowl2", T(0, 0, 0), seg=8)
MAKE = {"town_clock_broken": clock_broken, "leg_cast": leg_cast, "crisp_a": crisp(1), "crisp_b": crisp(5), "crisp_bowl": bowl}
