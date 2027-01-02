"""This video's Blender props (PROPS.md) and a few library ones into our own Studio, as ServerStorage.PropKit.<name>. They live only while Studio is open: run again after a restart, before build_world.py.
  .venv\\Scripts\\python.exe projects/asleep-first/studio/push_kit.py [name ...]   (none = all that are missing or empty)   --force: also the ones already there   --sizes: only print their boxes, no Studio"""
import base64, json, os, runpy, sys; import numpy as np; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
MORE = "lr_curtain lr_window duck stool crate raffle_mug bread_loaf mint_fridge red_bike raffle_umbrella real_bush lr_bed raffle_torch real_oak_far real_pine_far lamp_post lantern".split()
COATS = ["coat_duffel", "coat_rain"]   # packed by library/mesh/push.py, hang from y 0, one colour per corner
ALL = sorted(p.name for p in (V / "library/props").glob("af_*")) + MORE
FORCE = "--force" in sys.argv; a = [x for x in sys.argv[1:] if x[0] != "-"]
def files(n):
    for d in (V / "library/props" / n, V / "library/nature" / n, V / "library/town" / n):
        for g, j in ((f"{n}_rbx.glb", f"{n}_rbx.json"), (f"{n}.glb", f"{n}_rbx.json"), (f"{n}_parts.glb", f"{n}_parts.json")):
            if (d / g).exists() and (d / j).exists(): return str(d / g), str(d / j)
        if (d / f"{n}_vc.npz").exists(): return str(d / f"{n}_vc.npz"), None
    raise SystemExit("no model " + n)
if "--sizes" in sys.argv:
    from push_glb import read
    for n in a or ALL:
        if files(n)[1]: L = list(read(files(n)[0])); print(n, [round(min(float(v[:, i].min()) for _, v, _, _ in L), 2) for i in range(3)], [round(max(float(v[:, i].max()) for _, v, _, _ in L), 2) for i in range(3)], sum(len(f) for *_, f in L), "tris", [x[0] for x in L][:14])
    sys.exit()
# the painted dog (one colour per corner), as projects/pie/studio/push_vc.py does it
VC = '''local AS, SS = game:GetService("AssetService"), game.ServerStorage local box = SS._PushVc local L = box:GetChildren() table.sort(L, function(a, b) return a.Name < b.Name end) local s = {} for _, c in L do table.insert(s, c.Value) end
local buf = game:GetService("EncodingService"):Base64Decode(buffer.fromstring(table.concat(s))) local em = AS:CreateEditableMesh() local vi, ni, ci, o = {}, {}, {}, 0
for i = 1, %(vn)d do vi[i] = em:AddVertex(Vector3.new(buffer.readf32(buf, o), buffer.readf32(buf, o + 4), buffer.readf32(buf, o + 8)) - Vector3.new(%(mid)s)) ni[i] = em:AddNormal(Vector3.new(buffer.readf32(buf, o + 12), buffer.readf32(buf, o + 16), buffer.readf32(buf, o + 20))) ci[i] = em:AddColor(Color3.fromRGB(buffer.readu8(buf, o + 24), buffer.readu8(buf, o + 25), buffer.readu8(buf, o + 26)), 1) o += 27 end
for i = 1, %(fn)d do local a, b, c = buffer.readu16(buf, o) + 1, buffer.readu16(buf, o + 2) + 1, buffer.readu16(buf, o + 4) + 1 o += 6 local f = em:AddTriangle(vi[a], vi[b], vi[c]) if f then em:SetFaceNormals(f, { ni[a], ni[b], ni[c] }) em:SetFaceColors(f, { ci[a], ci[b], ci[c] }) end end
local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box }) p.Name = "%(name)s" p.Anchored = true p.CanCollide = false p.Material = Enum.Material.SmoothPlastic p.Color = Color3.new(1, 1, 1) p.CFrame = CFrame.new(%(mid)s)
local K = SS.PropKit local m = K:FindFirstChild("%(model)s") if %(first)s and m then m:Destroy() m = nil end if not m then m = Instance.new("Model") m.Name = "%(model)s" m.WorldPivot = CFrame.new() m.Parent = K end p.Parent = m m:SetAttribute("EditableMesh", true) box:Destroy() return p.Name .. " " .. tostring(p.Size)'''
def dog(s, n, f0):
    D = np.load(f0); names = [k[:-2] for k in D if k.endswith("_f")]
    for i, m in enumerate(names):
        v, nr, c, f = (D[f"{m}_{q}"] for q in "vncf"); mid = (v.min(0) + v.max(0)) / 2; rec = np.zeros(len(v), [("p", "<f4", 3), ("n", "<f4", 3), ("c", "u1", 3)]); rec["p"], rec["n"], rec["c"] = v, nr, c
        b = base64.b64encode(rec.tobytes() + f.astype("<u2").tobytes()).decode(); s.luau('local S = game.ServerStorage local b = S:FindFirstChild("_PushVc") if b then b:Destroy() end b = Instance.new("Folder") b.Name = "_PushVc" b.Parent = S return 1')
        for j in range(0, len(b), 120000): s.luau(f'local v = Instance.new("StringValue") v.Name = "{j // 120000:03d}" v.Value = "{b[j:j + 120000]}" v.Parent = game.ServerStorage._PushVc return 1')
        s.luau(VC % dict(vn=len(v), fn=len(f), mid=",".join(map(repr, mid.astype(float).tolist())), name=m, model=n, first="true" if i == 0 else "false"))
