"""Dresses the cast in F Class's own Studio and takes a line-up. cast.py build [names: only these, the others stay] | look [turn in degrees ...] | look:Name,Name [turn ...]   -> out/f-class/cast/lineup_<turn>.jpg. Run from the vault root."""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find; from PIL import Image
rd = lambda f: (D / f).read_text(encoding="utf8"); s = find("f-class"); s.timeout = 55
def store(i, n):                                                               # free store model, kept in the open place only
    if "true" in s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Store") then local f=Instance.new("Folder") f.Name="Store" f.Parent=S end return tostring(S.Store:FindFirstChild("{i}")~=nil)'): return
    s.luau('local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Fixed c.CFrame=CFrame.new(0,500,0) _G.B={} for _,x in workspace:GetChildren() do _G.B[x]=1 end return 1')
    s.call("insert_asset", {"assetId": i, "assetName": n, "assetType": "Model", "datamodel_type": "Edit"})
    print("store", n, s.luau(f'local m=Instance.new("Model") m.Name="{i}" for _,x in workspace:GetChildren() do if not _G.B[x] and not x:IsA("Terrain") and not x:IsA("Camera") then x.Parent=m end end for _,x in m:GetDescendants() do if x:IsA("LuaSourceContainer") or x:IsA("Sound") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end m.Parent=game.ServerStorage.Store return #m:GetDescendants()'), flush=True)
if sys.argv[1] == "build":
    for n in ("Strong", "Faces"): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(n + ".luau")}]=====] m.Parent=S return 1')
    s.timeout = 100; store("113368060863372", "Boot"); O = sys.argv[2:]; B = [O[i:i + 5] for i in range(0, len(O), 5)] or [None]
    for b in B: print(s.luau(('_G.ONLY = { "%s" } ' % '", "'.join(b) if b else "_G.ONLY = nil ") + rd("cast.luau")))
else:
    for t in sys.argv[2:] or ["0"]:
        print(s.luau(('_G.LINE = { "%s" } ' % sys.argv[1].split(":")[1].replace(",", '", "') if ":" in sys.argv[1] else "_G.LINE = nil ") + rd("lineup.luau").replace("@TURN@", t))); time.sleep(3 if t == (sys.argv[2:] or ["0"])[0] else 1.5); O = V / "out/f-class/cast"; O.mkdir(parents=True, exist_ok=True)
        im = Image.open(io.BytesIO(s.capture("cast"))).convert("RGB"); im.save(O / f"lineup{"2" if ":" in sys.argv[1] else ""}_{t}.jpg", quality=92)
s.close()
