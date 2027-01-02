"""Sends painted meshes into the open place: push.py <place name, exact> <set name> <mesh.json>. Puts data in ServerStorage.MeshData.<set>, and the PaintedMesh module. Never saves."""
import os, sys, json, time; from pathlib import Path
V = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(V / "scripts/roblox")); from studio_mcp import Studio
def find(name):                                                               # the studio whose place has exactly this name, never another chat's
    name = os.environ.get("STUDIO_PLACE", name)                                   # a second window for the same video: a copy of the place under its own name
    s = Studio()
    for _ in range(12):                                                       # the list is empty for the first seconds
        L = json.loads(s.text(s._rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})))["studios"]; hit = [x for x in L if (x["name"] or "").rsplit(".rbxl", 1)[0] == name]
        if hit: break
        time.sleep(1)
    assert len(hit) == 1, [x["name"] for x in L]; s.sid = hit[0]["id"]; return s
if __name__ == "__main__":
    s = find(sys.argv[1]); D = json.load(open(sys.argv[3])); v3 = lambda a: "Vector3.new(%r,%r,%r)" % tuple(a)
    src = (V / "library/mesh/PaintedMesh.luau").read_text(encoding="utf8")
    s.luau(f'local S=game.ServerStorage local o=S:FindFirstChild("PaintedMesh") if o then o:Destroy() end o=Instance.new("ModuleScript") o.Name="PaintedMesh" o.Source=[==[{src}]==] o.Parent=S local d=S:FindFirstChild("MeshData") or Instance.new("Folder",S) d.Name="MeshData" local x=d:FindFirstChild("{sys.argv[2]}") if x then x:Destroy() end x=Instance.new("Folder",d) x.Name="{sys.argv[2]}" return 1')
    B, n = [], 0; H = f'local R=game.ServerStorage.MeshData["{sys.argv[2]}"] local function g(p,n) local x=p:FindFirstChild(n) or Instance.new("Folder",p) x.Name=n return x end\n'
    def flush():
        global B, n
        if B: s.luau(H + "\n".join(B) + "\nreturn 1"); B, n = [], 0
    for ob, L in D.items():
        for q in L:
            B.append(f'do local f=g(g(R,"{ob}"),"{q["mat"]}") f:SetAttribute("vn",{q["vn"]}) f:SetAttribute("fn",{q["fn"]}) f:SetAttribute("k",{q["k"]!r}) f:SetAttribute("lo",{v3(q["lo"])}) f:SetAttribute("mid",{v3(q["mid"])}) f:SetAttribute("uk",{q.get("uk", 0)!r}) end')
            for j in range(0, len(q["b64"]), 150000):
                t = q["b64"][j:j + 150000]; B.append(f'do local x=Instance.new("StringValue") x.Name="{j // 150000:03d}" x.Value="{t}" x.Parent=R["{ob}"]["{q["mat"]}"] end'); n += len(t)
                if n > 600000: flush()
    flush(); print("pushed", sys.argv[2], sum(q["fn"] for L in D.values() for q in L), "tris"); s.close()
