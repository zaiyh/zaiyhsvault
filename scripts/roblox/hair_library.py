"""zaiyh's hair library: Studio OBJ exports of many R6 rigs, each wearing a hair (Documents/roblox blendeer/hair).
  python scripts/roblox/hair_library.py index <export.obj> [...]      -> assets/roblox/hair/library/index.json (rig name, file, head, hair parts)
  python scripts/roblox/hair_library.py take <rig name> <out dir>     -> one <part>.obj + .png per hair part, each with "# head x y z",
                                                                         ready for cast.json hair.roblox [{"files": [...]}]
  python scripts/roblox/hair_library.py save                          -> every hair into assets/roblox/hair/library/<rig>/ and every
                                                                         face into assets/roblox/faces/library/<rig>/ (zaiyh: save them all)
A rig = the groups named <Rig>1..N (limb boxes of 42 verts, head ~1.2 studs); its hair = the other groups around its head,
only the hair (zaiyh: "not the models, the hairs"; faces are a separate set, never paired with a hair).
The hair is exported worn, so r6.roblox_hair puts it back exactly (obj_head)."""
import sys, os, re, json, shutil
LIB = os.path.join("assets", "roblox", "hair", "library")
FACES = os.path.join("assets", "roblox", "faces", "library")
TURNS = {"hg": 2}   # rigs exported facing another way: quarter turns for r6.roblox_hair (found by rendering)
# Found by looking at every part on a contact sheet (2026-12-09); the shape rules in kind() cannot tell these from hair.
NOT_HAIR = {f"{r}|{p}": "hat" for r, p in [("Lincoln", "Handle6"), ("Christian", "Handle17"), ("Arvin", "Handle22"), ("Rany", "Handle34"),
            ("Wyatt", "Handle88"), ("Alexander", "Handle95"), ("Jamie", "Handle97"), ("Shay", "Handle101"), ("Cole", "Handle102"),
            ("Cole", "Handle103"), ("Faris", "Handle106"), ("Maximus", "Handle113"), ("Pat", "Handle118"), ("Ellis", "Handle128"),
            ("Randy", "Handle135"), ("Allan", "Handle145"), ("Benson", "Handle147"), ("Bradley", "Handle153"), ("Bradley", "Handle154"),
            ("Nic", "Handle162"), ("Muzan", "Handle8"), ("Startercharacter", "Handle21"), ("Spiderman", "Handle26"), ("RSix", "Handle32"),
            ("Mom2", "Handle48"), ("Man", "Handle75"), ("Guest", "Handle105"), ("Fall", "Handle107")]}
NOT_HAIR.update({f"{r}|{p}": "headphones/glasses/other" for r, p in [("Charlie", "Handle9"), ("Steven", "Handle15"), ("Lox", "Handle43"),
            ("Sky3", "Handle50"), ("Mikki", "Handle59"), ("Charlie2", "Handle78"), ("Cydrit", "Handle80"), ("Trevor", "Handle110"),
            ("Clayton", "Handle121"), ("Terrence", "Handle130"), ("Randy", "Handle134"), ("Cecil", "Handle141"), ("StrawberryGirl", "Handle19"),
            ("Slay", "Handle28"), ("RSix", "Handle31"), ("RSix", "Handle33"), ("hairttt", "Handle59"), ("Me", "Handle62"), ("Emo", "Handle124"),
            ("hdsds2", "Handle4"), ("hdsds5", "Handle14"), ("hg", "Handle2")]})
NOT_HAIR.update({f"{r}|{p}": "face" for r, p in [("Purple", "Handle34"), ("Me", "Handle60"), ("McdonaldsNekoWorker", "Handle65"),
            ("HeianRyomenSukunaModel", "Handle80"), ("Emo", "Handle122"), ("hdsds2", "Handle6")]})
SCARF = {"YujiRyomenSukunaModel|Handle82", "TeenYujiItadoriModel|Handle97", "UniformYujiItadoriModel|Handle100",
         "ShibuyaYujiItadoriModel|Handle102", "AwakenedYujiItadoriModel|Handle104"}   # hair and scarf in one mesh: cut below the chin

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

def kind(P, head):
    """'hair' or what else a worn part is, from its shape around the head (studs, head ~1.2, y up). zaiyh wants only the hair."""
    hx, hy, hz = head
    lo = [min(p[k] for p in P) for k in range(3)]; hi = [max(p[k] for p in P) for k in range(3)]
    size = [hi[k] - lo[k] for k in range(3)]; off = [(lo[k] + hi[k]) / 2 - c for k, c in enumerate(head)]
    cells = {(int((x - hx + 0.6) / 0.24), int((z - hz + 0.6) / 0.24)) for x, y, z in P if y > hy + 0.35 and abs(x - hx) < 0.6 and abs(z - hz) < 0.6}
    cov = len(cells) / 25   # how much of the scalp it covers from above
    if all(abs(o) < 0.05 for o in off) and all(1.17 < s < 1.26 for s in size): return "head mesh"
    if hi[1] - hy < 0.2: return "neck"
    if size[1] < 0.5 and cov < 0.5: return "glasses/band"
    if cov == 0 and max(size) < 0.95: return "small side piece"
    if hi[1] - hy > 1.6: return "horns/tall piece"
    return "hair"


