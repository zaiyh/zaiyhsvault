"""Cut a painted-on piece (goggles, band) out of a worn hair OBJ by its texture colour, and move it.
Some catalog hairs paint goggles onto the same mesh as the hair, so Studio can't move them on their own.
  python scripts/roblox/split_by_texture.py <hair.obj> <hair.png> <out_rest.obj> <out_piece.obj> <rule> [dy dz tilt_deg scale]
rule: "warm" = faces whose texture is red/yellow (R high, B low). The piece is tilted about X through its centre
(positive tilt = top leans back), scaled about its centre (to sit on the hair, not in it), then moved dy up and dz back (Roblox studs, +z = back). Both outputs keep "# head 0 0 0"."""
import math, os, shutil, sys
import numpy as np
from PIL import Image

def main(src, tex, out_rest, out_piece, rule, dy=0.0, dz=0.0, tilt=0.0, scale=1.0):
    head, V, T, faces = [], [], [], []
    for l in open(src):
        s = l.split()
        if not s: continue
        if s[0] == "v": V.append([float(x) for x in s[1:4]])
        elif s[0] == "vt": T.append([float(x) for x in s[1:3]])
        elif s[0] == "f": faces.append(s[1:])
        elif l.startswith("#"): head.append(l)
    V, T = np.array(V), np.array(T)
    img = np.asarray(Image.open(tex).convert("RGBA")).astype(int); h, w, _ = img.shape
    def col(f):   # texture colour at each corner's UV (OBJ v is bottom-up)
        uv = T[[int(c.split("/")[1]) - 1 for c in f]]
        return img[np.clip(((1 - uv[:, 1]) * h).astype(int), 0, h - 1), np.clip((uv[:, 0] * w).astype(int), 0, w - 1)]
    assert rule == "warm"
    pick = [((c[:, 0] > 120) & (c[:, 2] < 130)).sum() >= 1 for c in map(col, faces)]   # any warm corner: the rim faces count too
    used = sorted({int(c.split("/")[0]) - 1 for f, p in zip(faces, pick) if p for c in f})
    P = V.copy(); ctr = V[used].mean(0); a = math.radians(float(tilt))
    k = float(scale); P[used, 0] = ctr[0] + (P[used, 0] - ctr[0]) * k; y, z = (P[used, 1] - ctr[1]) * k, (P[used, 2] - ctr[2]) * k
    P[used, 1] = ctr[1] + y * math.cos(a) - z * math.sin(a) + float(dy)
    P[used, 2] = ctr[2] + y * math.sin(a) + z * math.cos(a) + float(dz)
    lines = [l for l in open(src) if l.startswith(("vt ", "vn "))]   # normals are left unrotated: hair shades smooth anyway
    for path, keep, VV in ((out_rest, False, V), (out_piece, True, P)):
        with open(path, "w") as o:
            o.writelines(head); o.write("# split by texture (%s) from %s\n" % (rule, os.path.basename(src)))
            o.writelines("v %.5f %.5f %.5f\n" % tuple(p) for p in VV); o.writelines(lines)
            o.writelines("f " + " ".join(f) + "\n" for f, p in zip(faces, pick) if p == keep)
        shutil.copyfile(tex, os.path.splitext(path)[0] + ".png")
    n = sum(pick); print("piece: %d of %d faces, centre %s" % (n, len(faces), np.round(ctr, 2)))
    assert 0 < n < len(faces), "rule picked nothing or everything"

if __name__ == "__main__":
    main(*sys.argv[1:])
