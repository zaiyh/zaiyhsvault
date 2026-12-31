"""The feelings each lead needs, on their own head and hair at phone size (stage 5 step 3). Top row level, second row 18 degrees down as they are filmed when sad.   feel.py -> out/scaredy-cat/cast/feel.jpg"""
import io, sys, time; sys.path[:0] = ["library/mesh", "scripts/roblox", "projects/scaredy-cat/studio"]
from push import find
from PIL import Image, ImageDraw
D = "projects/scaredy-cat/studio/"; s = find("scaredy-cat"); s.timeout = 60; R = []
for n in ("Strong", "Faces"): s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{open(D + n + ".luau", encoding="utf8").read()}]=====] m.Parent=S return 1')
SET = {"Wren": sys.argv[1].split(","), "Brother": sys.argv[2].split(",")}
for who, N in SET.items():
    L = ",".join(f'"{n}"' for n in N)
    r = s.luau(f'''local H=game.ServerStorage.Hidden for _,x in workspace:GetChildren() do if x.Name:sub(1,4)=="REF_" then x.Parent=H elseif x.Name=="Lineup" or x.Name=="Heads" then x:Destroy() end end
local f=Instance.new("Folder") f.Name="Heads" f.Parent=workspace local b=Instance.new("Part") b.Anchored=true b.Size=Vector3.new(120,80,1) b.Position=Vector3.new(600,8,-988) b.Color=Color3.fromRGB(120,140,150) b.Material=Enum.Material.SmoothPlastic b.Parent=f
local G=game.Lighting G.ClockTime=14 G.GeographicLatitude=60 G.Brightness=1.3 G.Ambient=Color3.fromRGB(165,163,160) G.OutdoorAmbient=G.Ambient G.ExposureCompensation=0 for _,x in G:GetChildren() do if x:IsA("PostEffect") then x.Enabled=false end end local F=require(game.ServerStorage.Faces:Clone()) local R=require(game.ServerStorage.Rig:Clone())
for i,n in {{{L}}} do for v,t in {{ 0,-18 }} do local r=game.ServerStorage.Outfits.{who}:Clone() r.Parent=f local k=r:GetScale() r.HumanoidRootPart.CFrame=CFrame.new(600+(i-{(len(N)+1)/2})*2.35*k,(8.2-v*2.7)*1.0-3*(k-1)*.3,-980)*CFrame.Angles(0,math.rad(180),0)*CFrame.new(0,-1.5*k,0) R.j(r,"NK",t,0,0) F.set(r,n) end end
R.cam(Vector3.new(600,4.2,-958),Vector3.new(600,4.2,-980),15.5) return 1'''); assert str(r).strip() == "1", r
    time.sleep(2.2); im = Image.open(io.BytesIO(s.capture())).convert("RGB"); d = ImageDraw.Draw(im); w, h = im.size; k = .97 if who == "Wren" else .8
    for i, n in enumerate(N): d.text((w / 2 + (i - (len(N) - 1) / 2) * 2.35 * k * h / 5.99, 6), n, fill=(255, 255, 0), font_size=24, anchor="ma")
    R.append(im)
s.luau('for _,x in game.Lighting:GetChildren() do if x:IsA("PostEffect") then x.Enabled=true end end workspace.Heads:Destroy() return 1'); s.close()
S = Image.new("RGB", (R[0].width, R[0].height * 2)); [S.paste(x, (0, i * R[0].height)) for i, x in enumerate(R)]; S.save("out/scaredy-cat/cast/feel.jpg", quality=92)