import studio_mcp; from push import find
s = find("asleep-first"); s.timeout = 180; shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda **k: s; os.environ["REC_STUDIO"] = s.sid
try:
    s.luau('local S=game.ServerStorage if not S:FindFirstChild("PropKit") then local f=Instance.new("Folder") f.Name="PropKit" f.Parent=S end return 1')
    # a model is alive when this session made its meshes: a saved and reopened place keeps the parts but not their shape
    have = s.luau('_G.KITLIVE=_G.KITLIVE or {} local o={} for n in _G.KITLIVE do if game.ServerStorage.PropKit:FindFirstChild(n) then o[#o+1]=n end end return table.concat(o," ")').strip().strip('"').split()
    for n in a or ALL:
        if n in have and not FORCE: continue
        g, j = files(n)
        if j: sys.argv = ["push_glb.py", g, j, n, "PropKit"]; runpy.run_path(str(V / "scripts/roblox/push_glb.py"), run_name="__main__")
        else: dog(s, n, g)
        s.luau(f'_G.KITLIVE["{n}"]=true return 1'); print("==", n, flush=True)
    if 'GRASS' not in s.luau('return _G.KITLIVE.GRASS and "GRASS" or ""') or FORCE: print(s.luau((Path(__file__).parent / 'grass.luau').read_text(encoding='utf8')))
    if 'EYE' not in s.luau('return _G.KITLIVE.EYE and "EYE" or ""') or FORCE: import push_eye; push_eye.push(s)   # the painted eye of s7
    if 'PHOTOS' not in s.luau('return _G.KITLIVE.PHOTOS and "PHOTOS" or ""') or FORCE: import push_photos; push_photos.push(s)   # the framed photos of the bedroom wall
finally: shut()
if not a:
    import subprocess; s = find("asleep-first"); need = s.luau('return _G.KITLIVE.COATS and "" or "need"').strip('"') or FORCE; s.close()
    if need:
        for n in COATS: subprocess.run([sys.executable, str(V / "library/mesh/push.py"), "asleep-first", n, str(V / "library/props" / n / f"{n}.json")], check=True)
        s = find("asleep-first"); s.timeout = 180; n = ",".join(f'"{x}"' for x in COATS)
        print(s.luau('local PM=require(game.ServerStorage.PaintedMesh:Clone()) local K=game.ServerStorage.PropKit for _,n in {'+n+'} do local o=K:FindFirstChild(n) if o then o:Destroy() end local m=Instance.new("Model") m.Name=n m.WorldPivot=CFrame.new() PM.build(game.ServerStorage.MeshData[n],m) m.Parent=K end _G.KITLIVE.COATS=true return "coats"')); s.close()
