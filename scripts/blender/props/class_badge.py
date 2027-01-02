"""Class badges (F Class): a round metal plate with a raised rim and a big letter, the small sister of the mirror's plates. 1 stud wide, faces -Y, centre at the origin. F dull pewter and dented, D copper, C iron, B bronze, A bright silver, S gold.
blender -b -P scripts/blender/props/class_badge.py -- <out.blend> [look.jpg]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from fclass_kit import *
A = sys.argv[sys.argv.index("--") + 1:]; P = Prop(); N = S.noise
LOOK = dict(F=((112, 114, 120), (40, 41, 46), (206, 208, 212)), D=((178, 112, 74), (74, 40, 26), (246, 214, 176)), C=((120, 128, 138), (44, 48, 56), (222, 228, 236)), B=((168, 130, 70), (66, 46, 24), (250, 226, 170)), A=((206, 214, 226), (74, 88, 112), (255, 255, 255)), S=((236, 184, 70), (120, 74, 18), (255, 246, 206)), E=((134, 122, 116), (54, 46, 46), (224, 212, 202)))
for k_, (ch, (metal, deep, hi)) in enumerate(LOOK.items()):
    f = S.Field((-.6, -.2, -.6), (.6, .12, .6), .0125); X, Y, Z = np.meshgrid(*f.ax, indexing="ij"); rr = np.sqrt(X * X + Z * Z); al = (slice(None),) * 3; disc = lambda r, a, b: np.maximum(rr - r, np.maximum(a - Y, Y - b)).astype("f4")
    f._put(al, disc(.5, -.05, .04), .02, False); f._put(al, (np.sqrt((rr - .455) ** 2 + (Y + .05) ** 2) - .05).astype("f4"), .015, False)
    for i in range(24): a = i * math.pi / 12; f.ell((.385 * math.cos(a), -.052, .385 * math.sin(a)), (.018, .018, .018), .006, mirror=False)
    h = .46; 
    for s in stroke(ch, -h * .31, -h * .5, h, -.06): f.path(s, [.05] * len(s), .01, mirror=False)
    if ch == "F":
        for c, r in (((.3, -.16, .26), .1), ((-.33, -.15, -.2), .09), ((.12, -.15, -.36), .07)): f.ell(c, (r, r, r), .03, cut=True, mirror=False)
        f.path([(-.34, -.062, .3), (-.2, -.058, .12)], [.008, .004], .004, cut=True, mirror=False); f.path([(.2, -.06, -.1), (.4, -.06, -.28)], [.007, .004], .004, cut=True, mirror=False)
    v, q = f.mesh(); v = S.smooth(q, v.astype("f8"), 1); e = crease(v, q, 5); d = np.full(len(v), 9.); vf = v * (1, 0, 1)
    for s in stroke(ch, -h * .31, -h * .5, h, 0):
        for a, b in zip(s[:-1], s[1:]): a, b = np.array(a), np.array(b); t = np.clip(((vf - a) @ (b - a)) / ((b - a) @ (b - a) + 1e-9), 0, 1); d = np.minimum(d, np.linalg.norm(vf - a - t[:, None] * (b - a), axis=1))
    L = ((d < .054) & (v[:, 1] < -.066))[:, None]; M, D_, H = lin(*metal), lin(*deep), lin(*hi); face = ((np.hypot(v[:, 0], v[:, 2]) < .4) & (v[:, 1] < -.03))[:, None]; g = (1 + .1 * N(v, 9, k_) + .07 * N(v * (1, 1, 6), 14, k_))[:, None]
    c = np.where(L, H, np.where(face, D_, M)) * g; c = np.clip(c * (1 + .5 * np.clip(e, -1, 0))[:, None] + .25 * np.clip(e, 0, 1)[:, None] * M, 0, 1)
    if ch == "F": rust = np.clip(N(v, 5, 9) - .25, 0, 1)[:, None] * 1.3; c = c * (1 - .6 * rust) + lin(104, 78, 62) * .6 * rust
    o = P.add("badge_" + ch, [(v, q, c)], "silver"); md = o.modifiers.new("d", "DECIMATE"); md.ratio = .35
P.save(A[0])
if len(A) > 1:
    for i, ch in enumerate("FEDCBAS"): bpy.data.objects["badge_" + ch].location = ((i % 3 - 1) * 1.15, 0, 1.75 - 1.15 * (i // 3))
    look(A[1], (0, 0, 1.2), 7.5, yaw=-12, pitch=2, lens=62, size=(900, 620), sun=.4)
