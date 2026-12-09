"""Copy one mesh out of a Roblox Studio OBJ export (a hair pack or a worn avatar) into a small OBJ of its own, with its UVs
and its texture (copied next to it as <out>.png), in studs, Roblox axes (Y up, -Z front).
  python scripts/roblox_hair.py <export.obj> <group> <out.obj> [head group]
With a head group (the head of the avatar wearing it, e.g. Rig1), the head's centre is written into the file
("# head x y z") and the hair is placed exactly as it was worn; without one, r6.fit_hair guesses."""
import sys, os, shutil

def extract(src, group, out, head=None):
    V, VT, faces, cur, mtl, mats, mtllib = [], [], [], None, None, {}, None
    with open(src, errors="ignore") as f:
        for l in f:
            if l.startswith(("o ", "g ")): cur = l[2:].strip()
            elif l.startswith("v "): V.append(l)
            elif l.startswith("vt "): VT.append(l)
            elif l.startswith("usemtl ") and cur == group: mtl = l.split()[1]
            elif l.startswith("mtllib "): mtllib = l[7:].strip()
            elif l.startswith("f "): faces.append((cur, l.split()[1:]))
    hv = [int(c.split("/")[0]) for g, fc in faces if g == head for c in fc] if head else []
    faces = [fc for g, fc in faces if g == group]
    assert faces, f"no faces in group {group!r}"
    vmap, tmap, ov, ot, of = {}, {}, [], [], []
    for fc in faces:
        row = []
        for c in fc:
            p = c.split("/"); vi = int(p[0]); vi = vi - 1 if vi > 0 else len(V) + vi
            if vi not in vmap: vmap[vi] = len(ov) + 1; ov.append(V[vi])
            s = str(vmap[vi])
            if len(p) > 1 and p[1]:
                ti = int(p[1]); ti = ti - 1 if ti > 0 else len(VT) + ti
                if ti not in tmap: tmap[ti] = len(ot) + 1; ot.append(VT[ti])
                s += "/" + str(tmap[ti])
            row.append(s)
        of.append("f " + " ".join(row) + "\n")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    hdr = [f"# {group} from {os.path.basename(src)}\n"]
    if hv:
        P = [tuple(map(float, V[i - 1 if i > 0 else len(V) + i].split()[1:4])) for i in hv]
        hdr.append("# head %.4f %.4f %.4f\n" % tuple((min(p[k] for p in P) + max(p[k] for p in P)) / 2 for k in range(3)))
    tex = None
    if mtl and mtllib:   # the group's diffuse texture
        cur_m = None
        for l in open(os.path.join(os.path.dirname(src), mtllib), errors="ignore"):
            if l.startswith("newmtl "): cur_m = l.split()[1]
            elif cur_m == mtl and l.startswith("map_Kd "): tex = os.path.join(os.path.dirname(src), l[7:].strip())
    if tex and os.path.exists(tex): shutil.copy(tex, os.path.splitext(out)[0] + ".png"); hdr.append("# texture\n")
    with open(out, "w") as f: f.writelines(hdr + [f"o {group}\n"] + ov + ot + of)
    return len(ov), len(of), bool(hv), bool(tex)

if __name__ == "__main__":
    print(sys.argv[3], *extract(*sys.argv[1:5]))
