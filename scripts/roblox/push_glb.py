"""Put a Blender prop into Studio without File > Import (no screen needed): the glb's meshes are rebuilt with EditableMesh.
  REC_STUDIO=<id> python scripts/roblox/push_glb.py <file.glb> <file.json> <ModelName> <ServerStorage folder>
Meshes keep their glb names; materials and colours come from the prop's _rbx.json / _parts.json; moving parts' pivots become
Vector3 attributes (<part>_at, <part>_axis). Axes as File > Import: Y up, the prop's Blender front (-Y) is +Z, ground at 0.
The geometry lives in this Studio session only: a saved and reopened place shows these parts empty, so run it again then
(or File > Import once for a permanent copy)."""
import base64, json, os, struct, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio

def read(path):
    b = open(path, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; g = json.loads(b[20:20 + n]); bin_ = b[20 + n + 8:]
    ty = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; dim = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
    def acc(i):
        a = g["accessors"][i]; v = g["bufferViews"][a["bufferView"]]; assert "byteStride" not in v or v["byteStride"] == np.dtype(ty[a["componentType"]]).itemsize * dim[a["type"]]
        return np.frombuffer(bin_, ty[a["componentType"]], a["count"] * dim[a["type"]], v.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(a["count"], -1)
    for nd in g["nodes"]:
        if "mesh" not in nd: continue
        assert not any(k in nd for k in ("rotation", "scale", "matrix")), "apply transforms in Blender first"
        t = np.array(nd.get("translation", [0, 0, 0]), "f4"); ps = []; ns = []; fs = []; o = 0
        for p in g["meshes"][nd["mesh"]]["primitives"]:
            v = acc(p["attributes"]["POSITION"]) + t; ps.append(v); ns.append(acc(p["attributes"]["NORMAL"])); fs.append(acc(p["indices"]).reshape(-1, 3).astype("i8") + o); o += len(v)
        yield nd["name"], np.concatenate(ps), np.concatenate(ns), np.concatenate(fs)

LUA = """
local AS, SS = game:GetService("AssetService"), game:GetService("ServerStorage")
local HS = game:GetService("HttpService")
local dst = SS:FindFirstChild("%(folder)s") or Instance.new("Folder"); dst.Name = "%(folder)s"; dst.Parent = SS
local box = SS:FindFirstChild("_PushGlb"); local parts = box:GetChildren(); table.sort(parts, function(a, b) return a.Name < b.Name end)
local str = {}; for _, c in parts do table.insert(str, c.Value) end; str = table.concat(str)
local MAP = {}; for i = 1, 64 do MAP[("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"):byte(i)] = i - 1 end
local n3 = #str // 4; local buf = buffer.create(n3 * 3 + 4)
for i = 0, n3 - 1 do
  local a, b, c, d = str:byte(i * 4 + 1, i * 4 + 4); local v = MAP[a] * 262144 + MAP[b] * 4096 + (MAP[c] or 0) * 64 + (MAP[d] or 0)
  buffer.writeu8(buf, i * 3, v // 65536); buffer.writeu8(buf, i * 3 + 1, (v // 256) %% 256); buffer.writeu8(buf, i * 3 + 2, v %% 256)
end
local vn, fn = %(vn)d, %(fn)d
local em = AS:CreateEditableMesh()
local lo, k = Vector3.new(%(lo)s), %(k)s; local vi, ni, o = {}, {}, 0
for i = 1, vn do
  vi[i] = em:AddVertex(lo + Vector3.new(buffer.readu16(buf, o), buffer.readu16(buf, o + 2), buffer.readu16(buf, o + 4)) * k - Vector3.new(%(mid)s))
  ni[i] = em:AddNormal(Vector3.new(buffer.readi8(buf, o + 6), buffer.readi8(buf, o + 7), buffer.readi8(buf, o + 8)) / 127); o += 9
end
for i = 1, fn do
  local a, b, c = buffer.readu16(buf, o) + 1, buffer.readu16(buf, o + 2) + 1, buffer.readu16(buf, o + 4) + 1; o += 6
  local f = em:AddTriangle(vi[a], vi[b], vi[c]); em:SetFaceNormals(f, { ni[a], ni[b], ni[c] })
end
local p = AS:CreateMeshPartAsync(Content.fromObject(em), { CollisionFidelity = Enum.CollisionFidelity.Box })
p.Name = "%(name)s"; p.Anchored = true; p.CanCollide = false; p.Material = Enum.Material.%(mat)s; p.Color = Color3.fromRGB(%(rgb)s)
p.CFrame = CFrame.new(%(mid)s)
local m = dst:FindFirstChild("%(model)s"); if %(first)s and m then m:Destroy(); m = nil end
if not m then m = Instance.new("Model"); m.Name = "%(model)s"; m.WorldPivot = CFrame.new(); m.Parent = dst end
p.Parent = m; m:SetAttribute("EditableMesh", true); box:Destroy()
return p.Name .. " " .. tostring(p.Size)
"""

def pieces(items):
    """{"_split": true} in the prop's json: one MeshPart per loose piece instead of one per colour, so a check that measures boxes sees cushions and legs, not one block round the whole sofa"""
    for name, v, nrm, f in items:
        _, u = np.unique(np.round(v, 4), axis=0, return_inverse=True); u = u.ravel(); par = list(range(int(u.max()) + 1))
        def top(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        for a, b, c in u[f]: a = top(a); par[top(b)] = a; par[top(c)] = a
        root = np.array([top(x) for x in range(len(par))])[u]
        for r in np.unique(root):
            keep = root == r; new = np.cumsum(keep) - 1; yield name, v[keep], nrm[keep], new[f[keep[f[:, 0]]]]

if __name__ == "__main__":
    glb, js, model, folder = sys.argv[1:5]; meta = json.load(open(js)); meshes = meta.get("meshes", meta)
    s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60)
    try:
        for i, (name, v, nrm, f) in enumerate(pieces(read(glb)) if meta.get("_split") else read(glb)):
            assert len(v) < 65536, name; lo, hi = v.min(0), v.max(0); k = float((hi - lo).max()) / 65535; mid = (lo + hi) / 2
            rec = np.zeros(len(v), dtype=[("p", "<u2", 3), ("n", "i1", 3)]); rec["p"] = np.round((v - lo) / k); rec["n"] = np.round(nrm * 127)
            b64 = base64.b64encode(rec.tobytes() + f.astype("<u2").tobytes()).decode()
            s.luau('local S = game.ServerStorage; local b = S:FindFirstChild("_PushGlb"); if b then b:Destroy() end; b = Instance.new("Folder"); b.Name = "_PushGlb"; b.Parent = S; return 1')
            for j in range(0, len(b64), 120000):
                s.luau(f'local v = Instance.new("StringValue"); v.Name = "{j // 120000:03d}"; v.Value = "{b64[j:j + 120000]}"; v.Parent = game.ServerStorage._PushGlb; return 1')
            m = meshes[name]; c3 = lambda a: ",".join(repr(float(x)) for x in a)
            print(s.luau(LUA % dict(folder=folder, model=model, name=name, vn=len(v), fn=len(f), lo=c3(lo), k=repr(k), mid=c3(mid), mat=m[0], rgb=",".join(map(str, m[1])), first="true" if i == 0 else "false")), len(f), "tris", flush=True)
        for part, pv in meta.get("pivots", {}).items():
            at, ax = ([a[0], a[2], -a[1]] for a in (pv["at"], pv["axis"]))
            s.luau(f'local m = game.ServerStorage["{folder}"]["{model}"]; m:SetAttribute("{part}_at", Vector3.new({c3(at)})); m:SetAttribute("{part}_axis", Vector3.new({c3(ax)})); return 1')
    finally: s.close()
