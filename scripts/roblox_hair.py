"""Copy one mesh out of a Roblox Studio OBJ export (a hair pack) into a small OBJ of its own, in studs, Roblox axes (Y up, -Z front).
  python scripts/roblox_hair.py <pack.obj> <group name> <out.obj>
Only v / vt and faces are kept; the vault stores the small file, not the pack."""
import sys, os

def extract(src, group, out):
    V, VT, faces, cur = [], [], [], None
    with open(src, errors="ignore") as f:
        for l in f:
            if l.startswith(("o ", "g ")): cur = l[2:].strip()
            elif l.startswith("v "): V.append(l)
            elif l.startswith("vt "): VT.append(l)
            elif l.startswith("f ") and cur == group: faces.append(l.split()[1:])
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
    with open(out, "w") as f: f.write(f"# {group} from {os.path.basename(src)}\no {group}\n"); f.writelines(ov + ot + of)
    return len(ov), len(of)

if __name__ == "__main__":
    print(sys.argv[3], *extract(*sys.argv[1:4]))
