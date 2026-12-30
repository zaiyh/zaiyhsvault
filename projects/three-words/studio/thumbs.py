"""Thumbnail stills: thumbs.py tA tB tC  -> out/three-words/thumb/<name>_raw.png. Its own module and vertical camera; the film's shots are never touched."""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/three-words/studio"; sys.path[:0] = [str(D), str(V / "library/mesh"), str(V / "scripts/roblox")]
import cv2, numpy as np, studio_rec as R; from PIL import Image; from push import find; from scenes import MODS, SCENES, src, rd
s = find("three-words"); s.timeout = 60
def put(n, t): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
try:
    for n in ("Faces", "Rig", "World"): put(n, src(n))
    t = src("Lake"); i = t.rindex("\nfunction O.pose("); put("ThumbShots", t[:i] + "\n" + rd("thumbs.luau") + t[i:])
    s.luau("_G.T=require(game.ServerStorage.ThumbShots:Clone()) _G.T.build() return 1")
    for n in sys.argv[1:]:
        vf = float(s.luau(f'_G.T.pose("{n}",0) local c=workspace.CurrentCamera _G.C=c.CFrame pcall(function() game:GetService("Selection"):Set({{}}) end) return c.FieldOfView')); time.sleep(3)
        w, h = Image.open(io.BytesIO(s.capture())).size; P, tf, mx, my = R.tile_plan(vf, w, h); L = []
        for p in P:                                                            # upright tiles, one above the other, stitched: the edit camera drops a 90 degree roll
            s.luau(f"local c=workspace.CurrentCamera c.CFrame=_G.C*CFrame.Angles(math.rad({p:.5f}),0,0) c.Focus=c.CFrame*CFrame.new(0,0,-8) c.FieldOfView={tf:.5f} return 1"); time.sleep(.5); s.capture(); L.append(cv2.imdecode(np.frombuffer(s.capture(), np.uint8), cv2.IMREAD_COLOR))
        o = cv2.remap(np.hstack(L), mx, my, cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); cv2.imwrite(str(V / f"out/three-words/thumb/{n}_raw.png"), cv2.resize(o, (1080, 1920), interpolation=cv2.INTER_AREA)); print(n, (w, h), len(L), "tiles", flush=True)
finally:
    s.luau('for _,n in {"Actors","ShotProps"} do local o=workspace:FindFirstChild(n) if o then o:ClearAllChildren() end end local m=game.ServerStorage:FindFirstChild("ThumbShots") if m then m:Destroy() end _G.T=nil return 1'); s.close()
