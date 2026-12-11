"""Draw prop builders (skydrill_props.py style: box/cyl/cone/ball parts) to a contact sheet WITHOUT Blender, so props can
be checked while Blender is busy with renders. Flat colours, depth-buffered, 3/4 view from the front; each cell is fitted
to its prop and labelled with its height. Not the final look: lights, bevels and materials come from the Blender render.
  .venv/Scripts/python scripts/blender/world/props_preview.py <out.png> [module=skydrill_props] [name,name,...]"""
import math, os, sys, types
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = []   # (triangles (n,3,3), rgb, emissive)

def _rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
def _euler(rot):   # Blender's XYZ Euler: R = Rz @ Ry @ Rx
    x, y, z = rot
    Rx = np.array([[1, 0, 0], [0, math.cos(x), -math.sin(x)], [0, math.sin(x), math.cos(x)]])
    Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
    Rz = np.array([[math.cos(z), -math.sin(z), 0], [math.sin(z), math.cos(z), 0], [0, 0, 1]])
    return Rz @ Ry @ Rx
def _add(V, F, loc, rot, col, emit):
    V = np.asarray(V, float) @ _euler(rot).T + loc
    PARTS.append((V[np.asarray(F)], _rgb(col), emit is not None))
def _ring(r, z, n): return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for k in range(n)]
def _frustum(r1, r2, h, n):
    V = _ring(r1, -h / 2, n) + _ring(r2, h / 2, n) + [(0, 0, -h / 2), (0, 0, h / 2)]
    F = [(k, (k + 1) % n, n + k) for k in range(n)] + [((k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)]
    F += [(2 * n, (k + 1) % n, k) for k in range(n)] + [(2 * n + 1, n + k, n + (k + 1) % n) for k in range(n)]
    return V, F

def box(size, loc, col, rot=(0, 0, 0), name="part", emit=None, strength=0.0, bevel=0.01):
    s = np.array(size) / 2; V = [(x * s[0], y * s[1], z * s[2]) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    F = [(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1), (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]
    _add(V, F, loc, rot, col, emit)
def cyl(r, h, loc, col, rot=(0, 0, 0), name="part", emit=None, strength=0.0, verts=16): _add(*_frustum(r, r, h, verts), loc, rot, col, emit)
def cone(r1, r2, h, loc, col, rot=(0, 0, 0), name="part", emit=None, strength=0.0, verts=12): _add(*_frustum(r1, r2, h, verts), loc, rot, col, emit)
def ball(r, loc, col, scale=(1, 1, 1), name="part", emit=None, strength=0.0, seg=12):
    n, m = seg, seg // 2; V = [(0, 0, -r)] + [(r * math.sin(math.pi * i / m) * math.cos(2 * math.pi * k / n), r * math.sin(math.pi * i / m) * math.sin(2 * math.pi * k / n),
                                              -r * math.cos(math.pi * i / m)) for i in range(1, m) for k in range(n)] + [(0, 0, r)]
    F = [(0, 1 + (k + 1) % n, 1 + k) for k in range(n)]
    for i in range(m - 2):
        a, b = 1 + i * n, 1 + (i + 1) * n
        F += [(a + k, a + (k + 1) % n, b + k) for k in range(n)] + [(a + (k + 1) % n, b + (k + 1) % n, b + k) for k in range(n)]
    top = len(V) - 1; c = 1 + (m - 2) * n; F += [(top, c + k, c + (k + 1) % n) for k in range(n)]
    _add(np.array(V) * scale, F, loc, (0, 0, 0), col, emit)

def load(module):
    # stand-ins for the Blender-only modules the prop file imports
    sys.modules.setdefault("bpy", types.ModuleType("bpy")); w = types.ModuleType("wkit"); b = types.ModuleType("bloxy")
    b.P = lambda *a, **k: None; sys.modules["wkit"] = w; sys.modules["bloxy"] = b
    sys.path.insert(0, HERE); M = __import__(module)
    M.box, M.cyl, M.cone, M.ball = box, cyl, cone, ball
    def shift(fn, at):
        n0 = len(PARTS); fn()
        for i in range(n0, len(PARTS)): PARTS[i] = (PARTS[i][0] + at, PARTS[i][1], PARTS[i][2])
    M._shift = shift
    return M

def draw(S=300, yaw=-32, pitch=18):
    T = np.concatenate([p[0] for p in PARTS]); col = np.concatenate([np.repeat(p[1][None], len(p[0]), 0) for p in PARTS])
    emit = np.concatenate([np.full(len(p[0]), p[2]) for p in PARTS])
    a, b = math.radians(yaw), math.radians(pitch)
    Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    # camera looks along +y (from the front, -y side), tipped down by pitch: screen x = x, screen up = z, depth = -y
    P = T @ Rz.T; y, z = P[..., 1].copy(), P[..., 2].copy()
    P[..., 1] = z * math.cos(b) - y * math.sin(b); P[..., 2] = -(y * math.cos(b) + z * math.sin(b))
    lo, hi = P.reshape(-1, 3).min(0), P.reshape(-1, 3).max(0); k = 0.84 * S / max(hi[0] - lo[0], hi[1] - lo[1], 1e-6)
    sx = (P[..., 0] - (lo[0] + hi[0]) / 2) * k + S / 2; sy = S / 2 - (P[..., 1] - (lo[1] + hi[1]) / 2) * k; sz = P[..., 2]
    n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    L = np.array([-0.45, -0.6, 0.66]); L /= np.linalg.norm(L)
    shade = np.where(emit, 1.15, 0.45 + 0.65 * np.clip(np.abs(n @ L), 0, 1))
    zb = np.full((S, S), -1e9); fb = np.full((S, S, 3), (58, 54, 52), np.float32)
    for i in range(len(T)):
        tx, ty, tz = sx[i], sy[i], sz[i]
        x0, x1 = max(0, int(tx.min())), min(S, int(tx.max()) + 2); y0, y1 = max(0, int(ty.min())), min(S, int(ty.max()) + 2)
        if x1 <= x0 or y1 <= y0: continue
        d = (ty[1] - ty[2]) * (tx[0] - tx[2]) + (tx[2] - tx[1]) * (ty[0] - ty[2])
        if abs(d) < 1e-9: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        w0 = ((ty[1] - ty[2]) * (X - tx[2]) + (tx[2] - tx[1]) * (Y - ty[2])) / d
        w1 = ((ty[2] - ty[0]) * (X - tx[2]) + (tx[0] - tx[2]) * (Y - ty[2])) / d; w2 = 1 - w0 - w1
        m = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
        zz = w0 * tz[0] + w1 * tz[1] + w2 * tz[2]; sub = zb[y0:y1, x0:x1]; win = m & (zz > sub)
        sub[win] = zz[win]; fb[y0:y1, x0:x1][win] = np.clip(col[i] * shade[i], 0, 255)
    return Image.fromarray(fb.astype(np.uint8)), hi[1] - lo[1]

def sheet(module, names, out, S=300, cols=6):
    M = load(module); names = names or list(M.BUILD)
    rows = (len(names) + cols - 1) // cols; W_ = Image.new("RGB", (S * cols, (S + 22) * rows), (40, 38, 36)); d = ImageDraw.Draw(W_)
    for i, nm in enumerate(names):
        PARTS.clear(); M.BUILD[nm]()
        zs = np.concatenate([p[0][..., 2].ravel() for p in PARTS]); im, _ = draw(S)
        x, y = (i % cols) * S, (i // cols) * (S + 22); W_.paste(im, (x, y + 22))
        d.text((x + 6, y + 5), "%s  %.1f m" % (nm, zs.max() - zs.min()), fill=(235, 230, 220))
    W_.save(out); print(out, len(names), "props")

if __name__ == "__main__":
    a = sys.argv[1:]
    sheet(a[1] if len(a) > 1 else "skydrill_props", a[2].split(",") if len(a) > 2 else None, a[0])
    # self-check: a unit box drawn alone fills part of the cell and leaves background round it
    PARTS.clear(); box((1, 1, 1), (0, 0, 0.5), "#ff0000"); im, h = draw(64); px = np.asarray(im)
    assert abs(h - 1.0) < 0.5 and (px[..., 0] > 100).any() and (px[..., 0] < 100).any(), "preview self-check failed"
