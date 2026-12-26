"""Look at chosen frames of a shot module fast: frames.py <Shots.lua> <sheet> <frame> [<frame> ...]
Pushes the module, poses each frame, captures it ungraded, one sheet of 5 across. Place-wide light goes back after."""
import io, os, re, sys, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
from PIL import Image
src = open(os.path.join(here, "peek.py"), encoding="utf-8").read(); grab = lambda n: re.search(n + r' = PROPS \+ """(.*?)"""', src, re.S).group(1)
props = re.search(r'PROPS = """(.*?)"""', src, re.S).group(1); keep, back = props + grab("KEEP"), props + grab("BACK")
def mod(s, name, path):
    t = open(path, encoding="utf-8").read(); q = "=" * 8; parts = [t[i:i + 90000] for i in range(0, len(t), 90000)]
    s.luau(f'local S = game.ServerStorage; local m = S:FindFirstChild("{name}") or Instance.new("ModuleScript"); m.Name = "{name}"; m.Parent = S; _G.MSsrc = ""; return 1')
    s.luau('local f = game.ServerStorage:FindFirstChild("MS_Src") or Instance.new("Folder"); f.Name = "MS_Src"; f:ClearAllChildren(); f.Parent = game.ServerStorage; return 1')
    for i, p in enumerate(parts): s.luau(f'local v = Instance.new("StringValue"); v.Name = "{i:02d}"; v.Value = [{q}[\n{p}]{q}]; v.Parent = game.ServerStorage.MS_Src; return 1')
    s.luau(f'local f = game.ServerStorage.MS_Src; local t = f:GetChildren(); table.sort(t, function(a,b) return a.Name < b.Name end); local o = ""; for _, v in t do o ..= v.Value end; game:GetService("ScriptEditorService"):UpdateSourceAsync(game.ServerStorage["{name}"], function() return o end); f:Destroy(); return #o')
if __name__ == "__main__":
    s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=90); ims = []; kept = False
    try:
        mod(s, "MSMoods", os.path.join(here, "MSMoods.lua")); mod(s, "MSShots", sys.argv[1]); s.luau(keep); kept = True
        for f in map(int, sys.argv[3:]):
            print(s.luau(f'pcall(function() game:GetService("Selection"):Set({{}}) end); local M = require(game.ServerStorage.MSShots:Clone()); return M.frame({f})')); time.sleep(0.35)
            im = Image.open(io.BytesIO(s.capture())).convert("RGB").rotate(90, expand=True); w = int(im.height * 9 / 16); x = (im.width - w) // 2; im = im.crop((x, 0, x + w, im.height))
            box = im.convert("L").point(lambda p: 255 if p > 6 else 0).getbbox(); im = im.crop(box); im.thumbnail((400, 710)); ims.append(im)
    finally:
        try:
            if kept:
                s.luau('local ok, M = pcall(function() return require(game.ServerStorage.MSShots:Clone()) end); if ok then M.finish() end; return 1'); print(s.luau(back))
        finally: s.close()
    w, h = ims[0].width + 5, ims[0].height + 5; c = min(5, len(ims)); sh = Image.new("RGB", (w * c, h * -(-len(ims) // c)), "white")
    for k, i in enumerate(ims): sh.paste(i, ((k % c) * w, (k // c) * h))
    sh.save(f"out/memory-shop/peek/{sys.argv[2]}.jpg", quality=87); print(sh.size)