def index(paths):
    rigs = []
    for p in paths:
        V, VT, groups, faces, mats, tex = read(p)
        for r in rigs_of(p, V, groups):
            if any(o["head"] == r["head"] for o in rigs): continue   # the same rig exported again in another file
            r["kinds"] = {g: kind([V[i] for i in groups[g]], r["head"]) for g in r["hair"]}; rigs.append(r)
    seen = {}
    for r in rigs:   # keep every name unique
        seen[r["name"].lower()] = seen.get(r["name"].lower(), 0) + 1
        if seen[r["name"].lower()] > 1: r["name"] += f"_{os.path.splitext(os.path.basename(r['file']))[0]}"
    assert len({r["name"].lower() for r in rigs}) == len(rigs), "duplicate rig names"
    for r in rigs:
        ks = {g: NOT_HAIR.get(f"{r['name']}|{g}", k) for g, k in r.pop("kinds").items()}
        r["hair"] = [g for g, k in ks.items() if k == "hair"]
        r["faces"] = [g for g, k in ks.items() if k in ("head mesh", "face")]
        r["other"] = {g: k for g, k in ks.items() if g not in r["hair"] + r["faces"]}
    unused = set(NOT_HAIR) - {f"{r['name']}|{g}" for r in rigs for g in r["other"] | dict.fromkeys(r["faces"])}
    assert not unused, f"NOT_HAIR entries that match no part: {unused}"
    rigs = [r for r in rigs if r["hair"] or r["faces"]]
    os.makedirs(LIB, exist_ok=True); json.dump(rigs, open(os.path.join(LIB, "index.json"), "w"), indent=1)
    print(len(rigs), "rigs,", sum(len(r["hair"]) for r in rigs), "hair parts,", sum(len(r["faces"]) for r in rigs), "faces ->", LIB)

def write(r, g, V, VT, groups, faces, mats, tex, out):
    """One worn part as its own OBJ (+ its texture as .png), with the head it was worn on."""
    hy = r["head"][1]; vi = sorted(groups[g]); vmap = {i: k + 1 for k, i in enumerate(vi)}; tmap = {}
    ix = lambda c: int(c[0]) - 1 if int(c[0]) > 0 else len(V) + int(c[0])
    fl = [fc for fc in faces[g] if not (f"{r['name']}|{g}" in SCARF and all(V[ix(c)][1] < hy - 0.45 for c in fc))]
    lines = [f"# {g} from {os.path.basename(r['file'])} (rig {r['name']}), worn in Roblox Studio",
             "# head {:.4f} {:.4f} {:.4f}".format(*r["head"]), f"o {g}"] + ["v %.5f %.5f %.5f" % V[i] for i in vi]
    for fc in fl:
        for c in fc:
            if len(c) > 1 and c[1] and int(c[1]) not in tmap: tmap[int(c[1])] = len(tmap) + 1
    lines += ["vt %.5f %.5f" % VT[t - 1 if t > 0 else len(VT) + t] for t in sorted(tmap, key=tmap.get)]
    lines += ["f " + " ".join(f"{vmap[ix(c)]}" + (f"/{tmap[int(c[1])]}" if len(c) > 1 and c[1] else "") for c in fc) for fc in fl]
    os.makedirs(out, exist_ok=True); base = os.path.join(out, f"{r['name']}_{g}"); open(base + ".obj", "w").write("\n".join(lines) + "\n")
    t = tex.get(mats.get(g)); src = os.path.join(os.path.dirname(r["file"]), t) if t else ""
    if t and os.path.exists(src): shutil.copy(src, base + ".png")
    return base + ".obj"

def take(name, out):
    r = next(r for r in json.load(open(os.path.join(LIB, "index.json"))) if r["name"].lower() == name.lower())
    data = read(r["file"])
    files = [os.path.relpath(write(r, g, *data, out), os.path.join("assets", "roblox", "hair")).replace("\\", "/") for g in r["hair"]]
    print(json.dumps(dict(files=files, **({"turns": TURNS[r["name"]]} if r["name"] in TURNS else {}))))

def save():
    """Every hair to LIB/<rig>/ and every face to FACES/<rig>/, plus each folder's cast.json entry in hair.json / faces.json."""
    rigs = json.load(open(os.path.join(LIB, "index.json"))); data, hair, facej = {}, {}, {}
    for r in rigs:
        if r["file"] not in data: data = {r["file"]: read(r["file"])}
        d = data[r["file"]]
        if r["hair"]:
            fs = [os.path.relpath(write(r, g, *d, os.path.join(LIB, r["name"])), os.path.join("assets", "roblox", "hair")).replace("\\", "/") for g in r["hair"]]
            hair[r["name"]] = dict(files=fs, **({"turns": TURNS[r["name"]]} if r["name"] in TURNS else {}))
        if r["faces"]:
            facej[r["name"]] = [write(r, g, *d, os.path.join(FACES, r["name"])).replace("\\", "/") for g in r["faces"]]
    json.dump(hair, open(os.path.join(LIB, "hair.json"), "w"), indent=1); json.dump(facej, open(os.path.join(FACES, "faces.json"), "w"), indent=1)
    print(len(hair), "hairs ->", LIB, "|", len(facej), "faces ->", FACES)

if __name__ == "__main__":
    {"index": lambda: index(sys.argv[2:]), "take": lambda: take(sys.argv[2], sys.argv[3]), "save": save}[sys.argv[1]]()
