"""Sends tiling surfaces into the open place: surf_push.py <place name> <folder> <name[:size[:rough 0-255]]> ...   (surf_paint.py makes them, Surface.luau uses them). Never saves."""
import sys, base64, time, cv2; from pathlib import Path; V = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
src = (V / "library/mesh/Surface.luau").read_text(encoding="utf8"); s = find(sys.argv[1]); s.timeout = 25; F = Path(sys.argv[2])
s.luau(f'local S=game.ServerStorage local o=S:FindFirstChild("Surface") if o then o:Destroy() end o=Instance.new("ModuleScript") o.Name="Surface" o.Source=[==[{src}]==] o.Parent=S local d=S:FindFirstChild("SurfData") or Instance.new("Folder",S) d.Name="SurfData" return 1')
for a in sys.argv[3:]:
    n, w, r = (a.split(":") + ["512", "200"][len(a.split(":")) - 1:])[:3]; w = int(w)
    s.luau(f'local D=game.ServerStorage.SurfData local x=D:FindFirstChild("{n}") if x then x:Destroy() end x=Instance.new("Folder",D) x.Name="{n}" x:SetAttribute("rough",{r}) x:SetAttribute("stamp",{int(time.time())}) for _,k in {{"c","n"}} do local f=Instance.new("Folder",x) f.Name=k f:SetAttribute("w",{w}) end return 1')
    C = []
    for k in "cn": e = base64.b64encode(cv2.cvtColor(cv2.resize(cv2.imread(str(F / f"{n}_{k}.png")), (w, w), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB).tobytes()).decode(); C += [(k, j // 150000, e[j:j + 150000]) for j in range(0, len(e), 150000)]
    for j in range(0, len(C), 6): s.luau(f'local d=game.ServerStorage.SurfData["{n}"]\n' + "\n".join(f'do local v=Instance.new("StringValue") v.Name="{i:03d}" v.Value="{c}" v.Parent=d["{k}"] end' for k, i, c in C[j:j + 6]) + "\nreturn 1")
    print("surface", n, w, flush=True)
s.close()
