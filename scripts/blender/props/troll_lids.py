"""One stone eyelid for the rock troll: a slice of a shell round the eye (radius .565, centre at the origin), from 5 degrees under the middle to 95 over it. Troll.luau turns it: upper lid as it is, lower lid turned down. blender -b -P scripts/blender/props/troll_lids.py -- <out.blend>"""
from pathlib import Path; exec(compile((Path(__file__).parent / "troll_head.py").read_text(encoding="utf-8").split("# --- head below")[0], "troll_head.py", "exec"))
nu, nv = 60, 44; U_, E_ = np.meshgrid(np.linspace(.02, np.pi - .02, nu), np.radians(np.linspace(-5, 95, nv))); e = np.degrees(E_).ravel(); u = U_.ravel(); E_ = E_.ravel()
p = np.stack([np.cos(u), -np.sin(u) * np.cos(E_), np.sin(u) * np.sin(E_)], 1); g, h = cells(p * .565 + 5, .2, 77); dome = SS(g, 0, .3); rim = np.exp(-((e + 2) / 6) ** 2)
v = p * (.568 + .03 * dome + .035 * rim)[:, None]; q = [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)]
n = np.cross(v[q[900][1]] - v[q[900][0]], v[q[900][3]] - v[q[900][0]]); q = [f[::-1] for f in q] if n @ v[q[900][0]] < 0 else q
k = (TOP + (TOP2 - TOP) * h[:, None]) * (.55 + .6 * dome[:, None]); k = k + (GAP - k) * (1 - SS(g, .02, .12))[:, None] * .8; k = k * (1 - .45 * rim[:, None]); obj("th_lid", [(v, q, k)]); P.save(A[0])
