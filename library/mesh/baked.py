"""Sends baked models into the open place: baked.py <place name> <bake folder> <name[:picture size]> ...  (made by scripts/blender/props/bake_kit.py, built by Baked.luau). Never saves."""
import sys, base64, time, numpy as np, cv2; from pathlib import Path; V = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
place, folder = sys.argv[1], Path(sys.argv[2]); src = (V / "library/mesh/Baked.luau").read_text(encoding="utf8")
for a in sys.argv[3:]:
    n, size = (a.split(":") + ["1024"])[:2]; size = int(size); z = np.load(folder / f"{n}.npz"); p = z["p"]; mid = (p.min(0) + p.max(0)) / 2; r = np.c_[p, z["n"], z["uv"]].astype("<f4").tobytes() + z["f"].astype("<u2").tobytes(); D = {"mesh": r}
    for k in "cn": im = cv2.cvtColor(cv2.imread(str(folder / f"{n}_{k}.png")), cv2.COLOR_BGR2RGB); im = cv2.resize(im, (size, size), interpolation=cv2.INTER_AREA) if im.shape[0] != size else im; D[k] = im.tobytes()
    for t in range(4):
        try:
            s = find(place); s.timeout = 25; s.luau(f'local S=game.ServerStorage local o=S:FindFirstChild("Baked") if o then o:Destroy() end o=Instance.new("ModuleScript") o.Name="Baked" o.Source=[==[{src}]==] o.Parent=S local B=S:FindFirstChild("BakedData") or Instance.new("Folder",S) B.Name="BakedData" local d=B:FindFirstChild("{n}") if d then d:Destroy() end d=Instance.new("Folder") d.Name="{n}" for _,k in {{"mesh","c","n"}} do local f=Instance.new("Folder") f.Name=k f:SetAttribute("w",{size}) f.Parent=d end d:SetAttribute("vn",{len(p)}) d:SetAttribute("fn",{len(z["f"])}) d:SetAttribute("mid",Vector3.new({mid[0]},{mid[1]},{mid[2]})) d:SetAttribute("stamp",{time.time()}) d.Parent=B return 1')
            C = [(k, i, c) for k, b in D.items() for e in [base64.b64encode(b).decode()] for i, c in enumerate(e[j:j + 150000] for j in range(0, len(e), 150000))]
            for j in range(0, len(C), 6): s.luau(f'local d=game.ServerStorage.BakedData["{n}"]\n' + "\n".join(f'do local v=Instance.new("StringValue") v.Name="{i:03d}" v.Value="{c}" v.Parent=d["{k}"] end' for k, i, c in C[j:j + 6]) + "\nreturn 1")
            s.close(); print("baked", n, len(z["f"]), "tris", size, flush=True); break
        except Exception as e: print("again:", type(e).__name__, str(e)[:120], flush=True)
    else: sys.exit("not sent: " + n)
