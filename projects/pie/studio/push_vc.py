"""Painted props (one colour per corner) from Blender into the pie place's PieKit. Models live only while Studio is open: run again after it was closed.
  .venv\\Scripts\\python.exe projects/pie/studio/push_vc.py [prop ...]"""
import base64, sys; import numpy as np; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
SURF = dict(filling=.12, wallL=.12, wallR=.12)
LUA = '''local AS, SS = game:GetService("AssetService"), game.ServerStorage local box = SS._PushVc local L = box:GetChildren() table.sort(L, function(a, b) return a.Name < b.Name end) local s = {} for _, c in L do table.insert(s, c.Value) end
local buf = game:GetService("EncodingService"):Base64Decode(buffer.fromstring(table.concat(s))) local em = AS:CreateEditableMesh() local vi, ni, ci, o = {}, {}, {}, 0
for i = 1, %(vn)d do vi[i] = em:AddVertex(Vector3.new(buffer.readf32(buf, o), buffer.readf32(buf, o + 4), buffer.readf32(buf, o + 8)) - Vector3.new(%(mid)s)) ni[i] = em:AddNormal(Vector3.new(buffer.readf32(buf, o + 12), buffer.readf32(buf, o + 16), buffer.readf32(buf, o + 20))) ci[i] = em:AddColor(Color3.fromRGB(buffer.readu8(buf, o + 24), buffer.readu8(buf, o + 25), buffer.readu8(buf, o + 26)), 1) o += 27 end
for i = 1, %(fn)d do local a, b, c = buffer.readu16(buf, o) + 1, buffer.readu16(buf, o + 2) + 1, buffer.readu16(buf, o + 4) + 1 o += 6 local f = em:AddTriangle(vi[a], vi[b], vi[c]) if f then em:SetFaceNormals(f, { ni[a], ni[b], ni[c] }) em:SetFaceColors(f, { ci[a], ci[b], ci[c] }) end end
local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box }) p.Name = "%(name)s" p.Anchored = true p.CanCollide = false p.Material = Enum.Material.SmoothPlastic p.Color = Color3.new(1, 1, 1) p.Reflectance = %(ref)s p.CFrame = CFrame.new(%(mid)s)
local K = SS.PieKit local m = K:FindFirstChild("%(model)s") if %(first)s and m then m:Destroy() m = nil end if not m then m = Instance.new("Model") m.Name = "%(model)s" m.WorldPivot = CFrame.new() m.Parent = K end p.Parent = m m:SetAttribute("EditableMesh", true) box:Destroy() return p.Name .. " " .. tostring(p.Size)'''
s = find("pie"); s.timeout = 300
try:
    for n in sys.argv[1:] or ("pie_whole", "pie_cut", "pie_slice", "pie_slice_bit"):
        D = np.load(V / "library/props" / n / f"{n}_vc.npz"); names = [k[:-2] for k in D if k.endswith("_f")]
        for i, m in enumerate(names):
            v, nr, c, f = (D[f"{m}_{q}"] for q in "vncf"); mid = (v.min(0) + v.max(0)) / 2; rec = np.zeros(len(v), [("p", "<f4", 3), ("n", "<f4", 3), ("c", "u1", 3)]); rec["p"], rec["n"], rec["c"] = v, nr, c
            b = base64.b64encode(rec.tobytes() + f.astype("<u2").tobytes()).decode(); s.luau('local S = game.ServerStorage local b = S:FindFirstChild("_PushVc") if b then b:Destroy() end b = Instance.new("Folder") b.Name = "_PushVc" b.Parent = S return 1')
            for j in range(0, len(b), 120000): s.luau(f'local v = Instance.new("StringValue") v.Name = "{j // 120000:03d}" v.Value = "{b[j:j + 120000]}" v.Parent = game.ServerStorage._PushVc return 1')
            print(n, s.luau(LUA % dict(vn=len(v), fn=len(f), mid=",".join(map(repr, mid.astype(float).tolist())), name=m, model=n, ref=SURF.get(m, 0) * .35, first="true" if i == 0 else "false")), flush=True)
finally: s.close()
