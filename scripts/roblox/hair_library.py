"""zaiyh's hair library: Studio OBJ exports of many R6 rigs, each wearing a hair (Documents/roblox blendeer/hair).
  python scripts/roblox/hair_library.py index <export.obj> [...]      -> assets/roblox/hair/library/index.json (rig name, file, head, hair parts)
  python scripts/roblox/hair_library.py take <rig name> <out dir>     -> one <part>.obj + .png per hair part, each with "# head x y z",
                                                                         ready for cast.json hair.roblox [{"files": [...]}]
A rig = the groups named <Rig>1..N (limb boxes of 42 verts, head ~1.2 studs); its hair = the other groups around its head.
The hair is exported worn, so r6.roblox_hair puts it back exactly (obj_head). Only the index is kept in the vault; hair is
taken out per video (zaiyh: storage)."""
import sys, os, re, json, shutil
LIB = os.path.join("assets", "roblox", "hair", "library")
TURNS = {"hg": 2}   # rigs exported facing another way: quarter turns for r6.roblox_hair (found by rendering)

def read(path):
    V, VT, groups, cur, mats, faces = [], [], {}, None, {}, {}
    for l in open(path, errors="ignore"):
        if l.startswith("v "): V.append(tuple(map(float, l.split()[1:4])))
        elif l.startswith("vt "): VT.append(tuple(map(float, l.split()[1:3])))
        elif l.startswith(("g ", "o ")): cur = l.split(None, 1)[1].strip(); groups.setdefault(cur, set()); faces.setdefault(cur, [])
        elif l.startswith("usemtl") and cur: mats[cur] = l.split(None, 1)[1].strip()
        elif l.startswith("f ") and cur:
            fc = [c.split("/") for c in l.split()[1:]]; faces[cur].append(fc)
            for c in fc: i = int(c[0]); groups[cur].add(i - 1 if i > 0 else len(V) + i)
    tex, m = {}, None
    mtl = os.path.splitext(path)[0] + ".mtl"
    if os.path.exists(mtl):
        for l in open(mtl, errors="ignore"):
            if l.startswith("newmtl"): m = l.split(None, 1)[1].strip()
            elif l.startswith("map_Kd") and m: tex[m] = l.split(None, 1)[1].strip()
    return V, VT, groups, faces, mats, tex

def rigs_of(path, V, groups):
    box = {}
    for g, vi in groups.items():
        if vi:
            P = [V[i] for i in vi]; lo = [min(p[k] for p in P) for k in range(3)]; hi = [max(p[k] for p in P) for k in range(3)]
            box[g] = ([(lo[k] + hi[k]) / 2 for k in range(3)], [hi[k] - lo[k] for k in range(3)], len(P))
    pre = lambda g: re.sub(r"\d+$", "", g)
    is_head = lambda s, n: n > 100 and all(abs(x - 1.2) < 0.15 for x in s)   # the standard Roblox head mesh
    rp = {pre(g) for g, (c, s, n) in box.items() if n == 42 or (is_head(s, n) and not g.startswith("Handle"))}   # block rigs and mesh characters
    body = {g for g in box if pre(g) in rp}
    out, seen, stem = [], {}, os.path.splitext(os.path.basename(path))[0]
    for g, (c, s, n) in box.items():
        if g in body and is_head(s, n) and not any(sum((c[k] - r["head"][k]) ** 2 for k in range(3)) < 0.01 for r in out):   # layered heads = one
            hair = [h for h, (hc, hs, hn) in box.items() if h not in body and hc[1] > c[1] - 1.2 and sum((hc[k] - c[k]) ** 2 for k in range(3)) < 2.25]
            name = pre(g) or stem; seen[name] = seen.get(name, 0) + 1   # parts named only 1..N: use the file name
            if seen[name] > 1: name += str(seen[name])          # the export has duplicate rig names (Sky, Charlie)
            out.append({"name": name, "file": os.path.abspath(path), "head": [round(x, 4) for x in c], "hair": hair})
    return out

def index(paths):
    rigs = []
    for p in paths:
        V, VT, groups, faces, mats, tex = read(p); rigs += rigs_of(p, V, groups)
    seen = {}
    for r in rigs:   # the same rig is often in several exports: keep every name unique
        seen[r["name"].lower()] = seen.get(r["name"].lower(), 0) + 1
        if seen[r["name"].lower()] > 1: r["name"] += f"_{os.path.splitext(os.path.basename(r['file']))[0]}"
    assert len({r["name"].lower() for r in rigs}) == len(rigs), "duplicate rig names"
    os.makedirs(LIB, exist_ok=True); json.dump(rigs, open(os.path.join(LIB, "index.json"), "w"), indent=1)
    print(len(rigs), "rigs indexed ->", os.path.join(LIB, "index.json"))

def take(name, out):
    r = next(r for r in json.load(open(os.path.join(LIB, "index.json"))) if r["name"].lower() == name.lower())
    V, VT, groups, faces, mats, tex = read(r["file"]); os.makedirs(out, exist_ok=True); files = []
    for g in r["hair"]:
        vi = sorted(groups[g]); vmap = {i: k + 1 for k, i in enumerate(vi)}; tmap = {}
        lines = [f"# {g} from {os.path.basename(r['file'])} (rig {r['name']}), worn in Roblox Studio",
                 "# head {:.4f} {:.4f} {:.4f}".format(*r["head"]), f"o {g}"]
        lines += ["v %.5f %.5f %.5f" % V[i] for i in vi]
        for fc in faces[g]:
            for c in fc:
                if len(c) > 1 and c[1] and int(c[1]) not in tmap: tmap[int(c[1])] = len(tmap) + 1
        inv = sorted(tmap, key=tmap.get); lines += ["vt %.5f %.5f" % VT[t - 1 if t > 0 else len(VT) + t] for t in inv]
        for fc in faces[g]:
            lines.append("f " + " ".join(f"{vmap[int(c[0]) - 1 if int(c[0]) > 0 else len(V) + int(c[0])]}" + (f"/{tmap[int(c[1])]}" if len(c) > 1 and c[1] else "") for c in fc))
        base = os.path.join(out, f"{r['name']}_{g}"); open(base + ".obj", "w").write("\n".join(lines) + "\n")
        t = tex.get(mats.get(g))
        if t and os.path.exists(os.path.join(os.path.dirname(r["file"]), t)): shutil.copy(os.path.join(os.path.dirname(r["file"]), t), base + ".png")
        files.append(os.path.relpath(base + ".obj", os.path.join("assets", "roblox", "hair")).replace("\\", "/"))
    print(json.dumps(dict(files=files, **({"turns": TURNS[r["name"]]} if r["name"] in TURNS else {}))))

if __name__ == "__main__":
    if sys.argv[1] == "index": index(sys.argv[2:])
    else: take(sys.argv[2], sys.argv[3])
